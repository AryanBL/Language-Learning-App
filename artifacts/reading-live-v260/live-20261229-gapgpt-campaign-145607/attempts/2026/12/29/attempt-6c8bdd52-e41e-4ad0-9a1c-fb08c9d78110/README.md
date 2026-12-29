# Reading attempt

## Attempt overview

Created 2026-12-29 14:56:55 +0330 (Asia/Tehran). Noted status: rejected.

```
{
  "logging_schema_version": 1,
  "attempt_id": "6c8bdd52-e41e-4ad0-9a1c-fb08c9d78110",
  "parent_attempt_id": null,
  "retry_number": 0,
  "timezone": "Asia/Tehran",
  "source_host": "AryanDesktop",
  "reading_skill_version": "2.6.0",
  "blueprint_version": "2.6.0",
  "cefr_level": "C1",
  "language": "en",
  "session_id": "dd59c33e-f09d-47b4-8d9a-12f465ee3d89",
  "provider_and_model": {
    "passage": {
      "digest": "e45e037733b4322d091dc5be4ef7b56d0b75599c4a7252b6af5db7ed7912203b",
      "provider": "gapgpt",
      "model": "deepseek-v4.1-flash"
    },
    "length_repair": {
      "digest": "e45e037733b4322d091dc5be4ef7b56d0b75599c4a7252b6af5db7ed7912203b",
      "provider": "gapgpt",
      "model": "deepseek-v4.1-flash"
    },
    "questions": {
      "digest": "7997197dd274bc0c442c491effaf63e550327114b999d95e8806436da580cf16",
      "provider": "gapgpt",
      "model": "deepseek-v4.1-flash"
    },
    "question_feasibility": {
      "digest": "b5319cfd43d8754bcceb7cbf2c3c57167b04040ef9c0353cdd61a8ce2cd4d734",
      "provider": "gapgpt",
      "model": "deepseek-v4.1-flash"
    },
    "opportunity_review": {
      "digest": "6b6b377a766a4f40c0319c295da77997de603a96cccf4bff1e57be2f47f2453c",
      "provider": "gapgpt",
      "model": "deepseek-v4.1-flash"
    },
    "review": {
      "digest": "f6d38041161bce467ad5f47eb6c07b6eb9a2a5eb09a93d7e2922c80b9f237c36",
      "provider": "gapgpt",
      "model": "deepseek-v4.1-flash"
    },
    "refine": {
      "digest": "ca16e5d3f6ae3882eddd52f28a1e2d1f4e166869b6c14288abb3231dff73d5e6",
      "provider": "gapgpt",
      "model": "deepseek-v4.1-flash"
    }
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-29 14:56:55 +0330 · configuration · stage-routes

[Event 2](events/000002-20261229-145655+0330-configuration-stage-routes.json)

```
{
  "passage": {
    "digest": "e45e037733b4322d091dc5be4ef7b56d0b75599c4a7252b6af5db7ed7912203b",
    "provider": "gapgpt",
    "model": "deepseek-v4.1-flash"
  },
  "length_repair": {
    "digest": "e45e037733b4322d091dc5be4ef7b56d0b75599c4a7252b6af5db7ed7912203b",
    "provider": "gapgpt",
    "model": "deepseek-v4.1-flash"
  },
  "questions": {
    "digest": "7997197dd274bc0c442c491effaf63e550327114b999d95e8806436da580cf16",
    "provider": "gapgpt",
    "model": "deepseek-v4.1-flash"
  },
  "question_feasibility": {
    "digest": "b5319cfd43d8754bcceb7cbf2c3c57167b04040ef9c0353cdd61a8ce2cd4d734",
    "provider": "gapgpt",
    "model": "deepseek-v4.1-flash"
  },
  "opportunity_review": {
    "digest": "6b6b377a766a4f40c0319c295da77997de603a96cccf4bff1e57be2f47f2453c",
    "provider": "gapgpt",
    "model": "deepseek-v4.1-flash"
  },
  "review": {
    "digest": "f6d38041161bce467ad5f47eb6c07b6eb9a2a5eb09a93d7e2922c80b9f237c36",
    "provider": "gapgpt",
    "model": "deepseek-v4.1-flash"
  },
  "refine": {
    "digest": "ca16e5d3f6ae3882eddd52f28a1e2d1f4e166869b6c14288abb3231dff73d5e6",
    "provider": "gapgpt",
    "model": "deepseek-v4.1-flash"
  }
}
```

### 2026-12-29 14:56:55 +0330 · configuration · assessment-contract

[Event 3](events/000003-20261229-145655+0330-configuration-assessment-contract.json)

```
{
  "module_id": "d1bc0db9-5c79-4d27-82b0-907d1fc45ac3",
  "blueprint": {
    "id": "C1",
    "version": "2.6.0",
    "competency_version": "1.0.0",
    "intended_use": "full module",
    "target_band": "C1",
    "passage_count": 1,
    "scoring_unit_count": 10,
    "require_independent_passages": true,
    "passage_specs": [
      {
        "difficulty_quota": {
          "A1": 2,
          "A2": 1,
          "B1": 1,
          "B2": 2,
          "C1": 2,
          "C2": 2
        },
        "paragraphs": {
          "min": 7,
          "max": 9
        },
        "band": "C1",
        "count": 1,
        "scoring_units_per_passage": 10,
        "words": {
          "min": 600,
          "max": 800,
          "target": 675
        },
        "genre_purposes": {
          "analytical_essay": "information_and_argument",
          "criticism": "information_and_argument",
          "formal_correspondence": "correspondence",
          "literary_sketch": "leisure"
        },
        "allowed_topics": [
          "public communication",
          "collective memory",
          "work and social change"
        ],
        "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 reading demands.",
        "allowed_competencies": [
          "R02",
          "R06",
          "R01",
          "R08",
          "R05",
          "R07",
          "R04",
          "R09",
          "R03"
        ],
        "family_max_units_per_passage": {
          "SHORT_ANSWER": 4,
          "SENTENCE_COMPLETION": 4,
          "REFERENCE_IDENTIFICATION": 4,
          "MULTIPLE_CHOICE": 4,
          "TRUE_FALSE_NOT_GIVEN": 4,
          "YES_NO_NOT_GIVEN": 4,
          "MATCHING_SENTENCE_ENDINGS": 4,
          "MATCHING_FEATURES": 4,
          "VOCABULARY_IN_CONTEXT": 4
        },
        "extractive_units_per_passage": {
          "min": 0,
          "max": 3
        },
        "extractive_max_words": {
          "SHORT_ANSWER": 4,
          "SENTENCE_COMPLETION": 4
        }
      }
    ],
    "module_competency_groups": [
      [
        "R04"
      ],
      [
        "R05"
      ],
      [
        "R07"
      ],
      [
        "R08"
      ],
      [
        "R09"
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
      "band": "C1",
      "genre": "literary_sketch",
      "topic": "collective memory",
      "purpose": "leisure",
      "words": {
        "min": 600,
        "max": 800,
        "target": 675
      },
      "questions": [],
      "word_budget": [
        67,
        88
      ],
      "groups": [],
      "paragraphs": {
        "min": 7,
        "max": 9
      },
      "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 reading demands."
    }
  ],
  "stage_configuration": {
    "passage": {
      "digest": "e45e037733b4322d091dc5be4ef7b56d0b75599c4a7252b6af5db7ed7912203b",
      "provider": "gapgpt",
      "model": "deepseek-v4.1-flash"
    },
    "length_repair": {
      "digest": "e45e037733b4322d091dc5be4ef7b56d0b75599c4a7252b6af5db7ed7912203b",
      "provider": "gapgpt",
      "model": "deepseek-v4.1-flash"
    },
    "questions": {
      "digest": "7997197dd274bc0c442c491effaf63e550327114b999d95e8806436da580cf16",
      "provider": "gapgpt",
      "model": "deepseek-v4.1-flash"
    },
    "question_feasibility": {
      "digest": "b5319cfd43d8754bcceb7cbf2c3c57167b04040ef9c0353cdd61a8ce2cd4d734",
      "provider": "gapgpt",
      "model": "deepseek-v4.1-flash"
    },
    "opportunity_review": {
      "digest": "6b6b377a766a4f40c0319c295da77997de603a96cccf4bff1e57be2f47f2453c",
      "provider": "gapgpt",
      "model": "deepseek-v4.1-flash"
    },
    "review": {
      "digest": "f6d38041161bce467ad5f47eb6c07b6eb9a2a5eb09a93d7e2922c80b9f237c36",
      "provider": "gapgpt",
      "model": "deepseek-v4.1-flash"
    },
    "refine": {
      "digest": "ca16e5d3f6ae3882eddd52f28a1e2d1f4e166869b6c14288abb3231dff73d5e6",
      "provider": "gapgpt",
      "model": "deepseek-v4.1-flash"
    }
  },
  "budgets": {
    "operations": 10,
    "http": 10,
    "recovery_attempts": 3,
    "candidate_attempts": 3,
    "length_repairs_per_candidate": 2,
    "transport_retries_per_operation": 2,
    "question_attempts_per_stage": 2,
    "question_refinements_per_candidate": 2,
    "independent_review_attempts": 3,
    "deadline_at": "2026-12-29T11:41:55.667861+00:00"
  }
}
```

## Passage generation

### 2026-12-29 14:56:55 +0330 · passage · operation-started

[Event 5](events/000005-20261229-145655+0330-passage-operation-started.json)

```
{
  "module_id": "d1bc0db9-5c79-4d27-82b0-907d1fc45ac3",
  "operation": "generate",
  "request": {
    "_candidate_id": "d1bc0db9-5c79-4d27-82b0-907d1fc45ac3",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "literary_sketch",
        "topic": "collective memory",
        "purpose": "leisure",
        "words": {
          "min": 600,
          "max": 800,
          "target": 675
        },
        "questions": [],
        "word_budget": [
          67,
          88
        ],
        "groups": [],
        "paragraphs": {
          "min": 7,
          "max": 9
        },
        "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 reading demands."
      }
    ],
    "skill_version": "2.6.0",
    "previous_content": [],
    "assessment_contract": {
      "scoring_units": 10,
      "difficulty_quota": {
        "A1": 2,
        "A2": 1,
        "B1": 1,
        "B2": 2,
        "C1": 2,
        "C2": 2
      },
      "selected_units": {
        "min": 5,
        "max": 9
      },
      "required_competency_groups": [
        [
          "R04"
        ],
        [
          "R05"
        ],
        [
          "R07"
        ],
        [
          "R08"
        ],
        [
          "R09"
        ]
      ],
      "competencies": {
        "R02": {
          "operation": "Locate or paraphrase information expressly stated in the passage.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "MATCHING_FEATURES"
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
        "R08": {
          "operation": "Explain the relationship between a claim, reason, and evidence using the text.",
          "families": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R05": {
          "operation": "Identify the function, order, or relationship of parts of the discourse.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R07": {
          "operation": "Identify the author's position or communicative intent from textual evidence.",
          "families": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_FEATURES"
          ]
        },
        "R04": {
          "operation": "Derive a warranted implication from textual clues.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS",
            "MATCHING_FEATURES"
          ]
        },
        "R09": {
          "operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
          "families": [
            "MULTIPLE_CHOICE"
          ]
        },
        "R03": {
          "operation": "Use surrounding language to determine the intended sense of a word or phrase.",
          "families": [
            "MULTIPLE_CHOICE",
            "VOCABULARY_IN_CONTEXT"
          ]
        }
      },
      "family_caps": {
        "SHORT_ANSWER": 4,
        "SENTENCE_COMPLETION": 4,
        "REFERENCE_IDENTIFICATION": 4,
        "MULTIPLE_CHOICE": 3,
        "TRUE_FALSE_NOT_GIVEN": 4,
        "YES_NO_NOT_GIVEN": 4,
        "MATCHING_SENTENCE_ENDINGS": 4,
        "MATCHING_FEATURES": 4,
        "VOCABULARY_IN_CONTEXT": 4
      },
      "minimum_families": 3,
      "extractive_units": {
        "min": 1,
        "max": 3
      },
      "extractive_word_limits": {
        "SHORT_ANSWER": 4,
        "SENTENCE_COMPLETION": 4
      }
    },
    "passage_plan": {
      "level": "C1",
      "target_words": 675,
      "paragraphs": [
        {
          "ref": "a",
          "objective": "Introduce the subject through a specific situation",
          "advisory_words": 85
        },
        {
          "ref": "b",
          "objective": "Explain the relevant background",
          "advisory_words": 85
        },
        {
          "ref": "c",
          "objective": "Explain how the central process works",
          "advisory_words": 85
        },
        {
          "ref": "d",
          "objective": "Make that explanation concrete with an example",
          "advisory_words": 84
        },
        {
          "ref": "e",
          "objective": "Compare another case or perspective",
          "advisory_words": 84
        },
        {
          "ref": "f",
          "objective": "Explain a constraint, exception or complication",
          "advisory_words": 84
        },
        {
          "ref": "g",
          "objective": "Connect earlier details to an implication",
          "advisory_words": 84
        },
        {
          "ref": "h",
          "objective": "Explain the wider significance using the details already developed",
          "advisory_words": 84
        }
      ],
      "assessment_contract": {
        "scoring_units": 10,
        "difficulty_quota": {
          "A1": 2,
          "A2": 1,
          "B1": 1,
          "B2": 2,
          "C1": 2,
          "C2": 2
        },
        "selected_units": {
          "min": 5,
          "max": 9
        },
        "required_competency_groups": [
          [
            "R04"
          ],
          [
            "R05"
          ],
          [
            "R07"
          ],
          [
            "R08"
          ],
          [
            "R09"
          ]
        ],
        "competencies": {
          "R02": {
            "operation": "Locate or paraphrase information expressly stated in the passage.",
            "families": [
              "SHORT_ANSWER",
              "SENTENCE_COMPLETION",
              "MULTIPLE_CHOICE",
              "TRUE_FALSE_NOT_GIVEN",
              "MATCHING_FEATURES"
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
          "R08": {
            "operation": "Explain the relationship between a claim, reason, and evidence using the text.",
            "families": [
              "MULTIPLE_CHOICE",
              "TRUE_FALSE_NOT_GIVEN",
              "YES_NO_NOT_GIVEN",
              "MATCHING_SENTENCE_ENDINGS"
            ]
          },
          "R05": {
            "operation": "Identify the function, order, or relationship of parts of the discourse.",
            "families": [
              "MULTIPLE_CHOICE",
              "MATCHING_SENTENCE_ENDINGS"
            ]
          },
          "R07": {
            "operation": "Identify the author's position or communicative intent from textual evidence.",
            "families": [
              "MULTIPLE_CHOICE",
              "TRUE_FALSE_NOT_GIVEN",
              "YES_NO_NOT_GIVEN",
              "MATCHING_FEATURES"
            ]
          },
          "R04": {
            "operation": "Derive a warranted implication from textual clues.",
            "families": [
              "MULTIPLE_CHOICE",
              "MATCHING_SENTENCE_ENDINGS",
              "MATCHING_FEATURES"
            ]
          },
          "R09": {
            "operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
            "families": [
              "MULTIPLE_CHOICE"
            ]
          },
          "R03": {
            "operation": "Use surrounding language to determine the intended sense of a word or phrase.",
            "families": [
              "MULTIPLE_CHOICE",
              "VOCABULARY_IN_CONTEXT"
            ]
          }
        },
        "family_caps": {
          "SHORT_ANSWER": 4,
          "SENTENCE_COMPLETION": 4,
          "REFERENCE_IDENTIFICATION": 4,
          "MULTIPLE_CHOICE": 3,
          "TRUE_FALSE_NOT_GIVEN": 4,
          "YES_NO_NOT_GIVEN": 4,
          "MATCHING_SENTENCE_ENDINGS": 4,
          "MATCHING_FEATURES": 4,
          "VOCABULARY_IN_CONTEXT": 4
        },
        "minimum_families": 3,
        "extractive_units": {
          "min": 1,
          "max": 3
        },
        "extractive_word_limits": {
          "SHORT_ANSWER": 4,
          "SENTENCE_COMPLETION": 4
        }
      }
    },
    "segment": "passage",
    "_http_reserve": 4
  }
}
```

### 2026-12-29 14:57:19 +0330 · passage · wire-body

[Event 6](events/000006-20261229-145719+0330-passage-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229192710-b3493c1c-b3da-4cf3-abb3-55687782dfb4\",\"object\":\"chat.completion\",\"created\":1798543640,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"passages\\\":{\\\"passage-a\\\":{\\\"slot\\\":\\\"passage-a\\\",\\\"title\\\":\\\"The Weight of What We Carry\\\",\\\"paragraphs\\\":[{\\\"ref\\\":\\\"a\\\",\\\"text\\\":\\\"Every year the town holds a memorial walk. People gather at the old bridge and walk to the hill. Last spring, an elderly woman named Marta placed a white stone on the wall. She had carried it from her village. She said nothing, but others watched her hands.\\\"},{\\\"ref\\\":\\\"b\\\",\\\"text\\\":\\\"Marta is not unusual. Across many places, ordinary people keep objects from events they did not experience directly. A stone, a spoon, a photograph without a name. These are not official records. They are small, personal signs that something important happened, even far away. Historians sometimes call this collective memory: the shared sense that a past belongs to a group, whether or not each member was there.\\\"},{\\\"ref\\\":\\\"c\\\",\\\"text\\\":\\\"The process works through repetition and place. A ritual returns each year at the same spot. A story gets told until it no longer needs a full telling. Children learn it before they learn why it matters. In this way memory moves from one person to another, not as data but as a habit of attention. It is sustained less by accuracy than by the willingness to gather.\\\"},{\\\"ref\\\":\\\"d\\\",\\\"text\\\":\\\"Consider a school that keeps a cracked bell in its hallway. The bell came from an earlier building destroyed by fire. No one alive heard it ring. Yet each morning a student touches it once before class. The gesture is not a fact about the fire. It is a small promise that the fire will not be forgotten. The bell stands in for experience, and the touching makes the meaning real again.\\\"},{\\\"ref\\\":\\\"e\\\",\\\"text\\\":\\\"Some argue that such gestures are fragile and easily manipulated. They point out that what a group remembers is often what it chooses to display. Others respond that choice is not the same as invention. A family may keep a photograph for reasons that fade, but the photograph still records a real face. The question is not whether memory is selective, but whether selection has a purpose beyond comfort. If the purpose is only to feel good, the memory may become decoration. If the purpose is to warn, it may keep working.\\\"},{\\\"ref\\\":\\\"f\\\",\\\"text\\\":\\\"There is a limit, however, to what anyone can transmit. A grandparent may describe a river crossing in careful detail, yet the grandchild will feel a different weather. The words travel; the fear does not. This does not make the memory false. It makes it partial. Much of collective memory is partial by necessity. The gap is not a failure. It is the space where the next person must decide what to do with the inherited sign.\\\"},{\\\"ref\\\":\\\"g\\\",\\\"text\\\":\\\"Marta's stone, then, is not a statement about the past. It is an invitation to look at the wall. The wall holds many stones from many hands. Some were placed in grief, some in curiosity, some because a friend asked. The bridge and the hill remain the same, but the meaning shifts each year as different people walk the same route. That shift is not a loss of memory. It is memory continuing to live.\\\"},{\\\"ref\\\":\\\"h\\\",\\\"text\\\":\\\"Perhaps this is why collective memory resists easy summary. It is not a record kept in one place. It is a practice kept in many places at once, by people who agree to carry what they cannot fully know. The practice succeeds not when everyone remembers the same facts, but when enough people keep the sign visible. The stone on the wall is small. Its weight is not in the stone. It is in the hand that agrees to place it there.\\\"}]}}}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":2202,\"completion_tokens\":751,\"total_tokens\":2953,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.00078},\"service_tier\":\"default\"}"
}
```

### 2026-12-29 14:57:20 +0330 · passage · wire-response

[Event 7](events/000007-20261229-145720+0330-passage-wire-response.json)

```
{"passages":{"passage-a":{"slot":"passage-a","title":"The Weight of What We Carry","paragraphs":[{"ref":"a","text":"Every year the town holds a memorial walk. People gather at the old bridge and walk to the hill. Last spring, an elderly woman named Marta placed a white stone on the wall. She had carried it from her village. She said nothing, but others watched her hands."},{"ref":"b","text":"Marta is not unusual. Across many places, ordinary people keep objects from events they did not experience directly. A stone, a spoon, a photograph without a name. These are not official records. They are small, personal signs that something important happened, even far away. Historians sometimes call this collective memory: the shared sense that a past belongs to a group, whether or not each member was there."},{"ref":"c","text":"The process works through repetition and place. A ritual returns each year at the same spot. A story gets told until it no longer needs a full telling. Children learn it before they learn why it matters. In this way memory moves from one person to another, not as data but as a habit of attention. It is sustained less by accuracy than by the willingness to gather."},{"ref":"d","text":"Consider a school that keeps a cracked bell in its hallway. The bell came from an earlier building destroyed by fire. No one alive heard it ring. Yet each morning a student touches it once before class. The gesture is not a fact about the fire. It is a small promise that the fire will not be forgotten. The bell stands in for experience, and the touching makes the meaning real again."},{"ref":"e","text":"Some argue that such gestures are fragile and easily manipulated. They point out that what a group remembers is often what it chooses to display. Others respond that choice is not the same as invention. A family may keep a photograph for reasons that fade, but the photograph still records a real face. The question is not whether memory is selective, but whether selection has a purpose beyond comfort. If the purpose is only to feel good, the memory may become decoration. If the purpose is to warn, it may keep working."},{"ref":"f","text":"There is a limit, however, to what anyone can transmit. A grandparent may describe a river crossing in careful detail, yet the grandchild will feel a different weather. The words travel; the fear does not. This does not make the memory false. It makes it partial. Much of collective memory is partial by necessity. The gap is not a failure. It is the space where the next person must decide what to do with the inherited sign."},{"ref":"g","text":"Marta's stone, then, is not a statement about the past. It is an invitation to look at the wall. The wall holds many stones from many hands. Some were placed in grief, some in curiosity, some because a friend asked. The bridge and the hill remain the same, but the meaning shifts each year as different people walk the same route. That shift is not a loss of memory. It is memory continuing to live."},{"ref":"h","text":"Perhaps this is why collective memory resists easy summary. It is not a record kept in one place. It is a practice kept in many places at once, by people who agree to carry what they cannot fully know. The practice succeeds not when everyone remembers the same facts, but when enough people keep the sign visible. The stone on the wall is small. Its weight is not in the stone. It is in the hand that agrees to place it there."}]}}}
```

### 2026-12-29 14:57:20 +0330 · passage · decoded-response

[Event 9](events/000009-20261229-145720+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "The Weight of What We Carry",
      "paragraphs": [
        {
          "ref": "a",
          "text": "Every year the town holds a memorial walk. People gather at the old bridge and walk to the hill. Last spring, an elderly woman named Marta placed a white stone on the wall. She had carried it from her village. She said nothing, but others watched her hands."
        },
        {
          "ref": "b",
          "text": "Marta is not unusual. Across many places, ordinary people keep objects from events they did not experience directly. A stone, a spoon, a photograph without a name. These are not official records. They are small, personal signs that something important happened, even far away. Historians sometimes call this collective memory: the shared sense that a past belongs to a group, whether or not each member was there."
        },
        {
          "ref": "c",
          "text": "The process works through repetition and place. A ritual returns each year at the same spot. A story gets told until it no longer needs a full telling. Children learn it before they learn why it matters. In this way memory moves from one person to another, not as data but as a habit of attention. It is sustained less by accuracy than by the willingness to gather."
        },
        {
          "ref": "d",
          "text": "Consider a school that keeps a cracked bell in its hallway. The bell came from an earlier building destroyed by fire. No one alive heard it ring. Yet each morning a student touches it once before class. The gesture is not a fact about the fire. It is a small promise that the fire will not be forgotten. The bell stands in for experience, and the touching makes the meaning real again."
        },
        {
          "ref": "e",
          "text": "Some argue that such gestures are fragile and easily manipulated. They point out that what a group remembers is often what it chooses to display. Others respond that choice is not the same as invention. A family may keep a photograph for reasons that fade, but the photograph still records a real face. The question is not whether memory is selective, but whether selection has a purpose beyond comfort. If the purpose is only to feel good, the memory may become decoration. If the purpose is to warn, it may keep working."
        },
        {
          "ref": "f",
          "text": "There is a limit, however, to what anyone can transmit. A grandparent may describe a river crossing in careful detail, yet the grandchild will feel a different weather. The words travel; the fear does not. This does not make the memory false. It makes it partial. Much of collective memory is partial by necessity. The gap is not a failure. It is the space where the next person must decide what to do with the inherited sign."
        },
        {
          "ref": "g",
          "text": "Marta's stone, then, is not a statement about the past. It is an invitation to look at the wall. The wall holds many stones from many hands. Some were placed in grief, some in curiosity, some because a friend asked. The bridge and the hill remain the same, but the meaning shifts each year as different people walk the same route. That shift is not a loss of memory. It is memory continuing to live."
        },
        {
          "ref": "h",
          "text": "Perhaps this is why collective memory resists easy summary. It is not a record kept in one place. It is a practice kept in many places at once, by people who agree to carry what they cannot fully know. The practice succeeds not when everyone remembers the same facts, but when enough people keep the sign visible. The stone on the wall is small. Its weight is not in the stone. It is in the hand that agrees to place it there."
        }
      ]
    }
  ]
}
```

### 2026-12-29 14:57:20 +0330 · passage · validated-response

[Event 10](events/000010-20261229-145720+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "The Weight of What We Carry",
      "paragraphs": [
        {
          "ref": "a",
          "text": "Every year the town holds a memorial walk. People gather at the old bridge and walk to the hill. Last spring, an elderly woman named Marta placed a white stone on the wall. She had carried it from her village. She said nothing, but others watched her hands."
        },
        {
          "ref": "b",
          "text": "Marta is not unusual. Across many places, ordinary people keep objects from events they did not experience directly. A stone, a spoon, a photograph without a name. These are not official records. They are small, personal signs that something important happened, even far away. Historians sometimes call this collective memory: the shared sense that a past belongs to a group, whether or not each member was there."
        },
        {
          "ref": "c",
          "text": "The process works through repetition and place. A ritual returns each year at the same spot. A story gets told until it no longer needs a full telling. Children learn it before they learn why it matters. In this way memory moves from one person to another, not as data but as a habit of attention. It is sustained less by accuracy than by the willingness to gather."
        },
        {
          "ref": "d",
          "text": "Consider a school that keeps a cracked bell in its hallway. The bell came from an earlier building destroyed by fire. No one alive heard it ring. Yet each morning a student touches it once before class. The gesture is not a fact about the fire. It is a small promise that the fire will not be forgotten. The bell stands in for experience, and the touching makes the meaning real again."
        },
        {
          "ref": "e",
          "text": "Some argue that such gestures are fragile and easily manipulated. They point out that what a group remembers is often what it chooses to display. Others respond that choice is not the same as invention. A family may keep a photograph for reasons that fade, but the photograph still records a real face. The question is not whether memory is selective, but whether selection has a purpose beyond comfort. If the purpose is only to feel good, the memory may become decoration. If the purpose is to warn, it may keep working."
        },
        {
          "ref": "f",
          "text": "There is a limit, however, to what anyone can transmit. A grandparent may describe a river crossing in careful detail, yet the grandchild will feel a different weather. The words travel; the fear does not. This does not make the memory false. It makes it partial. Much of collective memory is partial by necessity. The gap is not a failure. It is the space where the next person must decide what to do with the inherited sign."
        },
        {
          "ref": "g",
          "text": "Marta's stone, then, is not a statement about the past. It is an invitation to look at the wall. The wall holds many stones from many hands. Some were placed in grief, some in curiosity, some because a friend asked. The bridge and the hill remain the same, but the meaning shifts each year as different people walk the same route. That shift is not a loss of memory. It is memory continuing to live."
        },
        {
          "ref": "h",
          "text": "Perhaps this is why collective memory resists easy summary. It is not a record kept in one place. It is a practice kept in many places at once, by people who agree to carry what they cannot fully know. The practice succeeds not when everyone remembers the same facts, but when enough people keep the sign visible. The stone on the wall is small. Its weight is not in the stone. It is in the hand that agrees to place it there."
        }
      ]
    }
  ]
}
```

