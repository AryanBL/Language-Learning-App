# Reading attempt

## Attempt overview

Created 2026-12-28 19:56:14 +0330 (Asia/Tehran). Noted status: rejected.

```
{
  "logging_schema_version": 1,
  "attempt_id": "931eb0c7-eea8-46ad-9440-3ad52fe33233",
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

### 2026-12-28 19:56:15 +0330 · configuration · allocation-resolved

[Event 2](events/000002-20261228-195615+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "85660d77-cdf0-4e26-b020-fadb5bacd17c",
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
    "operations": 6,
    "http": 6,
    "recovery_attempts": 3,
    "deadline_at": "2026-12-28T16:41:15.370069+00:00"
  }
}
```

## Passage generation

### 2026-12-28 19:56:15 +0330 · passage · operation-started

[Event 4](events/000004-20261228-195615+0330-passage-operation-started.json)

```
{
  "module_id": "85660d77-cdf0-4e26-b020-fadb5bacd17c",
  "operation": "generate",
  "request": {
    "_candidate_id": "85660d77-cdf0-4e26-b020-fadb5bacd17c",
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

### 2026-12-28 19:56:15 +0330 · passage · decoded-response

[Event 5](events/000005-20261228-195615+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-52802069",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-52802069-00, site-52802069-01, site-52802069-09. 7801014: Before the holidays, the committee asked residents to write one observation on a postcard. 6236257: Once the shelves were empty, people brought the books down to the tram stop together. 5766557: During the second visit, each child received a card with a picture of the garden. 8017230: The night staff disagreed with the decision and asked the director to leave the gate open. 2673006 3107877 2928617 3544181 316069"
        },
        {
          "ref": "b",
          "text": "The register lists site-52802069-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 3773861: When the rain stopped, the younger volunteers carried every box back inside. 4745391: At first, the application arrived in a sealed envelope that someone left by the main door. 8908682: The night staff disagreed with the decision and asked the director to leave the gate open. 9045250 2901782 4178310 3510337 2764366 2878619 6648253 3043510 6567836"
        },
        {
          "ref": "c",
          "text": "The register lists site-52802069-02. 6995597: One director worried that changing the entrance would make the building harder to find. 7281037: The new assistant was patient with callers and always let them explain what had happened. 6132774: When the rain stopped, the younger volunteers carried every box back inside. 2994969: Once the shelves were empty, people brought the books down to the tram stop together. 6850488 19965 2670662 6989444 4935877 9481852 4103388 6335626 6302351 2907508 4243986"
        },
        {
          "ref": "d",
          "text": "The register lists site-52802069-03. 1556527: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6182157: After lunch, visitors could examine the notes next to the window near the staircase. 2402340: During the second visit, each child received a card with a picture of the garden. 6018145: The night staff disagreed with the decision and asked the director to leave the gate open. 627341 644231 7610787 4146087 9241309 7575572 4677737 7434075"
        },
        {
          "ref": "e",
          "text": "The register lists site-52802069-04. 8565595: The night staff disagreed with the decision and asked the director to leave the gate open. 2260210: Several neighbours hoped to share the equipment, although the old timetable made that hard. 203022: The group met without a formal chair, since nobody had offered to lead the discussion. 3937027: The new assistant was patient with callers and always let them explain what had happened. 5863837 606129 3315008 2089816 8795631 6975710 8950162"
        },
        {
          "ref": "f",
          "text": "The register lists site-52802069-05. 8770035: After lunch, visitors could examine the notes next to the window near the staircase. 5268214: After lunch, visitors could examine the notes next to the window near the staircase. 5574146: At first, the application arrived in a sealed envelope that someone left by the main door. 2518419: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 58156 7675718 9934793 6164968 602487 960658 6215494 166285"
        },
        {
          "ref": "g",
          "text": "The register lists site-52802069-06. 6767206: A month earlier, these changes would have seemed impossible to everyone in the room. 5438967: One director worried that changing the entrance would make the building harder to find. 1584118: People agreed to keep detailed records and come back before the end of the month. 9376934: The new assistant was patient with callers and always let them explain what had happened. 6560395 9664686 1876358 2681876 5933589 4235856 5327632 285060 4109942"
        },
        {
          "ref": "h",
          "text": "The register lists site-52802069-07. 1066248: The manager cancelled the appointment and put the newspapers back on their original shelf. 1741148: Before the holidays, the committee asked residents to write one observation on a postcard. 3230437: Before the holidays, the committee asked residents to write one observation on a postcard. 8770673: When the rain stopped, the younger volunteers carried every box back inside. 8450246 7846735 7615404 5563238 3849589 160845 6994780 2600275 4526631 1066065 2110937 9656907 1076237"
        },
        {
          "ref": "i",
          "text": "The register lists site-52802069-08. 3494567: Once the shelves were empty, people brought the books down to the tram stop together. 1490333: Once the shelves were empty, people brought the books down to the tram stop together. 8366129: A month earlier, these changes would have seemed impossible to everyone in the room. 6565530: When the rain stopped, the younger volunteers carried every box back inside. 8938825 2960277 2055914 4470410 5524688 4458204 9037074 6234424 7241107 5306769 7182707"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:56:15 +0330 · passage · validated-response

[Event 6](events/000006-20261228-195615+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-52802069",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-52802069-00, site-52802069-01, site-52802069-09. 7801014: Before the holidays, the committee asked residents to write one observation on a postcard. 6236257: Once the shelves were empty, people brought the books down to the tram stop together. 5766557: During the second visit, each child received a card with a picture of the garden. 8017230: The night staff disagreed with the decision and asked the director to leave the gate open. 2673006 3107877 2928617 3544181 316069"
        },
        {
          "ref": "b",
          "text": "The register lists site-52802069-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 3773861: When the rain stopped, the younger volunteers carried every box back inside. 4745391: At first, the application arrived in a sealed envelope that someone left by the main door. 8908682: The night staff disagreed with the decision and asked the director to leave the gate open. 9045250 2901782 4178310 3510337 2764366 2878619 6648253 3043510 6567836"
        },
        {
          "ref": "c",
          "text": "The register lists site-52802069-02. 6995597: One director worried that changing the entrance would make the building harder to find. 7281037: The new assistant was patient with callers and always let them explain what had happened. 6132774: When the rain stopped, the younger volunteers carried every box back inside. 2994969: Once the shelves were empty, people brought the books down to the tram stop together. 6850488 19965 2670662 6989444 4935877 9481852 4103388 6335626 6302351 2907508 4243986"
        },
        {
          "ref": "d",
          "text": "The register lists site-52802069-03. 1556527: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6182157: After lunch, visitors could examine the notes next to the window near the staircase. 2402340: During the second visit, each child received a card with a picture of the garden. 6018145: The night staff disagreed with the decision and asked the director to leave the gate open. 627341 644231 7610787 4146087 9241309 7575572 4677737 7434075"
        },
        {
          "ref": "e",
          "text": "The register lists site-52802069-04. 8565595: The night staff disagreed with the decision and asked the director to leave the gate open. 2260210: Several neighbours hoped to share the equipment, although the old timetable made that hard. 203022: The group met without a formal chair, since nobody had offered to lead the discussion. 3937027: The new assistant was patient with callers and always let them explain what had happened. 5863837 606129 3315008 2089816 8795631 6975710 8950162"
        },
        {
          "ref": "f",
          "text": "The register lists site-52802069-05. 8770035: After lunch, visitors could examine the notes next to the window near the staircase. 5268214: After lunch, visitors could examine the notes next to the window near the staircase. 5574146: At first, the application arrived in a sealed envelope that someone left by the main door. 2518419: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 58156 7675718 9934793 6164968 602487 960658 6215494 166285"
        },
        {
          "ref": "g",
          "text": "The register lists site-52802069-06. 6767206: A month earlier, these changes would have seemed impossible to everyone in the room. 5438967: One director worried that changing the entrance would make the building harder to find. 1584118: People agreed to keep detailed records and come back before the end of the month. 9376934: The new assistant was patient with callers and always let them explain what had happened. 6560395 9664686 1876358 2681876 5933589 4235856 5327632 285060 4109942"
        },
        {
          "ref": "h",
          "text": "The register lists site-52802069-07. 1066248: The manager cancelled the appointment and put the newspapers back on their original shelf. 1741148: Before the holidays, the committee asked residents to write one observation on a postcard. 3230437: Before the holidays, the committee asked residents to write one observation on a postcard. 8770673: When the rain stopped, the younger volunteers carried every box back inside. 8450246 7846735 7615404 5563238 3849589 160845 6994780 2600275 4526631 1066065 2110937 9656907 1076237"
        },
        {
          "ref": "i",
          "text": "The register lists site-52802069-08. 3494567: Once the shelves were empty, people brought the books down to the tram stop together. 1490333: Once the shelves were empty, people brought the books down to the tram stop together. 8366129: A month earlier, these changes would have seemed impossible to everyone in the room. 6565530: When the rain stopped, the younger volunteers carried every box back inside. 8938825 2960277 2055914 4470410 5524688 4458204 9037074 6234424 7241107 5306769 7182707"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:56:15 +0330 · passage · passage-validation

[Event 8](events/000008-20261228-195615+0330-passage-passage-validation.json)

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

### 2026-12-28 19:56:15 +0330 · passage · passage-frozen

[Event 18](events/000018-20261228-195615+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-52802069",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The register lists site-52802069-00, site-52802069-01, site-52802069-09. 7801014: Before the holidays, the committee asked residents to write one observation on a postcard. 6236257: Once the shelves were empty, people brought the books down to the tram stop together. 5766557: During the second visit, each child received a card with a picture of the garden. 8017230: The night staff disagreed with the decision and asked the director to leave the gate open. 2673006 3107877 2928617 3544181 316069"
      },
      {
        "ref": "b",
        "text": "The register lists site-52802069-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 3773861: When the rain stopped, the younger volunteers carried every box back inside. 4745391: At first, the application arrived in a sealed envelope that someone left by the main door. 8908682: The night staff disagreed with the decision and asked the director to leave the gate open. 9045250 2901782 4178310 3510337 2764366 2878619 6648253 3043510 6567836"
      },
      {
        "ref": "c",
        "text": "The register lists site-52802069-02. 6995597: One director worried that changing the entrance would make the building harder to find. 7281037: The new assistant was patient with callers and always let them explain what had happened. 6132774: When the rain stopped, the younger volunteers carried every box back inside. 2994969: Once the shelves were empty, people brought the books down to the tram stop together. 6850488 19965 2670662 6989444 4935877 9481852 4103388 6335626 6302351 2907508 4243986"
      },
      {
        "ref": "d",
        "text": "The register lists site-52802069-03. 1556527: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6182157: After lunch, visitors could examine the notes next to the window near the staircase. 2402340: During the second visit, each child received a card with a picture of the garden. 6018145: The night staff disagreed with the decision and asked the director to leave the gate open. 627341 644231 7610787 4146087 9241309 7575572 4677737 7434075"
      },
      {
        "ref": "e",
        "text": "The register lists site-52802069-04. 8565595: The night staff disagreed with the decision and asked the director to leave the gate open. 2260210: Several neighbours hoped to share the equipment, although the old timetable made that hard. 203022: The group met without a formal chair, since nobody had offered to lead the discussion. 3937027: The new assistant was patient with callers and always let them explain what had happened. 5863837 606129 3315008 2089816 8795631 6975710 8950162"
      },
      {
        "ref": "f",
        "text": "The register lists site-52802069-05. 8770035: After lunch, visitors could examine the notes next to the window near the staircase. 5268214: After lunch, visitors could examine the notes next to the window near the staircase. 5574146: At first, the application arrived in a sealed envelope that someone left by the main door. 2518419: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 58156 7675718 9934793 6164968 602487 960658 6215494 166285"
      },
      {
        "ref": "g",
        "text": "The register lists site-52802069-06. 6767206: A month earlier, these changes would have seemed impossible to everyone in the room. 5438967: One director worried that changing the entrance would make the building harder to find. 1584118: People agreed to keep detailed records and come back before the end of the month. 9376934: The new assistant was patient with callers and always let them explain what had happened. 6560395 9664686 1876358 2681876 5933589 4235856 5327632 285060 4109942"
      },
      {
        "ref": "h",
        "text": "The register lists site-52802069-07. 1066248: The manager cancelled the appointment and put the newspapers back on their original shelf. 1741148: Before the holidays, the committee asked residents to write one observation on a postcard. 3230437: Before the holidays, the committee asked residents to write one observation on a postcard. 8770673: When the rain stopped, the younger volunteers carried every box back inside. 8450246 7846735 7615404 5563238 3849589 160845 6994780 2600275 4526631 1066065 2110937 9656907 1076237"
      },
      {
        "ref": "i",
        "text": "The register lists site-52802069-08. 3494567: Once the shelves were empty, people brought the books down to the tram stop together. 1490333: Once the shelves were empty, people brought the books down to the tram stop together. 8366129: A month earlier, these changes would have seemed impossible to everyone in the room. 6565530: When the rain stopped, the younger volunteers carried every box back inside. 8938825 2960277 2055914 4470410 5524688 4458204 9037074 6234424 7241107 5306769 7182707"
      }
    ]
  }
]
```

