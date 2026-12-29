# Reading attempt

## Attempt overview

Created 2026-12-28 19:55:27 +0330 (Asia/Tehran). Noted status: approved.

```
{
  "logging_schema_version": 1,
  "attempt_id": "a1190f92-82d0-4896-9724-fb01572187d6",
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

### 2026-12-28 19:55:28 +0330 · configuration · allocation-resolved

[Event 2](events/000002-20261228-195528+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "9e718649-92e0-4dae-b0bb-ed448d14a221",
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
    "deadline_at": "2026-12-28T16:40:28.311429+00:00"
  }
}
```

### 2026-12-28 19:55:29 +0330 · configuration · allocation-resolved

[Event 35](events/000035-20261228-195529+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "a9e827f0-21cc-480c-bfcd-d7d5dfbfc19a",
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
    "deadline_at": "2026-12-28T16:40:28.311429+00:00"
  }
}
```

## Passage generation

### 2026-12-28 19:55:28 +0330 · passage · operation-started

[Event 4](events/000004-20261228-195528+0330-passage-operation-started.json)

```
{
  "module_id": "9e718649-92e0-4dae-b0bb-ed448d14a221",
  "operation": "generate",
  "request": {
    "_candidate_id": "9e718649-92e0-4dae-b0bb-ed448d14a221",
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

### 2026-12-28 19:55:28 +0330 · passage · decoded-response

[Event 5](events/000005-20261228-195528+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-38313740",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09. 4492010: People agreed to keep detailed records and come back before the end of the month. 4691838: During the second visit, each child received a card with a picture of the garden. 2889634: During the second visit, each child received a card with a picture of the garden. 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7942542 6470744 1422208 5659931 2034240 5930809"
        },
        {
          "ref": "b",
          "text": "The register lists site-38313740-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5449017: Once the shelves were empty, people brought the books down to the tram stop together. 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
        },
        {
          "ref": "c",
          "text": "The register lists site-38313740-02. 7135205: One director worried that changing the entrance would make the building harder to find. 9826792: When the rain stopped, the younger volunteers carried every box back inside. 328593: Once the shelves were empty, people brought the books down to the tram stop together. 6656604: When the rain stopped, the younger volunteers carried every box back inside. 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
        },
        {
          "ref": "d",
          "text": "The register lists site-38313740-03. 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. 4664101: During the second visit, each child received a card with a picture of the garden. 5219825: The new assistant was patient with callers and always let them explain what had happened. 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
        },
        {
          "ref": "e",
          "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
        },
        {
          "ref": "f",
          "text": "The register lists site-38313740-05. 5445596: One director worried that changing the entrance would make the building harder to find. 5447529: The new assistant was patient with callers and always let them explain what had happened. 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. 3255058: One director worried that changing the entrance would make the building harder to find. 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
        },
        {
          "ref": "g",
          "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
        },
        {
          "ref": "h",
          "text": "The register lists site-38313740-07. 7539524: The new assistant was patient with callers and always let them explain what had happened. 897831: The new assistant was patient with callers and always let them explain what had happened. 5276725: One director worried that changing the entrance would make the building harder to find. 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
        },
        {
          "ref": "i",
          "text": "The register lists site-38313740-08. 2671058: The new assistant was patient with callers and always let them explain what had happened. 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. 226208 9339189 1875457 9402768 1622426 407619"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:55:28 +0330 · passage · validated-response

[Event 6](events/000006-20261228-195528+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-38313740",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09. 4492010: People agreed to keep detailed records and come back before the end of the month. 4691838: During the second visit, each child received a card with a picture of the garden. 2889634: During the second visit, each child received a card with a picture of the garden. 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7942542 6470744 1422208 5659931 2034240 5930809"
        },
        {
          "ref": "b",
          "text": "The register lists site-38313740-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5449017: Once the shelves were empty, people brought the books down to the tram stop together. 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
        },
        {
          "ref": "c",
          "text": "The register lists site-38313740-02. 7135205: One director worried that changing the entrance would make the building harder to find. 9826792: When the rain stopped, the younger volunteers carried every box back inside. 328593: Once the shelves were empty, people brought the books down to the tram stop together. 6656604: When the rain stopped, the younger volunteers carried every box back inside. 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
        },
        {
          "ref": "d",
          "text": "The register lists site-38313740-03. 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. 4664101: During the second visit, each child received a card with a picture of the garden. 5219825: The new assistant was patient with callers and always let them explain what had happened. 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
        },
        {
          "ref": "e",
          "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
        },
        {
          "ref": "f",
          "text": "The register lists site-38313740-05. 5445596: One director worried that changing the entrance would make the building harder to find. 5447529: The new assistant was patient with callers and always let them explain what had happened. 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. 3255058: One director worried that changing the entrance would make the building harder to find. 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
        },
        {
          "ref": "g",
          "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
        },
        {
          "ref": "h",
          "text": "The register lists site-38313740-07. 7539524: The new assistant was patient with callers and always let them explain what had happened. 897831: The new assistant was patient with callers and always let them explain what had happened. 5276725: One director worried that changing the entrance would make the building harder to find. 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
        },
        {
          "ref": "i",
          "text": "The register lists site-38313740-08. 2671058: The new assistant was patient with callers and always let them explain what had happened. 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. 226208 9339189 1875457 9402768 1622426 407619"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:55:28 +0330 · passage · passage-validation

[Event 8](events/000008-20261228-195528+0330-passage-passage-validation.json)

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

### 2026-12-28 19:55:29 +0330 · passage · passage-frozen

[Event 18](events/000018-20261228-195529+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-38313740",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09. 4492010: People agreed to keep detailed records and come back before the end of the month. 4691838: During the second visit, each child received a card with a picture of the garden. 2889634: During the second visit, each child received a card with a picture of the garden. 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7942542 6470744 1422208 5659931 2034240 5930809"
      },
      {
        "ref": "b",
        "text": "The register lists site-38313740-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5449017: Once the shelves were empty, people brought the books down to the tram stop together. 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
      },
      {
        "ref": "c",
        "text": "The register lists site-38313740-02. 7135205: One director worried that changing the entrance would make the building harder to find. 9826792: When the rain stopped, the younger volunteers carried every box back inside. 328593: Once the shelves were empty, people brought the books down to the tram stop together. 6656604: When the rain stopped, the younger volunteers carried every box back inside. 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
      },
      {
        "ref": "d",
        "text": "The register lists site-38313740-03. 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. 4664101: During the second visit, each child received a card with a picture of the garden. 5219825: The new assistant was patient with callers and always let them explain what had happened. 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
      },
      {
        "ref": "e",
        "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
      },
      {
        "ref": "f",
        "text": "The register lists site-38313740-05. 5445596: One director worried that changing the entrance would make the building harder to find. 5447529: The new assistant was patient with callers and always let them explain what had happened. 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. 3255058: One director worried that changing the entrance would make the building harder to find. 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
      },
      {
        "ref": "g",
        "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
      },
      {
        "ref": "h",
        "text": "The register lists site-38313740-07. 7539524: The new assistant was patient with callers and always let them explain what had happened. 897831: The new assistant was patient with callers and always let them explain what had happened. 5276725: One director worried that changing the entrance would make the building harder to find. 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
      },
      {
        "ref": "i",
        "text": "The register lists site-38313740-08. 2671058: The new assistant was patient with callers and always let them explain what had happened. 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. 226208 9339189 1875457 9402768 1622426 407619"
      }
    ]
  }
]
```

## Question generation

### 2026-12-28 19:55:28 +0330 · question_feasibility · operation-started

[Event 9](events/000009-20261228-195528+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "9e718649-92e0-4dae-b0bb-ed448d14a221",
  "operation": "generate",
  "request": {
    "_candidate_id": "9e718649-92e0-4dae-b0bb-ed448d14a221",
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
        "title": "site-38313740",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09. 4492010: People agreed to keep detailed records and come back before the end of the month. 4691838: During the second visit, each child received a card with a picture of the garden. 2889634: During the second visit, each child received a card with a picture of the garden. 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7942542 6470744 1422208 5659931 2034240 5930809"
          },
          {
            "ref": "b",
            "text": "The register lists site-38313740-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5449017: Once the shelves were empty, people brought the books down to the tram stop together. 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
          },
          {
            "ref": "c",
            "text": "The register lists site-38313740-02. 7135205: One director worried that changing the entrance would make the building harder to find. 9826792: When the rain stopped, the younger volunteers carried every box back inside. 328593: Once the shelves were empty, people brought the books down to the tram stop together. 6656604: When the rain stopped, the younger volunteers carried every box back inside. 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
          },
          {
            "ref": "d",
            "text": "The register lists site-38313740-03. 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. 4664101: During the second visit, each child received a card with a picture of the garden. 5219825: The new assistant was patient with callers and always let them explain what had happened. 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
          },
          {
            "ref": "e",
            "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
          },
          {
            "ref": "f",
            "text": "The register lists site-38313740-05. 5445596: One director worried that changing the entrance would make the building harder to find. 5447529: The new assistant was patient with callers and always let them explain what had happened. 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. 3255058: One director worried that changing the entrance would make the building harder to find. 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
          },
          {
            "ref": "g",
            "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
          },
          {
            "ref": "h",
            "text": "The register lists site-38313740-07. 7539524: The new assistant was patient with callers and always let them explain what had happened. 897831: The new assistant was patient with callers and always let them explain what had happened. 5276725: One director worried that changing the entrance would make the building harder to find. 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
          },
          {
            "ref": "i",
            "text": "The register lists site-38313740-08. 2671058: The new assistant was patient with callers and always let them explain what had happened. 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. 226208 9339189 1875457 9402768 1622426 407619"
          }
        ]
      }
    ],
    "passage_version": "edc2523b80405558fd2e03b2feb5ceede8150fb5ee499a941af5c21eb27abc7f",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 163,
        "text": "4492010: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 164,
        "end": 254,
        "text": "4691838: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 255,
        "end": 345,
        "text": "2889634: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 346,
        "end": 446,
        "text": "2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 447,
        "end": 494,
        "text": "7942542 6470744 1422208 5659931 2034240 5930809"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-03."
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
        "text": "1167039: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 316,
        "text": "1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 317,
        "end": 411,
        "text": "5449017: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 412,
        "end": 483,
        "text": "5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 133,
        "text": "7135205: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 134,
        "end": 219,
        "text": "9826792: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 220,
        "end": 313,
        "text": "328593: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 314,
        "end": 399,
        "text": "6656604: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 400,
        "end": 509,
        "text": "4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 136,
        "text": "7471463: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 137,
        "end": 236,
        "text": "7677273: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 237,
        "end": 327,
        "text": "4664101: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 426,
        "text": "5219825: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 427,
        "end": 497,
        "text": "5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "8087606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 230,
        "text": "6725302: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 231,
        "end": 330,
        "text": "4439423: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 331,
        "end": 430,
        "text": "1637095: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 431,
        "end": 502,
        "text": "1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 133,
        "text": "5445596: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 134,
        "end": 232,
        "text": "5447529: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 233,
        "end": 332,
        "text": "7965998: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 333,
        "end": 429,
        "text": "3255058: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 430,
        "end": 507,
        "text": "4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 136,
        "text": "4573513: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 137,
        "end": 222,
        "text": "7172871: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 223,
        "end": 317,
        "text": "66444: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 318,
        "end": 413,
        "text": "5457290: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 414,
        "end": 509,
        "text": "5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 135,
        "text": "7539524: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 136,
        "end": 233,
        "text": "897831: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 234,
        "end": 330,
        "text": "5276725: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 331,
        "end": 422,
        "text": "1278828: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 484,
        "text": "8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 135,
        "text": "2671058: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 136,
        "end": 234,
        "text": "5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 235,
        "end": 330,
        "text": "3263401: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 331,
        "end": 430,
        "text": "2562621: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 431,
        "end": 476,
        "text": "226208 9339189 1875457 9402768 1622426 407619"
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

### 2026-12-28 19:55:28 +0330 · question_feasibility · decoded-response

[Event 10](events/000010-20261228-195528+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "edc2523b80405558fd2e03b2feb5ceede8150fb5ee499a941af5c21eb27abc7f",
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

### 2026-12-28 19:55:28 +0330 · question_feasibility · validated-response

[Event 11](events/000011-20261228-195528+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "edc2523b80405558fd2e03b2feb5ceede8150fb5ee499a941af5c21eb27abc7f",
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

### 2026-12-28 19:55:29 +0330 · reference_review · operation-started

[Event 13](events/000013-20261228-195529+0330-reference_review-operation-started.json)

```
{
  "module_id": "9e718649-92e0-4dae-b0bb-ed448d14a221",
  "operation": "generate",
  "request": {
    "_candidate_id": "9e718649-92e0-4dae-b0bb-ed448d14a221",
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
        "title": "site-38313740",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09. 4492010: People agreed to keep detailed records and come back before the end of the month. 4691838: During the second visit, each child received a card with a picture of the garden. 2889634: During the second visit, each child received a card with a picture of the garden. 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7942542 6470744 1422208 5659931 2034240 5930809"
          },
          {
            "ref": "b",
            "text": "The register lists site-38313740-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5449017: Once the shelves were empty, people brought the books down to the tram stop together. 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
          },
          {
            "ref": "c",
            "text": "The register lists site-38313740-02. 7135205: One director worried that changing the entrance would make the building harder to find. 9826792: When the rain stopped, the younger volunteers carried every box back inside. 328593: Once the shelves were empty, people brought the books down to the tram stop together. 6656604: When the rain stopped, the younger volunteers carried every box back inside. 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
          },
          {
            "ref": "d",
            "text": "The register lists site-38313740-03. 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. 4664101: During the second visit, each child received a card with a picture of the garden. 5219825: The new assistant was patient with callers and always let them explain what had happened. 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
          },
          {
            "ref": "e",
            "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
          },
          {
            "ref": "f",
            "text": "The register lists site-38313740-05. 5445596: One director worried that changing the entrance would make the building harder to find. 5447529: The new assistant was patient with callers and always let them explain what had happened. 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. 3255058: One director worried that changing the entrance would make the building harder to find. 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
          },
          {
            "ref": "g",
            "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
          },
          {
            "ref": "h",
            "text": "The register lists site-38313740-07. 7539524: The new assistant was patient with callers and always let them explain what had happened. 897831: The new assistant was patient with callers and always let them explain what had happened. 5276725: One director worried that changing the entrance would make the building harder to find. 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
          },
          {
            "ref": "i",
            "text": "The register lists site-38313740-08. 2671058: The new assistant was patient with callers and always let them explain what had happened. 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. 226208 9339189 1875457 9402768 1622426 407619"
          }
        ]
      }
    ],
    "passage_version": "edc2523b80405558fd2e03b2feb5ceede8150fb5ee499a941af5c21eb27abc7f",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 163,
        "text": "4492010: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 164,
        "end": 254,
        "text": "4691838: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 255,
        "end": 345,
        "text": "2889634: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 346,
        "end": 446,
        "text": "2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 447,
        "end": 494,
        "text": "7942542 6470744 1422208 5659931 2034240 5930809"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-03."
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
        "text": "1167039: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 316,
        "text": "1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 317,
        "end": 411,
        "text": "5449017: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 412,
        "end": 483,
        "text": "5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 133,
        "text": "7135205: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 134,
        "end": 219,
        "text": "9826792: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 220,
        "end": 313,
        "text": "328593: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 314,
        "end": 399,
        "text": "6656604: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 400,
        "end": 509,
        "text": "4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 136,
        "text": "7471463: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 137,
        "end": 236,
        "text": "7677273: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 237,
        "end": 327,
        "text": "4664101: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 426,
        "text": "5219825: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 427,
        "end": 497,
        "text": "5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "8087606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 230,
        "text": "6725302: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 231,
        "end": 330,
        "text": "4439423: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 331,
        "end": 430,
        "text": "1637095: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 431,
        "end": 502,
        "text": "1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 133,
        "text": "5445596: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 134,
        "end": 232,
        "text": "5447529: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 233,
        "end": 332,
        "text": "7965998: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 333,
        "end": 429,
        "text": "3255058: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 430,
        "end": 507,
        "text": "4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 136,
        "text": "4573513: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 137,
        "end": 222,
        "text": "7172871: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 223,
        "end": 317,
        "text": "66444: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 318,
        "end": 413,
        "text": "5457290: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 414,
        "end": 509,
        "text": "5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 135,
        "text": "7539524: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 136,
        "end": 233,
        "text": "897831: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 234,
        "end": 330,
        "text": "5276725: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 331,
        "end": 422,
        "text": "1278828: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 484,
        "text": "8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 135,
        "text": "2671058: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 136,
        "end": 234,
        "text": "5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 235,
        "end": 330,
        "text": "3263401: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 331,
        "end": 430,
        "text": "2562621: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 431,
        "end": 476,
        "text": "226208 9339189 1875457 9402768 1622426 407619"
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