### 2026-12-29 14:57:20 +0330 · passage · passage-validation

[Event 12](events/000012-20261229-145720+0330-passage-passage-validation.json)

```
{
  "paragraph_words": [
    48,
    67,
    68,
    72,
    92,
    77,
    75,
    82
  ],
  "passage_words": 581,
  "paragraph_count": 8,
  "requirements": {
    "words": {
      "min": 600,
      "max": 800,
      "target": 675
    },
    "paragraphs": {
      "min": 7,
      "max": 9
    }
  }
}
```

### 2026-12-29 14:57:45 +0330 · passage · passage-validation

[Event 22](events/000022-20261229-145745+0330-passage-passage-validation.json)

```
{
  "paragraph_words": [
    170,
    67,
    68,
    72,
    92,
    77,
    75,
    82
  ],
  "passage_words": 703,
  "paragraph_count": 8,
  "requirements": {
    "words": {
      "min": 600,
      "max": 800,
      "target": 675
    },
    "paragraphs": {
      "min": 7,
      "max": 9
    }
  }
}
```

## Passage revisions

### 2026-12-29 14:57:20 +0330 · length_repair · operation-started

[Event 14](events/000014-20261229-145720+0330-length_repair-operation-started.json)

```
{
  "module_id": "d1bc0db9-5c79-4d27-82b0-907d1fc45ac3",
  "operation": "generate",
  "request": {
    "_candidate_id": "d1bc0db9-5c79-4d27-82b0-907d1fc45ac3",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "literary_sketch",
        "topic": "collective memory",
        "purpose": "leisure",
        "words": {
          "min": 600,
          "max": 800,
          "target": 675
        },
        "questions": [],
        "word_budget": [
          67,
          88
        ],
        "groups": [],
        "paragraphs": {
          "min": 7,
          "max": 9
        },
        "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 reading demands."
      }
    ],
    "skill_version": "2.6.0",
    "previous_content": [],
    "assessment_contract": {
      "scoring_units": 10,
      "difficulty_quota": {
        "A1": 2,
        "A2": 1,
        "B1": 1,
        "B2": 2,
        "C1": 2,
        "C2": 2
      },
      "selected_units": {
        "min": 5,
        "max": 9
      },
      "required_competency_groups": [
        [
          "R04"
        ],
        [
          "R05"
        ],
        [
          "R07"
        ],
        [
          "R08"
        ],
        [
          "R09"
        ]
      ],
      "competencies": {
        "R02": {
          "operation": "Locate or paraphrase information expressly stated in the passage.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "MATCHING_FEATURES"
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
        "R08": {
          "operation": "Explain the relationship between a claim, reason, and evidence using the text.",
          "families": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R05": {
          "operation": "Identify the function, order, or relationship of parts of the discourse.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R07": {
          "operation": "Identify the author's position or communicative intent from textual evidence.",
          "families": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_FEATURES"
          ]
        },
        "R04": {
          "operation": "Derive a warranted implication from textual clues.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS",
            "MATCHING_FEATURES"
          ]
        },
        "R09": {
          "operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
          "families": [
            "MULTIPLE_CHOICE"
          ]
        },
        "R03": {
          "operation": "Use surrounding language to determine the intended sense of a word or phrase.",
          "families": [
            "MULTIPLE_CHOICE",
            "VOCABULARY_IN_CONTEXT"
          ]
        }
      },
      "family_caps": {
        "SHORT_ANSWER": 4,
        "SENTENCE_COMPLETION": 4,
        "REFERENCE_IDENTIFICATION": 4,
        "MULTIPLE_CHOICE": 3,
        "TRUE_FALSE_NOT_GIVEN": 4,
        "YES_NO_NOT_GIVEN": 4,
        "MATCHING_SENTENCE_ENDINGS": 4,
        "MATCHING_FEATURES": 4,
        "VOCABULARY_IN_CONTEXT": 4
      },
      "minimum_families": 3,
      "extractive_units": {
        "min": 1,
        "max": 3
      },
      "extractive_word_limits": {
        "SHORT_ANSWER": 4,
        "SENTENCE_COMPLETION": 4
      }
    },
    "segment": "length_repair",
    "_http_reserve": 4,
    "previous_passages": [
      {
        "slot": "passage-a",
        "title": "The Weight of What We Carry",
        "paragraphs": [
          {
            "ref": "a",
            "text": "Every year the town holds a memorial walk. People gather at the old bridge and walk to the hill. Last spring, an elderly woman named Marta placed a white stone on the wall. She had carried it from her village. She said nothing, but others watched her hands."
          },
          {
            "ref": "b",
            "text": "Marta is not unusual. Across many places, ordinary people keep objects from events they did not experience directly. A stone, a spoon, a photograph without a name. These are not official records. They are small, personal signs that something important happened, even far away. Historians sometimes call this collective memory: the shared sense that a past belongs to a group, whether or not each member was there."
          },
          {
            "ref": "c",
            "text": "The process works through repetition and place. A ritual returns each year at the same spot. A story gets told until it no longer needs a full telling. Children learn it before they learn why it matters. In this way memory moves from one person to another, not as data but as a habit of attention. It is sustained less by accuracy than by the willingness to gather."
          },
          {
            "ref": "d",
            "text": "Consider a school that keeps a cracked bell in its hallway. The bell came from an earlier building destroyed by fire. No one alive heard it ring. Yet each morning a student touches it once before class. The gesture is not a fact about the fire. It is a small promise that the fire will not be forgotten. The bell stands in for experience, and the touching makes the meaning real again."
          },
          {
            "ref": "e",
            "text": "Some argue that such gestures are fragile and easily manipulated. They point out that what a group remembers is often what it chooses to display. Others respond that choice is not the same as invention. A family may keep a photograph for reasons that fade, but the photograph still records a real face. The question is not whether memory is selective, but whether selection has a purpose beyond comfort. If the purpose is only to feel good, the memory may become decoration. If the purpose is to warn, it may keep working."
          },
          {
            "ref": "f",
            "text": "There is a limit, however, to what anyone can transmit. A grandparent may describe a river crossing in careful detail, yet the grandchild will feel a different weather. The words travel; the fear does not. This does not make the memory false. It makes it partial. Much of collective memory is partial by necessity. The gap is not a failure. It is the space where the next person must decide what to do with the inherited sign."
          },
          {
            "ref": "g",
            "text": "Marta's stone, then, is not a statement about the past. It is an invitation to look at the wall. The wall holds many stones from many hands. Some were placed in grief, some in curiosity, some because a friend asked. The bridge and the hill remain the same, but the meaning shifts each year as different people walk the same route. That shift is not a loss of memory. It is memory continuing to live."
          },
          {
            "ref": "h",
            "text": "Perhaps this is why collective memory resists easy summary. It is not a record kept in one place. It is a practice kept in many places at once, by people who agree to carry what they cannot fully know. The practice succeeds not when everyone remembers the same facts, but when enough people keep the sign visible. The stone on the wall is small. Its weight is not in the stone. It is in the hand that agrees to place it there."
          }
        ]
      }
    ],
    "passage_repair": {
      "original_words": 581,
      "target_words": 610,
      "target_change": 29,
      "minimum_change": 19,
      "unchanged_words": 533,
      "paragraphs": [
        {
          "ref": "a",
          "objective": "Introduce the subject through a specific situation",
          "original_words": 48,
          "change": 29,
          "target_words": 77
        }
      ]
    },
    "defects": [
      {
        "stage": "passage_length_check",
        "code": "passage_length",
        "entity": "passage-a",
        "path": [
          "passages",
          0,
          "paragraphs"
        ],
        "observed": "581",
        "category": "structural",
        "severity": null,
        "expected": "600–800 prose words; aim for 675",
        "required_correction": "600–800 prose words; aim for 675",
        "immutable_fields": [
          "allocation"
        ],
        "available_identifiers": [],
        "passage_context": {
          "paragraphs": [],
          "sentence_ids": []
        },
        "recoverability": "repair_component"
      }
    ]
  }
}
```