## Question generation

### 2026-12-28 19:56:15 +0330 · question_feasibility · operation-started

[Event 9](events/000009-20261228-195615+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "85660d77-cdf0-4e26-b020-fadb5bacd17c",
  "operation": "generate",
  "request": {
    "_candidate_id": "85660d77-cdf0-4e26-b020-fadb5bacd17c",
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
        "title": "site-52802069",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-52802069-00, site-52802069-01, site-52802069-09. 7801014: Before the holidays, the committee asked residents to write one observation on a postcard. 6236257: Once the shelves were empty, people brought the books down to the tram stop together. 5766557: During the second visit, each child received a card with a picture of the garden. 8017230: The night staff disagreed with the decision and asked the director to leave the gate open. 2673006 3107877 2928617 3544181 316069"
          },
          {
            "ref": "b",
            "text": "The register lists site-52802069-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 3773861: When the rain stopped, the younger volunteers carried every box back inside. 4745391: At first, the application arrived in a sealed envelope that someone left by the main door. 8908682: The night staff disagreed with the decision and asked the director to leave the gate open. 9045250 2901782 4178310 3510337 2764366 2878619 6648253 3043510 6567836"
          },
          {
            "ref": "c",
            "text": "The register lists site-52802069-02. 6995597: One director worried that changing the entrance would make the building harder to find. 7281037: The new assistant was patient with callers and always let them explain what had happened. 6132774: When the rain stopped, the younger volunteers carried every box back inside. 2994969: Once the shelves were empty, people brought the books down to the tram stop together. 6850488 19965 2670662 6989444 4935877 9481852 4103388 6335626 6302351 2907508 4243986"
          },
          {
            "ref": "d",
            "text": "The register lists site-52802069-03. 1556527: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6182157: After lunch, visitors could examine the notes next to the window near the staircase. 2402340: During the second visit, each child received a card with a picture of the garden. 6018145: The night staff disagreed with the decision and asked the director to leave the gate open. 627341 644231 7610787 4146087 9241309 7575572 4677737 7434075"
          },
          {
            "ref": "e",
            "text": "The register lists site-52802069-04. 8565595: The night staff disagreed with the decision and asked the director to leave the gate open. 2260210: Several neighbours hoped to share the equipment, although the old timetable made that hard. 203022: The group met without a formal chair, since nobody had offered to lead the discussion. 3937027: The new assistant was patient with callers and always let them explain what had happened. 5863837 606129 3315008 2089816 8795631 6975710 8950162"
          },
          {
            "ref": "f",
            "text": "The register lists site-52802069-05. 8770035: After lunch, visitors could examine the notes next to the window near the staircase. 5268214: After lunch, visitors could examine the notes next to the window near the staircase. 5574146: At first, the application arrived in a sealed envelope that someone left by the main door. 2518419: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 58156 7675718 9934793 6164968 602487 960658 6215494 166285"
          },
          {
            "ref": "g",
            "text": "The register lists site-52802069-06. 6767206: A month earlier, these changes would have seemed impossible to everyone in the room. 5438967: One director worried that changing the entrance would make the building harder to find. 1584118: People agreed to keep detailed records and come back before the end of the month. 9376934: The new assistant was patient with callers and always let them explain what had happened. 6560395 9664686 1876358 2681876 5933589 4235856 5327632 285060 4109942"
          },
          {
            "ref": "h",
            "text": "The register lists site-52802069-07. 1066248: The manager cancelled the appointment and put the newspapers back on their original shelf. 1741148: Before the holidays, the committee asked residents to write one observation on a postcard. 3230437: Before the holidays, the committee asked residents to write one observation on a postcard. 8770673: When the rain stopped, the younger volunteers carried every box back inside. 8450246 7846735 7615404 5563238 3849589 160845 6994780 2600275 4526631 1066065 2110937 9656907 1076237"
          },
          {
            "ref": "i",
            "text": "The register lists site-52802069-08. 3494567: Once the shelves were empty, people brought the books down to the tram stop together. 1490333: Once the shelves were empty, people brought the books down to the tram stop together. 8366129: A month earlier, these changes would have seemed impossible to everyone in the room. 6565530: When the rain stopped, the younger volunteers carried every box back inside. 8938825 2960277 2055914 4470410 5524688 4458204 9037074 6234424 7241107 5306769 7182707"
          }
        ]
      }
    ],
    "passage_version": "a094944927389f32860188bae91d22a2ce0390f4597b369acf69cc35688515d6",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-52802069-00, site-52802069-01, site-52802069-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 172,
        "text": "7801014: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 267,
        "text": "6236257: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 268,
        "end": 358,
        "text": "5766557: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 359,
        "end": 458,
        "text": "8017230: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 459,
        "end": 497,
        "text": "2673006 3107877 2928617 3544181 316069"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-03."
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
        "text": "3773861: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 206,
        "end": 305,
        "text": "4745391: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 306,
        "end": 405,
        "text": "8908682: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 406,
        "end": 477,
        "text": "9045250 2901782 4178310 3510337 2764366 2878619 6648253 3043510 6567836"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 133,
        "text": "6995597: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 134,
        "end": 232,
        "text": "7281037: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 233,
        "end": 318,
        "text": "6132774: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 319,
        "end": 413,
        "text": "2994969: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 414,
        "end": 499,
        "text": "6850488 19965 2670662 6989444 4935877 9481852 4103388 6335626 6302351 2907508 4243986"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 137,
        "text": "1556527: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 138,
        "end": 231,
        "text": "6182157: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 232,
        "end": 322,
        "text": "2402340: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 323,
        "end": 422,
        "text": "6018145: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 423,
        "end": 484,
        "text": "627341 644231 7610787 4146087 9241309 7575572 4677737 7434075"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "8565595: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 237,
        "text": "2260210: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 238,
        "end": 332,
        "text": "203022: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 333,
        "end": 431,
        "text": "3937027: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 432,
        "end": 486,
        "text": "5863837 606129 3315008 2089816 8795631 6975710 8950162"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 130,
        "text": "8770035: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 131,
        "end": 224,
        "text": "5268214: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 225,
        "end": 324,
        "text": "5574146: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 325,
        "end": 423,
        "text": "2518419: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 424,
        "end": 482,
        "text": "58156 7675718 9934793 6164968 602487 960658 6215494 166285"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 130,
        "text": "6767206: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 131,
        "end": 227,
        "text": "5438967: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 228,
        "end": 318,
        "text": "1584118: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 319,
        "end": 417,
        "text": "9376934: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 418,
        "end": 488,
        "text": "6560395 9664686 1876358 2681876 5933589 4235856 5327632 285060 4109942"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 136,
        "text": "1066248: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 236,
        "text": "1741148: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 237,
        "end": 336,
        "text": "3230437: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 337,
        "end": 422,
        "text": "8770673: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 525,
        "text": "8450246 7846735 7615404 5563238 3849589 160845 6994780 2600275 4526631 1066065 2110937 9656907 1076237"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 131,
        "text": "3494567: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 132,
        "end": 226,
        "text": "1490333: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 227,
        "end": 320,
        "text": "8366129: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 321,
        "end": 406,
        "text": "6565530: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 407,
        "end": 494,
        "text": "8938825 2960277 2055914 4470410 5524688 4458204 9037074 6234424 7241107 5306769 7182707"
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