### 2026-12-28 19:55:29 +0330 · reference_review · decoded-response

[Event 14](events/000014-20261228-195529+0330-reference_review-decoded-response.json)

```
{
  "passage_version": "edc2523b80405558fd2e03b2feb5ceede8150fb5ee499a941af5c21eb27abc7f",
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

### 2026-12-28 19:55:29 +0330 · reference_review · validated-response

[Event 15](events/000015-20261228-195529+0330-reference_review-validated-response.json)

```
{
  "passage_version": "edc2523b80405558fd2e03b2feb5ceede8150fb5ee499a941af5c21eb27abc7f",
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

### 2026-12-28 19:55:29 +0330 · questions · preflight-verdict

[Event 17](events/000017-20261228-195529+0330-questions-preflight-verdict.json)

```
{
  "passage_version": "edc2523b80405558fd2e03b2feb5ceede8150fb5ee499a941af5c21eb27abc7f",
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

### 2026-12-28 19:55:29 +0330 · questions · operation-started

[Event 19](events/000019-20261228-195529+0330-questions-operation-started.json)

```
{
  "module_id": "9e718649-92e0-4dae-b0bb-ed448d14a221",
  "operation": "generate",
  "request": {
    "_candidate_id": "9e718649-92e0-4dae-b0bb-ed448d14a221",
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
        "title": "site-38313740",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09. 4492010: People agreed to keep detailed records and come back before the end of the month. 4691838: During the second visit, each child received a card with a picture of the garden. 2889634: During the second visit, each child received a card with a picture of the garden. 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7942542 6470744 1422208 5659931 2034240 5930809"
          },
          {
            "ref": "b",
            "text": "The register lists site-38313740-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5449017: Once the shelves were empty, people brought the books down to the tram stop together. 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
          },
          {
            "ref": "c",
            "text": "The register lists site-38313740-02. 7135205: One director worried that changing the entrance would make the building harder to find. 9826792: When the rain stopped, the younger volunteers carried every box back inside. 328593: Once the shelves were empty, people brought the books down to the tram stop together. 6656604: When the rain stopped, the younger volunteers carried every box back inside. 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
          },
          {
            "ref": "d",
            "text": "The register lists site-38313740-03. 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. 4664101: During the second visit, each child received a card with a picture of the garden. 5219825: The new assistant was patient with callers and always let them explain what had happened. 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
          },
          {
            "ref": "e",
            "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
          },
          {
            "ref": "f",
            "text": "The register lists site-38313740-05. 5445596: One director worried that changing the entrance would make the building harder to find. 5447529: The new assistant was patient with callers and always let them explain what had happened. 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. 3255058: One director worried that changing the entrance would make the building harder to find. 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
          },
          {
            "ref": "g",
            "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
          },
          {
            "ref": "h",
            "text": "The register lists site-38313740-07. 7539524: The new assistant was patient with callers and always let them explain what had happened. 897831: The new assistant was patient with callers and always let them explain what had happened. 5276725: One director worried that changing the entrance would make the building harder to find. 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
          },
          {
            "ref": "i",
            "text": "The register lists site-38313740-08. 2671058: The new assistant was patient with callers and always let them explain what had happened. 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. 226208 9339189 1875457 9402768 1622426 407619"
          }
        ]
      }
    ],
    "passage_version": "edc2523b80405558fd2e03b2feb5ceede8150fb5ee499a941af5c21eb27abc7f",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 163,
        "text": "4492010: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 164,
        "end": 254,
        "text": "4691838: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 255,
        "end": 345,
        "text": "2889634: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 346,
        "end": 446,
        "text": "2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 447,
        "end": 494,
        "text": "7942542 6470744 1422208 5659931 2034240 5930809"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-03."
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
        "text": "1167039: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 316,
        "text": "1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 317,
        "end": 411,
        "text": "5449017: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 412,
        "end": 483,
        "text": "5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 133,
        "text": "7135205: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 134,
        "end": 219,
        "text": "9826792: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 220,
        "end": 313,
        "text": "328593: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 314,
        "end": 399,
        "text": "6656604: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 400,
        "end": 509,
        "text": "4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 136,
        "text": "7471463: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 137,
        "end": 236,
        "text": "7677273: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 237,
        "end": 327,
        "text": "4664101: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 426,
        "text": "5219825: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 427,
        "end": 497,
        "text": "5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "8087606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 230,
        "text": "6725302: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 231,
        "end": 330,
        "text": "4439423: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 331,
        "end": 430,
        "text": "1637095: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 431,
        "end": 502,
        "text": "1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 133,
        "text": "5445596: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 134,
        "end": 232,
        "text": "5447529: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 233,
        "end": 332,
        "text": "7965998: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 333,
        "end": 429,
        "text": "3255058: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 430,
        "end": 507,
        "text": "4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 136,
        "text": "4573513: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 137,
        "end": 222,
        "text": "7172871: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 223,
        "end": 317,
        "text": "66444: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 318,
        "end": 413,
        "text": "5457290: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 414,
        "end": 509,
        "text": "5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 135,
        "text": "7539524: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 136,
        "end": 233,
        "text": "897831: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 234,
        "end": 330,
        "text": "5276725: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 331,
        "end": 422,
        "text": "1278828: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 484,
        "text": "8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 135,
        "text": "2671058: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 136,
        "end": 234,
        "text": "5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 235,
        "end": 330,
        "text": "3263401: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 331,
        "end": 430,
        "text": "2562621: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 431,
        "end": 476,
        "text": "226208 9339189 1875457 9402768 1622426 407619"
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

### 2026-12-28 19:55:29 +0330 · questions · decoded-response

[Event 20](events/000020-20261228-195529+0330-questions-decoded-response.json)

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
      "prompt": "What site-38313740 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-38313740-00"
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
            "text": "site-38313740-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-38313740 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-38313740-01"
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
            "text": "site-38313740-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-38313740 detail appears at number 3?",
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
            "text": "site-38313740-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-38313740 detail appears at number 4?",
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
      "prompt": "What site-38313740 detail appears at number 5?",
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
            "text": "site-38313740-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38313740-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-38313740 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-38313740-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-38313740 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-38313740-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-38313740 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-38313740-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-38313740 detail appears at number 9?",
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
            "text": "site-38313740-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-38313740 detail appears at number 10?",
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
            "text": "site-38313740-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-38313740-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:55:29 +0330 · questions · validated-response

[Event 21](events/000021-20261228-195529+0330-questions-validated-response.json)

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
      "prompt": "What site-38313740 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-38313740-00"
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
            "text": "site-38313740-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-38313740 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-38313740-01"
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
            "text": "site-38313740-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-38313740 detail appears at number 3?",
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
            "text": "site-38313740-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-38313740 detail appears at number 4?",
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
      "prompt": "What site-38313740 detail appears at number 5?",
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
            "text": "site-38313740-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38313740-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-38313740 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-38313740-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-38313740 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-38313740-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-38313740 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-38313740-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-38313740 detail appears at number 9?",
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
            "text": "site-38313740-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-38313740 detail appears at number 10?",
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
            "text": "site-38313740-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-38313740-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:55:29 +0330 · questions · candidate-validated