### 2026-12-29 14:57:45 +0330 · length_repair · wire-body

[Event 15](events/000015-20261229-145745+0330-length_repair-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229192742-14d66c8a-1369-4abb-b5f2-9e3b12628890\",\"object\":\"chat.completion\",\"created\":1798543665,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"replacements\\\":[{\\\"ref\\\":\\\"a\\\",\\\"text\\\":\\\"Every year the town holds a memorial walk. People gather at the old bridge and walk slowly to the hill. Last spring, an elderly woman named Marta placed a smooth white stone on the low wall beside the path. She had carried it all the way from her village near the northern border. She said nothing at first, but a small group of neighbors watched her hands closely as she set the stone down and stepped back. Later, one of them saw the date painted faintly in red on the underside. No one asked her what it meant, yet everyone understood that the gesture was deliberate and private, and that the wall already held many similar stones from earlier years, each marking a loss that the town had agreed to keep close without fully explaining. After a few minutes of silence, Marta turned away from the wall and rejoined the walkers, and the line of people continued up the winding road toward the hill as if nothing unusual had occurred.\\\"}]}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":2222,\"completion_tokens\":202,\"total_tokens\":2424,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.000454},\"service_tier\":\"default\"}"
}
```

### 2026-12-29 14:57:45 +0330 · length_repair · wire-response

[Event 16](events/000016-20261229-145745+0330-length_repair-wire-response.json)

```
{"replacements":[{"ref":"a","text":"Every year the town holds a memorial walk. People gather at the old bridge and walk slowly to the hill. Last spring, an elderly woman named Marta placed a smooth white stone on the low wall beside the path. She had carried it all the way from her village near the northern border. She said nothing at first, but a small group of neighbors watched her hands closely as she set the stone down and stepped back. Later, one of them saw the date painted faintly in red on the underside. No one asked her what it meant, yet everyone understood that the gesture was deliberate and private, and that the wall already held many similar stones from earlier years, each marking a loss that the town had agreed to keep close without fully explaining. After a few minutes of silence, Marta turned away from the wall and rejoined the walkers, and the line of people continued up the winding road toward the hill as if nothing unusual had occurred."}]}
```

### 2026-12-29 14:57:45 +0330 · length_repair · decoded-response

[Event 18](events/000018-20261229-145745+0330-length_repair-decoded-response.json)

```
{
  "replacements": [
    {
      "ref": "a",
      "text": "Every year the town holds a memorial walk. People gather at the old bridge and walk slowly to the hill. Last spring, an elderly woman named Marta placed a smooth white stone on the low wall beside the path. She had carried it all the way from her village near the northern border. She said nothing at first, but a small group of neighbors watched her hands closely as she set the stone down and stepped back. Later, one of them saw the date painted faintly in red on the underside. No one asked her what it meant, yet everyone understood that the gesture was deliberate and private, and that the wall already held many similar stones from earlier years, each marking a loss that the town had agreed to keep close without fully explaining. After a few minutes of silence, Marta turned away from the wall and rejoined the walkers, and the line of people continued up the winding road toward the hill as if nothing unusual had occurred."
    }
  ]
}
```

### 2026-12-29 14:57:45 +0330 · length_repair · validated-response

[Event 19](events/000019-20261229-145745+0330-length_repair-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "The Weight of What We Carry",
      "paragraphs": [
        {
          "ref": "a",
          "text": "Every year the town holds a memorial walk. People gather at the old bridge and walk slowly to the hill. Last spring, an elderly woman named Marta placed a smooth white stone on the low wall beside the path. She had carried it all the way from her village near the northern border. She said nothing at first, but a small group of neighbors watched her hands closely as she set the stone down and stepped back. Later, one of them saw the date painted faintly in red on the underside. No one asked her what it meant, yet everyone understood that the gesture was deliberate and private, and that the wall already held many similar stones from earlier years, each marking a loss that the town had agreed to keep close without fully explaining. After a few minutes of silence, Marta turned away from the wall and rejoined the walkers, and the line of people continued up the winding road toward the hill as if nothing unusual had occurred."
        },
        {
          "ref": "b",
          "text": "Marta is not unusual. Across many places, ordinary people keep objects from events they did not experience directly. A stone, a spoon, a photograph without a name. These are not official records. They are small, personal signs that something important happened, even far away. Historians sometimes call this collective memory: the shared sense that a past belongs to a group, whether or not each member was there."
        },
        {
          "ref": "c",
          "text": "The process works through repetition and place. A ritual returns each year at the same spot. A story gets told until it no longer needs a full telling. Children learn it before they learn why it matters. In this way memory moves from one person to another, not as data but as a habit of attention. It is sustained less by accuracy than by the willingness to gather."
        },
        {
          "ref": "d",
          "text": "Consider a school that keeps a cracked bell in its hallway. The bell came from an earlier building destroyed by fire. No one alive heard it ring. Yet each morning a student touches it once before class. The gesture is not a fact about the fire. It is a small promise that the fire will not be forgotten. The bell stands in for experience, and the touching makes the meaning real again."
        },
        {
          "ref": "e",
          "text": "Some argue that such gestures are fragile and easily manipulated. They point out that what a group remembers is often what it chooses to display. Others respond that choice is not the same as invention. A family may keep a photograph for reasons that fade, but the photograph still records a real face. The question is not whether memory is selective, but whether selection has a purpose beyond comfort. If the purpose is only to feel good, the memory may become decoration. If the purpose is to warn, it may keep working."
        },
        {
          "ref": "f",
          "text": "There is a limit, however, to what anyone can transmit. A grandparent may describe a river crossing in careful detail, yet the grandchild will feel a different weather. The words travel; the fear does not. This does not make the memory false. It makes it partial. Much of collective memory is partial by necessity. The gap is not a failure. It is the space where the next person must decide what to do with the inherited sign."
        },
        {
          "ref": "g",
          "text": "Marta's stone, then, is not a statement about the past. It is an invitation to look at the wall. The wall holds many stones from many hands. Some were placed in grief, some in curiosity, some because a friend asked. The bridge and the hill remain the same, but the meaning shifts each year as different people walk the same route. That shift is not a loss of memory. It is memory continuing to live."
        },
        {
          "ref": "h",
          "text": "Perhaps this is why collective memory resists easy summary. It is not a record kept in one place. It is a practice kept in many places at once, by people who agree to carry what they cannot fully know. The practice succeeds not when everyone remembers the same facts, but when enough people keep the sign visible. The stone on the wall is small. Its weight is not in the stone. It is in the hand that agrees to place it there."
        }
      ]
    }
  ]
}
```

### 2026-12-29 14:57:45 +0330 · length_repair · passage-revision-result

[Event 20](events/000020-20261229-145745+0330-length_repair-passage-revision-result.json)

```
{
  "original_words": 581,
  "target_words": 610,
  "target_change": 29,
  "minimum_change": 19,
  "unchanged_words": 533,
  "paragraphs": [
    {
      "ref": "a",
      "objective": "Introduce the subject through a specific situation",
      "original_words": 48,
      "change": 29,
      "target_words": 77
    }
  ],
  "returned_refs": [
    "a"
  ],
  "repaired_words": 703,
  "outcome": "accepted",
  "http_attempts": 1,
  "logical_operations": 1
}
```

## Question generation

### 2026-12-29 14:57:46 +0330 · question_feasibility · operation-started