### 2026-12-28 19:56:15 +0330 · question_feasibility · decoded-response

[Event 10](events/000010-20261228-195615+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "a094944927389f32860188bae91d22a2ce0390f4597b369acf69cc35688515d6",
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

### 2026-12-28 19:56:15 +0330 · question_feasibility · validated-response

[Event 11](events/000011-20261228-195615+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "a094944927389f32860188bae91d22a2ce0390f4597b369acf69cc35688515d6",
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

### 2026-12-28 19:56:15 +0330 · reference_review · operation-started

[Event 13](events/000013-20261228-195615+0330-reference_review-operation-started.json)

```
{
  "module_id": "85660d77-cdf0-4e26-b020-fadb5bacd17c",
  "operation": "generate",
  "request": {
    "_candidate_id": "85660d77-cdf0-4e26-b020-fadb5bacd17c",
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
        "title": "site-52802069",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-52802069-00, site-52802069-01, site-52802069-09. 7801014: Before the holidays, the committee asked residents to write one observation on a postcard. 6236257: Once the shelves were empty, people brought the books down to the tram stop together. 5766557: During the second visit, each child received a card with a picture of the garden. 8017230: The night staff disagreed with the decision and asked the director to leave the gate open. 2673006 3107877 2928617 3544181 316069"
          },
          {
            "ref": "b",
            "text": "The register lists site-52802069-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 3773861: When the rain stopped, the younger volunteers carried every box back inside. 4745391: At first, the application arrived in a sealed envelope that someone left by the main door. 8908682: The night staff disagreed with the decision and asked the director to leave the gate open. 9045250 2901782 4178310 3510337 2764366 2878619 6648253 3043510 6567836"
          },
          {
            "ref": "c",
            "text": "The register lists site-52802069-02. 6995597: One director worried that changing the entrance would make the building harder to find. 7281037: The new assistant was patient with callers and always let them explain what had happened. 6132774: When the rain stopped, the younger volunteers carried every box back inside. 2994969: Once the shelves were empty, people brought the books down to the tram stop together. 6850488 19965 2670662 6989444 4935877 9481852 4103388 6335626 6302351 2907508 4243986"
          },
          {
            "ref": "d",
            "text": "The register lists site-52802069-03. 1556527: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6182157: After lunch, visitors could examine the notes next to the window near the staircase. 2402340: During the second visit, each child received a card with a picture of the garden. 6018145: The night staff disagreed with the decision and asked the director to leave the gate open. 627341 644231 7610787 4146087 9241309 7575572 4677737 7434075"
          },
          {
            "ref": "e",
            "text": "The register lists site-52802069-04. 8565595: The night staff disagreed with the decision and asked the director to leave the gate open. 2260210: Several neighbours hoped to share the equipment, although the old timetable made that hard. 203022: The group met without a formal chair, since nobody had offered to lead the discussion. 3937027: The new assistant was patient with callers and always let them explain what had happened. 5863837 606129 3315008 2089816 8795631 6975710 8950162"
          },
          {
            "ref": "f",
            "text": "The register lists site-52802069-05. 8770035: After lunch, visitors could examine the notes next to the window near the staircase. 5268214: After lunch, visitors could examine the notes next to the window near the staircase. 5574146: At first, the application arrived in a sealed envelope that someone left by the main door. 2518419: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 58156 7675718 9934793 6164968 602487 960658 6215494 166285"
          },
          {
            "ref": "g",
            "text": "The register lists site-52802069-06. 6767206: A month earlier, these changes would have seemed impossible to everyone in the room. 5438967: One director worried that changing the entrance would make the building harder to find. 1584118: People agreed to keep detailed records and come back before the end of the month. 9376934: The new assistant was patient with callers and always let them explain what had happened. 6560395 9664686 1876358 2681876 5933589 4235856 5327632 285060 4109942"
          },
          {
            "ref": "h",
            "text": "The register lists site-52802069-07. 1066248: The manager cancelled the appointment and put the newspapers back on their original shelf. 1741148: Before the holidays, the committee asked residents to write one observation on a postcard. 3230437: Before the holidays, the committee asked residents to write one observation on a postcard. 8770673: When the rain stopped, the younger volunteers carried every box back inside. 8450246 7846735 7615404 5563238 3849589 160845 6994780 2600275 4526631 1066065 2110937 9656907 1076237"
          },
          {
            "ref": "i",
            "text": "The register lists site-52802069-08. 3494567: Once the shelves were empty, people brought the books down to the tram stop together. 1490333: Once the shelves were empty, people brought the books down to the tram stop together. 8366129: A month earlier, these changes would have seemed impossible to everyone in the room. 6565530: When the rain stopped, the younger volunteers carried every box back inside. 8938825 2960277 2055914 4470410 5524688 4458204 9037074 6234424 7241107 5306769 7182707"
          }
        ]
      }
    ],
    "passage_version": "a094944927389f32860188bae91d22a2ce0390f4597b369acf69cc35688515d6",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-52802069-00, site-52802069-01, site-52802069-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 172,
        "text": "7801014: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 267,
        "text": "6236257: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 268,
        "end": 358,
        "text": "5766557: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 359,
        "end": 458,
        "text": "8017230: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 459,
        "end": 497,
        "text": "2673006 3107877 2928617 3544181 316069"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-03."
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
        "text": "3773861: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 206,
        "end": 305,
        "text": "4745391: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 306,
        "end": 405,
        "text": "8908682: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 406,
        "end": 477,
        "text": "9045250 2901782 4178310 3510337 2764366 2878619 6648253 3043510 6567836"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 133,
        "text": "6995597: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 134,
        "end": 232,
        "text": "7281037: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 233,
        "end": 318,
        "text": "6132774: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 319,
        "end": 413,
        "text": "2994969: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 414,
        "end": 499,
        "text": "6850488 19965 2670662 6989444 4935877 9481852 4103388 6335626 6302351 2907508 4243986"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 137,
        "text": "1556527: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 138,
        "end": 231,
        "text": "6182157: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 232,
        "end": 322,
        "text": "2402340: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 323,
        "end": 422,
        "text": "6018145: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 423,
        "end": 484,
        "text": "627341 644231 7610787 4146087 9241309 7575572 4677737 7434075"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "8565595: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 237,
        "text": "2260210: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 238,
        "end": 332,
        "text": "203022: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 333,
        "end": 431,
        "text": "3937027: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 432,
        "end": 486,
        "text": "5863837 606129 3315008 2089816 8795631 6975710 8950162"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 130,
        "text": "8770035: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 131,
        "end": 224,
        "text": "5268214: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 225,
        "end": 324,
        "text": "5574146: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 325,
        "end": 423,
        "text": "2518419: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 424,
        "end": 482,
        "text": "58156 7675718 9934793 6164968 602487 960658 6215494 166285"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 130,
        "text": "6767206: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 131,
        "end": 227,
        "text": "5438967: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 228,
        "end": 318,
        "text": "1584118: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 319,
        "end": 417,
        "text": "9376934: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 418,
        "end": 488,
        "text": "6560395 9664686 1876358 2681876 5933589 4235856 5327632 285060 4109942"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 136,
        "text": "1066248: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 236,
        "text": "1741148: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 237,
        "end": 336,
        "text": "3230437: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 337,
        "end": 422,
        "text": "8770673: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 525,
        "text": "8450246 7846735 7615404 5563238 3849589 160845 6994780 2600275 4526631 1066065 2110937 9656907 1076237"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 131,
        "text": "3494567: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 132,
        "end": 226,
        "text": "1490333: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 227,
        "end": 320,
        "text": "8366129: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 321,
        "end": 406,
        "text": "6565530: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 407,
        "end": 494,
        "text": "8938825 2960277 2055914 4470410 5524688 4458204 9037074 6234424 7241107 5306769 7182707"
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

### 2026-12-28 19:56:15 +0330 · reference_review · decoded-response

[Event 14](events/000014-20261228-195615+0330-reference_review-decoded-response.json)

```
{
  "passage_version": "a094944927389f32860188bae91d22a2ce0390f4597b369acf69cc35688515d6",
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

### 2026-12-28 19:56:15 +0330 · reference_review · validated-response

[Event 15](events/000015-20261228-195615+0330-reference_review-validated-response.json)

```
{
  "passage_version": "a094944927389f32860188bae91d22a2ce0390f4597b369acf69cc35688515d6",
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

### 2026-12-28 19:56:15 +0330 · questions · preflight-verdict

[Event 17](events/000017-20261228-195615+0330-questions-preflight-verdict.json)

```
{
  "passage_version": "a094944927389f32860188bae91d22a2ce0390f4597b369acf69cc35688515d6",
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

### 2026-12-28 19:56:15 +0330 · questions · operation-started

[Event 19](events/000019-20261228-195615+0330-questions-operation-started.json)

```
{
  "module_id": "85660d77-cdf0-4e26-b020-fadb5bacd17c",
  "operation": "generate",
  "request": {
    "_candidate_id": "85660d77-cdf0-4e26-b020-fadb5bacd17c",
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
        "title": "site-52802069",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-52802069-00, site-52802069-01, site-52802069-09. 7801014: Before the holidays, the committee asked residents to write one observation on a postcard. 6236257: Once the shelves were empty, people brought the books down to the tram stop together. 5766557: During the second visit, each child received a card with a picture of the garden. 8017230: The night staff disagreed with the decision and asked the director to leave the gate open. 2673006 3107877 2928617 3544181 316069"
          },
          {
            "ref": "b",
            "text": "The register lists site-52802069-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 3773861: When the rain stopped, the younger volunteers carried every box back inside. 4745391: At first, the application arrived in a sealed envelope that someone left by the main door. 8908682: The night staff disagreed with the decision and asked the director to leave the gate open. 9045250 2901782 4178310 3510337 2764366 2878619 6648253 3043510 6567836"
          },
          {
            "ref": "c",
            "text": "The register lists site-52802069-02. 6995597: One director worried that changing the entrance would make the building harder to find. 7281037: The new assistant was patient with callers and always let them explain what had happened. 6132774: When the rain stopped, the younger volunteers carried every box back inside. 2994969: Once the shelves were empty, people brought the books down to the tram stop together. 6850488 19965 2670662 6989444 4935877 9481852 4103388 6335626 6302351 2907508 4243986"
          },
          {
            "ref": "d",
            "text": "The register lists site-52802069-03. 1556527: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6182157: After lunch, visitors could examine the notes next to the window near the staircase. 2402340: During the second visit, each child received a card with a picture of the garden. 6018145: The night staff disagreed with the decision and asked the director to leave the gate open. 627341 644231 7610787 4146087 9241309 7575572 4677737 7434075"
          },
          {
            "ref": "e",
            "text": "The register lists site-52802069-04. 8565595: The night staff disagreed with the decision and asked the director to leave the gate open. 2260210: Several neighbours hoped to share the equipment, although the old timetable made that hard. 203022: The group met without a formal chair, since nobody had offered to lead the discussion. 3937027: The new assistant was patient with callers and always let them explain what had happened. 5863837 606129 3315008 2089816 8795631 6975710 8950162"
          },
          {
            "ref": "f",
            "text": "The register lists site-52802069-05. 8770035: After lunch, visitors could examine the notes next to the window near the staircase. 5268214: After lunch, visitors could examine the notes next to the window near the staircase. 5574146: At first, the application arrived in a sealed envelope that someone left by the main door. 2518419: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 58156 7675718 9934793 6164968 602487 960658 6215494 166285"
          },
          {
            "ref": "g",
            "text": "The register lists site-52802069-06. 6767206: A month earlier, these changes would have seemed impossible to everyone in the room. 5438967: One director worried that changing the entrance would make the building harder to find. 1584118: People agreed to keep detailed records and come back before the end of the month. 9376934: The new assistant was patient with callers and always let them explain what had happened. 6560395 9664686 1876358 2681876 5933589 4235856 5327632 285060 4109942"
          },
          {
            "ref": "h",
            "text": "The register lists site-52802069-07. 1066248: The manager cancelled the appointment and put the newspapers back on their original shelf. 1741148: Before the holidays, the committee asked residents to write one observation on a postcard. 3230437: Before the holidays, the committee asked residents to write one observation on a postcard. 8770673: When the rain stopped, the younger volunteers carried every box back inside. 8450246 7846735 7615404 5563238 3849589 160845 6994780 2600275 4526631 1066065 2110937 9656907 1076237"
          },
          {
            "ref": "i",
            "text": "The register lists site-52802069-08. 3494567: Once the shelves were empty, people brought the books down to the tram stop together. 1490333: Once the shelves were empty, people brought the books down to the tram stop together. 8366129: A month earlier, these changes would have seemed impossible to everyone in the room. 6565530: When the rain stopped, the younger volunteers carried every box back inside. 8938825 2960277 2055914 4470410 5524688 4458204 9037074 6234424 7241107 5306769 7182707"
          }
        ]
      }
    ],
    "passage_version": "a094944927389f32860188bae91d22a2ce0390f4597b369acf69cc35688515d6",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-52802069-00, site-52802069-01, site-52802069-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 172,
        "text": "7801014: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 267,
        "text": "6236257: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 268,
        "end": 358,
        "text": "5766557: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 359,
        "end": 458,
        "text": "8017230: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 459,
        "end": 497,
        "text": "2673006 3107877 2928617 3544181 316069"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-03."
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
        "text": "3773861: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 206,
        "end": 305,
        "text": "4745391: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 306,
        "end": 405,
        "text": "8908682: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 406,
        "end": 477,
        "text": "9045250 2901782 4178310 3510337 2764366 2878619 6648253 3043510 6567836"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 133,
        "text": "6995597: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 134,
        "end": 232,
        "text": "7281037: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 233,
        "end": 318,
        "text": "6132774: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 319,
        "end": 413,
        "text": "2994969: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 414,
        "end": 499,
        "text": "6850488 19965 2670662 6989444 4935877 9481852 4103388 6335626 6302351 2907508 4243986"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 137,
        "text": "1556527: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 138,
        "end": 231,
        "text": "6182157: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 232,
        "end": 322,
        "text": "2402340: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 323,
        "end": 422,
        "text": "6018145: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 423,
        "end": 484,
        "text": "627341 644231 7610787 4146087 9241309 7575572 4677737 7434075"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "8565595: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 237,
        "text": "2260210: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 238,
        "end": 332,
        "text": "203022: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 333,
        "end": 431,
        "text": "3937027: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 432,
        "end": 486,
        "text": "5863837 606129 3315008 2089816 8795631 6975710 8950162"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 130,
        "text": "8770035: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 131,
        "end": 224,
        "text": "5268214: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 225,
        "end": 324,
        "text": "5574146: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 325,
        "end": 423,
        "text": "2518419: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 424,
        "end": 482,
        "text": "58156 7675718 9934793 6164968 602487 960658 6215494 166285"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 130,
        "text": "6767206: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 131,
        "end": 227,
        "text": "5438967: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 228,
        "end": 318,
        "text": "1584118: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 319,
        "end": 417,
        "text": "9376934: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 418,
        "end": 488,
        "text": "6560395 9664686 1876358 2681876 5933589 4235856 5327632 285060 4109942"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 136,
        "text": "1066248: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 236,
        "text": "1741148: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 237,
        "end": 336,
        "text": "3230437: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 337,
        "end": 422,
        "text": "8770673: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 525,
        "text": "8450246 7846735 7615404 5563238 3849589 160845 6994780 2600275 4526631 1066065 2110937 9656907 1076237"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-52802069-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 131,
        "text": "3494567: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 132,
        "end": 226,
        "text": "1490333: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 227,
        "end": 320,
        "text": "8366129: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 321,
        "end": 406,
        "text": "6565530: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 407,
        "end": 494,
        "text": "8938825 2960277 2055914 4470410 5524688 4458204 9037074 6234424 7241107 5306769 7182707"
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

### 2026-12-28 19:56:15 +0330 · questions · decoded-response

[Event 20](events/000020-20261228-195615+0330-questions-decoded-response.json)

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
      "prompt": "What site-52802069 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-52802069-00"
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
            "text": "site-52802069-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-52802069 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-52802069-01"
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
            "text": "site-52802069-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-52802069 detail appears at number 3?",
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
            "text": "site-52802069-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-52802069 detail appears at number 4?",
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
      "prompt": "What site-52802069 detail appears at number 5?",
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
            "text": "site-52802069-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-52802069-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-52802069 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-52802069-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-52802069 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-52802069-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-52802069 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-52802069-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-52802069 detail appears at number 9?",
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
            "text": "site-52802069-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-52802069 detail appears at number 10?",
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
            "text": "site-52802069-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-52802069-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:15 +0330 · questions · validated-response

[Event 21](events/000021-20261228-195615+0330-questions-validated-response.json)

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
      "prompt": "What site-52802069 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-52802069-00"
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
            "text": "site-52802069-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-52802069 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-52802069-01"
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
            "text": "site-52802069-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-52802069 detail appears at number 3?",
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
            "text": "site-52802069-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-52802069 detail appears at number 4?",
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
      "prompt": "What site-52802069 detail appears at number 5?",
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
            "text": "site-52802069-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-52802069-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-52802069 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-52802069-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-52802069 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-52802069-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-52802069 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-52802069-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-52802069 detail appears at number 9?",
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
            "text": "site-52802069-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-52802069 detail appears at number 10?",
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
            "text": "site-52802069-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-52802069-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:15 +0330 · questions · candidate-validated

[Event 23](events/000023-20261228-195615+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-25e6de41867212bb530130a9f0a958e5",
      "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-52802069 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-6d2557178df3501d332ac5ad1a3ec493",
      "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-52802069 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-f1dc5ac6d7e5049baf098f912f0d8309",
      "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-52802069 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-4e5c153360192251d2316a79ed06509b",
            "text": "Option b"
          },
          {
            "id": "option-6917495b82ff62bd41f2337b97b3831d",
            "text": "Option d"
          },
          {
            "id": "option-becc9ba4152857c14451ee93bb08619c",
            "text": "Option c"
          },
          {
            "id": "option-c9e99ee69ef49cea928388ad033a206d",
            "text": "Option a"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-dafeb04caf02bd8207cd2db24807d10c",
      "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-0147041a5c19b6fef7fde8fcadf1c592",
            "text": "The register"
          },
          {
            "id": "option-045be4e4f69b245bfcc228bb445d8daf",
            "text": "the noticeboard"
          },
          {
            "id": "option-0fc9b817ec23af849b05959e26ac3f17",
            "text": "the ledger"
          },
          {
            "id": "option-dc55f4a4ebfdeda7bd7a7473423c377a",
            "text": "The cabinet"
          }
        ],
        "expression": {
          "id": "expression-81485cd0cc2feab18535461a824bd6e5",
          "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "paragraph_id": "para-2a7b8e5e5311fc670f60bac8816467b8",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-551256b455b964dc8ec1d6af0dfbc5d6",
      "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-52802069 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-018472903a48622455cca3570a469d07",
            "text": "Option d"
          },
          {
            "id": "option-73e9bae746786c2d262a0d04a60aedbb",
            "text": "Option a"
          },
          {
            "id": "option-aaea709574ff6fd9311f66ed4765f478",
            "text": "Option c"
          },
          {
            "id": "option-b028c999d004b25b18727d205c5c142e",
            "text": "Option b"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-2840abe27bd34302fef87e029e0f4cbe",
      "id": "unit-0736887dce6daa632fb28f2f5ccae33d",
      "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-52802069 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-2840abe27bd34302fef87e029e0f4cbe"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-2840abe27bd34302fef87e029e0f4cbe",
      "id": "unit-7ecf9537c64a4f5495a6fbf37f4d0288",
      "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-52802069 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-2840abe27bd34302fef87e029e0f4cbe"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-2840abe27bd34302fef87e029e0f4cbe",
      "id": "unit-cf6b0e0ca2382daf268dd1e9f6c7506b",
      "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-52802069 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-2840abe27bd34302fef87e029e0f4cbe"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-ee6d0687cf645b93f384e664197500a9",
      "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-52802069 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-240cc462ffa1c2ca4edb0a1cf10c8587",
            "text": "Option b"
          },
          {
            "id": "option-43422426a7447ebd0595f1b992651a85",
            "text": "Option a"
          },
          {
            "id": "option-bfacab620c91f0e7597e5fdb52a79441",
            "text": "Option c"
          },
          {
            "id": "option-df6b50edefc26d61ad711f4b4f0f24c8",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-9fba3fc6813a3bfa6b2f4aab810c8729",
      "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-52802069 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-734f2d76c988e0479566be2a255b6df3",
            "text": "Option d"
          },
          {
            "id": "option-9798a73dfc0f150ecbab811de40ff423",
            "text": "Option b"
          },
          {
            "id": "option-9f1ace6c0c11506e47833c143c1ce6c2",
            "text": "Option a"
          },
          {
            "id": "option-c8aa1276ac37ebb0ba91ae54b2acfe80",
            "text": "Option c"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-25e6de41867212bb530130a9f0a958e5",
      "answer": [
        "site-52802069-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1f85a10eab687f20bfe58e7b45d8ef48",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-547d21ec45a4dce1faa7d47877039385",
            "start": 19,
            "end": 35,
            "text": "site-52802069-00"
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
      "unit_id": "unit-6d2557178df3501d332ac5ad1a3ec493",
      "answer": [
        "site-52802069-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-dff3ed1549b08bba767b16c1ef31ef91",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-547d21ec45a4dce1faa7d47877039385",
            "start": 37,
            "end": 53,
            "text": "site-52802069-01"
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
      "unit_id": "unit-f1dc5ac6d7e5049baf098f912f0d8309",
      "answer": "option-c9e99ee69ef49cea928388ad033a206d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-9c377c919fa18bf6fc50c62d195a5cbb",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-a32fec8338e19093a8e713b89a4ca30e",
            "start": 19,
            "end": 35,
            "text": "site-52802069-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-dafeb04caf02bd8207cd2db24807d10c",
      "answer": "option-0147041a5c19b6fef7fde8fcadf1c592",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-81485cd0cc2feab18535461a824bd6e5",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-2a7b8e5e5311fc670f60bac8816467b8",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-0147041a5c19b6fef7fde8fcadf1c592",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-2a7b8e5e5311fc670f60bac8816467b8",
            "start": 0,
            "end": 12,
            "text": "The register"
          },
          {
            "id": "span-06b98f3c92b9bf3525607fb54525f695",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-2a7b8e5e5311fc670f60bac8816467b8",
            "start": 0,
            "end": 36,
            "text": "The register lists site-52802069-03."
          },
          {
            "id": "span-5b95f29f48c183f4c690b78c662be451",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-2a7b8e5e5311fc670f60bac8816467b8",
            "start": 37,
            "end": 48,
            "text": "It is open."
          },
          {
            "id": "span-176f61d8d6ac77d2c23951cd70a64294",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-2a7b8e5e5311fc670f60bac8816467b8",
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
      "unit_id": "unit-551256b455b964dc8ec1d6af0dfbc5d6",
      "answer": "option-73e9bae746786c2d262a0d04a60aedbb",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c889115b9c748c2630e5660ce9dd49ce",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-7f4f8daed33719eb887cf3b7b386760c",
            "start": 19,
            "end": 35,
            "text": "site-52802069-04"
          },
          {
            "id": "span-672205496426b27c546a33233696b2c4",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-4ef8ee0811635b41d770efcfceb49168",
            "start": 0,
            "end": 35,
            "text": "The register lists site-52802069-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-0736887dce6daa632fb28f2f5ccae33d",
      "answer": "option-65077a0a63fcdd76c6cdebaff71129ff",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-76759f1bd23591c1834c0c5b70b32785",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-88e97b0b82c161f234b9ef2290903f2c",
            "start": 19,
            "end": 35,
            "text": "site-52802069-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-7ecf9537c64a4f5495a6fbf37f4d0288",
      "answer": "option-cae574b81fd62ba5c8c9502b6597e355",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c86c513cd4960eb3085f1fac92c320cf",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-4ef8ee0811635b41d770efcfceb49168",
            "start": 19,
            "end": 35,
            "text": "site-52802069-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-cf6b0e0ca2382daf268dd1e9f6c7506b",
      "answer": "option-5d33bc9e2adfdfcb954ff331ff8d39d6",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-15b0060fc76886caae6c56fa9830b4ea",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-d49ac4c305f68b4d45ffd48f23c19c48",
            "start": 19,
            "end": 35,
            "text": "site-52802069-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ee6d0687cf645b93f384e664197500a9",
      "answer": "option-43422426a7447ebd0595f1b992651a85",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-53f6d442be275951dbb2cb4b1c9836d5",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-99edd18e5dac1a9076df1fc9d76a829f",
            "start": 19,
            "end": 35,
            "text": "site-52802069-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-9fba3fc6813a3bfa6b2f4aab810c8729",
      "answer": "option-9f1ace6c0c11506e47833c143c1ce6c2",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-aa0470dc17c2ab8e8f4ecb747fddafa2",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-547d21ec45a4dce1faa7d47877039385",
            "start": 55,
            "end": 71,
            "text": "site-52802069-09"
          },
          {
            "id": "span-52af2d00b33a76e526e23848e77fc5a5",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-a32fec8338e19093a8e713b89a4ca30e",
            "start": 0,
            "end": 35,
            "text": "The register lists site-52802069-02"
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
      "id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-52802069",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-547d21ec45a4dce1faa7d47877039385",
          "text": "The register lists site-52802069-00, site-52802069-01, site-52802069-09. 7801014: Before the holidays, the committee asked residents to write one observation on a postcard. 6236257: Once the shelves were empty, people brought the books down to the tram stop together. 5766557: During the second visit, each child received a card with a picture of the garden. 8017230: The night staff disagreed with the decision and asked the director to leave the gate open. 2673006 3107877 2928617 3544181 316069"
        },
        {
          "id": "para-2a7b8e5e5311fc670f60bac8816467b8",
          "text": "The register lists site-52802069-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 3773861: When the rain stopped, the younger volunteers carried every box back inside. 4745391: At first, the application arrived in a sealed envelope that someone left by the main door. 8908682: The night staff disagreed with the decision and asked the director to leave the gate open. 9045250 2901782 4178310 3510337 2764366 2878619 6648253 3043510 6567836"
        },
        {
          "id": "para-a32fec8338e19093a8e713b89a4ca30e",
          "text": "The register lists site-52802069-02. 6995597: One director worried that changing the entrance would make the building harder to find. 7281037: The new assistant was patient with callers and always let them explain what had happened. 6132774: When the rain stopped, the younger volunteers carried every box back inside. 2994969: Once the shelves were empty, people brought the books down to the tram stop together. 6850488 19965 2670662 6989444 4935877 9481852 4103388 6335626 6302351 2907508 4243986"
        },
        {
          "id": "para-bec92e726c36eacc8101153cda8f97ae",
          "text": "The register lists site-52802069-03. 1556527: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6182157: After lunch, visitors could examine the notes next to the window near the staircase. 2402340: During the second visit, each child received a card with a picture of the garden. 6018145: The night staff disagreed with the decision and asked the director to leave the gate open. 627341 644231 7610787 4146087 9241309 7575572 4677737 7434075"
        },
        {
          "id": "para-7f4f8daed33719eb887cf3b7b386760c",
          "text": "The register lists site-52802069-04. 8565595: The night staff disagreed with the decision and asked the director to leave the gate open. 2260210: Several neighbours hoped to share the equipment, although the old timetable made that hard. 203022: The group met without a formal chair, since nobody had offered to lead the discussion. 3937027: The new assistant was patient with callers and always let them explain what had happened. 5863837 606129 3315008 2089816 8795631 6975710 8950162"
        },
        {
          "id": "para-88e97b0b82c161f234b9ef2290903f2c",
          "text": "The register lists site-52802069-05. 8770035: After lunch, visitors could examine the notes next to the window near the staircase. 5268214: After lunch, visitors could examine the notes next to the window near the staircase. 5574146: At first, the application arrived in a sealed envelope that someone left by the main door. 2518419: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 58156 7675718 9934793 6164968 602487 960658 6215494 166285"
        },
        {
          "id": "para-4ef8ee0811635b41d770efcfceb49168",
          "text": "The register lists site-52802069-06. 6767206: A month earlier, these changes would have seemed impossible to everyone in the room. 5438967: One director worried that changing the entrance would make the building harder to find. 1584118: People agreed to keep detailed records and come back before the end of the month. 9376934: The new assistant was patient with callers and always let them explain what had happened. 6560395 9664686 1876358 2681876 5933589 4235856 5327632 285060 4109942"
        },
        {
          "id": "para-d49ac4c305f68b4d45ffd48f23c19c48",
          "text": "The register lists site-52802069-07. 1066248: The manager cancelled the appointment and put the newspapers back on their original shelf. 1741148: Before the holidays, the committee asked residents to write one observation on a postcard. 3230437: Before the holidays, the committee asked residents to write one observation on a postcard. 8770673: When the rain stopped, the younger volunteers carried every box back inside. 8450246 7846735 7615404 5563238 3849589 160845 6994780 2600275 4526631 1066065 2110937 9656907 1076237"
        },
        {
          "id": "para-99edd18e5dac1a9076df1fc9d76a829f",
          "text": "The register lists site-52802069-08. 3494567: Once the shelves were empty, people brought the books down to the tram stop together. 1490333: Once the shelves were empty, people brought the books down to the tram stop together. 8366129: A month earlier, these changes would have seemed impossible to everyone in the room. 6565530: When the rain stopped, the younger volunteers carried every box back inside. 8938825 2960277 2055914 4470410 5524688 4458204 9037074 6234424 7241107 5306769 7182707"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-25e6de41867212bb530130a9f0a958e5",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-6d2557178df3501d332ac5ad1a3ec493",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-f1dc5ac6d7e5049baf098f912f0d8309",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-dafeb04caf02bd8207cd2db24807d10c",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-551256b455b964dc8ec1d6af0dfbc5d6",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-0736887dce6daa632fb28f2f5ccae33d",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-7ecf9537c64a4f5495a6fbf37f4d0288",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-cf6b0e0ca2382daf268dd1e9f6c7506b",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-ee6d0687cf645b93f384e664197500a9",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-9fba3fc6813a3bfa6b2f4aab810c8729",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

## Independent answers

### 2026-12-28 19:56:16 +0330 · review · independent-answers

[Event 29](events/000029-20261228-195616+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-25e6de41867212bb530130a9f0a958e5",
    "answer": "site-52802069-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-4c04a30e7a78e487ee7ce17fe9d167f4",
          "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "paragraph_id": "para-547d21ec45a4dce1faa7d47877039385",
          "start": 19,
          "end": 35,
          "text": "site-52802069-00"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-52802069-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-6d2557178df3501d332ac5ad1a3ec493",
    "answer": "site-52802069-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-6575408a80ed53c6302be54a08d135a6",
          "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "paragraph_id": "para-547d21ec45a4dce1faa7d47877039385",
          "start": 37,
          "end": 53,
          "text": "site-52802069-01"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-52802069-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-f1dc5ac6d7e5049baf098f912f0d8309",
    "answer": "option-c9e99ee69ef49cea928388ad033a206d",
    "evidence": {
      "anchors": [
        {
          "id": "span-6b79a77a40fb41d45b81147fd71fce17",
          "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "paragraph_id": "para-a32fec8338e19093a8e713b89a4ca30e",
          "start": 19,
          "end": 35,
          "text": "site-52802069-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-c9e99ee69ef49cea928388ad033a206d",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-4e5c153360192251d2316a79ed06509b",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-becc9ba4152857c14451ee93bb08619c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-6917495b82ff62bd41f2337b97b3831d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-c9e99ee69ef49cea928388ad033a206d",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-dafeb04caf02bd8207cd2db24807d10c",
    "answer": "option-0147041a5c19b6fef7fde8fcadf1c592",
    "evidence": {
      "anchors": [
        {
          "id": "expression-81485cd0cc2feab18535461a824bd6e5",
          "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "paragraph_id": "para-2a7b8e5e5311fc670f60bac8816467b8",
          "start": 37,
          "end": 39,
          "text": "It"
        },
        {
          "id": "option-0147041a5c19b6fef7fde8fcadf1c592",
          "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "paragraph_id": "para-2a7b8e5e5311fc670f60bac8816467b8",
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
        "option": "option-0147041a5c19b6fef7fde8fcadf1c592",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-dc55f4a4ebfdeda7bd7a7473423c377a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-0fc9b817ec23af849b05959e26ac3f17",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-045be4e4f69b245bfcc228bb445d8daf",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-0147041a5c19b6fef7fde8fcadf1c592",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-551256b455b964dc8ec1d6af0dfbc5d6",
    "answer": "option-73e9bae746786c2d262a0d04a60aedbb",
    "evidence": {
      "anchors": [
        {
          "id": "span-a66498bb6259464ae9a2dbc528b71657",
          "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "paragraph_id": "para-7f4f8daed33719eb887cf3b7b386760c",
          "start": 19,
          "end": 35,
          "text": "site-52802069-04"
        },
        {
          "id": "span-904551195fdaa5a332bee486c4ac76f8",
          "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "paragraph_id": "para-4ef8ee0811635b41d770efcfceb49168",
          "start": 0,
          "end": 35,
          "text": "The register lists site-52802069-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-73e9bae746786c2d262a0d04a60aedbb",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-b028c999d004b25b18727d205c5c142e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-aaea709574ff6fd9311f66ed4765f478",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-018472903a48622455cca3570a469d07",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-73e9bae746786c2d262a0d04a60aedbb",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-0736887dce6daa632fb28f2f5ccae33d",
    "answer": "option-65077a0a63fcdd76c6cdebaff71129ff",
    "evidence": {
      "anchors": [
        {
          "id": "span-ac8ed545c39050fec70a6148e670af53",
          "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "paragraph_id": "para-88e97b0b82c161f234b9ef2290903f2c",
          "start": 19,
          "end": 35,
          "text": "site-52802069-05"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-575cc472f36b9990c37004e1fc8512d8",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-65077a0a63fcdd76c6cdebaff71129ff",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-cae574b81fd62ba5c8c9502b6597e355",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-5d33bc9e2adfdfcb954ff331ff8d39d6",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-65077a0a63fcdd76c6cdebaff71129ff",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-7ecf9537c64a4f5495a6fbf37f4d0288",
    "answer": "option-cae574b81fd62ba5c8c9502b6597e355",
    "evidence": {
      "anchors": [
        {
          "id": "span-0f58bbff598abc9b87b9f875bed2028e",
          "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "paragraph_id": "para-4ef8ee0811635b41d770efcfceb49168",
          "start": 19,
          "end": 35,
          "text": "site-52802069-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-575cc472f36b9990c37004e1fc8512d8",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-65077a0a63fcdd76c6cdebaff71129ff",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-cae574b81fd62ba5c8c9502b6597e355",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-5d33bc9e2adfdfcb954ff331ff8d39d6",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-cae574b81fd62ba5c8c9502b6597e355",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-cf6b0e0ca2382daf268dd1e9f6c7506b",
    "answer": "option-5d33bc9e2adfdfcb954ff331ff8d39d6",
    "evidence": {
      "anchors": [
        {
          "id": "span-13022cb77ef49535159ad912f70f0a3b",
          "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "paragraph_id": "para-d49ac4c305f68b4d45ffd48f23c19c48",
          "start": 19,
          "end": 35,
          "text": "site-52802069-07"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-575cc472f36b9990c37004e1fc8512d8",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-65077a0a63fcdd76c6cdebaff71129ff",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-cae574b81fd62ba5c8c9502b6597e355",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-5d33bc9e2adfdfcb954ff331ff8d39d6",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-5d33bc9e2adfdfcb954ff331ff8d39d6",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ee6d0687cf645b93f384e664197500a9",
    "answer": "option-43422426a7447ebd0595f1b992651a85",
    "evidence": {
      "anchors": [
        {
          "id": "span-dc99016c495036f380f140d11cbc19bb",
          "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "paragraph_id": "para-99edd18e5dac1a9076df1fc9d76a829f",
          "start": 19,
          "end": 35,
          "text": "site-52802069-08"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-43422426a7447ebd0595f1b992651a85",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-240cc462ffa1c2ca4edb0a1cf10c8587",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-bfacab620c91f0e7597e5fdb52a79441",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-df6b50edefc26d61ad711f4b4f0f24c8",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-43422426a7447ebd0595f1b992651a85",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-9fba3fc6813a3bfa6b2f4aab810c8729",
    "answer": "option-9f1ace6c0c11506e47833c143c1ce6c2",
    "evidence": {
      "anchors": [
        {
          "id": "span-169117d7c1956e8d35773d291cae9100",
          "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "paragraph_id": "para-547d21ec45a4dce1faa7d47877039385",
          "start": 55,
          "end": 71,
          "text": "site-52802069-09"
        },
        {
          "id": "span-f0d73f38f79c84f003e82108ee921699",
          "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "paragraph_id": "para-a32fec8338e19093a8e713b89a4ca30e",
          "start": 0,
          "end": 35,
          "text": "The register lists site-52802069-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-9f1ace6c0c11506e47833c143c1ce6c2",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-9798a73dfc0f150ecbab811de40ff423",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-c8aa1276ac37ebb0ba91ae54b2acfe80",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-734f2d76c988e0479566be2a255b6df3",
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
          "paragraph": "para-547d21ec45a4dce1faa7d47877039385",
          "contribution": "Synthetic contribution from a."
        },
        {
          "paragraph": "para-a32fec8338e19093a8e713b89a4ca30e",
          "contribution": "Synthetic contribution from c."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-9f1ace6c0c11506e47833c143c1ce6c2",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-28 19:56:15 +0330 · review · operation-started

[Event 24](events/000024-20261228-195615+0330-review-operation-started.json)

```
{
  "module_id": "85660d77-cdf0-4e26-b020-fadb5bacd17c",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "public services",
          "purpose": "information_and_argument",
          "title": "site-52802069",
          "paragraphs": [
            {
              "id": "para-547d21ec45a4dce1faa7d47877039385",
              "ref": "a",
              "text": "The register lists site-52802069-00, site-52802069-01, site-52802069-09. 7801014: Before the holidays, the committee asked residents to write one observation on a postcard. 6236257: Once the shelves were empty, people brought the books down to the tram stop together. 5766557: During the second visit, each child received a card with a picture of the garden. 8017230: The night staff disagreed with the decision and asked the director to leave the gate open. 2673006 3107877 2928617 3544181 316069"
            },
            {
              "id": "para-2a7b8e5e5311fc670f60bac8816467b8",
              "ref": "b",
              "text": "The register lists site-52802069-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 3773861: When the rain stopped, the younger volunteers carried every box back inside. 4745391: At first, the application arrived in a sealed envelope that someone left by the main door. 8908682: The night staff disagreed with the decision and asked the director to leave the gate open. 9045250 2901782 4178310 3510337 2764366 2878619 6648253 3043510 6567836"
            },
            {
              "id": "para-a32fec8338e19093a8e713b89a4ca30e",
              "ref": "c",
              "text": "The register lists site-52802069-02. 6995597: One director worried that changing the entrance would make the building harder to find. 7281037: The new assistant was patient with callers and always let them explain what had happened. 6132774: When the rain stopped, the younger volunteers carried every box back inside. 2994969: Once the shelves were empty, people brought the books down to the tram stop together. 6850488 19965 2670662 6989444 4935877 9481852 4103388 6335626 6302351 2907508 4243986"
            },
            {
              "id": "para-bec92e726c36eacc8101153cda8f97ae",
              "ref": "d",
              "text": "The register lists site-52802069-03. 1556527: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6182157: After lunch, visitors could examine the notes next to the window near the staircase. 2402340: During the second visit, each child received a card with a picture of the garden. 6018145: The night staff disagreed with the decision and asked the director to leave the gate open. 627341 644231 7610787 4146087 9241309 7575572 4677737 7434075"
            },
            {
              "id": "para-7f4f8daed33719eb887cf3b7b386760c",
              "ref": "e",
              "text": "The register lists site-52802069-04. 8565595: The night staff disagreed with the decision and asked the director to leave the gate open. 2260210: Several neighbours hoped to share the equipment, although the old timetable made that hard. 203022: The group met without a formal chair, since nobody had offered to lead the discussion. 3937027: The new assistant was patient with callers and always let them explain what had happened. 5863837 606129 3315008 2089816 8795631 6975710 8950162"
            },
            {
              "id": "para-88e97b0b82c161f234b9ef2290903f2c",
              "ref": "f",
              "text": "The register lists site-52802069-05. 8770035: After lunch, visitors could examine the notes next to the window near the staircase. 5268214: After lunch, visitors could examine the notes next to the window near the staircase. 5574146: At first, the application arrived in a sealed envelope that someone left by the main door. 2518419: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 58156 7675718 9934793 6164968 602487 960658 6215494 166285"
            },
            {
              "id": "para-4ef8ee0811635b41d770efcfceb49168",
              "ref": "g",
              "text": "The register lists site-52802069-06. 6767206: A month earlier, these changes would have seemed impossible to everyone in the room. 5438967: One director worried that changing the entrance would make the building harder to find. 1584118: People agreed to keep detailed records and come back before the end of the month. 9376934: The new assistant was patient with callers and always let them explain what had happened. 6560395 9664686 1876358 2681876 5933589 4235856 5327632 285060 4109942"
            },
            {
              "id": "para-d49ac4c305f68b4d45ffd48f23c19c48",
              "ref": "h",
              "text": "The register lists site-52802069-07. 1066248: The manager cancelled the appointment and put the newspapers back on their original shelf. 1741148: Before the holidays, the committee asked residents to write one observation on a postcard. 3230437: Before the holidays, the committee asked residents to write one observation on a postcard. 8770673: When the rain stopped, the younger volunteers carried every box back inside. 8450246 7846735 7615404 5563238 3849589 160845 6994780 2600275 4526631 1066065 2110937 9656907 1076237"
            },
            {
              "id": "para-99edd18e5dac1a9076df1fc9d76a829f",
              "ref": "i",
              "text": "The register lists site-52802069-08. 3494567: Once the shelves were empty, people brought the books down to the tram stop together. 1490333: Once the shelves were empty, people brought the books down to the tram stop together. 8366129: A month earlier, these changes would have seemed impossible to everyone in the room. 6565530: When the rain stopped, the younger volunteers carried every box back inside. 8938825 2960277 2055914 4470410 5524688 4458204 9037074 6234424 7241107 5306769 7182707"
            }
          ],
          "groups": [
            {
              "ref": "g-e",
              "reuse": false,
              "options": [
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
              "text": "[a1] The register lists site-52802069-00, site-52802069-01, site-52802069-09. [a2] 7801014: Before the holidays, the committee asked residents to write one observation on a postcard. [a3] 6236257: Once the shelves were empty, people brought the books down to the tram stop together. [a4] 5766557: During the second visit, each child received a card with a picture of the garden. [a5] 8017230: The night staff disagreed with the decision and asked the director to leave the gate open. [a6] 2673006 3107877 2928617 3544181 316069"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-52802069-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 3773861: When the rain stopped, the younger volunteers carried every box back inside. [b5] 4745391: At first, the application arrived in a sealed envelope that someone left by the main door. [b6] 8908682: The night staff disagreed with the decision and asked the director to leave the gate open. [b7] 9045250 2901782 4178310 3510337 2764366 2878619 6648253 3043510 6567836"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-52802069-02. [c2] 6995597: One director worried that changing the entrance would make the building harder to find. [c3] 7281037: The new assistant was patient with callers and always let them explain what had happened. [c4] 6132774: When the rain stopped, the younger volunteers carried every box back inside. [c5] 2994969: Once the shelves were empty, people brought the books down to the tram stop together. [c6] 6850488 19965 2670662 6989444 4935877 9481852 4103388 6335626 6302351 2907508 4243986"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-52802069-03. [d2] 1556527: Several neighbours hoped to share the equipment, although the old timetable made that hard. [d3] 6182157: After lunch, visitors could examine the notes next to the window near the staircase. [d4] 2402340: During the second visit, each child received a card with a picture of the garden. [d5] 6018145: The night staff disagreed with the decision and asked the director to leave the gate open. [d6] 627341 644231 7610787 4146087 9241309 7575572 4677737 7434075"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-52802069-04. [e2] 8565595: The night staff disagreed with the decision and asked the director to leave the gate open. [e3] 2260210: Several neighbours hoped to share the equipment, although the old timetable made that hard. [e4] 203022: The group met without a formal chair, since nobody had offered to lead the discussion. [e5] 3937027: The new assistant was patient with callers and always let them explain what had happened. [e6] 5863837 606129 3315008 2089816 8795631 6975710 8950162"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-52802069-05. [f2] 8770035: After lunch, visitors could examine the notes next to the window near the staircase. [f3] 5268214: After lunch, visitors could examine the notes next to the window near the staircase. [f4] 5574146: At first, the application arrived in a sealed envelope that someone left by the main door. [f5] 2518419: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [f6] 58156 7675718 9934793 6164968 602487 960658 6215494 166285"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-52802069-06. [g2] 6767206: A month earlier, these changes would have seemed impossible to everyone in the room. [g3] 5438967: One director worried that changing the entrance would make the building harder to find. [g4] 1584118: People agreed to keep detailed records and come back before the end of the month. [g5] 9376934: The new assistant was patient with callers and always let them explain what had happened. [g6] 6560395 9664686 1876358 2681876 5933589 4235856 5327632 285060 4109942"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-52802069-07. [h2] 1066248: The manager cancelled the appointment and put the newspapers back on their original shelf. [h3] 1741148: Before the holidays, the committee asked residents to write one observation on a postcard. [h4] 3230437: Before the holidays, the committee asked residents to write one observation on a postcard. [h5] 8770673: When the rain stopped, the younger volunteers carried every box back inside. [h6] 8450246 7846735 7615404 5563238 3849589 160845 6994780 2600275 4526631 1066065 2110937 9656907 1076237"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-52802069-08. [i2] 3494567: Once the shelves were empty, people brought the books down to the tram stop together. [i3] 1490333: Once the shelves were empty, people brought the books down to the tram stop together. [i4] 8366129: A month earlier, these changes would have seemed impossible to everyone in the room. [i5] 6565530: When the rain stopped, the younger volunteers carried every box back inside. [i6] 8938825 2960277 2055914 4470410 5524688 4458204 9037074 6234424 7241107 5306769 7182707"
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
          "passage_version": "a094944927389f32860188bae91d22a2ce0390f4597b369acf69cc35688515d6"
        }
      ],
      "questions": [
        {
          "id": "unit-25e6de41867212bb530130a9f0a958e5",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-52802069 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-6d2557178df3501d332ac5ad1a3ec493",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-52802069 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-f1dc5ac6d7e5049baf098f912f0d8309",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-52802069 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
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
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-dafeb04caf02bd8207cd2db24807d10c",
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
              "ref": "d",
              "text": "the noticeboard"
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
            "text": "It"
          },
          "contextual_scope": "target_and_antecedent"
        },
        {
          "id": "unit-551256b455b964dc8ec1d6af0dfbc5d6",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-52802069 detail appears at number 5?",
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
          "id": "unit-0736887dce6daa632fb28f2f5ccae33d",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-52802069 detail appears at number 6?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "B1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-7ecf9537c64a4f5495a6fbf37f4d0288",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-52802069 detail appears at number 7?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-cf6b0e0ca2382daf268dd1e9f6c7506b",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-52802069 detail appears at number 8?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "C2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-ee6d0687cf645b93f384e664197500a9",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-52802069 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "options": [
            {
              "ref": "b",
              "text": "Option b"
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
              "ref": "d",
              "text": "Option d"
            }
          ],
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-9fba3fc6813a3bfa6b2f4aab810c8729",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-52802069 detail appears at number 10?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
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
            },
            {
              "ref": "c",
              "text": "Option c"
            }
          ],
          "contextual_scope": "cross_paragraph"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:56:15 +0330 · review · decoded-response

[Event 25](events/000025-20261228-195615+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-52802069-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-52802069-00"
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
      "answer": "site-52802069-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-52802069-01"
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
            "text": "site-52802069-02"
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
            "text": "site-52802069-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-52802069-06"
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
            "text": "site-52802069-05"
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
            "text": "site-52802069-06"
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
            "text": "site-52802069-07"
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
            "text": "site-52802069-08"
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
            "text": "site-52802069-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-52802069-02"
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
      "dimension": "clarity",
      "affected": [
        "q-a-1"
      ],
      "severity": "major",
      "reason": "The prompt needs an explicit criterion."
    }
  ]
}
```

### 2026-12-28 19:56:16 +0330 · review · normalized-response

[Event 26](events/000026-20261228-195616+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-52802069-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-52802069-00"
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
      "answer": "site-52802069-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-52802069-01"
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
            "text": "site-52802069-02"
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
            "text": "site-52802069-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-52802069-06"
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
            "text": "site-52802069-05"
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
            "text": "site-52802069-06"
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
            "text": "site-52802069-07"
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
            "text": "site-52802069-08"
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
            "text": "site-52802069-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-52802069-02"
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
      "dimension": "clarity",
      "affected": [
        "q-a-1"
      ],
      "severity": "major",
      "reason": "The prompt needs an explicit criterion."
    }
  ]
}
```

### 2026-12-28 19:56:16 +0330 · review · validated-response

[Event 27](events/000027-20261228-195616+0330-review-validated-response.json)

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
      "dimension": "clarity",
      "severity": "major",
      "affected": [
        "q-a-1"
      ],
      "reason": "The prompt needs an explicit criterion.",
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
      "answer": "site-52802069-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-52802069-00"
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
      "answer": "site-52802069-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-52802069-01"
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
            "text": "site-52802069-02"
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
            "text": "site-52802069-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-52802069-06"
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
            "text": "site-52802069-05"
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
            "text": "site-52802069-06"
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
            "text": "site-52802069-07"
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
            "text": "site-52802069-08"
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
            "text": "site-52802069-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-52802069-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:56:16 +0330 · review · canonical-review

[Event 30](events/000030-20261228-195616+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-25e6de41867212bb530130a9f0a958e5",
      "answer": "site-52802069-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-4c04a30e7a78e487ee7ce17fe9d167f4",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-547d21ec45a4dce1faa7d47877039385",
            "start": 19,
            "end": 35,
            "text": "site-52802069-00"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-6d2557178df3501d332ac5ad1a3ec493",
      "answer": "site-52802069-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-6575408a80ed53c6302be54a08d135a6",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-547d21ec45a4dce1faa7d47877039385",
            "start": 37,
            "end": 53,
            "text": "site-52802069-01"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-f1dc5ac6d7e5049baf098f912f0d8309",
      "answer": "option-c9e99ee69ef49cea928388ad033a206d",
      "evidence": {
        "anchors": [
          {
            "id": "span-6b79a77a40fb41d45b81147fd71fce17",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-a32fec8338e19093a8e713b89a4ca30e",
            "start": 19,
            "end": 35,
            "text": "site-52802069-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-c9e99ee69ef49cea928388ad033a206d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-4e5c153360192251d2316a79ed06509b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-becc9ba4152857c14451ee93bb08619c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-6917495b82ff62bd41f2337b97b3831d",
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
      "unit_id": "unit-dafeb04caf02bd8207cd2db24807d10c",
      "answer": "option-0147041a5c19b6fef7fde8fcadf1c592",
      "evidence": {
        "anchors": [
          {
            "id": "expression-81485cd0cc2feab18535461a824bd6e5",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-2a7b8e5e5311fc670f60bac8816467b8",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-0147041a5c19b6fef7fde8fcadf1c592",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-2a7b8e5e5311fc670f60bac8816467b8",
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
          "option": "option-0147041a5c19b6fef7fde8fcadf1c592",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-dc55f4a4ebfdeda7bd7a7473423c377a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-0fc9b817ec23af849b05959e26ac3f17",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-045be4e4f69b245bfcc228bb445d8daf",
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
      "unit_id": "unit-551256b455b964dc8ec1d6af0dfbc5d6",
      "answer": "option-73e9bae746786c2d262a0d04a60aedbb",
      "evidence": {
        "anchors": [
          {
            "id": "span-a66498bb6259464ae9a2dbc528b71657",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-7f4f8daed33719eb887cf3b7b386760c",
            "start": 19,
            "end": 35,
            "text": "site-52802069-04"
          },
          {
            "id": "span-904551195fdaa5a332bee486c4ac76f8",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-4ef8ee0811635b41d770efcfceb49168",
            "start": 0,
            "end": 35,
            "text": "The register lists site-52802069-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-73e9bae746786c2d262a0d04a60aedbb",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-b028c999d004b25b18727d205c5c142e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-aaea709574ff6fd9311f66ed4765f478",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-018472903a48622455cca3570a469d07",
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
      "unit_id": "unit-0736887dce6daa632fb28f2f5ccae33d",
      "answer": "option-65077a0a63fcdd76c6cdebaff71129ff",
      "evidence": {
        "anchors": [
          {
            "id": "span-ac8ed545c39050fec70a6148e670af53",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-88e97b0b82c161f234b9ef2290903f2c",
            "start": 19,
            "end": 35,
            "text": "site-52802069-05"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-575cc472f36b9990c37004e1fc8512d8",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-65077a0a63fcdd76c6cdebaff71129ff",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-cae574b81fd62ba5c8c9502b6597e355",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-5d33bc9e2adfdfcb954ff331ff8d39d6",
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
      "unit_id": "unit-7ecf9537c64a4f5495a6fbf37f4d0288",
      "answer": "option-cae574b81fd62ba5c8c9502b6597e355",
      "evidence": {
        "anchors": [
          {
            "id": "span-0f58bbff598abc9b87b9f875bed2028e",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-4ef8ee0811635b41d770efcfceb49168",
            "start": 19,
            "end": 35,
            "text": "site-52802069-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-575cc472f36b9990c37004e1fc8512d8",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-65077a0a63fcdd76c6cdebaff71129ff",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-cae574b81fd62ba5c8c9502b6597e355",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-5d33bc9e2adfdfcb954ff331ff8d39d6",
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
      "unit_id": "unit-cf6b0e0ca2382daf268dd1e9f6c7506b",
      "answer": "option-5d33bc9e2adfdfcb954ff331ff8d39d6",
      "evidence": {
        "anchors": [
          {
            "id": "span-13022cb77ef49535159ad912f70f0a3b",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-d49ac4c305f68b4d45ffd48f23c19c48",
            "start": 19,
            "end": 35,
            "text": "site-52802069-07"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-575cc472f36b9990c37004e1fc8512d8",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-65077a0a63fcdd76c6cdebaff71129ff",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-cae574b81fd62ba5c8c9502b6597e355",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-5d33bc9e2adfdfcb954ff331ff8d39d6",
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
      "unit_id": "unit-ee6d0687cf645b93f384e664197500a9",
      "answer": "option-43422426a7447ebd0595f1b992651a85",
      "evidence": {
        "anchors": [
          {
            "id": "span-dc99016c495036f380f140d11cbc19bb",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-99edd18e5dac1a9076df1fc9d76a829f",
            "start": 19,
            "end": 35,
            "text": "site-52802069-08"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-43422426a7447ebd0595f1b992651a85",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-240cc462ffa1c2ca4edb0a1cf10c8587",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-bfacab620c91f0e7597e5fdb52a79441",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-df6b50edefc26d61ad711f4b4f0f24c8",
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
      "unit_id": "unit-9fba3fc6813a3bfa6b2f4aab810c8729",
      "answer": "option-9f1ace6c0c11506e47833c143c1ce6c2",
      "evidence": {
        "anchors": [
          {
            "id": "span-169117d7c1956e8d35773d291cae9100",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-547d21ec45a4dce1faa7d47877039385",
            "start": 55,
            "end": 71,
            "text": "site-52802069-09"
          },
          {
            "id": "span-f0d73f38f79c84f003e82108ee921699",
            "passage_id": "passage-e8a45b66a8b19bf2f0cdd73f574f8631",
            "paragraph_id": "para-a32fec8338e19093a8e713b89a4ca30e",
            "start": 0,
            "end": 35,
            "text": "The register lists site-52802069-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-9f1ace6c0c11506e47833c143c1ce6c2",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-9798a73dfc0f150ecbab811de40ff423",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-c8aa1276ac37ebb0ba91ae54b2acfe80",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-734f2d76c988e0479566be2a255b6df3",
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
            "paragraph": "para-547d21ec45a4dce1faa7d47877039385",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "para-a32fec8338e19093a8e713b89a4ca30e",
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
      "dimension": "clarity",
      "affected_ids": [
        "unit-25e6de41867212bb530130a9f0a958e5"
      ],
      "reason": "The prompt needs an explicit criterion.",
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
      "unit_id": "unit-25e6de41867212bb530130a9f0a958e5",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-6d2557178df3501d332ac5ad1a3ec493",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-f1dc5ac6d7e5049baf098f912f0d8309",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-dafeb04caf02bd8207cd2db24807d10c",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-551256b455b964dc8ec1d6af0dfbc5d6",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-0736887dce6daa632fb28f2f5ccae33d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-7ecf9537c64a4f5495a6fbf37f4d0288",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-cf6b0e0ca2382daf268dd1e9f6c7506b",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ee6d0687cf645b93f384e664197500a9",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-9fba3fc6813a3bfa6b2f4aab810c8729",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:56:16 +0330 · review · question-dependencies

[Event 31](events/000031-20261228-195616+0330-review-question-dependencies.json)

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

### 2026-12-28 19:56:16 +0330 · review · validation-rejected

[Event 32](events/000032-20261228-195616+0330-review-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "review",
      "code": "review_clarity",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": {
        "reason": "The prompt needs an explicit criterion.",
        "affected_ids": [
          "unit-25e6de41867212bb530130a9f0a958e5"
        ],
        "affected_slots": [
          "q-a-1"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Narrow the prompt to one defensible answer from the passage.",
      "required_correction": "Narrow the prompt to one defensible answer from the passage.",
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
        "question_prompt": "What site-52802069 detail appears at number 1?",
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

### 2026-12-28 19:56:16 +0330 · refine · repair-exhausted

[Event 33](events/000033-20261228-195616+0330-refine-repair-exhausted.json)

```
{
  "scope": [
    "q-a-1"
  ],
  "reason": "review_clarity",
  "defects": [
    {
      "stage": "review",
      "code": "review_clarity",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": {
        "reason": "The prompt needs an explicit criterion.",
        "affected_ids": [
          "unit-25e6de41867212bb530130a9f0a958e5"
        ],
        "affected_slots": [
          "q-a-1"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Narrow the prompt to one defensible answer from the passage.",
      "required_correction": "Narrow the prompt to one defensible answer from the passage.",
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
        "question_prompt": "What site-52802069 detail appears at number 1?",
        "paragraphs": [],
        "sentence_ids": [],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question"
    }
  ]
}
```

## Final result

```
{
  "status": "rejected",
  "completed": "2026-12-28 19:56:16 +0330",
  "last_completed_stage": "review",
  "final_rejection_reason": "review_clarity",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 5,
  "reason": "review_clarity",
  "chain_operations": 5,
  "elapsed_ms": 1412,
  "usage": {
    "operations": 5,
    "requests_attempted": 0,
    "responses_received": 0,
    "validation_failures": 0,
    "total_tokens": {
      "sum": 50,
      "observations": 5
    }
  },
  "stages": {
    "passage_draft": "passed",
    "passage_length_check": "passed",
    "question_feasibility_draft": "passed",
    "reference_review_draft": "passed",
    "question_preflight": "passed",
    "questions_draft": "passed",
    "generate_draft": "passed",
    "reference_resolution": "passed",
    "assembly": "passed",
    "canonical_schema": "passed",
    "educational_validation": "passed",
    "review_draft": "passed",
    "review_assembly": "passed",
    "review": "failed"
  },
  "reported_cost": "Not available"
}
```