[Event 23](events/000023-20261228-195529+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-226b959d8f82b31f669df9dc9a10e69a",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-38313740 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-0b603eeaaf44cd6df64d6fd1628fde74",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-38313740 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-e4511e8458f45db5b14f244f4bfe5a00",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-38313740 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-161f5748a5a906f6d6050bf217e87dd6",
            "text": "Option c"
          },
          {
            "id": "option-6c8945e9d9038b3a109c12ec2c79e36a",
            "text": "Option a"
          },
          {
            "id": "option-8e4843fc899e5dca2f56bc8078d00dfa",
            "text": "Option b"
          },
          {
            "id": "option-e4d8d9eb76a889f63bb919c3df3a52c0",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-97d5598fcc49b490d8894195ce953a1c",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-45510fd523bf35a8ce02ace14ae1e9ed",
            "text": "The register"
          },
          {
            "id": "option-4b9cd44058dea04535282e786b3698ae",
            "text": "the ledger"
          },
          {
            "id": "option-4fa75ba5bf30bef2d24074af0f79fbf7",
            "text": "the noticeboard"
          },
          {
            "id": "option-ab4fcf776b74baabb35b08c5faeeb523",
            "text": "The cabinet"
          }
        ],
        "expression": {
          "id": "expression-8e4fe9d0b9112e3c0b47170691bffdbd",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-92ad50ba31b2cd43f9f4018c32615491",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-38313740 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-4c227a94aa8d491cb2eb52f7e5ebba1c",
            "text": "Option d"
          },
          {
            "id": "option-4e8806446caa6f055a4fe5a10d0075fb",
            "text": "Option c"
          },
          {
            "id": "option-749bccac07d8fa021c0c67bd2fd88911",
            "text": "Option a"
          },
          {
            "id": "option-9f421bb1bae9ee9a24ce5dd3c8355275",
            "text": "Option b"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-47257c3668a1e2166630b0ffbc0bf4b0",
      "id": "unit-0c9142d06c39a3b7e5297a808aeebf82",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-38313740 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-47257c3668a1e2166630b0ffbc0bf4b0"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-47257c3668a1e2166630b0ffbc0bf4b0",
      "id": "unit-a5f128264351825a8a991cc465bc0849",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-38313740 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-47257c3668a1e2166630b0ffbc0bf4b0"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-47257c3668a1e2166630b0ffbc0bf4b0",
      "id": "unit-9b570472bb13145f0c039de2bc6f63e4",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-38313740 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-47257c3668a1e2166630b0ffbc0bf4b0"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-23f3fbb99fbac78b9a991878e92afe92",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-38313740 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-011926f3a5f73913c37c3cd2ae3c0b0a",
            "text": "Option c"
          },
          {
            "id": "option-aafff235de24fd21250efc22c7f7151d",
            "text": "Option d"
          },
          {
            "id": "option-af2b1bce7d765c9f1d1cf110925099b5",
            "text": "Option b"
          },
          {
            "id": "option-bf0827b0b8649ed879e2d4239e331c59",
            "text": "Option a"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-4a0f80eaea1451442cdabfe10968c57d",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-38313740 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-2864624b8330d5e972259d60a475706e",
            "text": "Option b"
          },
          {
            "id": "option-df74cc7af1207f42d367e987a9642b56",
            "text": "Option d"
          },
          {
            "id": "option-ed8a694205eedb86fd231489c2804006",
            "text": "Option c"
          },
          {
            "id": "option-f1a50e1faf6cf0a820d8960c79acd438",
            "text": "Option a"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-226b959d8f82b31f669df9dc9a10e69a",
      "answer": [
        "site-38313740-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2c0795b637fe4ba9f924f0b9bb02491f",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
            "start": 19,
            "end": 35,
            "text": "site-38313740-00"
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
      "unit_id": "unit-0b603eeaaf44cd6df64d6fd1628fde74",
      "answer": [
        "site-38313740-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-f8de2646cc69f17f7a70c021e8dad503",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
            "start": 37,
            "end": 53,
            "text": "site-38313740-01"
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
      "unit_id": "unit-e4511e8458f45db5b14f244f4bfe5a00",
      "answer": "option-6c8945e9d9038b3a109c12ec2c79e36a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-524f0048a320ee9e42b666635691ab5a",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-f61933b07656083b9e2af1bfc9cad759",
            "start": 19,
            "end": 35,
            "text": "site-38313740-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-97d5598fcc49b490d8894195ce953a1c",
      "answer": "option-45510fd523bf35a8ce02ace14ae1e9ed",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-8e4fe9d0b9112e3c0b47170691bffdbd",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-45510fd523bf35a8ce02ace14ae1e9ed",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
            "start": 0,
            "end": 12,
            "text": "The register"
          },
          {
            "id": "span-a02eea9e59dff3c00dc9f698dc170786",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
            "start": 0,
            "end": 36,
            "text": "The register lists site-38313740-03."
          },
          {
            "id": "span-f233a60f0c5a00497dc659ecd220fd5a",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
            "start": 37,
            "end": 48,
            "text": "It is open."
          },
          {
            "id": "span-97414d54ea73dbd7773eb800419d30c8",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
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
      "unit_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
      "answer": "option-749bccac07d8fa021c0c67bd2fd88911",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-509947c77054bae521b9103354275f45",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-8cf2d1a91e3c27d2b59f1df955f4de1a",
            "start": 19,
            "end": 35,
            "text": "site-38313740-04"
          },
          {
            "id": "span-782c3f076a66767b38dd975fdfdc63fe",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-127578498365dbab55013ce52aa84c0e",
            "start": 0,
            "end": 35,
            "text": "The register lists site-38313740-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-0c9142d06c39a3b7e5297a808aeebf82",
      "answer": "option-ed9690771c793f973a9f4ad23d8e749a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c536a9da0e58cdfde2c6977c454efec6",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-bd4c5ec6b633ba43cf159814995ecacd",
            "start": 19,
            "end": 35,
            "text": "site-38313740-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-a5f128264351825a8a991cc465bc0849",
      "answer": "option-7bf61a19091b146225047d611437913d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1653fce06936e6b168f830a99a621518",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-127578498365dbab55013ce52aa84c0e",
            "start": 19,
            "end": 35,
            "text": "site-38313740-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-9b570472bb13145f0c039de2bc6f63e4",
      "answer": "option-da7f9df8b68d1abe724fdeccd7de32ee",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-bb0788f5f74855091e1187ea82090fed",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-9357d23b00e59e3c77b614dcd8a75018",
            "start": 19,
            "end": 35,
            "text": "site-38313740-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-23f3fbb99fbac78b9a991878e92afe92",
      "answer": "option-bf0827b0b8649ed879e2d4239e331c59",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8c64986f6d7e4d9e1f94ba69590b357f",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-439b528ace90b70da8c8cb55dece8a92",
            "start": 19,
            "end": 35,
            "text": "site-38313740-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-4a0f80eaea1451442cdabfe10968c57d",
      "answer": "option-f1a50e1faf6cf0a820d8960c79acd438",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-31fb7a65ada896129ab505b29732c01b",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
            "start": 55,
            "end": 71,
            "text": "site-38313740-09"
          },
          {
            "id": "span-ab97d09e0f626d578cfde4cd700bfffd",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-f61933b07656083b9e2af1bfc9cad759",
            "start": 0,
            "end": 35,
            "text": "The register lists site-38313740-02"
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
      "id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-38313740",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-1c901d0c4beb4dc6939b3ea334da9834",
          "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09. 4492010: People agreed to keep detailed records and come back before the end of the month. 4691838: During the second visit, each child received a card with a picture of the garden. 2889634: During the second visit, each child received a card with a picture of the garden. 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7942542 6470744 1422208 5659931 2034240 5930809"
        },
        {
          "id": "para-384fb3dde6f9c0f08589408b4382c5c4",
          "text": "The register lists site-38313740-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5449017: Once the shelves were empty, people brought the books down to the tram stop together. 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
        },
        {
          "id": "para-f61933b07656083b9e2af1bfc9cad759",
          "text": "The register lists site-38313740-02. 7135205: One director worried that changing the entrance would make the building harder to find. 9826792: When the rain stopped, the younger volunteers carried every box back inside. 328593: Once the shelves were empty, people brought the books down to the tram stop together. 6656604: When the rain stopped, the younger volunteers carried every box back inside. 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
        },
        {
          "id": "para-84da0f4ec3712ce6451dc2f346a997c0",
          "text": "The register lists site-38313740-03. 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. 4664101: During the second visit, each child received a card with a picture of the garden. 5219825: The new assistant was patient with callers and always let them explain what had happened. 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
        },
        {
          "id": "para-8cf2d1a91e3c27d2b59f1df955f4de1a",
          "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
        },
        {
          "id": "para-bd4c5ec6b633ba43cf159814995ecacd",
          "text": "The register lists site-38313740-05. 5445596: One director worried that changing the entrance would make the building harder to find. 5447529: The new assistant was patient with callers and always let them explain what had happened. 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. 3255058: One director worried that changing the entrance would make the building harder to find. 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
        },
        {
          "id": "para-127578498365dbab55013ce52aa84c0e",
          "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
        },
        {
          "id": "para-9357d23b00e59e3c77b614dcd8a75018",
          "text": "The register lists site-38313740-07. 7539524: The new assistant was patient with callers and always let them explain what had happened. 897831: The new assistant was patient with callers and always let them explain what had happened. 5276725: One director worried that changing the entrance would make the building harder to find. 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
        },
        {
          "id": "para-439b528ace90b70da8c8cb55dece8a92",
          "text": "The register lists site-38313740-08. 2671058: The new assistant was patient with callers and always let them explain what had happened. 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. 226208 9339189 1875457 9402768 1622426 407619"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-226b959d8f82b31f669df9dc9a10e69a",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-0b603eeaaf44cd6df64d6fd1628fde74",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-e4511e8458f45db5b14f244f4bfe5a00",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-97d5598fcc49b490d8894195ce953a1c",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-0c9142d06c39a3b7e5297a808aeebf82",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-a5f128264351825a8a991cc465bc0849",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-9b570472bb13145f0c039de2bc6f63e4",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-23f3fbb99fbac78b9a991878e92afe92",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-4a0f80eaea1451442cdabfe10968c57d",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

### 2026-12-28 19:55:29 +0330 · questions · candidate-validated

[Event 41](events/000041-20261228-195529+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-226b959d8f82b31f669df9dc9a10e69a",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-38313740 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-0b603eeaaf44cd6df64d6fd1628fde74",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-38313740 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-e4511e8458f45db5b14f244f4bfe5a00",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-38313740 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-161f5748a5a906f6d6050bf217e87dd6",
            "text": "Option c"
          },
          {
            "id": "option-6c8945e9d9038b3a109c12ec2c79e36a",
            "text": "Option a"
          },
          {
            "id": "option-8e4843fc899e5dca2f56bc8078d00dfa",
            "text": "Option b"
          },
          {
            "id": "option-e4d8d9eb76a889f63bb919c3df3a52c0",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-97d5598fcc49b490d8894195ce953a1c",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-45510fd523bf35a8ce02ace14ae1e9ed",
            "text": "The register"
          },
          {
            "id": "option-4b9cd44058dea04535282e786b3698ae",
            "text": "the ledger"
          },
          {
            "id": "option-4fa75ba5bf30bef2d24074af0f79fbf7",
            "text": "the noticeboard"
          },
          {
            "id": "option-ab4fcf776b74baabb35b08c5faeeb523",
            "text": "The cabinet"
          }
        ],
        "expression": {
          "id": "expression-8e4fe9d0b9112e3c0b47170691bffdbd",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-92ad50ba31b2cd43f9f4018c32615491",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-38313740 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-4c227a94aa8d491cb2eb52f7e5ebba1c",
            "text": "Option d"
          },
          {
            "id": "option-4e8806446caa6f055a4fe5a10d0075fb",
            "text": "Option c"
          },
          {
            "id": "option-749bccac07d8fa021c0c67bd2fd88911",
            "text": "Option a"
          },
          {
            "id": "option-9f421bb1bae9ee9a24ce5dd3c8355275",
            "text": "A new plausible alternative."
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-47257c3668a1e2166630b0ffbc0bf4b0",
      "id": "unit-0c9142d06c39a3b7e5297a808aeebf82",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-38313740 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-47257c3668a1e2166630b0ffbc0bf4b0"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-47257c3668a1e2166630b0ffbc0bf4b0",
      "id": "unit-a5f128264351825a8a991cc465bc0849",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-38313740 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-47257c3668a1e2166630b0ffbc0bf4b0"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-47257c3668a1e2166630b0ffbc0bf4b0",
      "id": "unit-9b570472bb13145f0c039de2bc6f63e4",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-38313740 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-47257c3668a1e2166630b0ffbc0bf4b0"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-23f3fbb99fbac78b9a991878e92afe92",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-38313740 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-011926f3a5f73913c37c3cd2ae3c0b0a",
            "text": "Option c"
          },
          {
            "id": "option-aafff235de24fd21250efc22c7f7151d",
            "text": "Option d"
          },
          {
            "id": "option-af2b1bce7d765c9f1d1cf110925099b5",
            "text": "Option b"
          },
          {
            "id": "option-bf0827b0b8649ed879e2d4239e331c59",
            "text": "Option a"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-4a0f80eaea1451442cdabfe10968c57d",
      "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-38313740 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-2864624b8330d5e972259d60a475706e",
            "text": "Option b"
          },
          {
            "id": "option-df74cc7af1207f42d367e987a9642b56",
            "text": "Option d"
          },
          {
            "id": "option-ed8a694205eedb86fd231489c2804006",
            "text": "Option c"
          },
          {
            "id": "option-f1a50e1faf6cf0a820d8960c79acd438",
            "text": "Option a"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-226b959d8f82b31f669df9dc9a10e69a",
      "answer": [
        "site-38313740-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2c0795b637fe4ba9f924f0b9bb02491f",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
            "start": 19,
            "end": 35,
            "text": "site-38313740-00"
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
      "unit_id": "unit-0b603eeaaf44cd6df64d6fd1628fde74",
      "answer": [
        "site-38313740-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-f8de2646cc69f17f7a70c021e8dad503",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
            "start": 37,
            "end": 53,
            "text": "site-38313740-01"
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
      "unit_id": "unit-e4511e8458f45db5b14f244f4bfe5a00",
      "answer": "option-6c8945e9d9038b3a109c12ec2c79e36a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-524f0048a320ee9e42b666635691ab5a",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-f61933b07656083b9e2af1bfc9cad759",
            "start": 19,
            "end": 35,
            "text": "site-38313740-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-97d5598fcc49b490d8894195ce953a1c",
      "answer": "option-45510fd523bf35a8ce02ace14ae1e9ed",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-8e4fe9d0b9112e3c0b47170691bffdbd",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-45510fd523bf35a8ce02ace14ae1e9ed",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
            "start": 0,
            "end": 12,
            "text": "The register"
          },
          {
            "id": "span-a02eea9e59dff3c00dc9f698dc170786",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
            "start": 0,
            "end": 36,
            "text": "The register lists site-38313740-03."
          },
          {
            "id": "span-f233a60f0c5a00497dc659ecd220fd5a",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
            "start": 37,
            "end": 48,
            "text": "It is open."
          },
          {
            "id": "span-97414d54ea73dbd7773eb800419d30c8",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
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
      "unit_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
      "answer": "option-749bccac07d8fa021c0c67bd2fd88911",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-509947c77054bae521b9103354275f45",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-8cf2d1a91e3c27d2b59f1df955f4de1a",
            "start": 19,
            "end": 35,
            "text": "site-38313740-04"
          },
          {
            "id": "span-782c3f076a66767b38dd975fdfdc63fe",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-127578498365dbab55013ce52aa84c0e",
            "start": 0,
            "end": 35,
            "text": "The register lists site-38313740-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-0c9142d06c39a3b7e5297a808aeebf82",
      "answer": "option-ed9690771c793f973a9f4ad23d8e749a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c536a9da0e58cdfde2c6977c454efec6",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-bd4c5ec6b633ba43cf159814995ecacd",
            "start": 19,
            "end": 35,
            "text": "site-38313740-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-a5f128264351825a8a991cc465bc0849",
      "answer": "option-7bf61a19091b146225047d611437913d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1653fce06936e6b168f830a99a621518",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-127578498365dbab55013ce52aa84c0e",
            "start": 19,
            "end": 35,
            "text": "site-38313740-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-9b570472bb13145f0c039de2bc6f63e4",
      "answer": "option-da7f9df8b68d1abe724fdeccd7de32ee",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-bb0788f5f74855091e1187ea82090fed",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-9357d23b00e59e3c77b614dcd8a75018",
            "start": 19,
            "end": 35,
            "text": "site-38313740-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-23f3fbb99fbac78b9a991878e92afe92",
      "answer": "option-bf0827b0b8649ed879e2d4239e331c59",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8c64986f6d7e4d9e1f94ba69590b357f",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-439b528ace90b70da8c8cb55dece8a92",
            "start": 19,
            "end": 35,
            "text": "site-38313740-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-4a0f80eaea1451442cdabfe10968c57d",
      "answer": "option-f1a50e1faf6cf0a820d8960c79acd438",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-31fb7a65ada896129ab505b29732c01b",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
            "start": 55,
            "end": 71,
            "text": "site-38313740-09"
          },
          {
            "id": "span-ab97d09e0f626d578cfde4cd700bfffd",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-f61933b07656083b9e2af1bfc9cad759",
            "start": 0,
            "end": 35,
            "text": "The register lists site-38313740-02"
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
      "id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-38313740",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-1c901d0c4beb4dc6939b3ea334da9834",
          "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09. 4492010: People agreed to keep detailed records and come back before the end of the month. 4691838: During the second visit, each child received a card with a picture of the garden. 2889634: During the second visit, each child received a card with a picture of the garden. 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7942542 6470744 1422208 5659931 2034240 5930809"
        },
        {
          "id": "para-384fb3dde6f9c0f08589408b4382c5c4",
          "text": "The register lists site-38313740-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5449017: Once the shelves were empty, people brought the books down to the tram stop together. 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
        },
        {
          "id": "para-f61933b07656083b9e2af1bfc9cad759",
          "text": "The register lists site-38313740-02. 7135205: One director worried that changing the entrance would make the building harder to find. 9826792: When the rain stopped, the younger volunteers carried every box back inside. 328593: Once the shelves were empty, people brought the books down to the tram stop together. 6656604: When the rain stopped, the younger volunteers carried every box back inside. 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
        },
        {
          "id": "para-84da0f4ec3712ce6451dc2f346a997c0",
          "text": "The register lists site-38313740-03. 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. 4664101: During the second visit, each child received a card with a picture of the garden. 5219825: The new assistant was patient with callers and always let them explain what had happened. 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
        },
        {
          "id": "para-8cf2d1a91e3c27d2b59f1df955f4de1a",
          "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
        },
        {
          "id": "para-bd4c5ec6b633ba43cf159814995ecacd",
          "text": "The register lists site-38313740-05. 5445596: One director worried that changing the entrance would make the building harder to find. 5447529: The new assistant was patient with callers and always let them explain what had happened. 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. 3255058: One director worried that changing the entrance would make the building harder to find. 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
        },
        {
          "id": "para-127578498365dbab55013ce52aa84c0e",
          "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
        },
        {
          "id": "para-9357d23b00e59e3c77b614dcd8a75018",
          "text": "The register lists site-38313740-07. 7539524: The new assistant was patient with callers and always let them explain what had happened. 897831: The new assistant was patient with callers and always let them explain what had happened. 5276725: One director worried that changing the entrance would make the building harder to find. 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
        },
        {
          "id": "para-439b528ace90b70da8c8cb55dece8a92",
          "text": "The register lists site-38313740-08. 2671058: The new assistant was patient with callers and always let them explain what had happened. 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. 226208 9339189 1875457 9402768 1622426 407619"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-226b959d8f82b31f669df9dc9a10e69a",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-0b603eeaaf44cd6df64d6fd1628fde74",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-e4511e8458f45db5b14f244f4bfe5a00",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-97d5598fcc49b490d8894195ce953a1c",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-0c9142d06c39a3b7e5297a808aeebf82",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-a5f128264351825a8a991cc465bc0849",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-9b570472bb13145f0c039de2bc6f63e4",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-23f3fbb99fbac78b9a991878e92afe92",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-4a0f80eaea1451442cdabfe10968c57d",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

## Independent answers

### 2026-12-28 19:55:29 +0330 · review · independent-answers

[Event 29](events/000029-20261228-195529+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-226b959d8f82b31f669df9dc9a10e69a",
    "answer": "site-38313740-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-bb34cd772559a0cf1a9e12d99ae3a111",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
          "start": 19,
          "end": 35,
          "text": "site-38313740-00"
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
      "site-38313740-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-0b603eeaaf44cd6df64d6fd1628fde74",
    "answer": "site-38313740-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-b6a214e6114322c152194615ba396e69",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
          "start": 37,
          "end": 53,
          "text": "site-38313740-01"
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
      "site-38313740-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e4511e8458f45db5b14f244f4bfe5a00",
    "answer": "option-6c8945e9d9038b3a109c12ec2c79e36a",
    "evidence": {
      "anchors": [
        {
          "id": "span-00065a5a4427e95dd02d1de5a6fb9c58",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-f61933b07656083b9e2af1bfc9cad759",
          "start": 19,
          "end": 35,
          "text": "site-38313740-02"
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
        "option": "option-6c8945e9d9038b3a109c12ec2c79e36a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-8e4843fc899e5dca2f56bc8078d00dfa",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-161f5748a5a906f6d6050bf217e87dd6",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-e4d8d9eb76a889f63bb919c3df3a52c0",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-6c8945e9d9038b3a109c12ec2c79e36a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-97d5598fcc49b490d8894195ce953a1c",
    "answer": "option-45510fd523bf35a8ce02ace14ae1e9ed",
    "evidence": {
      "anchors": [
        {
          "id": "expression-8e4fe9d0b9112e3c0b47170691bffdbd",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
          "start": 37,
          "end": 39,
          "text": "It"
        },
        {
          "id": "option-45510fd523bf35a8ce02ace14ae1e9ed",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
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
        "option": "option-45510fd523bf35a8ce02ace14ae1e9ed",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ab4fcf776b74baabb35b08c5faeeb523",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-4b9cd44058dea04535282e786b3698ae",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-4fa75ba5bf30bef2d24074af0f79fbf7",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-45510fd523bf35a8ce02ace14ae1e9ed",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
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
        "option": "option-749bccac07d8fa021c0c67bd2fd88911",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-9f421bb1bae9ee9a24ce5dd3c8355275",
        "support": "supported",
        "defensible": true,
        "partially_correct": true,
        "ambiguous": true,
        "explanation": "Option b expresses a competing reading of the same criterion."
      },
      {
        "option": "option-4e8806446caa6f055a4fe5a10d0075fb",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-4c227a94aa8d491cb2eb52f7e5ebba1c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-749bccac07d8fa021c0c67bd2fd88911",
    "key_agreement": false,
    "evidence_validation": "unavailable"
  },
  {
    "unit_id": "unit-0c9142d06c39a3b7e5297a808aeebf82",
    "answer": "option-ed9690771c793f973a9f4ad23d8e749a",
    "evidence": {
      "anchors": [
        {
          "id": "span-00bb041c262082361fa9ff3044cf1633",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-bd4c5ec6b633ba43cf159814995ecacd",
          "start": 19,
          "end": 35,
          "text": "site-38313740-05"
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
        "option": "option-c97b22116c1b4a940808243141660918",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ed9690771c793f973a9f4ad23d8e749a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-7bf61a19091b146225047d611437913d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-da7f9df8b68d1abe724fdeccd7de32ee",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-ed9690771c793f973a9f4ad23d8e749a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-a5f128264351825a8a991cc465bc0849",
    "answer": "option-7bf61a19091b146225047d611437913d",
    "evidence": {
      "anchors": [
        {
          "id": "span-1b424b91e1a6db0b98785082c6962b2a",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-127578498365dbab55013ce52aa84c0e",
          "start": 19,
          "end": 35,
          "text": "site-38313740-06"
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
        "option": "option-c97b22116c1b4a940808243141660918",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ed9690771c793f973a9f4ad23d8e749a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-7bf61a19091b146225047d611437913d",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-da7f9df8b68d1abe724fdeccd7de32ee",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-7bf61a19091b146225047d611437913d",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-9b570472bb13145f0c039de2bc6f63e4",
    "answer": "option-da7f9df8b68d1abe724fdeccd7de32ee",
    "evidence": {
      "anchors": [
        {
          "id": "span-1ffe98789f2649a77ce69c2a77f7ba1a",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-9357d23b00e59e3c77b614dcd8a75018",
          "start": 19,
          "end": 35,
          "text": "site-38313740-07"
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
        "option": "option-c97b22116c1b4a940808243141660918",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ed9690771c793f973a9f4ad23d8e749a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-7bf61a19091b146225047d611437913d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-da7f9df8b68d1abe724fdeccd7de32ee",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-da7f9df8b68d1abe724fdeccd7de32ee",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-23f3fbb99fbac78b9a991878e92afe92",
    "answer": "option-bf0827b0b8649ed879e2d4239e331c59",
    "evidence": {
      "anchors": [
        {
          "id": "span-2fe1b448874841aadea611118ca5f5e3",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-439b528ace90b70da8c8cb55dece8a92",
          "start": 19,
          "end": 35,
          "text": "site-38313740-08"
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
        "option": "option-bf0827b0b8649ed879e2d4239e331c59",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-af2b1bce7d765c9f1d1cf110925099b5",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-011926f3a5f73913c37c3cd2ae3c0b0a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-aafff235de24fd21250efc22c7f7151d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-bf0827b0b8649ed879e2d4239e331c59",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-4a0f80eaea1451442cdabfe10968c57d",
    "answer": "option-f1a50e1faf6cf0a820d8960c79acd438",
    "evidence": {
      "anchors": [
        {
          "id": "span-23fed4bc0c99bfb83a039c970b5cd7ba",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
          "start": 55,
          "end": 71,
          "text": "site-38313740-09"
        },
        {
          "id": "span-bdb1f8e3ef40e5fd305a8658a246905f",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-f61933b07656083b9e2af1bfc9cad759",
          "start": 0,
          "end": 35,
          "text": "The register lists site-38313740-02"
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
        "option": "option-f1a50e1faf6cf0a820d8960c79acd438",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-2864624b8330d5e972259d60a475706e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-ed8a694205eedb86fd231489c2804006",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-df74cc7af1207f42d367e987a9642b56",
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
          "paragraph": "para-1c901d0c4beb4dc6939b3ea334da9834",
          "contribution": "Synthetic contribution from a."
        },
        {
          "paragraph": "para-f61933b07656083b9e2af1bfc9cad759",
          "contribution": "Synthetic contribution from c."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-f1a50e1faf6cf0a820d8960c79acd438",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

### 2026-12-28 19:55:30 +0330 · review · independent-answers

[Event 48](events/000048-20261228-195530+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-226b959d8f82b31f669df9dc9a10e69a",
    "answer": "site-38313740-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-1006157ab10398e3a58519f34c3dff42",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
          "start": 19,
          "end": 35,
          "text": "site-38313740-00"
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
      "site-38313740-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-0b603eeaaf44cd6df64d6fd1628fde74",
    "answer": "site-38313740-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-aa588dbd7ed3fea66861d5ddae346b31",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
          "start": 37,
          "end": 53,
          "text": "site-38313740-01"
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
      "site-38313740-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e4511e8458f45db5b14f244f4bfe5a00",
    "answer": "option-6c8945e9d9038b3a109c12ec2c79e36a",
    "evidence": {
      "anchors": [
        {
          "id": "span-8a6afe37f44aca17ecefe5f0d48dbbd5",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-f61933b07656083b9e2af1bfc9cad759",
          "start": 19,
          "end": 35,
          "text": "site-38313740-02"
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
        "option": "option-6c8945e9d9038b3a109c12ec2c79e36a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-8e4843fc899e5dca2f56bc8078d00dfa",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-161f5748a5a906f6d6050bf217e87dd6",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-e4d8d9eb76a889f63bb919c3df3a52c0",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-6c8945e9d9038b3a109c12ec2c79e36a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-97d5598fcc49b490d8894195ce953a1c",
    "answer": "option-45510fd523bf35a8ce02ace14ae1e9ed",
    "evidence": {
      "anchors": [
        {
          "id": "expression-8e4fe9d0b9112e3c0b47170691bffdbd",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
          "start": 37,
          "end": 39,
          "text": "It"
        },
        {
          "id": "option-45510fd523bf35a8ce02ace14ae1e9ed",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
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
        "option": "option-45510fd523bf35a8ce02ace14ae1e9ed",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ab4fcf776b74baabb35b08c5faeeb523",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-4b9cd44058dea04535282e786b3698ae",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-4fa75ba5bf30bef2d24074af0f79fbf7",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-45510fd523bf35a8ce02ace14ae1e9ed",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
    "answer": "option-749bccac07d8fa021c0c67bd2fd88911",
    "evidence": {
      "anchors": [
        {
          "id": "span-e86258cdf322c246c11b121f32e04289",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-8cf2d1a91e3c27d2b59f1df955f4de1a",
          "start": 19,
          "end": 35,
          "text": "site-38313740-04"
        },
        {
          "id": "span-69993a82fe7372dbe580fb38da92f10f",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-127578498365dbab55013ce52aa84c0e",
          "start": 0,
          "end": 35,
          "text": "The register lists site-38313740-06"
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
        "option": "option-749bccac07d8fa021c0c67bd2fd88911",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-9f421bb1bae9ee9a24ce5dd3c8355275",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-4e8806446caa6f055a4fe5a10d0075fb",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-4c227a94aa8d491cb2eb52f7e5ebba1c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-749bccac07d8fa021c0c67bd2fd88911",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-0c9142d06c39a3b7e5297a808aeebf82",
    "answer": "option-ed9690771c793f973a9f4ad23d8e749a",
    "evidence": {
      "anchors": [
        {
          "id": "span-f23fd594aa548094ec9c0136e03e5dc4",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-bd4c5ec6b633ba43cf159814995ecacd",
          "start": 19,
          "end": 35,
          "text": "site-38313740-05"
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
        "option": "option-c97b22116c1b4a940808243141660918",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ed9690771c793f973a9f4ad23d8e749a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-7bf61a19091b146225047d611437913d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-da7f9df8b68d1abe724fdeccd7de32ee",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-ed9690771c793f973a9f4ad23d8e749a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-a5f128264351825a8a991cc465bc0849",
    "answer": "option-7bf61a19091b146225047d611437913d",
    "evidence": {
      "anchors": [
        {
          "id": "span-1d7b6cf22621258d8faa6454ddf95be5",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-127578498365dbab55013ce52aa84c0e",
          "start": 19,
          "end": 35,
          "text": "site-38313740-06"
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
        "option": "option-c97b22116c1b4a940808243141660918",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ed9690771c793f973a9f4ad23d8e749a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-7bf61a19091b146225047d611437913d",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-da7f9df8b68d1abe724fdeccd7de32ee",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-7bf61a19091b146225047d611437913d",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-9b570472bb13145f0c039de2bc6f63e4",
    "answer": "option-da7f9df8b68d1abe724fdeccd7de32ee",
    "evidence": {
      "anchors": [
        {
          "id": "span-8ff5846d581d56dd4dcbeeac3848e7b2",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-9357d23b00e59e3c77b614dcd8a75018",
          "start": 19,
          "end": 35,
          "text": "site-38313740-07"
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
        "option": "option-c97b22116c1b4a940808243141660918",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ed9690771c793f973a9f4ad23d8e749a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-7bf61a19091b146225047d611437913d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-da7f9df8b68d1abe724fdeccd7de32ee",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-da7f9df8b68d1abe724fdeccd7de32ee",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-23f3fbb99fbac78b9a991878e92afe92",
    "answer": "option-bf0827b0b8649ed879e2d4239e331c59",
    "evidence": {
      "anchors": [
        {
          "id": "span-fc0f9dfeb78bb225ff2c2beb70b5eeb2",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-439b528ace90b70da8c8cb55dece8a92",
          "start": 19,
          "end": 35,
          "text": "site-38313740-08"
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
        "option": "option-bf0827b0b8649ed879e2d4239e331c59",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-af2b1bce7d765c9f1d1cf110925099b5",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-011926f3a5f73913c37c3cd2ae3c0b0a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-aafff235de24fd21250efc22c7f7151d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-bf0827b0b8649ed879e2d4239e331c59",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-4a0f80eaea1451442cdabfe10968c57d",
    "answer": "option-f1a50e1faf6cf0a820d8960c79acd438",
    "evidence": {
      "anchors": [
        {
          "id": "span-ed9f6d16a792c9e1ce2af47973910296",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
          "start": 55,
          "end": 71,
          "text": "site-38313740-09"
        },
        {
          "id": "span-0df468365fefcd9de8dfbf07bc862746",
          "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "paragraph_id": "para-f61933b07656083b9e2af1bfc9cad759",
          "start": 0,
          "end": 35,
          "text": "The register lists site-38313740-02"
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
        "option": "option-f1a50e1faf6cf0a820d8960c79acd438",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-2864624b8330d5e972259d60a475706e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-ed8a694205eedb86fd231489c2804006",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-df74cc7af1207f42d367e987a9642b56",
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
          "paragraph": "para-1c901d0c4beb4dc6939b3ea334da9834",
          "contribution": "Synthetic contribution from a."
        },
        {
          "paragraph": "para-f61933b07656083b9e2af1bfc9cad759",
          "contribution": "Synthetic contribution from c."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-f1a50e1faf6cf0a820d8960c79acd438",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-28 19:55:29 +0330 · review · operation-started

[Event 24](events/000024-20261228-195529+0330-review-operation-started.json)

```
{
  "module_id": "9e718649-92e0-4dae-b0bb-ed448d14a221",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "public services",
          "purpose": "information_and_argument",
          "title": "site-38313740",
          "paragraphs": [
            {
              "id": "para-1c901d0c4beb4dc6939b3ea334da9834",
              "ref": "a",
              "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09. 4492010: People agreed to keep detailed records and come back before the end of the month. 4691838: During the second visit, each child received a card with a picture of the garden. 2889634: During the second visit, each child received a card with a picture of the garden. 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7942542 6470744 1422208 5659931 2034240 5930809"
            },
            {
              "id": "para-384fb3dde6f9c0f08589408b4382c5c4",
              "ref": "b",
              "text": "The register lists site-38313740-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5449017: Once the shelves were empty, people brought the books down to the tram stop together. 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
            },
            {
              "id": "para-f61933b07656083b9e2af1bfc9cad759",
              "ref": "c",
              "text": "The register lists site-38313740-02. 7135205: One director worried that changing the entrance would make the building harder to find. 9826792: When the rain stopped, the younger volunteers carried every box back inside. 328593: Once the shelves were empty, people brought the books down to the tram stop together. 6656604: When the rain stopped, the younger volunteers carried every box back inside. 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
            },
            {
              "id": "para-84da0f4ec3712ce6451dc2f346a997c0",
              "ref": "d",
              "text": "The register lists site-38313740-03. 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. 4664101: During the second visit, each child received a card with a picture of the garden. 5219825: The new assistant was patient with callers and always let them explain what had happened. 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
            },
            {
              "id": "para-8cf2d1a91e3c27d2b59f1df955f4de1a",
              "ref": "e",
              "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
            },
            {
              "id": "para-bd4c5ec6b633ba43cf159814995ecacd",
              "ref": "f",
              "text": "The register lists site-38313740-05. 5445596: One director worried that changing the entrance would make the building harder to find. 5447529: The new assistant was patient with callers and always let them explain what had happened. 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. 3255058: One director worried that changing the entrance would make the building harder to find. 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
            },
            {
              "id": "para-127578498365dbab55013ce52aa84c0e",
              "ref": "g",
              "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
            },
            {
              "id": "para-9357d23b00e59e3c77b614dcd8a75018",
              "ref": "h",
              "text": "The register lists site-38313740-07. 7539524: The new assistant was patient with callers and always let them explain what had happened. 897831: The new assistant was patient with callers and always let them explain what had happened. 5276725: One director worried that changing the entrance would make the building harder to find. 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
            },
            {
              "id": "para-439b528ace90b70da8c8cb55dece8a92",
              "ref": "i",
              "text": "The register lists site-38313740-08. 2671058: The new assistant was patient with callers and always let them explain what had happened. 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. 226208 9339189 1875457 9402768 1622426 407619"
            }
          ],
          "groups": [
            {
              "ref": "g-e",
              "reuse": false,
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
                  "ref": "d",
                  "text": "Option d"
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
              "text": "[a1] The register lists site-38313740-00, site-38313740-01, site-38313740-09. [a2] 4492010: People agreed to keep detailed records and come back before the end of the month. [a3] 4691838: During the second visit, each child received a card with a picture of the garden. [a4] 2889634: During the second visit, each child received a card with a picture of the garden. [a5] 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. [a6] 7942542 6470744 1422208 5659931 2034240 5930809"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-38313740-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. [b5] 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b6] 5449017: Once the shelves were empty, people brought the books down to the tram stop together. [b7] 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-38313740-02. [c2] 7135205: One director worried that changing the entrance would make the building harder to find. [c3] 9826792: When the rain stopped, the younger volunteers carried every box back inside. [c4] 328593: Once the shelves were empty, people brought the books down to the tram stop together. [c5] 6656604: When the rain stopped, the younger volunteers carried every box back inside. [c6] 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-38313740-03. [d2] 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. [d3] 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. [d4] 4664101: During the second visit, each child received a card with a picture of the garden. [d5] 5219825: The new assistant was patient with callers and always let them explain what had happened. [d6] 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-38313740-04. [e2] 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. [e3] 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. [e4] 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. [e5] 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. [e6] 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-38313740-05. [f2] 5445596: One director worried that changing the entrance would make the building harder to find. [f3] 5447529: The new assistant was patient with callers and always let them explain what had happened. [f4] 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. [f5] 3255058: One director worried that changing the entrance would make the building harder to find. [f6] 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-38313740-06. [g2] 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. [g3] 7172871: When the rain stopped, the younger volunteers carried every box back inside. [g4] 66444: One director worried that changing the entrance would make the building harder to find. [g5] 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. [g6] 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-38313740-07. [h2] 7539524: The new assistant was patient with callers and always let them explain what had happened. [h3] 897831: The new assistant was patient with callers and always let them explain what had happened. [h4] 5276725: One director worried that changing the entrance would make the building harder to find. [h5] 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. [h6] 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-38313740-08. [i2] 2671058: The new assistant was patient with callers and always let them explain what had happened. [i3] 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [i4] 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. [i5] 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. [i6] 226208 9339189 1875457 9402768 1622426 407619"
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
          "passage_version": "edc2523b80405558fd2e03b2feb5ceede8150fb5ee499a941af5c21eb27abc7f"
        }
      ],
      "questions": [
        {
          "id": "unit-226b959d8f82b31f669df9dc9a10e69a",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-38313740 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-0b603eeaaf44cd6df64d6fd1628fde74",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-38313740 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-e4511e8458f45db5b14f244f4bfe5a00",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-38313740 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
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
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-97d5598fcc49b490d8894195ce953a1c",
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
              "ref": "c",
              "text": "the ledger"
            },
            {
              "ref": "d",
              "text": "the noticeboard"
            },
            {
              "ref": "b",
              "text": "The cabinet"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "It"
          },
          "contextual_scope": "target_and_antecedent"
        },
        {
          "id": "unit-92ad50ba31b2cd43f9f4018c32615491",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-38313740 detail appears at number 5?",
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
              "ref": "a",
              "text": "Option a"
            },
            {
              "ref": "b",
              "text": "Option b"
            }
          ],
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-0c9142d06c39a3b7e5297a808aeebf82",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-38313740 detail appears at number 6?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "B1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-a5f128264351825a8a991cc465bc0849",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-38313740 detail appears at number 7?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-9b570472bb13145f0c039de2bc6f63e4",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-38313740 detail appears at number 8?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "C2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-23f3fbb99fbac78b9a991878e92afe92",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-38313740 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "options": [
            {
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "d",
              "text": "Option d"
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
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-4a0f80eaea1451442cdabfe10968c57d",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-38313740 detail appears at number 10?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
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
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "a",
              "text": "Option a"
            }
          ],
          "contextual_scope": "cross_paragraph"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:55:29 +0330 · review · decoded-response

[Event 25](events/000025-20261228-195529+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-38313740-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38313740-00"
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
      "answer": "site-38313740-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38313740-01"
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
            "text": "site-38313740-02"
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
            "text": "site-38313740-05"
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
            "text": "site-38313740-06"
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
            "text": "site-38313740-07"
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
            "text": "site-38313740-08"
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
            "text": "site-38313740-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-38313740-02"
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

### 2026-12-28 19:55:29 +0330 · review · normalized-response

[Event 26](events/000026-20261228-195529+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-38313740-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38313740-00"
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
      "answer": "site-38313740-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38313740-01"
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
            "text": "site-38313740-02"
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
            "text": "site-38313740-05"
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
            "text": "site-38313740-06"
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
            "text": "site-38313740-07"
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
            "text": "site-38313740-08"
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
            "text": "site-38313740-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-38313740-02"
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

### 2026-12-28 19:55:29 +0330 · review · validated-response

[Event 27](events/000027-20261228-195529+0330-review-validated-response.json)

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
      "answer": "site-38313740-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38313740-00"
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
      "answer": "site-38313740-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38313740-01"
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
            "text": "site-38313740-02"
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
            "text": "site-38313740-05"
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
            "text": "site-38313740-06"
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
            "text": "site-38313740-07"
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
            "text": "site-38313740-08"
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
            "text": "site-38313740-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-38313740-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:55:29 +0330 · review · canonical-review

[Event 30](events/000030-20261228-195529+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-226b959d8f82b31f669df9dc9a10e69a",
      "answer": "site-38313740-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-bb34cd772559a0cf1a9e12d99ae3a111",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
            "start": 19,
            "end": 35,
            "text": "site-38313740-00"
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
      "unit_id": "unit-0b603eeaaf44cd6df64d6fd1628fde74",
      "answer": "site-38313740-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-b6a214e6114322c152194615ba396e69",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
            "start": 37,
            "end": 53,
            "text": "site-38313740-01"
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
      "unit_id": "unit-e4511e8458f45db5b14f244f4bfe5a00",
      "answer": "option-6c8945e9d9038b3a109c12ec2c79e36a",
      "evidence": {
        "anchors": [
          {
            "id": "span-00065a5a4427e95dd02d1de5a6fb9c58",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-f61933b07656083b9e2af1bfc9cad759",
            "start": 19,
            "end": 35,
            "text": "site-38313740-02"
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
          "option": "option-6c8945e9d9038b3a109c12ec2c79e36a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-8e4843fc899e5dca2f56bc8078d00dfa",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-161f5748a5a906f6d6050bf217e87dd6",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-e4d8d9eb76a889f63bb919c3df3a52c0",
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
      "unit_id": "unit-97d5598fcc49b490d8894195ce953a1c",
      "answer": "option-45510fd523bf35a8ce02ace14ae1e9ed",
      "evidence": {
        "anchors": [
          {
            "id": "expression-8e4fe9d0b9112e3c0b47170691bffdbd",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-45510fd523bf35a8ce02ace14ae1e9ed",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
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
          "option": "option-45510fd523bf35a8ce02ace14ae1e9ed",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ab4fcf776b74baabb35b08c5faeeb523",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-4b9cd44058dea04535282e786b3698ae",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-4fa75ba5bf30bef2d24074af0f79fbf7",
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
      "unit_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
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
          "option": "option-749bccac07d8fa021c0c67bd2fd88911",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-9f421bb1bae9ee9a24ce5dd3c8355275",
          "support": "supported",
          "defensible": true,
          "partially_correct": true,
          "ambiguous": true,
          "explanation": "Option b expresses a competing reading of the same criterion."
        },
        {
          "option": "option-4e8806446caa6f055a4fe5a10d0075fb",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-4c227a94aa8d491cb2eb52f7e5ebba1c",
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
      "unit_id": "unit-0c9142d06c39a3b7e5297a808aeebf82",
      "answer": "option-ed9690771c793f973a9f4ad23d8e749a",
      "evidence": {
        "anchors": [
          {
            "id": "span-00bb041c262082361fa9ff3044cf1633",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-bd4c5ec6b633ba43cf159814995ecacd",
            "start": 19,
            "end": 35,
            "text": "site-38313740-05"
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
          "option": "option-c97b22116c1b4a940808243141660918",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ed9690771c793f973a9f4ad23d8e749a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-7bf61a19091b146225047d611437913d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-da7f9df8b68d1abe724fdeccd7de32ee",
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
      "unit_id": "unit-a5f128264351825a8a991cc465bc0849",
      "answer": "option-7bf61a19091b146225047d611437913d",
      "evidence": {
        "anchors": [
          {
            "id": "span-1b424b91e1a6db0b98785082c6962b2a",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-127578498365dbab55013ce52aa84c0e",
            "start": 19,
            "end": 35,
            "text": "site-38313740-06"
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
          "option": "option-c97b22116c1b4a940808243141660918",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ed9690771c793f973a9f4ad23d8e749a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-7bf61a19091b146225047d611437913d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-da7f9df8b68d1abe724fdeccd7de32ee",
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
      "unit_id": "unit-9b570472bb13145f0c039de2bc6f63e4",
      "answer": "option-da7f9df8b68d1abe724fdeccd7de32ee",
      "evidence": {
        "anchors": [
          {
            "id": "span-1ffe98789f2649a77ce69c2a77f7ba1a",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-9357d23b00e59e3c77b614dcd8a75018",
            "start": 19,
            "end": 35,
            "text": "site-38313740-07"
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
          "option": "option-c97b22116c1b4a940808243141660918",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ed9690771c793f973a9f4ad23d8e749a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-7bf61a19091b146225047d611437913d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-da7f9df8b68d1abe724fdeccd7de32ee",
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
      "unit_id": "unit-23f3fbb99fbac78b9a991878e92afe92",
      "answer": "option-bf0827b0b8649ed879e2d4239e331c59",
      "evidence": {
        "anchors": [
          {
            "id": "span-2fe1b448874841aadea611118ca5f5e3",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-439b528ace90b70da8c8cb55dece8a92",
            "start": 19,
            "end": 35,
            "text": "site-38313740-08"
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
          "option": "option-bf0827b0b8649ed879e2d4239e331c59",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-af2b1bce7d765c9f1d1cf110925099b5",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-011926f3a5f73913c37c3cd2ae3c0b0a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-aafff235de24fd21250efc22c7f7151d",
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
      "unit_id": "unit-4a0f80eaea1451442cdabfe10968c57d",
      "answer": "option-f1a50e1faf6cf0a820d8960c79acd438",
      "evidence": {
        "anchors": [
          {
            "id": "span-23fed4bc0c99bfb83a039c970b5cd7ba",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
            "start": 55,
            "end": 71,
            "text": "site-38313740-09"
          },
          {
            "id": "span-bdb1f8e3ef40e5fd305a8658a246905f",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-f61933b07656083b9e2af1bfc9cad759",
            "start": 0,
            "end": 35,
            "text": "The register lists site-38313740-02"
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
          "option": "option-f1a50e1faf6cf0a820d8960c79acd438",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-2864624b8330d5e972259d60a475706e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-ed8a694205eedb86fd231489c2804006",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-df74cc7af1207f42d367e987a9642b56",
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
            "paragraph": "para-1c901d0c4beb4dc6939b3ea334da9834",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "para-f61933b07656083b9e2af1bfc9cad759",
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
        "unit-92ad50ba31b2cd43f9f4018c32615491"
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
        "unit-92ad50ba31b2cd43f9f4018c32615491"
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
      "unit_id": "unit-226b959d8f82b31f669df9dc9a10e69a",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-0b603eeaaf44cd6df64d6fd1628fde74",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e4511e8458f45db5b14f244f4bfe5a00",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-97d5598fcc49b490d8894195ce953a1c",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
      "source": "unavailable"
    },
    {
      "unit_id": "unit-0c9142d06c39a3b7e5297a808aeebf82",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-a5f128264351825a8a991cc465bc0849",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-9b570472bb13145f0c039de2bc6f63e4",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-23f3fbb99fbac78b9a991878e92afe92",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-4a0f80eaea1451442cdabfe10968c57d",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:55:29 +0330 · review · question-dependencies

[Event 31](events/000031-20261228-195529+0330-review-question-dependencies.json)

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

### 2026-12-28 19:55:29 +0330 · review · operation-started

[Event 43](events/000043-20261228-195529+0330-review-operation-started.json)

```
{
  "module_id": "a9e827f0-21cc-480c-bfcd-d7d5dfbfc19a",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "public services",
          "purpose": "information_and_argument",
          "title": "site-38313740",
          "paragraphs": [
            {
              "id": "para-1c901d0c4beb4dc6939b3ea334da9834",
              "ref": "a",
              "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09. 4492010: People agreed to keep detailed records and come back before the end of the month. 4691838: During the second visit, each child received a card with a picture of the garden. 2889634: During the second visit, each child received a card with a picture of the garden. 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7942542 6470744 1422208 5659931 2034240 5930809"
            },
            {
              "id": "para-384fb3dde6f9c0f08589408b4382c5c4",
              "ref": "b",
              "text": "The register lists site-38313740-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5449017: Once the shelves were empty, people brought the books down to the tram stop together. 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
            },
            {
              "id": "para-f61933b07656083b9e2af1bfc9cad759",
              "ref": "c",
              "text": "The register lists site-38313740-02. 7135205: One director worried that changing the entrance would make the building harder to find. 9826792: When the rain stopped, the younger volunteers carried every box back inside. 328593: Once the shelves were empty, people brought the books down to the tram stop together. 6656604: When the rain stopped, the younger volunteers carried every box back inside. 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
            },
            {
              "id": "para-84da0f4ec3712ce6451dc2f346a997c0",
              "ref": "d",
              "text": "The register lists site-38313740-03. 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. 4664101: During the second visit, each child received a card with a picture of the garden. 5219825: The new assistant was patient with callers and always let them explain what had happened. 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
            },
            {
              "id": "para-8cf2d1a91e3c27d2b59f1df955f4de1a",
              "ref": "e",
              "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
            },
            {
              "id": "para-bd4c5ec6b633ba43cf159814995ecacd",
              "ref": "f",
              "text": "The register lists site-38313740-05. 5445596: One director worried that changing the entrance would make the building harder to find. 5447529: The new assistant was patient with callers and always let them explain what had happened. 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. 3255058: One director worried that changing the entrance would make the building harder to find. 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
            },
            {
              "id": "para-127578498365dbab55013ce52aa84c0e",
              "ref": "g",
              "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
            },
            {
              "id": "para-9357d23b00e59e3c77b614dcd8a75018",
              "ref": "h",
              "text": "The register lists site-38313740-07. 7539524: The new assistant was patient with callers and always let them explain what had happened. 897831: The new assistant was patient with callers and always let them explain what had happened. 5276725: One director worried that changing the entrance would make the building harder to find. 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
            },
            {
              "id": "para-439b528ace90b70da8c8cb55dece8a92",
              "ref": "i",
              "text": "The register lists site-38313740-08. 2671058: The new assistant was patient with callers and always let them explain what had happened. 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. 226208 9339189 1875457 9402768 1622426 407619"
            }
          ],
          "groups": [
            {
              "ref": "g-e",
              "reuse": false,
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
                  "ref": "d",
                  "text": "Option d"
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
              "text": "[a1] The register lists site-38313740-00, site-38313740-01, site-38313740-09. [a2] 4492010: People agreed to keep detailed records and come back before the end of the month. [a3] 4691838: During the second visit, each child received a card with a picture of the garden. [a4] 2889634: During the second visit, each child received a card with a picture of the garden. [a5] 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. [a6] 7942542 6470744 1422208 5659931 2034240 5930809"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-38313740-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. [b5] 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b6] 5449017: Once the shelves were empty, people brought the books down to the tram stop together. [b7] 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-38313740-02. [c2] 7135205: One director worried that changing the entrance would make the building harder to find. [c3] 9826792: When the rain stopped, the younger volunteers carried every box back inside. [c4] 328593: Once the shelves were empty, people brought the books down to the tram stop together. [c5] 6656604: When the rain stopped, the younger volunteers carried every box back inside. [c6] 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-38313740-03. [d2] 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. [d3] 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. [d4] 4664101: During the second visit, each child received a card with a picture of the garden. [d5] 5219825: The new assistant was patient with callers and always let them explain what had happened. [d6] 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-38313740-04. [e2] 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. [e3] 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. [e4] 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. [e5] 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. [e6] 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-38313740-05. [f2] 5445596: One director worried that changing the entrance would make the building harder to find. [f3] 5447529: The new assistant was patient with callers and always let them explain what had happened. [f4] 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. [f5] 3255058: One director worried that changing the entrance would make the building harder to find. [f6] 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-38313740-06. [g2] 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. [g3] 7172871: When the rain stopped, the younger volunteers carried every box back inside. [g4] 66444: One director worried that changing the entrance would make the building harder to find. [g5] 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. [g6] 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-38313740-07. [h2] 7539524: The new assistant was patient with callers and always let them explain what had happened. [h3] 897831: The new assistant was patient with callers and always let them explain what had happened. [h4] 5276725: One director worried that changing the entrance would make the building harder to find. [h5] 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. [h6] 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-38313740-08. [i2] 2671058: The new assistant was patient with callers and always let them explain what had happened. [i3] 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [i4] 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. [i5] 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. [i6] 226208 9339189 1875457 9402768 1622426 407619"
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
          "passage_version": "edc2523b80405558fd2e03b2feb5ceede8150fb5ee499a941af5c21eb27abc7f"
        }
      ],
      "questions": [
        {
          "id": "unit-226b959d8f82b31f669df9dc9a10e69a",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-38313740 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-0b603eeaaf44cd6df64d6fd1628fde74",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-38313740 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-e4511e8458f45db5b14f244f4bfe5a00",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-38313740 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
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
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-97d5598fcc49b490d8894195ce953a1c",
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
              "ref": "c",
              "text": "the ledger"
            },
            {
              "ref": "d",
              "text": "the noticeboard"
            },
            {
              "ref": "b",
              "text": "The cabinet"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "It"
          },
          "contextual_scope": "target_and_antecedent"
        },
        {
          "id": "unit-92ad50ba31b2cd43f9f4018c32615491",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-38313740 detail appears at number 5?",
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
              "ref": "a",
              "text": "Option a"
            },
            {
              "ref": "b",
              "text": "A new plausible alternative."
            }
          ],
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-0c9142d06c39a3b7e5297a808aeebf82",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-38313740 detail appears at number 6?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "B1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-a5f128264351825a8a991cc465bc0849",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-38313740 detail appears at number 7?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-9b570472bb13145f0c039de2bc6f63e4",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-38313740 detail appears at number 8?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "C2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-23f3fbb99fbac78b9a991878e92afe92",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-38313740 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "options": [
            {
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "d",
              "text": "Option d"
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
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-4a0f80eaea1451442cdabfe10968c57d",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-38313740 detail appears at number 10?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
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
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "a",
              "text": "Option a"
            }
          ],
          "contextual_scope": "cross_paragraph"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:55:30 +0330 · review · decoded-response

[Event 44](events/000044-20261228-195530+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-38313740-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38313740-00"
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
      "answer": "site-38313740-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38313740-01"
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
            "text": "site-38313740-02"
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
            "text": "site-38313740-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38313740-06"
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
            "text": "site-38313740-05"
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
            "text": "site-38313740-06"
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
            "text": "site-38313740-07"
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
            "text": "site-38313740-08"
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
            "text": "site-38313740-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-38313740-02"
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

### 2026-12-28 19:55:30 +0330 · review · normalized-response

[Event 45](events/000045-20261228-195530+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-38313740-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38313740-00"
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
      "answer": "site-38313740-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38313740-01"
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
            "text": "site-38313740-02"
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
            "text": "site-38313740-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38313740-06"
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
            "text": "site-38313740-05"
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
            "text": "site-38313740-06"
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
            "text": "site-38313740-07"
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
            "text": "site-38313740-08"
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
            "text": "site-38313740-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-38313740-02"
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

### 2026-12-28 19:55:30 +0330 · review · validated-response

[Event 46](events/000046-20261228-195530+0330-review-validated-response.json)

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
      "answer": "site-38313740-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38313740-00"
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
      "answer": "site-38313740-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38313740-01"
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
            "text": "site-38313740-02"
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
            "text": "site-38313740-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38313740-06"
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
            "text": "site-38313740-05"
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
            "text": "site-38313740-06"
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
            "text": "site-38313740-07"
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
            "text": "site-38313740-08"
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
            "text": "site-38313740-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-38313740-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:55:30 +0330 · review · canonical-review

[Event 49](events/000049-20261228-195530+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-226b959d8f82b31f669df9dc9a10e69a",
      "answer": "site-38313740-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-1006157ab10398e3a58519f34c3dff42",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
            "start": 19,
            "end": 35,
            "text": "site-38313740-00"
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
      "unit_id": "unit-0b603eeaaf44cd6df64d6fd1628fde74",
      "answer": "site-38313740-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-aa588dbd7ed3fea66861d5ddae346b31",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
            "start": 37,
            "end": 53,
            "text": "site-38313740-01"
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
      "unit_id": "unit-e4511e8458f45db5b14f244f4bfe5a00",
      "answer": "option-6c8945e9d9038b3a109c12ec2c79e36a",
      "evidence": {
        "anchors": [
          {
            "id": "span-8a6afe37f44aca17ecefe5f0d48dbbd5",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-f61933b07656083b9e2af1bfc9cad759",
            "start": 19,
            "end": 35,
            "text": "site-38313740-02"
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
          "option": "option-6c8945e9d9038b3a109c12ec2c79e36a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-8e4843fc899e5dca2f56bc8078d00dfa",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-161f5748a5a906f6d6050bf217e87dd6",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-e4d8d9eb76a889f63bb919c3df3a52c0",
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
      "unit_id": "unit-97d5598fcc49b490d8894195ce953a1c",
      "answer": "option-45510fd523bf35a8ce02ace14ae1e9ed",
      "evidence": {
        "anchors": [
          {
            "id": "expression-8e4fe9d0b9112e3c0b47170691bffdbd",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-45510fd523bf35a8ce02ace14ae1e9ed",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-384fb3dde6f9c0f08589408b4382c5c4",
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
          "option": "option-45510fd523bf35a8ce02ace14ae1e9ed",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ab4fcf776b74baabb35b08c5faeeb523",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-4b9cd44058dea04535282e786b3698ae",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-4fa75ba5bf30bef2d24074af0f79fbf7",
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
      "unit_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
      "answer": "option-749bccac07d8fa021c0c67bd2fd88911",
      "evidence": {
        "anchors": [
          {
            "id": "span-e86258cdf322c246c11b121f32e04289",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-8cf2d1a91e3c27d2b59f1df955f4de1a",
            "start": 19,
            "end": 35,
            "text": "site-38313740-04"
          },
          {
            "id": "span-69993a82fe7372dbe580fb38da92f10f",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-127578498365dbab55013ce52aa84c0e",
            "start": 0,
            "end": 35,
            "text": "The register lists site-38313740-06"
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
          "option": "option-749bccac07d8fa021c0c67bd2fd88911",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-9f421bb1bae9ee9a24ce5dd3c8355275",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-4e8806446caa6f055a4fe5a10d0075fb",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-4c227a94aa8d491cb2eb52f7e5ebba1c",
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
      "unit_id": "unit-0c9142d06c39a3b7e5297a808aeebf82",
      "answer": "option-ed9690771c793f973a9f4ad23d8e749a",
      "evidence": {
        "anchors": [
          {
            "id": "span-f23fd594aa548094ec9c0136e03e5dc4",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-bd4c5ec6b633ba43cf159814995ecacd",
            "start": 19,
            "end": 35,
            "text": "site-38313740-05"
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
          "option": "option-c97b22116c1b4a940808243141660918",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ed9690771c793f973a9f4ad23d8e749a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-7bf61a19091b146225047d611437913d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-da7f9df8b68d1abe724fdeccd7de32ee",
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
      "unit_id": "unit-a5f128264351825a8a991cc465bc0849",
      "answer": "option-7bf61a19091b146225047d611437913d",
      "evidence": {
        "anchors": [
          {
            "id": "span-1d7b6cf22621258d8faa6454ddf95be5",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-127578498365dbab55013ce52aa84c0e",
            "start": 19,
            "end": 35,
            "text": "site-38313740-06"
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
          "option": "option-c97b22116c1b4a940808243141660918",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ed9690771c793f973a9f4ad23d8e749a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-7bf61a19091b146225047d611437913d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-da7f9df8b68d1abe724fdeccd7de32ee",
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
      "unit_id": "unit-9b570472bb13145f0c039de2bc6f63e4",
      "answer": "option-da7f9df8b68d1abe724fdeccd7de32ee",
      "evidence": {
        "anchors": [
          {
            "id": "span-8ff5846d581d56dd4dcbeeac3848e7b2",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-9357d23b00e59e3c77b614dcd8a75018",
            "start": 19,
            "end": 35,
            "text": "site-38313740-07"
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
          "option": "option-c97b22116c1b4a940808243141660918",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ed9690771c793f973a9f4ad23d8e749a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-7bf61a19091b146225047d611437913d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-da7f9df8b68d1abe724fdeccd7de32ee",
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
      "unit_id": "unit-23f3fbb99fbac78b9a991878e92afe92",
      "answer": "option-bf0827b0b8649ed879e2d4239e331c59",
      "evidence": {
        "anchors": [
          {
            "id": "span-fc0f9dfeb78bb225ff2c2beb70b5eeb2",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-439b528ace90b70da8c8cb55dece8a92",
            "start": 19,
            "end": 35,
            "text": "site-38313740-08"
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
          "option": "option-bf0827b0b8649ed879e2d4239e331c59",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-af2b1bce7d765c9f1d1cf110925099b5",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-011926f3a5f73913c37c3cd2ae3c0b0a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-aafff235de24fd21250efc22c7f7151d",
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
      "unit_id": "unit-4a0f80eaea1451442cdabfe10968c57d",
      "answer": "option-f1a50e1faf6cf0a820d8960c79acd438",
      "evidence": {
        "anchors": [
          {
            "id": "span-ed9f6d16a792c9e1ce2af47973910296",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-1c901d0c4beb4dc6939b3ea334da9834",
            "start": 55,
            "end": 71,
            "text": "site-38313740-09"
          },
          {
            "id": "span-0df468365fefcd9de8dfbf07bc862746",
            "passage_id": "passage-c01b7dbc97987ac8864c7f7c0ea76d1e",
            "paragraph_id": "para-f61933b07656083b9e2af1bfc9cad759",
            "start": 0,
            "end": 35,
            "text": "The register lists site-38313740-02"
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
          "option": "option-f1a50e1faf6cf0a820d8960c79acd438",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-2864624b8330d5e972259d60a475706e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-ed8a694205eedb86fd231489c2804006",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-df74cc7af1207f42d367e987a9642b56",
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
            "paragraph": "para-1c901d0c4beb4dc6939b3ea334da9834",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "para-f61933b07656083b9e2af1bfc9cad759",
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
      "unit_id": "unit-226b959d8f82b31f669df9dc9a10e69a",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-0b603eeaaf44cd6df64d6fd1628fde74",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e4511e8458f45db5b14f244f4bfe5a00",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-97d5598fcc49b490d8894195ce953a1c",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-0c9142d06c39a3b7e5297a808aeebf82",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-a5f128264351825a8a991cc465bc0849",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-9b570472bb13145f0c039de2bc6f63e4",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-23f3fbb99fbac78b9a991878e92afe92",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-4a0f80eaea1451442cdabfe10968c57d",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:55:30 +0330 · review · question-dependencies

[Event 50](events/000050-20261228-195530+0330-review-question-dependencies.json)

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

### 2026-12-28 19:55:29 +0330 · review · validation-rejected

[Event 32](events/000032-20261228-195529+0330-review-validation-rejected.json)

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
          "option": "option-9f421bb1bae9ee9a24ce5dd3c8355275",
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
        "question_prompt": "What site-38313740 detail appears at number 5?",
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
          "unit-92ad50ba31b2cd43f9f4018c32615491"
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
        "question_prompt": "What site-38313740 detail appears at number 5?",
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
          "unit-92ad50ba31b2cd43f9f4018c32615491"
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
        "question_prompt": "What site-38313740 detail appears at number 5?",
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

### 2026-12-28 19:55:29 +0330 · refine · before-refinement

[Event 36](events/000036-20261228-195529+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-38313740",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09. 4492010: People agreed to keep detailed records and come back before the end of the month. 4691838: During the second visit, each child received a card with a picture of the garden. 2889634: During the second visit, each child received a card with a picture of the garden. 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7942542 6470744 1422208 5659931 2034240 5930809"
          },
          {
            "ref": "b",
            "text": "The register lists site-38313740-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5449017: Once the shelves were empty, people brought the books down to the tram stop together. 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
          },
          {
            "ref": "c",
            "text": "The register lists site-38313740-02. 7135205: One director worried that changing the entrance would make the building harder to find. 9826792: When the rain stopped, the younger volunteers carried every box back inside. 328593: Once the shelves were empty, people brought the books down to the tram stop together. 6656604: When the rain stopped, the younger volunteers carried every box back inside. 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
          },
          {
            "ref": "d",
            "text": "The register lists site-38313740-03. 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. 4664101: During the second visit, each child received a card with a picture of the garden. 5219825: The new assistant was patient with callers and always let them explain what had happened. 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
          },
          {
            "ref": "e",
            "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
          },
          {
            "ref": "f",
            "text": "The register lists site-38313740-05. 5445596: One director worried that changing the entrance would make the building harder to find. 5447529: The new assistant was patient with callers and always let them explain what had happened. 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. 3255058: One director worried that changing the entrance would make the building harder to find. 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
          },
          {
            "ref": "g",
            "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
          },
          {
            "ref": "h",
            "text": "The register lists site-38313740-07. 7539524: The new assistant was patient with callers and always let them explain what had happened. 897831: The new assistant was patient with callers and always let them explain what had happened. 5276725: One director worried that changing the entrance would make the building harder to find. 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
          },
          {
            "ref": "i",
            "text": "The register lists site-38313740-08. 2671058: The new assistant was patient with callers and always let them explain what had happened. 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. 226208 9339189 1875457 9402768 1622426 407619"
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
        "prompt": "What site-38313740 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-38313740-00"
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
              "text": "site-38313740-00"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-38313740 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-38313740-01"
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
              "text": "site-38313740-01"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-38313740 detail appears at number 3?",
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
              "text": "site-38313740-02"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-38313740 detail appears at number 4?",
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
        "prompt": "What site-38313740 detail appears at number 5?",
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
              "text": "site-38313740-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-38313740-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-38313740 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-38313740-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-38313740 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-38313740-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-38313740 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-38313740-07"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-38313740 detail appears at number 9?",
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
              "text": "site-38313740-08"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-38313740 detail appears at number 10?",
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
              "text": "site-38313740-09"
            },
            {
              "paragraph": "c",
              "text": "The register lists site-38313740-02"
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
          "option": "option-9f421bb1bae9ee9a24ce5dd3c8355275",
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
        "question_prompt": "What site-38313740 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
          },
          {
            "ref": "g",
            "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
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
      "question_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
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
              "text": "site-38313740-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-38313740-06"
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
          "unit-92ad50ba31b2cd43f9f4018c32615491"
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
        "question_prompt": "What site-38313740 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
          },
          {
            "ref": "g",
            "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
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
      "question_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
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
              "text": "site-38313740-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-38313740-06"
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
          "unit-92ad50ba31b2cd43f9f4018c32615491"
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
        "question_prompt": "What site-38313740 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
          },
          {
            "ref": "g",
            "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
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
      "question_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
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
              "text": "site-38313740-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-38313740-06"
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
  "frozen_passage_fingerprint": "258b5c465d3ced3674dd7db8e6e63311f380a357d96bea63bb15c397d7e9dd3b"
}
```

### 2026-12-28 19:55:29 +0330 · refine · operation-started

[Event 37](events/000037-20261228-195529+0330-refine-operation-started.json)

```
{
  "module_id": "a9e827f0-21cc-480c-bfcd-d7d5dfbfc19a",
  "operation": "refine",
  "request": {
    "_candidate_id": "a9e827f0-21cc-480c-bfcd-d7d5dfbfc19a",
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
            "option": "option-9f421bb1bae9ee9a24ce5dd3c8355275",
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
          "question_prompt": "What site-38313740 detail appears at number 5?",
          "paragraphs": [
            {
              "ref": "e",
              "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
            },
            {
              "ref": "g",
              "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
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
        "question_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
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
                "text": "site-38313740-04"
              },
              {
                "paragraph": "g",
                "text": "The register lists site-38313740-06"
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
            "unit-92ad50ba31b2cd43f9f4018c32615491"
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
          "question_prompt": "What site-38313740 detail appears at number 5?",
          "paragraphs": [
            {
              "ref": "e",
              "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
            },
            {
              "ref": "g",
              "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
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
        "question_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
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
                "text": "site-38313740-04"
              },
              {
                "paragraph": "g",
                "text": "The register lists site-38313740-06"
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
            "unit-92ad50ba31b2cd43f9f4018c32615491"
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
          "question_prompt": "What site-38313740 detail appears at number 5?",
          "paragraphs": [
            {
              "ref": "e",
              "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
            },
            {
              "ref": "g",
              "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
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
        "question_id": "unit-92ad50ba31b2cd43f9f4018c32615491",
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
                "text": "site-38313740-04"
              },
              {
                "paragraph": "g",
                "text": "The register lists site-38313740-06"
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
          "title": "site-38313740",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09. 4492010: People agreed to keep detailed records and come back before the end of the month. 4691838: During the second visit, each child received a card with a picture of the garden. 2889634: During the second visit, each child received a card with a picture of the garden. 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7942542 6470744 1422208 5659931 2034240 5930809"
            },
            {
              "ref": "b",
              "text": "The register lists site-38313740-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5449017: Once the shelves were empty, people brought the books down to the tram stop together. 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
            },
            {
              "ref": "c",
              "text": "The register lists site-38313740-02. 7135205: One director worried that changing the entrance would make the building harder to find. 9826792: When the rain stopped, the younger volunteers carried every box back inside. 328593: Once the shelves were empty, people brought the books down to the tram stop together. 6656604: When the rain stopped, the younger volunteers carried every box back inside. 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
            },
            {
              "ref": "d",
              "text": "The register lists site-38313740-03. 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. 4664101: During the second visit, each child received a card with a picture of the garden. 5219825: The new assistant was patient with callers and always let them explain what had happened. 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
            },
            {
              "ref": "e",
              "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
            },
            {
              "ref": "f",
              "text": "The register lists site-38313740-05. 5445596: One director worried that changing the entrance would make the building harder to find. 5447529: The new assistant was patient with callers and always let them explain what had happened. 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. 3255058: One director worried that changing the entrance would make the building harder to find. 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
            },
            {
              "ref": "g",
              "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
            },
            {
              "ref": "h",
              "text": "The register lists site-38313740-07. 7539524: The new assistant was patient with callers and always let them explain what had happened. 897831: The new assistant was patient with callers and always let them explain what had happened. 5276725: One director worried that changing the entrance would make the building harder to find. 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
            },
            {
              "ref": "i",
              "text": "The register lists site-38313740-08. 2671058: The new assistant was patient with callers and always let them explain what had happened. 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. 226208 9339189 1875457 9402768 1622426 407619"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-5",
          "prompt": "What site-38313740 detail appears at number 5?",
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
                "text": "site-38313740-04"
              },
              {
                "paragraph": "g",
                "text": "The register lists site-38313740-06"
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
        "text": "[a1] The register lists site-38313740-00, site-38313740-01, site-38313740-09. [a2] 4492010: People agreed to keep detailed records and come back before the end of the month. [a3] 4691838: During the second visit, each child received a card with a picture of the garden. [a4] 2889634: During the second visit, each child received a card with a picture of the garden. [a5] 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. [a6] 7942542 6470744 1422208 5659931 2034240 5930809"
      },
      {
        "ref": "b",
        "text": "[b1] The register lists site-38313740-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. [b5] 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b6] 5449017: Once the shelves were empty, people brought the books down to the tram stop together. [b7] 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
      },
      {
        "ref": "c",
        "text": "[c1] The register lists site-38313740-02. [c2] 7135205: One director worried that changing the entrance would make the building harder to find. [c3] 9826792: When the rain stopped, the younger volunteers carried every box back inside. [c4] 328593: Once the shelves were empty, people brought the books down to the tram stop together. [c5] 6656604: When the rain stopped, the younger volunteers carried every box back inside. [c6] 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
      },
      {
        "ref": "d",
        "text": "[d1] The register lists site-38313740-03. [d2] 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. [d3] 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. [d4] 4664101: During the second visit, each child received a card with a picture of the garden. [d5] 5219825: The new assistant was patient with callers and always let them explain what had happened. [d6] 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
      },
      {
        "ref": "e",
        "text": "[e1] The register lists site-38313740-04. [e2] 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. [e3] 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. [e4] 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. [e5] 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. [e6] 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
      },
      {
        "ref": "f",
        "text": "[f1] The register lists site-38313740-05. [f2] 5445596: One director worried that changing the entrance would make the building harder to find. [f3] 5447529: The new assistant was patient with callers and always let them explain what had happened. [f4] 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. [f5] 3255058: One director worried that changing the entrance would make the building harder to find. [f6] 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
      },
      {
        "ref": "g",
        "text": "[g1] The register lists site-38313740-06. [g2] 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. [g3] 7172871: When the rain stopped, the younger volunteers carried every box back inside. [g4] 66444: One director worried that changing the entrance would make the building harder to find. [g5] 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. [g6] 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
      },
      {
        "ref": "h",
        "text": "[h1] The register lists site-38313740-07. [h2] 7539524: The new assistant was patient with callers and always let them explain what had happened. [h3] 897831: The new assistant was patient with callers and always let them explain what had happened. [h4] 5276725: One director worried that changing the entrance would make the building harder to find. [h5] 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. [h6] 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
      },
      {
        "ref": "i",
        "text": "[i1] The register lists site-38313740-08. [i2] 2671058: The new assistant was patient with callers and always let them explain what had happened. [i3] 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [i4] 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. [i5] 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. [i6] 226208 9339189 1875457 9402768 1622426 407619"
      }
    ],
    "passage_version": "edc2523b80405558fd2e03b2feb5ceede8150fb5ee499a941af5c21eb27abc7f",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 163,
        "text": "4492010: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 164,
        "end": 254,
        "text": "4691838: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 255,
        "end": 345,
        "text": "2889634: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 346,
        "end": 446,
        "text": "2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 447,
        "end": 494,
        "text": "7942542 6470744 1422208 5659931 2034240 5930809"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-03."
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
        "text": "1167039: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 316,
        "text": "1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 317,
        "end": 411,
        "text": "5449017: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 412,
        "end": 483,
        "text": "5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 133,
        "text": "7135205: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 134,
        "end": 219,
        "text": "9826792: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 220,
        "end": 313,
        "text": "328593: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 314,
        "end": 399,
        "text": "6656604: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 400,
        "end": 509,
        "text": "4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 136,
        "text": "7471463: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 137,
        "end": 236,
        "text": "7677273: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 237,
        "end": 327,
        "text": "4664101: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 426,
        "text": "5219825: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 427,
        "end": 497,
        "text": "5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "8087606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 230,
        "text": "6725302: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 231,
        "end": 330,
        "text": "4439423: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 331,
        "end": 430,
        "text": "1637095: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 431,
        "end": 502,
        "text": "1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 133,
        "text": "5445596: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 134,
        "end": 232,
        "text": "5447529: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 233,
        "end": 332,
        "text": "7965998: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 333,
        "end": 429,
        "text": "3255058: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 430,
        "end": 507,
        "text": "4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 136,
        "text": "4573513: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 137,
        "end": 222,
        "text": "7172871: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 223,
        "end": 317,
        "text": "66444: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 318,
        "end": 413,
        "text": "5457290: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 414,
        "end": 509,
        "text": "5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 135,
        "text": "7539524: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 136,
        "end": 233,
        "text": "897831: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 234,
        "end": 330,
        "text": "5276725: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 331,
        "end": 422,
        "text": "1278828: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 484,
        "text": "8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38313740-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 135,
        "text": "2671058: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 136,
        "end": 234,
        "text": "5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 235,
        "end": 330,
        "text": "3263401: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 331,
        "end": 430,
        "text": "2562621: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 431,
        "end": 476,
        "text": "226208 9339189 1875457 9402768 1622426 407619"
      }
    ]
  }
}
```

### 2026-12-28 19:55:29 +0330 · refine · decoded-response

[Event 38](events/000038-20261228-195529+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-5": {
      "slot": "q-a-5",
      "prompt": "What site-38313740 detail appears at number 5?",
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
            "text": "site-38313740-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38313740-06"
          }
        ],
        "sentence_ids": []
      }
    }
  }
}
```

### 2026-12-28 19:55:29 +0330 · refine · validated-response

[Event 39](events/000039-20261228-195529+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-38313740",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-38313740-00, site-38313740-01, site-38313740-09. 4492010: People agreed to keep detailed records and come back before the end of the month. 4691838: During the second visit, each child received a card with a picture of the garden. 2889634: During the second visit, each child received a card with a picture of the garden. 2657373: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7942542 6470744 1422208 5659931 2034240 5930809"
        },
        {
          "ref": "b",
          "text": "The register lists site-38313740-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1167039: The group met without a formal chair, since nobody had offered to lead the discussion. 1549893: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5449017: Once the shelves were empty, people brought the books down to the tram stop together. 5893382 4415954 5734300 4998771 5496372 5066936 9250100 1648809 4283031"
        },
        {
          "ref": "c",
          "text": "The register lists site-38313740-02. 7135205: One director worried that changing the entrance would make the building harder to find. 9826792: When the rain stopped, the younger volunteers carried every box back inside. 328593: Once the shelves were empty, people brought the books down to the tram stop together. 6656604: When the rain stopped, the younger volunteers carried every box back inside. 4122124 5246017 6916232 3266435 4440814 69128 3262913 6240887 2158922 4967662 6689739 9120762 8264219 3263384"
        },
        {
          "ref": "d",
          "text": "The register lists site-38313740-03. 7471463: Before the holidays, the committee asked residents to write one observation on a postcard. 7677273: Before the holidays, the committee asked residents to write one observation on a postcard. 4664101: During the second visit, each child received a card with a picture of the garden. 5219825: The new assistant was patient with callers and always let them explain what had happened. 5699436 7109016 3155224 2732375 594542 9062205 8212792 7570480 1582335"
        },
        {
          "ref": "e",
          "text": "The register lists site-38313740-04. 8087606: The manager cancelled the appointment and put the newspapers back on their original shelf. 6725302: A month earlier, these changes would have seemed impossible to everyone in the room. 4439423: The night staff disagreed with the decision and asked the director to leave the gate open. 1637095: The manager cancelled the appointment and put the newspapers back on their original shelf. 1176132 6141574 3795770 9498522 9959486 9547306 1166599 3458684 5452675"
        },
        {
          "ref": "f",
          "text": "The register lists site-38313740-05. 5445596: One director worried that changing the entrance would make the building harder to find. 5447529: The new assistant was patient with callers and always let them explain what had happened. 7965998: Before the holidays, the committee asked residents to write one observation on a postcard. 3255058: One director worried that changing the entrance would make the building harder to find. 4636693 8515790 6551370 6908183 7881930 56688 5584593 3199203 6315844 4161675"
        },
        {
          "ref": "g",
          "text": "The register lists site-38313740-06. 4573513: Before the holidays, the committee asked residents to write one observation on a postcard. 7172871: When the rain stopped, the younger volunteers carried every box back inside. 66444: One director worried that changing the entrance would make the building harder to find. 5457290: The group met without a formal chair, since nobody had offered to lead the discussion. 5142817 4371031 7045912 7239337 3125792 5856888 6664165 9173017 8594525 4356338 3509962 5610917"
        },
        {
          "ref": "h",
          "text": "The register lists site-38313740-07. 7539524: The new assistant was patient with callers and always let them explain what had happened. 897831: The new assistant was patient with callers and always let them explain what had happened. 5276725: One director worried that changing the entrance would make the building harder to find. 1278828: Older visitors wanted a bench beside the water so they could rest during the walk. 8201044 400406 714431 1238957 6757167 8610951 5785394 8976649"
        },
        {
          "ref": "i",
          "text": "The register lists site-38313740-08. 2671058: The new assistant was patient with callers and always let them explain what had happened. 5048720: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3263401: The group met without a formal chair, since nobody had offered to lead the discussion. 2562621: The night staff disagreed with the decision and asked the director to leave the gate open. 226208 9339189 1875457 9402768 1622426 407619"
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
      "prompt": "What site-38313740 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-38313740-00"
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
            "text": "site-38313740-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-38313740 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-38313740-01"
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
            "text": "site-38313740-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-38313740 detail appears at number 3?",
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
            "text": "site-38313740-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-38313740 detail appears at number 4?",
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
      "prompt": "What site-38313740 detail appears at number 5?",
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
            "text": "site-38313740-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38313740-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-38313740 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-38313740-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-38313740 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-38313740-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-38313740 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-38313740-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-38313740 detail appears at number 9?",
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
            "text": "site-38313740-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-38313740 detail appears at number 10?",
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
            "text": "site-38313740-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-38313740-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:55:29 +0330 · refine · refinement-validated

[Event 42](events/000042-20261228-195529+0330-refine-refinement-validated.json)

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
        "prompt": "What site-38313740 detail appears at number 5?",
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
              "text": "site-38313740-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-38313740-06"
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-5",
        "prompt": "What site-38313740 detail appears at number 5?",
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
              "text": "site-38313740-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-38313740-06"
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
  "frozen_passage_fingerprint": "51a6c22a62a181d4180e27e9e102eb11f5b5c9181de98e527119a4ea5aa3d337",
  "requires_fresh_review": true
}
```

### 2026-12-28 19:55:30 +0330 · refine · fresh-review-decision

[Event 51](events/000051-20261228-195530+0330-refine-fresh-review-decision.json)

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
  "completed": "2026-12-28 19:55:30 +0330",
  "last_completed_stage": "approval",
  "final_rejection_reason": "Not available",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 7,
  "reason": null,
  "chain_operations": 7,
  "elapsed_ms": 2495,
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