[Event 23](events/000023-20261229-145746+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "d1bc0db9-5c79-4d27-82b0-907d1fc45ac3",
  "operation": "generate",
  "request": {
    "passage_version": "e354d248016433122994df6773c1d1f1732bf17a3f57cd667fa369b97efaa10a",
    "title": "The Weight of What We Carry",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "Every year the town holds a memorial walk."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "People gather at the old bridge and walk slowly to the hill."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "Last spring, an elderly woman named Marta placed a smooth white stone on the low wall beside the path."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "She had carried it all the way from her village near the northern border."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "She said nothing at first, but a small group of neighbors watched her hands closely as she set the stone down and stepped back."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "text": "Later, one of them saw the date painted faintly in red on the underside."
      },
      {
        "id": "a7",
        "paragraph": "a",
        "text": "No one asked her what it meant, yet everyone understood that the gesture was deliberate and private, and that the wall already held many similar stones from earlier years, each marking a loss that the town had agreed to keep close without fully explaining."
      },
      {
        "id": "a8",
        "paragraph": "a",
        "text": "After a few minutes of silence, Marta turned away from the wall and rejoined the walkers, and the line of people continued up the winding road toward the hill as if nothing unusual had occurred."
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "Marta is not unusual."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "text": "Across many places, ordinary people keep objects from events they did not experience directly."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "text": "A stone, a spoon, a photograph without a name."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "text": "These are not official records."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "They are small, personal signs that something important happened, even far away."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "Historians sometimes call this collective memory: the shared sense that a past belongs to a group, whether or not each member was there."
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The process works through repetition and place."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "A ritual returns each year at the same spot."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "A story gets told until it no longer needs a full telling."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "Children learn it before they learn why it matters."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "In this way memory moves from one person to another, not as data but as a habit of attention."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "It is sustained less by accuracy than by the willingness to gather."
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "Consider a school that keeps a cracked bell in its hallway."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "The bell came from an earlier building destroyed by fire."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "No one alive heard it ring."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "Yet each morning a student touches it once before class."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "The gesture is not a fact about the fire."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "text": "It is a small promise that the fire will not be forgotten."
      },
      {
        "id": "d7",
        "paragraph": "d",
        "text": "The bell stands in for experience, and the touching makes the meaning real again."
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "Some argue that such gestures are fragile and easily manipulated."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "They point out that what a group remembers is often what it chooses to display."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "Others respond that choice is not the same as invention."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "A family may keep a photograph for reasons that fade, but the photograph still records a real face."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "The question is not whether memory is selective, but whether selection has a purpose beyond comfort."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "text": "If the purpose is only to feel good, the memory may become decoration."
      },
      {
        "id": "e7",
        "paragraph": "e",
        "text": "If the purpose is to warn, it may keep working."
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "There is a limit, however, to what anyone can transmit."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "A grandparent may describe a river crossing in careful detail, yet the grandchild will feel a different weather."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "The words travel; the fear does not."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "This does not make the memory false."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "It makes it partial."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "text": "Much of collective memory is partial by necessity."
      },
      {
        "id": "f7",
        "paragraph": "f",
        "text": "The gap is not a failure."
      },
      {
        "id": "f8",
        "paragraph": "f",
        "text": "It is the space where the next person must decide what to do with the inherited sign."
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "Marta's stone, then, is not a statement about the past."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "It is an invitation to look at the wall."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "The wall holds many stones from many hands."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "Some were placed in grief, some in curiosity, some because a friend asked."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "The bridge and the hill remain the same, but the meaning shifts each year as different people walk the same route."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "That shift is not a loss of memory."
      },
      {
        "id": "g7",
        "paragraph": "g",
        "text": "It is memory continuing to live."
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "Perhaps this is why collective memory resists easy summary."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "It is not a record kept in one place."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "It is a practice kept in many places at once, by people who agree to carry what they cannot fully know."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "The practice succeeds not when everyone remembers the same facts, but when enough people keep the sign visible."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "The stone on the wall is small."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "text": "Its weight is not in the stone."
      },
      {
        "id": "h7",
        "paragraph": "h",
        "text": "It is in the hand that agrees to place it there."
      }
    ],
    "assessment_contract": {
      "scoring_units": 10,
      "difficulty_quota": {
        "A1": 2,
        "A2": 1,
        "B1": 1,
        "B2": 2,
        "C1": 2,
        "C2": 2
      },
      "selected_units": {
        "min": 5,
        "max": 9
      },
      "required_competency_groups": [
        [
          "R04"
        ],
        [
          "R05"
        ],
        [
          "R07"
        ],
        [
          "R08"
        ],
        [
          "R09"
        ]
      ],
      "competencies": {
        "R02": {
          "operation": "Locate or paraphrase information expressly stated in the passage.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "MATCHING_FEATURES"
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
        "R08": {
          "operation": "Explain the relationship between a claim, reason, and evidence using the text.",
          "families": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R05": {
          "operation": "Identify the function, order, or relationship of parts of the discourse.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R07": {
          "operation": "Identify the author's position or communicative intent from textual evidence.",
          "families": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_FEATURES"
          ]
        },
        "R04": {
          "operation": "Derive a warranted implication from textual clues.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS",
            "MATCHING_FEATURES"
          ]
        },
        "R09": {
          "operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
          "families": [
            "MULTIPLE_CHOICE"
          ]
        },
        "R03": {
          "operation": "Use surrounding language to determine the intended sense of a word or phrase.",
          "families": [
            "MULTIPLE_CHOICE",
            "VOCABULARY_IN_CONTEXT"
          ]
        }
      },
      "family_caps": {
        "SHORT_ANSWER": 4,
        "SENTENCE_COMPLETION": 4,
        "REFERENCE_IDENTIFICATION": 4,
        "MULTIPLE_CHOICE": 3,
        "TRUE_FALSE_NOT_GIVEN": 4,
        "YES_NO_NOT_GIVEN": 4,
        "MATCHING_SENTENCE_ENDINGS": 4,
        "MATCHING_FEATURES": 4,
        "VOCABULARY_IN_CONTEXT": 4
      },
      "minimum_families": 3,
      "extractive_units": {
        "min": 1,
        "max": 3
      },
      "extractive_word_limits": {
        "SHORT_ANSWER": 4,
        "SENTENCE_COMPLETION": 4
      }
    },
    "_frozen_passages": [
      {
        "slot": "passage-a",
        "title": "The Weight of What We Carry",
        "paragraphs": [
          {
            "ref": "a",
            "text": "Every year the town holds a memorial walk. People gather at the old bridge and walk slowly to the hill. Last spring, an elderly woman named Marta placed a smooth white stone on the low wall beside the path. She had carried it all the way from her village near the northern border. She said nothing at first, but a small group of neighbors watched her hands closely as she set the stone down and stepped back. Later, one of them saw the date painted faintly in red on the underside. No one asked her what it meant, yet everyone understood that the gesture was deliberate and private, and that the wall already held many similar stones from earlier years, each marking a loss that the town had agreed to keep close without fully explaining. After a few minutes of silence, Marta turned away from the wall and rejoined the walkers, and the line of people continued up the winding road toward the hill as if nothing unusual had occurred."
          },
          {
            "ref": "b",
            "text": "Marta is not unusual. Across many places, ordinary people keep objects from events they did not experience directly. A stone, a spoon, a photograph without a name. These are not official records. They are small, personal signs that something important happened, even far away. Historians sometimes call this collective memory: the shared sense that a past belongs to a group, whether or not each member was there."
          },
          {
            "ref": "c",
            "text": "The process works through repetition and place. A ritual returns each year at the same spot. A story gets told until it no longer needs a full telling. Children learn it before they learn why it matters. In this way memory moves from one person to another, not as data but as a habit of attention. It is sustained less by accuracy than by the willingness to gather."
          },
          {
            "ref": "d",
            "text": "Consider a school that keeps a cracked bell in its hallway. The bell came from an earlier building destroyed by fire. No one alive heard it ring. Yet each morning a student touches it once before class. The gesture is not a fact about the fire. It is a small promise that the fire will not be forgotten. The bell stands in for experience, and the touching makes the meaning real again."
          },
          {
            "ref": "e",
            "text": "Some argue that such gestures are fragile and easily manipulated. They point out that what a group remembers is often what it chooses to display. Others respond that choice is not the same as invention. A family may keep a photograph for reasons that fade, but the photograph still records a real face. The question is not whether memory is selective, but whether selection has a purpose beyond comfort. If the purpose is only to feel good, the memory may become decoration. If the purpose is to warn, it may keep working."
          },
          {
            "ref": "f",
            "text": "There is a limit, however, to what anyone can transmit. A grandparent may describe a river crossing in careful detail, yet the grandchild will feel a different weather. The words travel; the fear does not. This does not make the memory false. It makes it partial. Much of collective memory is partial by necessity. The gap is not a failure. It is the space where the next person must decide what to do with the inherited sign."
          },
          {
            "ref": "g",
            "text": "Marta's stone, then, is not a statement about the past. It is an invitation to look at the wall. The wall holds many stones from many hands. Some were placed in grief, some in curiosity, some because a friend asked. The bridge and the hill remain the same, but the meaning shifts each year as different people walk the same route. That shift is not a loss of memory. It is memory continuing to live."
          },
          {
            "ref": "h",
            "text": "Perhaps this is why collective memory resists easy summary. It is not a record kept in one place. It is a practice kept in many places at once, by people who agree to carry what they cannot fully know. The practice succeeds not when everyone remembers the same facts, but when enough people keep the sign visible. The stone on the wall is small. Its weight is not in the stone. It is in the hand that agrees to place it there."
          }
        ]
      }
    ],
    "segment": "question_feasibility",
    "_http_reserve": 3
  }
}
```

### 2026-12-29 14:59:07 +0330 · question_feasibility · wire-body

[Event 24](events/000024-20261229-145907+0330-question_feasibility-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229192813-18ea7fb1-3cfe-4c5b-aa5a-9593b5c6d8ce\",\"object\":\"chat.completion\",\"created\":1798543747,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\n  \\\"passage_version\\\": \\\"e354d248016433122994df6773c1d1f1732bf17a3f57cd667fa369b97efaa10a\\\",\\n  \\\"opportunities\\\": [\\n    {\\n  \\\"id\\\": \\\"opp-001\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R04\\\",\\n  \\\"difficulty\\\": \\\"B1\\\",\\n  \\\"concept_key\\\": \\\"collective_memory_definition\\\",\\n  \\\"concept\\\": \\\"Definition of collective memory as shared sense of a past belonging to a group\\\",\\n  \\\"reasoning\\\": \\\"Requires matching a plain definition in b6 to an everyday example, inferring that Marta's stone is an instance without explicit statement.\\\",\\n  \\\"probe\\\": \\\"What is collective memory, according to the passage?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"b6\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"b1\\\", \\\"b2\\\", \\\"b6\\\"],\\n  \\\"context\\\": \\\"local\\\",\\n  \\\"answer\\\": \\\"the shared sense that a past belongs to a group, whether or not each member was there\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"b6\\\", \\\"start\\\": 26, \\\"end\\\": 112},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"a formal archive kept by historians\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"semantic_neighbour\\\",\\n  \\\"plausible_misreading\\\": \\\"Confuses collective memory with official records because historians are mentioned.\\\",\\n  \\\"elimination\\\": \\\"b4 says 'These are not official records.' and b6 defines it as a shared sense, not an archive.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"b4\\\", \\\"b6\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"the sum of all individual memories added together\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"unsupported_inference\\\",\\n  \\\"plausible_misreading\\\": \\\"Assumes collective memory is just aggregate personal memory, missing the group belonging aspect.\\\",\\n  \\\"elimination\\\": \\\"b6 stresses a shared sense that a past belongs to a group, not an aggregation.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"b6\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"a story that everyone tells in the same way\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"scope_distortion\\\",\\n  \\\"plausible_misreading\\\": \\\"Equates collective memory with uniform telling, but c3 says a story gets told until it no longer needs a full telling.\\\",\\n  \\\"elimination\\\": \\\"c3 indicates variation and abbreviation, not identical telling.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"c3\\\"]\\n}\\n  ],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"Direct definition in b6; answer can be extracted or paraphrased.\\\",\\n  \\\"ambiguity\\\": \\\"None serious; b6 is explicit.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-002\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R04\\\",\\n  \\\"difficulty\\\": \\\"B1\\\",\\n  \\\"concept_key\\\": \\\"collective_memory_basis\\\",\\n  \\\"concept\\\": \\\"Collective memory is sustained by willingness to gather rather than accuracy\\\",\\n  \\\"reasoning\\\": \\\"Infer the relative importance of gathering over factual precision from c6 within the explanation of repetition and place.\\\",\\n  \\\"probe\\\": \\\"According to paragraph c, what sustains collective memory?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"c6\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"c1\\\", \\\"c2\\\", \\\"c6\\\"],\\n  \\\"context\\\": \\\"local\\\",\\n  \\\"answer\\\": \\\"the willingness to gather\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"c6\\\", \\\"start\\\": 45, \\\"end\\\": 69},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"strict factual accuracy\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"reversed_causality\\\",\\n  \\\"plausible_misreading\\\": \\\"Assumes accuracy is the main support, but c6 says 'less by accuracy'.\\\",\\n  \\\"elimination\\\": \\\"c6 explicitly contrasts accuracy with willingness to gather.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"c6\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"official records and documents\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"semantic_neighbour\\\",\\n  \\\"plausible_misreading\\\": \\\"Links to 'Historians' in b6, but paragraph c is about ritual and story.\\\",\\n  \\\"elimination\\\": \\\"c1-c6 describe repetition, place, story, children learning, not documents.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"c1\\\", \\\"c2\\\", \\\"c3\\\", \\\"c4\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"individual memory carried alone\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"scope_distortion\\\",\\n  \\\"plausible_misreading\\\": \\\"Misses the group dimension; c5 says memory moves from one person to another.\\\",\\n  \\\"elimination\\\": \\\"c5 and c6 emphasize shared practice, not solitary recall.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"c5\\\", \\\"c6\\\"]\\n}\\n  ],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"c6 directly states the contrast; B1 inference from local paragraph.\\\",\\n  \\\"ambiguity\\\": \\\"Low; 'less by accuracy than by willingness to gather' is clear.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-003\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R04\\\",\\n  \\\"difficulty\\\": \\\"B2\\\",\\n  \\\"concept_key\\\": \\\"bell_function\\\",\\n  \\\"concept\\\": \\\"The bell and touching gesture function as a promise not to forget, not as a factual record\\\",\\n  \\\"reasoning\\\": \\\"Relate the example of the bell to its stated function, distinguishing factual record from symbolic promise.\\\",\\n  \\\"probe\\\": \\\"What is the purpose of touching the cracked bell each morning?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"d5\\\", \\\"d6\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"d1\\\", \\\"d2\\\", \\\"d3\\\", \\\"d4\\\", \\\"d5\\\", \\\"d6\\\", \\\"d7\\\"],\\n  \\\"context\\\": \\\"local\\\",\\n  \\\"answer\\\": \\\"a small promise that the fire will not be forgotten\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"d6\\\", \\\"start\\\": 7, \\\"end\\\": 58},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"to record the exact facts of the fire\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"contextual_misinterpretation\\\",\\n  \\\"plausible_misreading\\\": \\\"Treats the gesture as a factual record, but d5 says it is not a fact about the fire.\\\",\\n  \\\"elimination\\\": \\\"d5 explicitly denies it is a fact about the fire.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"d5\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"to remember the sound of the bell\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"nearby_detail\\\",\\n  \\\"plausible_misreading\\\": \\\"Picks up on 'bell' and 'ring' in d3, but d3 says no one alive heard it ring.\\\",\\n  \\\"elimination\\\": \\\"d3 states no one alive heard it ring, so sound is not the point.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"d3\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"to honor the earlier building's architecture\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"unsupported_inference\\\",\\n  \\\"plausible_misreading\\\": \\\"Assumes the bell's value is architectural, but d6 focuses on not forgetting the fire.\\\",\\n  \\\"elimination\\\": \\\"No architectural benefit is mentioned; d6 gives the promise as purpose.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"d6\\\"]\\n}\\n  ],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"d5 and d6 provide direct support.\\\",\\n  \\\"ambiguity\\\": \\\"None; d5 and d6 are explicit.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-004\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R08\\\",\\n  \\\"difficulty\\\": \\\"B2\\\",\\n  \\\"concept_key\\\": \\\"memory_selectivity_debate\\\",\\n  \\\"concept\\\": \\\"The relationship between claims that memory is selective/manipulated and the response that choice is not invention\\\",\\n  \\\"reasoning\\\": \\\"Identify the argumentative structure: e1-e2 present a criticism, e3-e5 a response, requiring integration of claim and counter-claim.\\\",\\n  \\\"probe\\\": \\\"What is the function of the photograph example in paragraph e?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"e3\\\", \\\"e4\\\", \\\"e5\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"e1\\\", \\\"e2\\\", \\\"e3\\\", \\\"e4\\\", \\\"e5\\\", \\\"e6\\\", \\\"e7\\\"],\\n  \\\"context\\\": \\\"cross_paragraph\\\",\\n  \\\"answer\\\": \\\"It illustrates that selection is not invention, because the photograph still records a real face.\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"e4\\\", \\\"start\\\": 0, \\\"end\\\": 94},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"It proves that memory is always accurate.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"scope_distortion\\\",\\n  \\\"plausible_misreading\\\": \\\"Overstates the claim; e4 only says the photograph records a real face, not full accuracy.\\\",\\n  \\\"elimination\\\": \\\"e4 limits to a real face; e6 and e7 show purposes can vary.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"e4\\\", \\\"e5\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"It shows that families manipulate memory for comfort.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"incorrect_attribution\\\",\\n  \\\"plausible_misreading\\\": \\\"Attributes manipulation to the family example, but e4 is used by the 'Others respond' side to defend choice.\\\",\\n  \\\"elimination\\\": \\\"e3 signals a response to the manipulation claim; e4 supports that choice is not invention.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"e3\\\", \\\"e4\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"It introduces a new argument about official records.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"contextual_misinterpretation\\\",\\n  \\\"plausible_misreading\\\": \\\"Sees 'photograph' and links to records, but paragraph e is about selection vs. invention.\\\",\\n  \\\"elimination\\\": \\\"b4 discusses records, but e4 is about a private family photograph.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"e4\\\"]\\n}\\n  ],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"The argumentative move is clear from e3 'Others respond' and e4.\\\",\\n  \\\"ambiguity\\\": \\\"Low; 'choice is not the same as invention' anchors the function.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-005\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R08\\\",\\n  \\\"difficulty\\\": \\\"B2\\\",\\n  \\\"concept_key\\\": \\\"purpose_of_selection\\\",\\n  \\\"concept\\\": \\\"The criterion for evaluating memory is whether selection has a purpose beyond comfort\\\",\\n  \\\"reasoning\\\": \\\"Relate e5's question to e6-e7's distinction between decoration and warning, requiring claim-reason mapping.\\\",\\n  \\\"probe\\\": \\\"According to paragraph e, when may a memory 'keep working'?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"e5\\\", \\\"e6\\\", \\\"e7\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"e5\\\", \\\"e6\\\", \\\"e7\\\"],\\n  \\\"context\\\": \\\"local\\\",\\n  \\\"answer\\\": \\\"when its purpose is to warn\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"e7\\\", \\\"start\\\": 23, \\\"end\\\": 42},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"when its purpose is only to feel good\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"reversed_causality\\\",\\n  \\\"plausible_misreading\\\": \\\"Confuses the condition; e6 says if only to feel good it may become decoration.\\\",\\n  \\\"elimination\\\": \\\"e6 gives the negative case; e7 gives the positive.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"e6\\\", \\\"e7\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"when it is free of any purpose\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"scope_distortion\\\",\\n  \\\"plausible_misreading\\\": \\\"Ignores e5's requirement of a purpose beyond comfort.\\\",\\n  \\\"elimination\\\": \\\"e5 asks whether selection has a purpose beyond comfort; e7 specifies a warning purpose.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"e5\\\", \\\"e7\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"when everyone remembers the same facts\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"contextual_misinterpretation\\\",\\n  \\\"plausible_misreading\\\": \\\"Borrows h4's criterion, but paragraph e is about purpose, not uniform facts.\\\",\\n  \\\"elimination\\\": \\\"h4 is a later paragraph; e7 ties working to warning purpose.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"h4\\\", \\\"e7\\\"]\\n}\\n  ],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"e6 and e7 directly state the two cases.\\\",\\n  \\\"ambiguity\\\": \\\"None; e7 explicitly says 'If the purpose is to warn, it may keep working.'\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-006\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R04\\\",\\n  \\\"difficulty\\\": \\\"C1\\\",\\n  \\\"concept_key\\\": \\\"transmission_limit\\\",\\n  \\\"concept\\\": \\\"What can be transmitted is partial and the gap is not a failure but space for decision\\\",\\n  \\\"reasoning\\\": \\\"Interpret f2-f8 to draw the nuanced implication that partial memory is productive, not defective.\\\",\\n  \\\"probe\\\": \\\"What does the passage suggest about the gap between a grandparent's account and a grandchild's feeling?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"f2\\\", \\\"f3\\\", \\\"f4\\\", \\\"f5\\\", \\\"f6\\\", \\\"f7\\\", \\\"f8\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"f1\\\", \\\"f2\\\", \\\"f3\\\", \\\"f4\\\", \\\"f5\\\", \\\"f6\\\", \\\"f7\\\", \\\"f8\\\"],\\n  \\\"context\\\": \\\"local\\\",\\n  \\\"answer\\\": \\\"It is not a failure but the space where the next person must decide what to do with the inherited sign.\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"f8\\\", \\\"start\\\": 0, \\\"end\\\": 93},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"It means the memory is false and should be discarded.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"reversed_causality\\\",\\n  \\\"plausible_misreading\\\": \\\"Takes 'partial' as 'false', but f4 says it does not make the memory false.\\\",\\n  \\\"elimination\\\": \\\"f4 explicitly denies falsity; f5 says partial.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"f4\\\", \\\"f5\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"It is a failure of communication that should be corrected.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"contextual_misinterpretation\\\",\\n  \\\"plausible_misreading\\\": \\\"Assumes gaps are failures, but f7 says 'The gap is not a failure.'\\\",\\n  \\\"elimination\\\": \\\"f7 rejects the failure reading; f8 recasts it as space for decision.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"f7\\\", \\\"f8\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"It proves that grandchildren cannot learn from grandparents.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"scope_distortion\\\",\\n  \\\"plausible_misreading\\\": \\\"Overgeneralizes from 'different weather' to inability to learn.\\\",\\n  \\\"elimination\\\": \\\"f2 and f3 show words travel; only fear does not. Learning is not denied.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"f2\\\", \\\"f3\\\"]\\n}\\n  ],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"f4-f8 provide explicit statements about partiality and gap.\\\",\\n  \\\"ambiguity\\\": \\\"Low; f7 and f8 clarify the stance.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-007\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R07\\\",\\n  \\\"difficulty\\\": \\\"C1\\\",\\n  \\\"concept_key\\\": \\\"marta_stone_invitation\\\",\\n  \\\"concept\\\": \\\"Marta's stone is an invitation to look at the wall, not a statement about the past\\\",\\n  \\\"reasoning\\\": \\\"Infer communicative intent from g1-g2 and the surrounding description of varied stones.\\\",\\n  \\\"probe\\\": \\\"What does the passage say Marta's stone is?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"g1\\\", \\\"g2\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"g1\\\", \\\"g2\\\", \\\"g3\\\", \\\"g4\\\", \\\"g5\\\"],\\n  \\\"context\\\": \\\"cross_paragraph\\\",\\n  \\\"answer\\\": \\\"an invitation to look at the wall\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"g2\\\", \\\"start\\\": 7, \\\"end\\\": 40},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"a statement about the past\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"reversed_causality\\\",\\n  \\\"plausible_misreading\\\": \\\"Ignores the negation in g1.\\\",\\n  \\\"elimination\\\": \\\"g1 explicitly says it is not a statement about the past.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"g1\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"a record of Marta's village history\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"nearby_detail\\\",\\n  \\\"plausible_misreading\\\": \\\"Links to a4 about village, but g2 defines it as invitation.\\\",\\n  \\\"elimination\\\": \\\"The village origin is biographical; g1-g2 give the symbolic function.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"a4\\\", \\\"g2\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"a demand for others to explain their losses\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"unsupported_inference\\\",\\n  \\\"plausible_misreading\\\": \\\"Reads 'invitation' as pressure, but a7 says no one asked and the gesture was private.\\\",\\n  \\\"elimination\\\": \\\"a7 and g4 show varied, optional participation, not demand.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"a7\\\", \\\"g4\\\"]\\n}\\n  ],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"g1 and g2 directly state the interpretation.\\\",\\n  \\\"ambiguity\\\": \\\"None; g1-g2 are explicit.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-008\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R09\\\",\\n  \\\"difficulty\\\": \\\"C2\\\",\\n  \\\"concept_key\\\": \\\"collective_memory_practice_vs_record\\\",\\n  \\\"concept\\\": \\\"Collective memory resists summary because it is a practice kept in many places, not a record, and succeeds when enough people keep the sign visible\\\",\\n  \\\"reasoning\\\": \\\"Integrate b6 definition, c5 habit of attention, f8 partiality as space, and h1-h4 practice/visibility. The relationship changes interpretation: memory is not a fact set but an ongoing practice dependent on participation.\\\",\\n  \\\"probe\\\": \\\"Why does collective memory resist easy summary, according to the passage as a whole?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"h1\\\", \\\"h2\\\", \\\"h3\\\", \\\"h4\\\", \\\"c5\\\", \\\"f8\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"b6\\\", \\\"c5\\\", \\\"f8\\\", \\\"h1\\\", \\\"h2\\\", \\\"h3\\\", \\\"h4\\\"],\\n  \\\"context\\\": \\\"complete\\\",\\n  \\\"answer\\\": \\\"Because it is not a record kept in one place but a practice kept in many places, and it succeeds not when everyone remembers the same facts but when enough people keep the sign visible.\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"h3\\\", \\\"start\\\": 0, \\\"end\\\": 108},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"Because it is kept in a single official archive that is hard to access.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"reversed_causality\\\",\\n  \\\"plausible_misreading\\\": \\\"Contradicts h2 'not a record kept in one place'.\\\",\\n  \\\"elimination\\\": \\\"h2 directly denies single place; h3 says many places.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"h2\\\", \\\"h3\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"Because it depends on exact factual recall by all members.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"scope_distortion\\\",\\n  \\\"plausible_misreading\\\": \\\"Confuses with h4, which says success is not about same facts.\\\",\\n  \\\"elimination\\\": \\\"h4 explicitly rejects uniform factual recall as the criterion.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"h4\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"Because it is too emotionally painful to summarize.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"unsupported_inference\\\",\\n  \\\"plausible_misreading\\\": \\\"Reads 'weight' and 'grief' as the obstacle, but h3 gives practice-in-many-places as reason.\\\",\\n  \\\"elimination\\\": \\\"No sentence says pain prevents summary; h1-h3 locate difficulty in its distributed, practical nature.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"h1\\\", \\\"h2\\\", \\\"h3\\\"]\\n}\\n  ],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"Multiple separated parts (b6, c5, f8, h1-h4) converge; C2 requires integration.\\\",\\n  \\\"ambiguity\\\": \\\"Moderate: several paragraphs contribute, but h2-h4 and h1 provide the core summary. Distractors use partial truths from adjacent ideas.\\\",\\n  \\\"note\\\": \\\"Ensure answer combines practice-in-many-places and visibility criteria from separate paragraphs to meet R09.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-009\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R03\\\",\\n  \\\"difficulty\\\": \\\"A2\\\",\\n  \\\"concept_key\\\": \\\"screen_gap\\\",\\n  \\\"concept\\\": \\\"screen gap\\\",\\n  \\\"reasoning\\\": \\\"Placeholder removed.\\\",\\n  \\\"probe\\\": \\\"Placeholder removed.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"a7\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"a7\\\"],\\n  \\\"context\\\": \\\"local\\\",\\n  \\\"answer\\\": \\\"Placeholder removed.\\\",\\n  \\\"answer_span\\\": null,\\n  \\\"distractors\\\": [],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"Placeholder removed.\\\",\\n  \\\"ambiguity\\\": \\\"Placeholder removed.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-010\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R05\\\",\\n  \\\"difficulty\\\": \\\"B2\\\",\\n  \\\"concept_key\\\": \\\"paragraph_function_d\\\",\\n  \\\"concept\\\": \\\"Paragraph d provides a concrete example of a sign standing in for experience\\\",\\n  \\\"reasoning\\\": \\\"Identify the function of the school bell example within the passage's explanation of collective memory.\\\",\\n  \\\"probe\\\": \\\"What is the main purpose of paragraph d?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"d1\\\", \\\"d2\\\", \\\"d3\\\", \\\"d4\\\", \\\"d5\\\", \\\"d6\\\", \\\"d7\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"c1\\\", \\\"c2\\\", \\\"c3\\\", \\\"c4\\\", \\\"c5\\\", \\\"c6\\\", \\\"d1\\\", \\\"d2\\\", \\\"d3\\\", \\\"d4\\\", \\\"d5\\\", \\\"d6\\\", \\\"d7\\\"],\\n  \\\"context\\\": \\\"cross_paragraph\\\",\\n  \\\"answer\\\": \\\"To illustrate how an object can stand in for experience and be made real through ritual gesture\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"d7\\\", \\\"start\\\": 0, \\\"end\\\": 84},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"To argue that schools should preserve old buildings\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"unsupported_inference\\\",\\n  \\\"plausible_misreading\\\": \\\"Reads a policy recommendation from 'came from an earlier building destroyed by fire'.\\\",\\n  \\\"elimination\\\": \\\"d1-d7 are illustrative; no recommendation about school policy is made.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"d1\\\", \\\"d2\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"To show that bells are more important than photographs\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"nearby_detail\\\",\\n  \\\"plausible_misreading\\\": \\\"Compares two objects mentioned in different paragraphs.\\\",\\n  \\\"elimination\\\": \\\"No comparison of importance is made; b3 and d1 are both examples.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"b3\\\", \\\"d1\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"To prove that collective memory requires official records\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"contextual_misinterpretation\\\",\\n  \\\"plausible_misreading\\\": \\\"Links to 'official records' from b4, but paragraph d is about a non-official sign.\\\",\\n  \\\"elimination\\\": \\\"b4 says 'These are not official records'; d7 says the bell 'stands in for experience'.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"b4\\\", \\\"d7\\\"]\\n}\\n  ],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"Paragraph function is signaled by 'Consider' and the concluding d7.\\\",\\n  \\\"ambiguity\\\": \\\"Low; d7 gives the paragraph's summary claim.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-011\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R01\\\",\\n  \\\"difficulty\\\": \\\"C1\\\",\\n  \\\"concept_key\\\": \\\"main_message_collective_memory\\\",\\n  \\\"concept\\\": \\\"Collective memory is a living, participatory practice rather than a fixed record\\\",\\n  \\\"reasoning\\\": \\\"Requires synthesizing the definition, examples, debate, limits, and conclusion into a single main message.\\\",\\n  \\\"probe\\\": \\\"Which statement best summarizes the passage's main message?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"h1\\\", \\\"h2\\\", \\\"h3\\\", \\\"h4\\\", \\\"g6\\\", \\\"g7\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"b6\\\", \\\"c5\\\", \\\"c6\\\", \\\"g1\\\", \\\"g2\\\", \\\"g5\\\", \\\"g6\\\", \\\"g7\\\", \\\"h1\\\", \\\"h2\\\", \\\"h3\\\", \\\"h4\\\"],\\n  \\\"context\\\": \\\"complete\\\",\\n  \\\"answer\\\": \\\"Collective memory endures as a shared, changing practice of keeping signs visible, not as a fixed factual record.\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"h3\\\", \\\"start\\\": 3, \\\"end\\\": 108},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"Collective memory should be replaced by official history.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"reversed_causality\\\",\\n  \\\"plausible_misreading\\\": \\\"Takes the discussion of limits as a critique, but the passage defends collective memory.\\\",\\n  \\\"elimination\\\": \\\"h4 and g7 affirm its continuation; e3-e4 defend it against manipulation claims.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"e3\\\", \\\"e4\\\", \\\"g7\\\", \\\"h4\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"Only eyewitnesses can truly carry memory.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"contextual_misinterpretation\\\",\\n  \\\"plausible_misreading\\\": \\\"Assumes direct experience is necessary, but b2 and d3-d4 show otherwise.\\\",\\n  \\\"elimination\\\": \\\"b2 says ordinary people keep objects from events they did not experience; d3-d4 confirm.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"b2\\\", \\\"d3\\\", \\\"d4\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"Memorials are valuable mainly because they preserve exact facts.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"scope_distortion\\\",\\n  \\\"plausible_misreading\\\": \\\"Focuses on accuracy, but c6 says memory is sustained less by accuracy.\\\",\\n  \\\"elimination\\\": \\\"c6 and h4 reject exactness as the measure.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"c6\\\", \\\"h4\\\"]\\n}\\n  ],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"The conclusion h1-h4 and g6-g7 provide the summary.\\\",\\n  \\\"ambiguity\\\": \\\"Low; the main message is stated in various ways.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-012\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R07\\\",\\n  \\\"difficulty\\\": \\\"C1\\\",\\n  \\\"concept_key\\\": \\\"author_stance_partiality\\\",\\n  \\\"concept\\\": \\\"The author views partiality as inherent and not a failure, implying a positive stance toward imperfect transmission\\\",\\n  \\\"reasoning\\\": \\\"Infer the author's attitude from f4-f8 and h3-h4, distinguishing acceptance from criticism.\\\",\\n  \\\"probe\\\": \\\"What is the author's attitude toward the partial nature of collective memory?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"f4\\\", \\\"f5\\\", \\\"f6\\\", \\\"f7\\\", \\\"f8\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"f1\\\", \\\"f2\\\", \\\"f3\\\", \\\"f4\\\", \\\"f5\\\", \\\"f6\\\", \\\"f7\\\", \\\"f8\\\", \\\"h3\\\", \\\"h4\\\"],\\n  \\\"context\\\": \\\"cross_paragraph\\\",\\n  \\\"answer\\\": \\\"Accepting it as necessary and productive rather than a defect\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"f7\\\", \\\"start\\\": 0, \\\"end\\\": 23},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"Critical, because partial memory should be corrected\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"reversed_causality\\\",\\n  \\\"plausible_misreading\\\": \\\"Reads 'limit' as a flaw, but f7 says the gap is not a failure.\\\",\\n  \\\"elimination\\\": \\\"f7 and f8 recast partiality as space for decision.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"f7\\\", \\\"f8\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"Neutral, with no evaluative stance\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"scope_distortion\\\",\\n  \\\"plausible_misreading\\\": \\\"Misses the positive reframing in f8 and h4.\\\",\\n  \\\"elimination\\\": \\\"f8 calls it 'the space where the next person must decide' and h4 presents success criteria, showing evaluation.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"f8\\\", \\\"h4\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"Anxious that collective memory is disappearing\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"unsupported_inference\\\",\\n  \\\"plausible_misreading\\\": \\\"Projects concern from 'fragile' in e1, but the author's own voice is in f and h.\\\",\\n  \\\"elimination\\\": \\\"e1 is others' argument; f7-f8 and h4 are affirming.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"e1\\\", \\\"f7\\\", \\\"f8\\\", \\\"h4\\\"]\\n}\\n  ],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"The stance is conveyed through f7-f8 and h3-h4.\\\",\\n  \\\"ambiguity\\\": \\\"Moderate; requires distinguishing author's voice from reported views in e.\\\",\\n  \\\"note\\\": \\\"C1 stance inference with competing readings from e vs f/h.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-013\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R04\\\",\\n  \\\"difficulty\\\": \\\"C2\\\",\\n  \\\"concept_key\\\": \\\"weight_metaphor\\\",\\n  \\\"concept\\\": \\\"The weight of the stone is in the hand that places it, meaning responsibility and participation, not physical mass\\\",\\n  \\\"reasoning\\\": \\\"Interpret the final metaphor h5-h7 in light of the whole passage's emphasis on practice and participation, requiring integration of the closing image with earlier themes.\\\",\\n  \\\"probe\\\": \\\"What does the passage suggest is the 'weight' of the stone?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"h5\\\", \\\"h6\\\", \\\"h7\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"h1\\\", \\\"h2\\\", \\\"h3\\\", \\\"h4\\\", \\\"h5\\\", \\\"h6\\\", \\\"h7\\\", \\\"g1\\\", \\\"g2\\\", \\\"g3\\\", \\\"g4\\\"],\\n  \\\"context\\\": \\\"complete\\\",\\n  \\\"answer\\\": \\\"the commitment or responsibility of the person who chooses to place it\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"h7\\\", \\\"start\\\": 0, \\\"end\\\": 43},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"the physical heaviness of the stone\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"reversed_causality\\\",\\n  \\\"plausible_misreading\\\": \\\"Takes 'weight' literally, but h6 says 'Its weight is not in the stone.'\\\",\\n  \\\"elimination\\\": \\\"h6 explicitly denies physical location of weight.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"h6\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"the number of stones on the wall\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"nearby_detail\\\",\\n  \\\"plausible_misreading\\\": \\\"Focuses on g3, but h7 locates weight in the hand.\\\",\\n  \\\"elimination\\\": \\\"h7 says 'It is in the hand that agrees to place it there.'\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"g3\\\", \\\"h7\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"the age of the bridge and hill\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"unsupported_inference\\\",\\n  \\\"plausible_misreading\\\": \\\"Links to 'remain the same' in g5, but weight is about human action.\\\",\\n  \\\"elimination\\\": \\\"h7 ties weight to the hand, not landscape age.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"g5\\\", \\\"h7\\\"]\\n}\\n  ],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"h6-h7 directly guide the metaphor.\\\",\\n  \\\"ambiguity\\\": \\\"Low; h6 and h7 are explicit.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-014\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R06\\\",\\n  \\\"difficulty\\\": \\\"B1\\\",\\n  \\\"concept_key\\\": \\\"pronoun_it_d7\\\",\\n  \\\"concept\\\": \\\"Pronoun 'It' in d7 refers to the gesture of touching the bell\\\",\\n  \\\"reasoning\\\": \\\"Resolve pronoun reference across d4-d7 within the same example.\\\",\\n  \\\"probe\\\": \\\"In sentence d7, what does 'It' refer to?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"d4\\\", \\\"d5\\\", \\\"d6\\\", \\\"d7\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"d4\\\", \\\"d5\\\", \\\"d6\\\", \\\"d7\\\"],\\n  \\\"context\\\": \\\"local\\\",\\n  \\\"answer\\\": \\\"The gesture of touching the bell\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"d4\\\", \\\"start\\\": 0, \\\"end\\\": 44},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"The bell\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"nearby_detail\\\",\\n  \\\"plausible_misreading\\\": \\\"Nearest noun is 'bell', but d5 and d6 describe the gesture as the promise.\\\",\\n  \\\"elimination\\\": \\\"d5 'The gesture is not a fact' and d6 'It is a small promise' both refer to the gesture, so d7 'It' continues that.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"d5\\\", \\\"d6\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"The fire\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"semantic_neighbour\\\",\\n  \\\"plausible_misreading\\\": \\\"Fire is mentioned in d2 and d6, but d7 is about the touching making meaning real.\\\",\\n  \\\"elimination\\\": \\\"d7 says 'the touching makes the meaning real again', indicating the gesture is the subject.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"d7\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"The morning class\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"contextual_misinterpretation\\\",\\n  \\\"plausible_misreading\\\": \\\"Class is mentioned in d4, but is not the antecedent for the promise.\\\",\\n  \\\"elimination\\\": \\\"d6's 'small promise' is the immediate antecedent; d7 restates it as 'the touching'.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"d4\\\", \\\"d6\\\"]\\n}\\n  ],\\n  \\\"reference\\\": {\\\"kind\\\": \\\"pronoun\\\", \\\"target\\\": {\\\"sentence_id\\\": \\\"d7\\\", \\\"start\\\": 0, \\\"end\\\": 2}, \\\"antecedent\\\": {\\\"sentence_id\\\": \\\"d4\\\", \\\"start\\\": 0, \\\"end\\\": 44}},\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"Local reference resolution within d4-d7.\\\",\\n  \\\"ambiguity\\\": \\\"Low; d5-d6 clarify the referent.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-015\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R06\\\",\\n  \\\"difficulty\\\": \\\"C1\\\",\\n  \\\"concept_key\\\": \\\"pronoun_it_f8\\\",\\n  \\\"concept\\\": \\\"Pronoun 'It' in f8 refers to the gap in collective memory\\\",\\n  \\\"reasoning\\\": \\\"Resolve pronoun across f6-f8 where 'the gap' is introduced and 'It' continues.\\\",\\n  \\\"probe\\\": \\\"In sentence f8, what does 'It' refer to?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"f6\\\", \\\"f7\\\", \\\"f8\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"f6\\\", \\\"f7\\\", \\\"f8\\\"],\\n  \\\"context\\\": \\\"local\\\",\\n  \\\"answer\\\": \\\"The gap\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"f7\\\", \\\"start\\\": 4, \\\"end\\\": 7},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"The memory\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"nearby_detail\\\",\\n  \\\"plausible_misreading\\\": \\\"Memory is prominent in f6, but f7 specifies 'The gap'.\\\",\\n  \\\"elimination\\\": \\\"f7 'The gap is not a failure' provides the immediate antecedent.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"f6\\\", \\\"f7\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"The failure\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"reversed_causality\\\",\\n  \\\"plausible_misreading\\\": \\\"Takes 'failure' as antecedent, but f7 negates it.\\\",\\n  \\\"elimination\\\": \\\"f7 says the gap is not a failure, so 'It' cannot refer to failure.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"f7\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"The inherited sign\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"semantic_neighbour\\\",\\n  \\\"plausible_misreading\\\": \\\"Appears at the end of f8, but 'It' is at the start referring back to gap.\\\",\\n  \\\"elimination\\\": \\\"Word order: 'It is the space... to do with the inherited sign'; 'It' refers to gap.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"f8\\\"]\\n}\\n  ],\\n  \\\"reference\\\": {\\\"kind\\\": \\\"pronoun\\\", \\\"target\\\": {\\\"sentence_id\\\": \\\"f8\\\", \\\"start\\\": 0, \\\"end\\\": 2}, \\\"antecedent\\\": {\\\"sentence_id\\\": \\\"f7\\\", \\\"start\\\": 4, \\\"end\\\": 7}},\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"Local reference within f6-f8.\\\",\\n  \\\"ambiguity\\\": \\\"Low; f7 provides clear antecedent.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-016\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R09\\\",\\n  \\\"difficulty\\\": \\\"C2\\\",\\n  \\\"concept_key\\\": \\\"ritual_repetition_and_change\\\",\\n  \\\"concept\\\": \\\"The same route and place gain shifting meaning each year because different people participate, and this shift is memory continuing to live\\\",\\n  \\\"reasoning\\\": \\\"Integrate c1-c6 on repetition/place with g5-g7 on shifting meaning to interpret why ritual repetition does not fix memory. Requires combining separated parts: paragraph c mechanism and paragraph g consequence.\\\",\\n  \\\"probe\\\": \\\"How does the passage explain the relationship between the unchanging route and the changing meaning of the walk?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"c1\\\", \\\"c2\\\", \\\"c5\\\", \\\"c6\\\", \\\"g5\\\", \\\"g6\\\", \\\"g7\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"c1\\\", \\\"c2\\\", \\\"c3\\\", \\\"c4\\\", \\\"c5\\\", \\\"c6\\\", \\\"g3\\\", \\\"g4\\\", \\\"g5\\\", \\\"g6\\\", \\\"g7\\\"],\\n  \\\"context\\\": \\\"complete\\\",\\n  \\\"answer\\\": \\\"The ritual repeats in place, but because different people join each year and carry it as a habit of attention, the meaning shifts and memory continues to live.\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"g5\\\", \\\"start\\\": 0, \\\"end\\\": 115},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"The route stays the same, so the meaning must also stay the same.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"reversed_causality\\\",\\n  \\\"plausible_misreading\\\": \\\"Assumes fixed place yields fixed meaning, but g5 says meaning shifts.\\\",\\n  \\\"elimination\\\": \\\"g5 explicitly says 'the meaning shifts each year'.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"g5\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"The meaning changes because the bridge and hill are rebuilt each year.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"contextual_misinterpretation\\\",\\n  \\\"plausible_misreading\\\": \\\"Invents physical change, but g5 says 'remain the same'.\\\",\\n  \\\"elimination\\\": \\\"g5 states the bridge and hill remain the same.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"g5\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"The shift in meaning is a loss of memory that should be prevented.\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"scope_distortion\\\",\\n  \\\"plausible_misreading\\\": \\\"Treats change as loss, but g6 says it is not a loss.\\\",\\n  \\\"elimination\\\": \\\"g6-g7 explicitly call it memory continuing to live.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"g6\\\", \\\"g7\\\"]\\n}\\n  ],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"Combines c1-c6 and g5-g7; answer requires integrating both.\\\",\\n  \\\"ambiguity\\\": \\\"Moderate; the link is implicit but supported by c6 'habit of attention' and g5 'different people walk the same route'.\\\",\\n  \\\"note\\\": \\\"R09 requires contributions from separate paragraphs c and g.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-017\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R05\\\",\\n  \\\"difficulty\\\": \\\"C1\\\",\\n  \\\"concept_key\\\": \\\"debate_structure_e\\\",\\n  \\\"concept\\\": \\\"Paragraph e follows a claim-counterclaim structure: criticism that memory is manipulated, then response that choice is not invention, then a criterion for purpose\\\",\\n  \\\"reasoning\\\": \\\"Identify discourse function and order within e1-e7, distinguishing diagnostic question from the two purposes.\\\",\\n  \\\"probe\\\": \\\"Which best describes the structure of paragraph e?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"e1\\\", \\\"e3\\\", \\\"e5\\\", \\\"e6\\\", \\\"e7\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"e1\\\", \\\"e2\\\", \\\"e3\\\", \\\"e4\\\", \\\"e5\\\", \\\"e6\\\", \\\"e7\\\"],\\n  \\\"context\\\": \\\"local\\\",\\n  \\\"answer\\\": \\\"A criticism, a response, then a criterion and two possible purposes\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"e5\\\", \\\"start\\\": 0, \\\"end\\\": 88},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"A single argument with no counterpoint\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"reversed_causality\\\",\\n  \\\"plausible_misreading\\\": \\\"Misses 'Others respond' in e3.\\\",\\n  \\\"elimination\\\": \\\"e3 signals a counterpoint, creating a two-sided exchange.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"e3\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"A chronological narrative of events\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"contextual_misinterpretation\\\",\\n  \\\"plausible_misreading\\\": \\\"Reads the examples as story, but e1 and e3 are argumentative markers.\\\",\\n  \\\"elimination\\\": \\\"'Some argue' and 'Others respond' are argumentative, not chronological.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"e1\\\", \\\"e3\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"A definition followed by examples\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"semantic_neighbour\\\",\\n  \\\"plausible_misreading\\\": \\\"Similar to b6 definition, but e is a debate with a criterion.\\\",\\n  \\\"elimination\\\": \\\"e5 introduces a question/criterion, not a definition.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"e5\\\", \\\"b6\\\"]\\n}\\n  ],\\n  \\\"reference\\\": null,\\n  \\\"task_id\\\": null,\\n  \\\"feasibility\\\": \\\"Markers 'Some argue' / 'Others respond' and e5-e7 clarify.\\\",\\n  \\\"ambiguity\\\": \\\"Low; structure is explicitly signaled.\\\"\\n},\\n{\\n  \\\"id\\\": \\\"opp-018\\\",\\n  \\\"families\\\": [\\\"MULTIPLE_CHOICE\\\"],\\n  \\\"competency\\\": \\\"R07\\\",\\n  \\\"difficulty\\\": \\\"C2\\\",\\n  \\\"concept_key\\\": \\\"author_communicative_intent\\\",\\n  \\\"concept\\\": \\\"The passage aims to explain and defend collective memory as an ongoing practice, not to prescribe policy or prove a single fact\\\",\\n  \\\"reasoning\\\": \\\"Infer overall communicative intent from the descriptive and affirming tone, examples, and conclusion, while distinguishing from argumentative or prescriptive purposes.\\\",\\n  \\\"probe\\\": \\\"What is the author's main communicative intent in this passage?\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"b6\\\", \\\"c5\\\", \\\"g7\\\", \\\"h1\\\", \\\"h3\\\", \\\"h4\\\"],\\n  \\\"context_sentence_ids\\\": [\\\"b6\\\", \\\"c5\\\", \\\"c6\\\", \\\"g7\\\", \\\"h1\\\", \\\"h2\\\", \\\"h3\\\", \\\"h4\\\"],\\n  \\\"context\\\": \\\"complete\\\",\\n  \\\"answer\\\": \\\"To explain how collective memory works and affirm its value as a living practice\\\",\\n  \\\"answer_span\\\": {\\\"sentence_id\\\": \\\"h3\\\", \\\"start\\\": 0, \\\"end\\\": 108},\\n  \\\"distractors\\\": [\\n    {\\n  \\\"text\\\": \\\"To persuade readers to build more memorials\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"unsupported_inference\\\",\\n  \\\"plausible_misreading\\\": \\\"Infers a practical recommendation from the memorial examples.\\\",\\n  \\\"elimination\\\": \\\"No sentence recommends building memorials; the focus is on existing practices.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"g3\\\", \\\"h4\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"To prove that collective memory is always accurate\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"scope_distortion\\\",\\n  \\\"plausible_misreading\\\": \\\"Confuses affirmation with a claim of accuracy, but c6 and f5 say it is partial.\\\",\\n  \\\"elimination\\\": \\\"c6 'less by accuracy' and f5 'It makes it partial' deny accuracy as the point.\\\",\\n  \\\"evidence_sentence_ids\\\": [\\\"c6\\\", \\\"f5\\\"]\\n},\\n{\\n  \\\"text\\\": \\\"To criticize those who keep personal objects\\\",\\n  \\\"span\\\": null,\\n  \\\"strategy\\\": \\\"reversed_causality\\\",\\n  \\\"plausible_misreading\\\": \\\"Sees discussion of fragility as criticism, but e1 is others' view and the overall\"},\"finish_reason\":\"length\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":3785,\"completion_tokens\":10500,\"total_tokens\":14285,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.006868},\"service_tier\":\"default\"}"
}
```

### 2026-12-29 14:59:07 +0330 · question_feasibility · wire-response

[Event 25](events/000025-20261229-145907+0330-question_feasibility-wire-response.json)

```
{
  "passage_version": "e354d248016433122994df6773c1d1f1732bf17a3f57cd667fa369b97efaa10a",
  "opportunities": [
    {
  "id": "opp-001",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R04",
  "difficulty": "B1",
  "concept_key": "collective_memory_definition",
  "concept": "Definition of collective memory as shared sense of a past belonging to a group",
  "reasoning": "Requires matching a plain definition in b6 to an everyday example, inferring that Marta's stone is an instance without explicit statement.",
  "probe": "What is collective memory, according to the passage?",
  "evidence_sentence_ids": ["b6"],
  "context_sentence_ids": ["b1", "b2", "b6"],
  "context": "local",
  "answer": "the shared sense that a past belongs to a group, whether or not each member was there",
  "answer_span": {"sentence_id": "b6", "start": 26, "end": 112},
  "distractors": [
    {
  "text": "a formal archive kept by historians",
  "span": null,
  "strategy": "semantic_neighbour",
  "plausible_misreading": "Confuses collective memory with official records because historians are mentioned.",
  "elimination": "b4 says 'These are not official records.' and b6 defines it as a shared sense, not an archive.",
  "evidence_sentence_ids": ["b4", "b6"]
},
{
  "text": "the sum of all individual memories added together",
  "span": null,
  "strategy": "unsupported_inference",
  "plausible_misreading": "Assumes collective memory is just aggregate personal memory, missing the group belonging aspect.",
  "elimination": "b6 stresses a shared sense that a past belongs to a group, not an aggregation.",
  "evidence_sentence_ids": ["b6"]
},
{
  "text": "a story that everyone tells in the same way",
  "span": null,
  "strategy": "scope_distortion",
  "plausible_misreading": "Equates collective memory with uniform telling, but c3 says a story gets told until it no longer needs a full telling.",
  "elimination": "c3 indicates variation and abbreviation, not identical telling.",
  "evidence_sentence_ids": ["c3"]
}
  ],
  "reference": null,
  "task_id": null,
  "feasibility": "Direct definition in b6; answer can be extracted or paraphrased.",
  "ambiguity": "None serious; b6 is explicit."
},
{
  "id": "opp-002",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R04",
  "difficulty": "B1",
  "concept_key": "collective_memory_basis",
  "concept": "Collective memory is sustained by willingness to gather rather than accuracy",
  "reasoning": "Infer the relative importance of gathering over factual precision from c6 within the explanation of repetition and place.",
  "probe": "According to paragraph c, what sustains collective memory?",
  "evidence_sentence_ids": ["c6"],
  "context_sentence_ids": ["c1", "c2", "c6"],
  "context": "local",
  "answer": "the willingness to gather",
  "answer_span": {"sentence_id": "c6", "start": 45, "end": 69},
  "distractors": [
    {
  "text": "strict factual accuracy",
  "span": null,
  "strategy": "reversed_causality",
  "plausible_misreading": "Assumes accuracy is the main support, but c6 says 'less by accuracy'.",
  "elimination": "c6 explicitly contrasts accuracy with willingness to gather.",
  "evidence_sentence_ids": ["c6"]
},
{
  "text": "official records and documents",
  "span": null,
  "strategy": "semantic_neighbour",
  "plausible_misreading": "Links to 'Historians' in b6, but paragraph c is about ritual and story.",
  "elimination": "c1-c6 describe repetition, place, story, children learning, not documents.",
  "evidence_sentence_ids": ["c1", "c2", "c3", "c4"]
},
{
  "text": "individual memory carried alone",
  "span": null,
  "strategy": "scope_distortion",
  "plausible_misreading": "Misses the group dimension; c5 says memory moves from one person to another.",
  "elimination": "c5 and c6 emphasize shared practice, not solitary recall.",
  "evidence_sentence_ids": ["c5", "c6"]
}
  ],
  "reference": null,
  "task_id": null,
  "feasibility": "c6 directly states the contrast; B1 inference from local paragraph.",
  "ambiguity": "Low; 'less by accuracy than by willingness to gather' is clear."
},
{
  "id": "opp-003",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R04",
  "difficulty": "B2",
  "concept_key": "bell_function",
  "concept": "The bell and touching gesture function as a promise not to forget, not as a factual record",
  "reasoning": "Relate the example of the bell to its stated function, distinguishing factual record from symbolic promise.",
  "probe": "What is the purpose of touching the cracked bell each morning?",
  "evidence_sentence_ids": ["d5", "d6"],
  "context_sentence_ids": ["d1", "d2", "d3", "d4", "d5", "d6", "d7"],
  "context": "local",
  "answer": "a small promise that the fire will not be forgotten",
  "answer_span": {"sentence_id": "d6", "start": 7, "end": 58},
  "distractors": [
    {
  "text": "to record the exact facts of the fire",
  "span": null,
  "strategy": "contextual_misinterpretation",
  "plausible_misreading": "Treats the gesture as a factual record, but d5 says it is not a fact about the fire.",
  "elimination": "d5 explicitly denies it is a fact about the fire.",
  "evidence_sentence_ids": ["d5"]
},
{
  "text": "to remember the sound of the bell",
  "span": null,
  "strategy": "nearby_detail",
  "plausible_misreading": "Picks up on 'bell' and 'ring' in d3, but d3 says no one alive heard it ring.",
  "elimination": "d3 states no one alive heard it ring, so sound is not the point.",
  "evidence_sentence_ids": ["d3"]
},
{
  "text": "to honor the earlier building's architecture",
  "span": null,
  "strategy": "unsupported_inference",
  "plausible_misreading": "Assumes the bell's value is architectural, but d6 focuses on not forgetting the fire.",
  "elimination": "No architectural benefit is mentioned; d6 gives the promise as purpose.",
  "evidence_sentence_ids": ["d6"]
}
  ],
  "reference": null,
  "task_id": null,
  "feasibility": "d5 and d6 provide direct support.",
  "ambiguity": "None; d5 and d6 are explicit."
},
{
  "id": "opp-004",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R08",
  "difficulty": "B2",
  "concept_key": "memory_selectivity_debate",
  "concept": "The relationship between claims that memory is selective/manipulated and the response that choice is not invention",
  "reasoning": "Identify the argumentative structure: e1-e2 present a criticism, e3-e5 a response, requiring integration of claim and counter-claim.",
  "probe": "What is the function of the photograph example in paragraph e?",
  "evidence_sentence_ids": ["e3", "e4", "e5"],
  "context_sentence_ids": ["e1", "e2", "e3", "e4", "e5", "e6", "e7"],
  "context": "cross_paragraph",
  "answer": "It illustrates that selection is not invention, because the photograph still records a real face.",
  "answer_span": {"sentence_id": "e4", "start": 0, "end": 94},
  "distractors": [
    {
  "text": "It proves that memory is always accurate.",
  "span": null,
  "strategy": "scope_distortion",
  "plausible_misreading": "Overstates the claim; e4 only says the photograph records a real face, not full accuracy.",
  "elimination": "e4 limits to a real face; e6 and e7 show purposes can vary.",
  "evidence_sentence_ids": ["e4", "e5"]
},
{
  "text": "It shows that families manipulate memory for comfort.",
  "span": null,
  "strategy": "incorrect_attribution",
  "plausible_misreading": "Attributes manipulation to the family example, but e4 is used by the 'Others respond' side to defend choice.",
  "elimination": "e3 signals a response to the manipulation claim; e4 supports that choice is not invention.",
  "evidence_sentence_ids": ["e3", "e4"]
},
{
  "text": "It introduces a new argument about official records.",
  "span": null,
  "strategy": "contextual_misinterpretation",
  "plausible_misreading": "Sees 'photograph' and links to records, but paragraph e is about selection vs. invention.",
  "elimination": "b4 discusses records, but e4 is about a private family photograph.",
  "evidence_sentence_ids": ["e4"]
}
  ],
  "reference": null,
  "task_id": null,
  "feasibility": "The argumentative move is clear from e3 'Others respond' and e4.",
  "ambiguity": "Low; 'choice is not the same as invention' anchors the function."
},
{
  "id": "opp-005",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R08",
  "difficulty": "B2",
  "concept_key": "purpose_of_selection",
  "concept": "The criterion for evaluating memory is whether selection has a purpose beyond comfort",
  "reasoning": "Relate e5's question to e6-e7's distinction between decoration and warning, requiring claim-reason mapping.",
  "probe": "According to paragraph e, when may a memory 'keep working'?",
  "evidence_sentence_ids": ["e5", "e6", "e7"],
  "context_sentence_ids": ["e5", "e6", "e7"],
  "context": "local",
  "answer": "when its purpose is to warn",
  "answer_span": {"sentence_id": "e7", "start": 23, "end": 42},
  "distractors": [
    {
  "text": "when its purpose is only to feel good",
  "span": null,
  "strategy": "reversed_causality",
  "plausible_misreading": "Confuses the condition; e6 says if only to feel good it may become decoration.",
  "elimination": "e6 gives the negative case; e7 gives the positive.",
  "evidence_sentence_ids": ["e6", "e7"]
},
{
  "text": "when it is free of any purpose",
  "span": null,
  "strategy": "scope_distortion",
  "plausible_misreading": "Ignores e5's requirement of a purpose beyond comfort.",
  "elimination": "e5 asks whether selection has a purpose beyond comfort; e7 specifies a warning purpose.",
  "evidence_sentence_ids": ["e5", "e7"]
},
{
  "text": "when everyone remembers the same facts",
  "span": null,
  "strategy": "contextual_misinterpretation",
  "plausible_misreading": "Borrows h4's criterion, but paragraph e is about purpose, not uniform facts.",
  "elimination": "h4 is a later paragraph; e7 ties working to warning purpose.",
  "evidence_sentence_ids": ["h4", "e7"]
}
  ],
  "reference": null,
  "task_id": null,
  "feasibility": "e6 and e7 directly state the two cases.",
  "ambiguity": "None; e7 explicitly says 'If the purpose is to warn, it may keep working.'"
},
{
  "id": "opp-006",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R04",
  "difficulty": "C1",
  "concept_key": "transmission_limit",
  "concept": "What can be transmitted is partial and the gap is not a failure but space for decision",
  "reasoning": "Interpret f2-f8 to draw the nuanced implication that partial memory is productive, not defective.",
  "probe": "What does the passage suggest about the gap between a grandparent's account and a grandchild's feeling?",
  "evidence_sentence_ids": ["f2", "f3", "f4", "f5", "f6", "f7", "f8"],
  "context_sentence_ids": ["f1", "f2", "f3", "f4", "f5", "f6", "f7", "f8"],
  "context": "local",
  "answer": "It is not a failure but the space where the next person must decide what to do with the inherited sign.",
  "answer_span": {"sentence_id": "f8", "start": 0, "end": 93},
  "distractors": [
    {
  "text": "It means the memory is false and should be discarded.",
  "span": null,
  "strategy": "reversed_causality",
  "plausible_misreading": "Takes 'partial' as 'false', but f4 says it does not make the memory false.",
  "elimination": "f4 explicitly denies falsity; f5 says partial.",
  "evidence_sentence_ids": ["f4", "f5"]
},
{
  "text": "It is a failure of communication that should be corrected.",
  "span": null,
  "strategy": "contextual_misinterpretation",
  "plausible_misreading": "Assumes gaps are failures, but f7 says 'The gap is not a failure.'",
  "elimination": "f7 rejects the failure reading; f8 recasts it as space for decision.",
  "evidence_sentence_ids": ["f7", "f8"]
},
{
  "text": "It proves that grandchildren cannot learn from grandparents.",
  "span": null,
  "strategy": "scope_distortion",
  "plausible_misreading": "Overgeneralizes from 'different weather' to inability to learn.",
  "elimination": "f2 and f3 show words travel; only fear does not. Learning is not denied.",
  "evidence_sentence_ids": ["f2", "f3"]
}
  ],
  "reference": null,
  "task_id": null,
  "feasibility": "f4-f8 provide explicit statements about partiality and gap.",
  "ambiguity": "Low; f7 and f8 clarify the stance."
},
{
  "id": "opp-007",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R07",
  "difficulty": "C1",
  "concept_key": "marta_stone_invitation",
  "concept": "Marta's stone is an invitation to look at the wall, not a statement about the past",
  "reasoning": "Infer communicative intent from g1-g2 and the surrounding description of varied stones.",
  "probe": "What does the passage say Marta's stone is?",
  "evidence_sentence_ids": ["g1", "g2"],
  "context_sentence_ids": ["g1", "g2", "g3", "g4", "g5"],
  "context": "cross_paragraph",
  "answer": "an invitation to look at the wall",
  "answer_span": {"sentence_id": "g2", "start": 7, "end": 40},
  "distractors": [
    {
  "text": "a statement about the past",
  "span": null,
  "strategy": "reversed_causality",
  "plausible_misreading": "Ignores the negation in g1.",
  "elimination": "g1 explicitly says it is not a statement about the past.",
  "evidence_sentence_ids": ["g1"]
},
{
  "text": "a record of Marta's village history",
  "span": null,
  "strategy": "nearby_detail",
  "plausible_misreading": "Links to a4 about village, but g2 defines it as invitation.",
  "elimination": "The village origin is biographical; g1-g2 give the symbolic function.",
  "evidence_sentence_ids": ["a4", "g2"]
},
{
  "text": "a demand for others to explain their losses",
  "span": null,
  "strategy": "unsupported_inference",
  "plausible_misreading": "Reads 'invitation' as pressure, but a7 says no one asked and the gesture was private.",
  "elimination": "a7 and g4 show varied, optional participation, not demand.",
  "evidence_sentence_ids": ["a7", "g4"]
}
  ],
  "reference": null,
  "task_id": null,
  "feasibility": "g1 and g2 directly state the interpretation.",
  "ambiguity": "None; g1-g2 are explicit."
},
{
  "id": "opp-008",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R09",
  "difficulty": "C2",
  "concept_key": "collective_memory_practice_vs_record",
  "concept": "Collective memory resists summary because it is a practice kept in many places, not a record, and succeeds when enough people keep the sign visible",
  "reasoning": "Integrate b6 definition, c5 habit of attention, f8 partiality as space, and h1-h4 practice/visibility. The relationship changes interpretation: memory is not a fact set but an ongoing practice dependent on participation.",
  "probe": "Why does collective memory resist easy summary, according to the passage as a whole?",
  "evidence_sentence_ids": ["h1", "h2", "h3", "h4", "c5", "f8"],
  "context_sentence_ids": ["b6", "c5", "f8", "h1", "h2", "h3", "h4"],
  "context": "complete",
  "answer": "Because it is not a record kept in one place but a practice kept in many places, and it succeeds not when everyone remembers the same facts but when enough people keep the sign visible.",
  "answer_span": {"sentence_id": "h3", "start": 0, "end": 108},
  "distractors": [
    {
  "text": "Because it is kept in a single official archive that is hard to access.",
  "span": null,
  "strategy": "reversed_causality",
  "plausible_misreading": "Contradicts h2 'not a record kept in one place'.",
  "elimination": "h2 directly denies single place; h3 says many places.",
  "evidence_sentence_ids": ["h2", "h3"]
},
{
  "text": "Because it depends on exact factual recall by all members.",
  "span": null,
  "strategy": "scope_distortion",
  "plausible_misreading": "Confuses with h4, which says success is not about same facts.",
  "elimination": "h4 explicitly rejects uniform factual recall as the criterion.",
  "evidence_sentence_ids": ["h4"]
},
{
  "text": "Because it is too emotionally painful to summarize.",
  "span": null,
  "strategy": "unsupported_inference",
  "plausible_misreading": "Reads 'weight' and 'grief' as the obstacle, but h3 gives practice-in-many-places as reason.",
  "elimination": "No sentence says pain prevents summary; h1-h3 locate difficulty in its distributed, practical nature.",
  "evidence_sentence_ids": ["h1", "h2", "h3"]
}
  ],
  "reference": null,
  "task_id": null,
  "feasibility": "Multiple separated parts (b6, c5, f8, h1-h4) converge; C2 requires integration.",
  "ambiguity": "Moderate: several paragraphs contribute, but h2-h4 and h1 provide the core summary. Distractors use partial truths from adjacent ideas.",
  "note": "Ensure answer combines practice-in-many-places and visibility criteria from separate paragraphs to meet R09."
},
{
  "id": "opp-009",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R03",
  "difficulty": "A2",
  "concept_key": "screen_gap",
  "concept": "screen gap",
  "reasoning": "Placeholder removed.",
  "probe": "Placeholder removed.",
  "evidence_sentence_ids": ["a7"],
  "context_sentence_ids": ["a7"],
  "context": "local",
  "answer": "Placeholder removed.",
  "answer_span": null,
  "distractors": [],
  "reference": null,
  "task_id": null,
  "feasibility": "Placeholder removed.",
  "ambiguity": "Placeholder removed."
},
{
  "id": "opp-010",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R05",
  "difficulty": "B2",
  "concept_key": "paragraph_function_d",
  "concept": "Paragraph d provides a concrete example of a sign standing in for experience",
  "reasoning": "Identify the function of the school bell example within the passage's explanation of collective memory.",
  "probe": "What is the main purpose of paragraph d?",
  "evidence_sentence_ids": ["d1", "d2", "d3", "d4", "d5", "d6", "d7"],
  "context_sentence_ids": ["c1", "c2", "c3", "c4", "c5", "c6", "d1", "d2", "d3", "d4", "d5", "d6", "d7"],
  "context": "cross_paragraph",
  "answer": "To illustrate how an object can stand in for experience and be made real through ritual gesture",
  "answer_span": {"sentence_id": "d7", "start": 0, "end": 84},
  "distractors": [
    {
  "text": "To argue that schools should preserve old buildings",
  "span": null,
  "strategy": "unsupported_inference",
  "plausible_misreading": "Reads a policy recommendation from 'came from an earlier building destroyed by fire'.",
  "elimination": "d1-d7 are illustrative; no recommendation about school policy is made.",
  "evidence_sentence_ids": ["d1", "d2"]
},
{
  "text": "To show that bells are more important than photographs",
  "span": null,
  "strategy": "nearby_detail",
  "plausible_misreading": "Compares two objects mentioned in different paragraphs.",
  "elimination": "No comparison of importance is made; b3 and d1 are both examples.",
  "evidence_sentence_ids": ["b3", "d1"]
},
{
  "text": "To prove that collective memory requires official records",
  "span": null,
  "strategy": "contextual_misinterpretation",
  "plausible_misreading": "Links to 'official records' from b4, but paragraph d is about a non-official sign.",
  "elimination": "b4 says 'These are not official records'; d7 says the bell 'stands in for experience'.",
  "evidence_sentence_ids": ["b4", "d7"]
}
  ],
  "reference": null,
  "task_id": null,
  "feasibility": "Paragraph function is signaled by 'Consider' and the concluding d7.",
  "ambiguity": "Low; d7 gives the paragraph's summary claim."
},
{
  "id": "opp-011",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R01",
  "difficulty": "C1",
  "concept_key": "main_message_collective_memory",
  "concept": "Collective memory is a living, participatory practice rather than a fixed record",
  "reasoning": "Requires synthesizing the definition, examples, debate, limits, and conclusion into a single main message.",
  "probe": "Which statement best summarizes the passage's main message?",
  "evidence_sentence_ids": ["h1", "h2", "h3", "h4", "g6", "g7"],
  "context_sentence_ids": ["b6", "c5", "c6", "g1", "g2", "g5", "g6", "g7", "h1", "h2", "h3", "h4"],
  "context": "complete",
  "answer": "Collective memory endures as a shared, changing practice of keeping signs visible, not as a fixed factual record.",
  "answer_span": {"sentence_id": "h3", "start": 3, "end": 108},
  "distractors": [
    {
  "text": "Collective memory should be replaced by official history.",
  "span": null,
  "strategy": "reversed_causality",
  "plausible_misreading": "Takes the discussion of limits as a critique, but the passage defends collective memory.",
  "elimination": "h4 and g7 affirm its continuation; e3-e4 defend it against manipulation claims.",
  "evidence_sentence_ids": ["e3", "e4", "g7", "h4"]
},
{
  "text": "Only eyewitnesses can truly carry memory.",
  "span": null,
  "strategy": "contextual_misinterpretation",
  "plausible_misreading": "Assumes direct experience is necessary, but b2 and d3-d4 show otherwise.",
  "elimination": "b2 says ordinary people keep objects from events they did not experience; d3-d4 confirm.",
  "evidence_sentence_ids": ["b2", "d3", "d4"]
},
{
  "text": "Memorials are valuable mainly because they preserve exact facts.",
  "span": null,
  "strategy": "scope_distortion",
  "plausible_misreading": "Focuses on accuracy, but c6 says memory is sustained less by accuracy.",
  "elimination": "c6 and h4 reject exactness as the measure.",
  "evidence_sentence_ids": ["c6", "h4"]
}
  ],
  "reference": null,
  "task_id": null,
  "feasibility": "The conclusion h1-h4 and g6-g7 provide the summary.",
  "ambiguity": "Low; the main message is stated in various ways."
},
{
  "id": "opp-012",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R07",
  "difficulty": "C1",
  "concept_key": "author_stance_partiality",
  "concept": "The author views partiality as inherent and not a failure, implying a positive stance toward imperfect transmission",
  "reasoning": "Infer the author's attitude from f4-f8 and h3-h4, distinguishing acceptance from criticism.",
  "probe": "What is the author's attitude toward the partial nature of collective memory?",
  "evidence_sentence_ids": ["f4", "f5", "f6", "f7", "f8"],
  "context_sentence_ids": ["f1", "f2", "f3", "f4", "f5", "f6", "f7", "f8", "h3", "h4"],
  "context": "cross_paragraph",
  "answer": "Accepting it as necessary and productive rather than a defect",
  "answer_span": {"sentence_id": "f7", "start": 0, "end": 23},
  "distractors": [
    {
  "text": "Critical, because partial memory should be corrected",
  "span": null,
  "strategy": "reversed_causality",
  "plausible_misreading": "Reads 'limit' as a flaw, but f7 says the gap is not a failure.",
  "elimination": "f7 and f8 recast partiality as space for decision.",
  "evidence_sentence_ids": ["f7", "f8"]
},
{
  "text": "Neutral, with no evaluative stance",
  "span": null,
  "strategy": "scope_distortion",
  "plausible_misreading": "Misses the positive reframing in f8 and h4.",
  "elimination": "f8 calls it 'the space where the next person must decide' and h4 presents success criteria, showing evaluation.",
  "evidence_sentence_ids": ["f8", "h4"]
},
{
  "text": "Anxious that collective memory is disappearing",
  "span": null,
  "strategy": "unsupported_inference",
  "plausible_misreading": "Projects concern from 'fragile' in e1, but the author's own voice is in f and h.",
  "elimination": "e1 is others' argument; f7-f8 and h4 are affirming.",
  "evidence_sentence_ids": ["e1", "f7", "f8", "h4"]
}
  ],
  "reference": null,
  "task_id": null,
  "feasibility": "The stance is conveyed through f7-f8 and h3-h4.",
  "ambiguity": "Moderate; requires distinguishing author's voice from reported views in e.",
  "note": "C1 stance inference with competing readings from e vs f/h."
},
{
  "id": "opp-013",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R04",
  "difficulty": "C2",
  "concept_key": "weight_metaphor",
  "concept": "The weight of the stone is in the hand that places it, meaning responsibility and participation, not physical mass",
  "reasoning": "Interpret the final metaphor h5-h7 in light of the whole passage's emphasis on practice and participation, requiring integration of the closing image with earlier themes.",
  "probe": "What does the passage suggest is the 'weight' of the stone?",
  "evidence_sentence_ids": ["h5", "h6", "h7"],
  "context_sentence_ids": ["h1", "h2", "h3", "h4", "h5", "h6", "h7", "g1", "g2", "g3", "g4"],
  "context": "complete",
  "answer": "the commitment or responsibility of the person who chooses to place it",
  "answer_span": {"sentence_id": "h7", "start": 0, "end": 43},
  "distractors": [
    {
  "text": "the physical heaviness of the stone",
  "span": null,
  "strategy": "reversed_causality",
  "plausible_misreading": "Takes 'weight' literally, but h6 says 'Its weight is not in the stone.'",
  "elimination": "h6 explicitly denies physical location of weight.",
  "evidence_sentence_ids": ["h6"]
},
{
  "text": "the number of stones on the wall",
  "span": null,
  "strategy": "nearby_detail",
  "plausible_misreading": "Focuses on g3, but h7 locates weight in the hand.",
  "elimination": "h7 says 'It is in the hand that agrees to place it there.'",
  "evidence_sentence_ids": ["g3", "h7"]
},
{
  "text": "the age of the bridge and hill",
  "span": null,
  "strategy": "unsupported_inference",
  "plausible_misreading": "Links to 'remain the same' in g5, but weight is about human action.",
  "elimination": "h7 ties weight to the hand, not landscape age.",
  "evidence_sentence_ids": ["g5", "h7"]
}
  ],
  "reference": null,
  "task_id": null,
  "feasibility": "h6-h7 directly guide the metaphor.",
  "ambiguity": "Low; h6 and h7 are explicit."
},
{
  "id": "opp-014",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R06",
  "difficulty": "B1",
  "concept_key": "pronoun_it_d7",
  "concept": "Pronoun 'It' in d7 refers to the gesture of touching the bell",
  "reasoning": "Resolve pronoun reference across d4-d7 within the same example.",
  "probe": "In sentence d7, what does 'It' refer to?",
  "evidence_sentence_ids": ["d4", "d5", "d6", "d7"],
  "context_sentence_ids": ["d4", "d5", "d6", "d7"],
  "context": "local",
  "answer": "The gesture of touching the bell",
  "answer_span": {"sentence_id": "d4", "start": 0, "end": 44},
  "distractors": [
    {
  "text": "The bell",
  "span": null,
  "strategy": "nearby_detail",
  "plausible_misreading": "Nearest noun is 'bell', but d5 and d6 describe the gesture as the promise.",
  "elimination": "d5 'The gesture is not a fact' and d6 'It is a small promise' both refer to the gesture, so d7 'It' continues that.",
  "evidence_sentence_ids": ["d5", "d6"]
},
{
  "text": "The fire",
  "span": null,
  "strategy": "semantic_neighbour",
  "plausible_misreading": "Fire is mentioned in d2 and d6, but d7 is about the touching making meaning real.",
  "elimination": "d7 says 'the touching makes the meaning real again', indicating the gesture is the subject.",
  "evidence_sentence_ids": ["d7"]
},
{
  "text": "The morning class",
  "span": null,
  "strategy": "contextual_misinterpretation",
  "plausible_misreading": "Class is mentioned in d4, but is not the antecedent for the promise.",
  "elimination": "d6's 'small promise' is the immediate antecedent; d7 restates it as 'the touching'.",
  "evidence_sentence_ids": ["d4", "d6"]
}
  ],
  "reference": {"kind": "pronoun", "target": {"sentence_id": "d7", "start": 0, "end": 2}, "antecedent": {"sentence_id": "d4", "start": 0, "end": 44}},
  "task_id": null,
  "feasibility": "Local reference resolution within d4-d7.",
  "ambiguity": "Low; d5-d6 clarify the referent."
},
{
  "id": "opp-015",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R06",
  "difficulty": "C1",
  "concept_key": "pronoun_it_f8",
  "concept": "Pronoun 'It' in f8 refers to the gap in collective memory",
  "reasoning": "Resolve pronoun across f6-f8 where 'the gap' is introduced and 'It' continues.",
  "probe": "In sentence f8, what does 'It' refer to?",
  "evidence_sentence_ids": ["f6", "f7", "f8"],
  "context_sentence_ids": ["f6", "f7", "f8"],
  "context": "local",
  "answer": "The gap",
  "answer_span": {"sentence_id": "f7", "start": 4, "end": 7},
  "distractors": [
    {
  "text": "The memory",
  "span": null,
  "strategy": "nearby_detail",
  "plausible_misreading": "Memory is prominent in f6, but f7 specifies 'The gap'.",
  "elimination": "f7 'The gap is not a failure' provides the immediate antecedent.",
  "evidence_sentence_ids": ["f6", "f7"]
},
{
  "text": "The failure",
  "span": null,
  "strategy": "reversed_causality",
  "plausible_misreading": "Takes 'failure' as antecedent, but f7 negates it.",
  "elimination": "f7 says the gap is not a failure, so 'It' cannot refer to failure.",
  "evidence_sentence_ids": ["f7"]
},
{
  "text": "The inherited sign",
  "span": null,
  "strategy": "semantic_neighbour",
  "plausible_misreading": "Appears at the end of f8, but 'It' is at the start referring back to gap.",
  "elimination": "Word order: 'It is the space... to do with the inherited sign'; 'It' refers to gap.",
  "evidence_sentence_ids": ["f8"]
}
  ],
  "reference": {"kind": "pronoun", "target": {"sentence_id": "f8", "start": 0, "end": 2}, "antecedent": {"sentence_id": "f7", "start": 4, "end": 7}},
  "task_id": null,
  "feasibility": "Local reference within f6-f8.",
  "ambiguity": "Low; f7 provides clear antecedent."
},
{
  "id": "opp-016",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R09",
  "difficulty": "C2",
  "concept_key": "ritual_repetition_and_change",
  "concept": "The same route and place gain shifting meaning each year because different people participate, and this shift is memory continuing to live",
  "reasoning": "Integrate c1-c6 on repetition/place with g5-g7 on shifting meaning to interpret why ritual repetition does not fix memory. Requires combining separated parts: paragraph c mechanism and paragraph g consequence.",
  "probe": "How does the passage explain the relationship between the unchanging route and the changing meaning of the walk?",
  "evidence_sentence_ids": ["c1", "c2", "c5", "c6", "g5", "g6", "g7"],
  "context_sentence_ids": ["c1", "c2", "c3", "c4", "c5", "c6", "g3", "g4", "g5", "g6", "g7"],
  "context": "complete",
  "answer": "The ritual repeats in place, but because different people join each year and carry it as a habit of attention, the meaning shifts and memory continues to live.",
  "answer_span": {"sentence_id": "g5", "start": 0, "end": 115},
  "distractors": [
    {
  "text": "The route stays the same, so the meaning must also stay the same.",
  "span": null,
  "strategy": "reversed_causality",
  "plausible_misreading": "Assumes fixed place yields fixed meaning, but g5 says meaning shifts.",
  "elimination": "g5 explicitly says 'the meaning shifts each year'.",
  "evidence_sentence_ids": ["g5"]
},
{
  "text": "The meaning changes because the bridge and hill are rebuilt each year.",
  "span": null,
  "strategy": "contextual_misinterpretation",
  "plausible_misreading": "Invents physical change, but g5 says 'remain the same'.",
  "elimination": "g5 states the bridge and hill remain the same.",
  "evidence_sentence_ids": ["g5"]
},
{
  "text": "The shift in meaning is a loss of memory that should be prevented.",
  "span": null,
  "strategy": "scope_distortion",
  "plausible_misreading": "Treats change as loss, but g6 says it is not a loss.",
  "elimination": "g6-g7 explicitly call it memory continuing to live.",
  "evidence_sentence_ids": ["g6", "g7"]
}
  ],
  "reference": null,
  "task_id": null,
  "feasibility": "Combines c1-c6 and g5-g7; answer requires integrating both.",
  "ambiguity": "Moderate; the link is implicit but supported by c6 'habit of attention' and g5 'different people walk the same route'.",
  "note": "R09 requires contributions from separate paragraphs c and g."
},
{
  "id": "opp-017",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R05",
  "difficulty": "C1",
  "concept_key": "debate_structure_e",
  "concept": "Paragraph e follows a claim-counterclaim structure: criticism that memory is manipulated, then response that choice is not invention, then a criterion for purpose",
  "reasoning": "Identify discourse function and order within e1-e7, distinguishing diagnostic question from the two purposes.",
  "probe": "Which best describes the structure of paragraph e?",
  "evidence_sentence_ids": ["e1", "e3", "e5", "e6", "e7"],
  "context_sentence_ids": ["e1", "e2", "e3", "e4", "e5", "e6", "e7"],
  "context": "local",
  "answer": "A criticism, a response, then a criterion and two possible purposes",
  "answer_span": {"sentence_id": "e5", "start": 0, "end": 88},
  "distractors": [
    {
  "text": "A single argument with no counterpoint",
  "span": null,
  "strategy": "reversed_causality",
  "plausible_misreading": "Misses 'Others respond' in e3.",
  "elimination": "e3 signals a counterpoint, creating a two-sided exchange.",
  "evidence_sentence_ids": ["e3"]
},
{
  "text": "A chronological narrative of events",
  "span": null,
  "strategy": "contextual_misinterpretation",
  "plausible_misreading": "Reads the examples as story, but e1 and e3 are argumentative markers.",
  "elimination": "'Some argue' and 'Others respond' are argumentative, not chronological.",
  "evidence_sentence_ids": ["e1", "e3"]
},
{
  "text": "A definition followed by examples",
  "span": null,
  "strategy": "semantic_neighbour",
  "plausible_misreading": "Similar to b6 definition, but e is a debate with a criterion.",
  "elimination": "e5 introduces a question/criterion, not a definition.",
  "evidence_sentence_ids": ["e5", "b6"]
}
  ],
  "reference": null,
  "task_id": null,
  "feasibility": "Markers 'Some argue' / 'Others respond' and e5-e7 clarify.",
  "ambiguity": "Low; structure is explicitly signaled."
},
{
  "id": "opp-018",
  "families": ["MULTIPLE_CHOICE"],
  "competency": "R07",
  "difficulty": "C2",
  "concept_key": "author_communicative_intent",
  "concept": "The passage aims to explain and defend collective memory as an ongoing practice, not to prescribe policy or prove a single fact",
  "reasoning": "Infer overall communicative intent from the descriptive and affirming tone, examples, and conclusion, while distinguishing from argumentative or prescriptive purposes.",
  "probe": "What is the author's main communicative intent in this passage?",
  "evidence_sentence_ids": ["b6", "c5", "g7", "h1", "h3", "h4"],
  "context_sentence_ids": ["b6", "c5", "c6", "g7", "h1", "h2", "h3", "h4"],
  "context": "complete",
  "answer": "To explain how collective memory works and affirm its value as a living practice",
  "answer_span": {"sentence_id": "h3", "start": 0, "end": 108},
  "distractors": [
    {
  "text": "To persuade readers to build more memorials",
  "span": null,
  "strategy": "unsupported_inference",
  "plausible_misreading": "Infers a practical recommendation from the memorial examples.",
  "elimination": "No sentence recommends building memorials; the focus is on existing practices.",
  "evidence_sentence_ids": ["g3", "h4"]
},
{
  "text": "To prove that collective memory is always accurate",
  "span": null,
  "strategy": "scope_distortion",
  "plausible_misreading": "Confuses affirmation with a claim of accuracy, but c6 and f5 say it is partial.",
  "elimination": "c6 'less by accuracy' and f5 'It makes it partial' deny accuracy as the point.",
  "evidence_sentence_ids": ["c6", "f5"]
},
{
  "text": "To criticize those who keep personal objects",
  "span": null,
  "strategy": "reversed_causality",
  "plausible_misreading": "Sees discussion of fragility as criticism, but e1 is others' view and the overall
```

### 2026-12-29 14:59:08 +0330 · question_feasibility · operation-started

[Event 29](events/000029-20261229-145908+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "d1bc0db9-5c79-4d27-82b0-907d1fc45ac3",
  "operation": "generate",
  "request": {
    "passage_version": "e354d248016433122994df6773c1d1f1732bf17a3f57cd667fa369b97efaa10a",
    "title": "The Weight of What We Carry",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "Every year the town holds a memorial walk."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "People gather at the old bridge and walk slowly to the hill."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "Last spring, an elderly woman named Marta placed a smooth white stone on the low wall beside the path."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "She had carried it all the way from her village near the northern border."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "She said nothing at first, but a small group of neighbors watched her hands closely as she set the stone down and stepped back."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "text": "Later, one of them saw the date painted faintly in red on the underside."
      },
      {
        "id": "a7",
        "paragraph": "a",
        "text": "No one asked her what it meant, yet everyone understood that the gesture was deliberate and private, and that the wall already held many similar stones from earlier years, each marking a loss that the town had agreed to keep close without fully explaining."
      },
      {
        "id": "a8",
        "paragraph": "a",
        "text": "After a few minutes of silence, Marta turned away from the wall and rejoined the walkers, and the line of people continued up the winding road toward the hill as if nothing unusual had occurred."
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "Marta is not unusual."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "text": "Across many places, ordinary people keep objects from events they did not experience directly."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "text": "A stone, a spoon, a photograph without a name."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "text": "These are not official records."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "They are small, personal signs that something important happened, even far away."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "Historians sometimes call this collective memory: the shared sense that a past belongs to a group, whether or not each member was there."
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The process works through repetition and place."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "A ritual returns each year at the same spot."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "A story gets told until it no longer needs a full telling."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "Children learn it before they learn why it matters."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "In this way memory moves from one person to another, not as data but as a habit of attention."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "It is sustained less by accuracy than by the willingness to gather."
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "Consider a school that keeps a cracked bell in its hallway."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "The bell came from an earlier building destroyed by fire."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "No one alive heard it ring."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "Yet each morning a student touches it once before class."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "The gesture is not a fact about the fire."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "text": "It is a small promise that the fire will not be forgotten."
      },
      {
        "id": "d7",
        "paragraph": "d",
        "text": "The bell stands in for experience, and the touching makes the meaning real again."
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "Some argue that such gestures are fragile and easily manipulated."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "They point out that what a group remembers is often what it chooses to display."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "Others respond that choice is not the same as invention."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "A family may keep a photograph for reasons that fade, but the photograph still records a real face."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "The question is not whether memory is selective, but whether selection has a purpose beyond comfort."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "text": "If the purpose is only to feel good, the memory may become decoration."
      },
      {
        "id": "e7",
        "paragraph": "e",
        "text": "If the purpose is to warn, it may keep working."
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "There is a limit, however, to what anyone can transmit."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "A grandparent may describe a river crossing in careful detail, yet the grandchild will feel a different weather."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "The words travel; the fear does not."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "This does not make the memory false."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "It makes it partial."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "text": "Much of collective memory is partial by necessity."
      },
      {
        "id": "f7",
        "paragraph": "f",
        "text": "The gap is not a failure."
      },
      {
        "id": "f8",
        "paragraph": "f",
        "text": "It is the space where the next person must decide what to do with the inherited sign."
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "Marta's stone, then, is not a statement about the past."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "It is an invitation to look at the wall."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "The wall holds many stones from many hands."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "Some were placed in grief, some in curiosity, some because a friend asked."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "The bridge and the hill remain the same, but the meaning shifts each year as different people walk the same route."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "That shift is not a loss of memory."
      },
      {
        "id": "g7",
        "paragraph": "g",
        "text": "It is memory continuing to live."
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "Perhaps this is why collective memory resists easy summary."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "It is not a record kept in one place."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "It is a practice kept in many places at once, by people who agree to carry what they cannot fully know."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "The practice succeeds not when everyone remembers the same facts, but when enough people keep the sign visible."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "The stone on the wall is small."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "text": "Its weight is not in the stone."
      },
      {
        "id": "h7",
        "paragraph": "h",
        "text": "It is in the hand that agrees to place it there."
      }
    ],
    "assessment_contract": {
      "scoring_units": 10,
      "difficulty_quota": {
        "A1": 2,
        "A2": 1,
        "B1": 1,
        "B2": 2,
        "C1": 2,
        "C2": 2
      },
      "selected_units": {
        "min": 5,
        "max": 9
      },
      "required_competency_groups": [
        [
          "R04"
        ],
        [
          "R05"
        ],
        [
          "R07"
        ],
        [
          "R08"
        ],
        [
          "R09"
        ]
      ],
      "competencies": {
        "R02": {
          "operation": "Locate or paraphrase information expressly stated in the passage.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "MATCHING_FEATURES"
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
        "R08": {
          "operation": "Explain the relationship between a claim, reason, and evidence using the text.",
          "families": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R05": {
          "operation": "Identify the function, order, or relationship of parts of the discourse.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R07": {
          "operation": "Identify the author's position or communicative intent from textual evidence.",
          "families": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_FEATURES"
          ]
        },
        "R04": {
          "operation": "Derive a warranted implication from textual clues.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS",
            "MATCHING_FEATURES"
          ]
        },
        "R09": {
          "operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
          "families": [
            "MULTIPLE_CHOICE"
          ]
        },
        "R03": {
          "operation": "Use surrounding language to determine the intended sense of a word or phrase.",
          "families": [
            "MULTIPLE_CHOICE",
            "VOCABULARY_IN_CONTEXT"
          ]
        }
      },
      "family_caps": {
        "SHORT_ANSWER": 4,
        "SENTENCE_COMPLETION": 4,
        "REFERENCE_IDENTIFICATION": 4,
        "MULTIPLE_CHOICE": 3,
        "TRUE_FALSE_NOT_GIVEN": 4,
        "YES_NO_NOT_GIVEN": 4,
        "MATCHING_SENTENCE_ENDINGS": 4,
        "MATCHING_FEATURES": 4,
        "VOCABULARY_IN_CONTEXT": 4
      },
      "minimum_families": 3,
      "extractive_units": {
        "min": 1,
        "max": 3
      },
      "extractive_word_limits": {
        "SHORT_ANSWER": 4,
        "SENTENCE_COMPLETION": 4
      }
    },
    "_frozen_passages": [
      {
        "slot": "passage-a",
        "title": "The Weight of What We Carry",
        "paragraphs": [
          {
            "ref": "a",
            "text": "Every year the town holds a memorial walk. People gather at the old bridge and walk slowly to the hill. Last spring, an elderly woman named Marta placed a smooth white stone on the low wall beside the path. She had carried it all the way from her village near the northern border. She said nothing at first, but a small group of neighbors watched her hands closely as she set the stone down and stepped back. Later, one of them saw the date painted faintly in red on the underside. No one asked her what it meant, yet everyone understood that the gesture was deliberate and private, and that the wall already held many similar stones from earlier years, each marking a loss that the town had agreed to keep close without fully explaining. After a few minutes of silence, Marta turned away from the wall and rejoined the walkers, and the line of people continued up the winding road toward the hill as if nothing unusual had occurred."
          },
          {
            "ref": "b",
            "text": "Marta is not unusual. Across many places, ordinary people keep objects from events they did not experience directly. A stone, a spoon, a photograph without a name. These are not official records. They are small, personal signs that something important happened, even far away. Historians sometimes call this collective memory: the shared sense that a past belongs to a group, whether or not each member was there."
          },
          {
            "ref": "c",
            "text": "The process works through repetition and place. A ritual returns each year at the same spot. A story gets told until it no longer needs a full telling. Children learn it before they learn why it matters. In this way memory moves from one person to another, not as data but as a habit of attention. It is sustained less by accuracy than by the willingness to gather."
          },
          {
            "ref": "d",
            "text": "Consider a school that keeps a cracked bell in its hallway. The bell came from an earlier building destroyed by fire. No one alive heard it ring. Yet each morning a student touches it once before class. The gesture is not a fact about the fire. It is a small promise that the fire will not be forgotten. The bell stands in for experience, and the touching makes the meaning real again."
          },
          {
            "ref": "e",
            "text": "Some argue that such gestures are fragile and easily manipulated. They point out that what a group remembers is often what it chooses to display. Others respond that choice is not the same as invention. A family may keep a photograph for reasons that fade, but the photograph still records a real face. The question is not whether memory is selective, but whether selection has a purpose beyond comfort. If the purpose is only to feel good, the memory may become decoration. If the purpose is to warn, it may keep working."
          },
          {
            "ref": "f",
            "text": "There is a limit, however, to what anyone can transmit. A grandparent may describe a river crossing in careful detail, yet the grandchild will feel a different weather. The words travel; the fear does not. This does not make the memory false. It makes it partial. Much of collective memory is partial by necessity. The gap is not a failure. It is the space where the next person must decide what to do with the inherited sign."
          },
          {
            "ref": "g",
            "text": "Marta's stone, then, is not a statement about the past. It is an invitation to look at the wall. The wall holds many stones from many hands. Some were placed in grief, some in curiosity, some because a friend asked. The bridge and the hill remain the same, but the meaning shifts each year as different people walk the same route. That shift is not a loss of memory. It is memory continuing to live."
          },
          {
            "ref": "h",
            "text": "Perhaps this is why collective memory resists easy summary. It is not a record kept in one place. It is a practice kept in many places at once, by people who agree to carry what they cannot fully know. The practice succeeds not when everyone remembers the same facts, but when enough people keep the sign visible. The stone on the wall is small. Its weight is not in the stone. It is in the hand that agrees to place it there."
          }
        ]
      }
    ],
    "segment": "question_feasibility",
    "_http_reserve": 3,
    "_retry_kind": "opportunity_retries"
  }
}
```

## Rejection reasons

### 2026-12-29 14:57:20 +0330 · passage_length_check · validation-rejected

[Event 13](events/000013-20261229-145720+0330-passage_length_check-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "passage_length_check",
      "code": "passage_length",
      "entity": "passage-a",
      "path": [
        "passages",
        0,
        "paragraphs"
      ],
      "observed": "581",
      "category": "structural",
      "severity": null,
      "expected": "600–800 prose words; aim for 675",
      "required_correction": "600–800 prose words; aim for 675",
      "immutable_fields": [
        "allocation"
      ],
      "available_identifiers": [],
      "passage_context": {
        "paragraphs": [],
        "sentence_ids": []
      },
      "recoverability": "repair_component"
    }
  ],
  "retrying_stage": true,
  "recovery": "repair_component"
}
```

### 2026-12-29 14:59:07 +0330 · provider_transport · validation-rejected

[Event 28](events/000028-20261229-145907+0330-provider_transport-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "provider_transport",
      "code": "truncated_json",
      "entity": "module",
      "path": [
        "module"
      ],
      "observed": "truncated_json",
      "category": "execution",
      "severity": null,
      "expected": "Conform to the supplied contract and blueprint.",
      "required_correction": "Conform to the supplied contract and blueprint.",
      "immutable_fields": [
        "allocation"
      ],
      "available_identifiers": [],
      "passage_context": {
        "paragraphs": [],
        "sentence_ids": []
      },
      "recoverability": "retry_operation"
    }
  ],
  "retrying_stage": true,
  "recovery": "retry_operation"
}
```

### 2026-12-29 15:00:30 +0330 · provider_transport · validation-rejected

[Event 32](events/000032-20261229-150030+0330-provider_transport-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "provider_transport",
      "code": "timeout",
      "entity": "module",
      "path": [
        "module"
      ],
      "observed": "timeout",
      "category": "execution",
      "severity": null,
      "expected": "Conform to the supplied contract and blueprint.",
      "required_correction": "Conform to the supplied contract and blueprint.",
      "immutable_fields": [
        "allocation"
      ],
      "available_identifiers": [],
      "passage_context": {
        "paragraphs": [],
        "sentence_ids": []
      },
      "recoverability": "retry_operation"
    }
  ],
  "retrying_stage": false,
  "recovery": "retry_operation"
}
```

## Final result

```
{
  "status": "rejected",
  "completed": "2026-12-29 15:00:30 +0330",
  "last_completed_stage": "passage",
  "final_rejection_reason": "timeout",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 4,
  "reason": "timeout",
  "chain_operations": 4,
  "elapsed_ms": 215400,
  "usage": {
    "operations": 4,
    "requests_attempted": 4,
    "responses_received": 3,
    "validation_failures": 0,
    "input_tokens": {
      "sum": 8209,
      "observations": 3
    },
    "output_tokens": {
      "sum": 11453,
      "observations": 3
    },
    "total_tokens": {
      "sum": 19662,
      "observations": 3
    },
    "reported_total_tokens": {
      "sum": 19662,
      "observations": 3
    },
    "cached_input_tokens": {
      "sum": 0,
      "observations": 3
    },
    "uncached_input_tokens": {
      "sum": 8209,
      "observations": 3
    },
    "cache_write_tokens": {
      "sum": 0,
      "observations": 3
    },
    "reasoning_tokens": {
      "sum": 0,
      "observations": 3
    },
    "non_reasoning_output_tokens": {
      "sum": 11453,
      "observations": 3
    },
    "estimated_cost": {
      "sum": 0.00810315,
      "observations": 3
    }
  },
  "passage_word_counts": {
    "initial_words": 581,
    "final_words": 703
  },
  "retry_counters": {
    "candidate_attempts": 1,
    "candidate_retries": 0,
    "passage_draft_repairs": 0,
    "passage_length_repairs": 1,
    "passage_opportunity_repairs": 0,
    "opportunity_retries": 1,
    "transport_retries": 0,
    "provider_response_retries": 0,
    "wire_compatibility_retries": 0,
    "question_generation_repairs": 0,
    "question_refinements": 0,
    "independent_review_repairs": 0
  },
  "stages": {
    "passage_draft": "passed",
    "length_repair_draft": "passed",
    "passage_length_check": "passed",
    "provider_transport": "failed"
  },
  "reported_cost": "Not available"
}
```
