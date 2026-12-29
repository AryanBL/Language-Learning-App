# Reading attempt

## Attempt overview

Created 2026-12-28 12:51:09 +0330 (Asia/Tehran). Noted status: rejected.

```
{
  "logging_schema_version": 1,
  "attempt_id": "0b97f343-11b9-438f-a03c-4d378803dea6",
  "parent_attempt_id": null,
  "retry_number": 0,
  "timezone": "Asia/Tehran",
  "source_host": "AryanDesktop",
  "reading_skill_version": "2.6.0",
  "blueprint_version": "2.6.0",
  "cefr_level": "B2",
  "language": "en",
  "provider_and_model": {
    "passage": {
      "digest": "70b9d12e4d57f53c49f12dfaade2ab0a09b0e3551703fbf5eeb8e13f53b92742",
      "provider": "gemini",
      "model": "gemini-3.6-flash"
    },
    "length_repair": {
      "digest": "70b9d12e4d57f53c49f12dfaade2ab0a09b0e3551703fbf5eeb8e13f53b92742",
      "provider": "gemini",
      "model": "gemini-3.6-flash"
    },
    "questions": {
      "digest": "62251af71f888ff70cdc33ee085c04eb3c23c394cb60f24d1a8cbf5a89536a86",
      "provider": "gemini",
      "model": "gemini-3.6-flash"
    },
    "review": {
      "digest": "03c42e4ea4ea7b117abf74c049d0f899b9a46095ba895ae0bc4a7dd2498137a3",
      "provider": "gemini",
      "model": "gemini-3.6-flash"
    },
    "refine": {
      "digest": "71433aba1a6128ed158b89887008fb00bddd19b92c5d5cb7cc3fecc508684f77",
      "provider": "gemini",
      "model": "gemini-3.6-flash"
    }
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-28 12:51:09 +0330 · configuration · stage-routes

[Event 2](events/000002-20261228-125109+0330-configuration-stage-routes.json)

```
{
  "passage": {
    "digest": "70b9d12e4d57f53c49f12dfaade2ab0a09b0e3551703fbf5eeb8e13f53b92742",
    "provider": "gemini",
    "model": "gemini-3.6-flash"
  },
  "length_repair": {
    "digest": "70b9d12e4d57f53c49f12dfaade2ab0a09b0e3551703fbf5eeb8e13f53b92742",
    "provider": "gemini",
    "model": "gemini-3.6-flash"
  },
  "questions": {
    "digest": "62251af71f888ff70cdc33ee085c04eb3c23c394cb60f24d1a8cbf5a89536a86",
    "provider": "gemini",
    "model": "gemini-3.6-flash"
  },
  "review": {
    "digest": "03c42e4ea4ea7b117abf74c049d0f899b9a46095ba895ae0bc4a7dd2498137a3",
    "provider": "gemini",
    "model": "gemini-3.6-flash"
  },
  "refine": {
    "digest": "71433aba1a6128ed158b89887008fb00bddd19b92c5d5cb7cc3fecc508684f77",
    "provider": "gemini",
    "model": "gemini-3.6-flash"
  }
}
```

### 2026-12-28 12:51:09 +0330 · configuration · allocation-resolved

[Event 3](events/000003-20261228-125109+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "0767d0d8-0d8b-44b9-a96c-6c1d9b9eea7d",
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
      "genre": "feature_article",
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
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1"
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
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4
        },
        {
          "slot": "q-a-4",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R04",
          "difficulty": "B1",
          "group": "g-c"
        },
        {
          "slot": "q-a-5",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "group": "g-c"
        },
        {
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "C2",
          "group": "g-c"
        },
        {
          "slot": "q-a-7",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2"
        },
        {
          "slot": "q-a-8",
          "family": "VOCABULARY_IN_CONTEXT",
          "competency": "R03",
          "difficulty": "A2"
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
          "ref": "g-c",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "questions": [
            "q-a-4",
            "q-a-5",
            "q-a-6"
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
    "passage": {
      "digest": "70b9d12e4d57f53c49f12dfaade2ab0a09b0e3551703fbf5eeb8e13f53b92742",
      "provider": "gemini",
      "model": "gemini-3.6-flash"
    },
    "length_repair": {
      "digest": "70b9d12e4d57f53c49f12dfaade2ab0a09b0e3551703fbf5eeb8e13f53b92742",
      "provider": "gemini",
      "model": "gemini-3.6-flash"
    },
    "questions": {
      "digest": "62251af71f888ff70cdc33ee085c04eb3c23c394cb60f24d1a8cbf5a89536a86",
      "provider": "gemini",
      "model": "gemini-3.6-flash"
    },
    "review": {
      "digest": "03c42e4ea4ea7b117abf74c049d0f899b9a46095ba895ae0bc4a7dd2498137a3",
      "provider": "gemini",
      "model": "gemini-3.6-flash"
    },
    "refine": {
      "digest": "71433aba1a6128ed158b89887008fb00bddd19b92c5d5cb7cc3fecc508684f77",
      "provider": "gemini",
      "model": "gemini-3.6-flash"
    }
  },
  "budgets": {
    "operations": 10,
    "http": 10,
    "recovery_attempts": 3,
    "deadline_at": "2026-12-28T09:36:09.597137+00:00"
  }
}
```

## Passage generation

### 2026-12-28 12:51:09 +0330 · passage · operation-started

[Event 4](events/000004-20261228-125109+0330-passage-operation-started.json)

```
{
  "module_id": "0767d0d8-0d8b-44b9-a96c-6c1d9b9eea7d",
  "operation": "generate",
  "request": {
    "_candidate_id": "0767d0d8-0d8b-44b9-a96c-6c1d9b9eea7d",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "feature_article",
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
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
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
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-4",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R04",
            "difficulty": "B1",
            "group": "g-c"
          },
          {
            "slot": "q-a-5",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-c"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "C2",
            "group": "g-c"
          },
          {
            "slot": "q-a-7",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          },
          {
            "slot": "q-a-8",
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "A2"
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
            "ref": "g-c",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-4",
              "q-a-5",
              "q-a-6"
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
    "_reading_operations": {
      "R01": "Identify the main message or summarize the text as a whole.",
      "R02": "Locate or paraphrase information expressly stated in the passage.",
      "R03": "Use surrounding language to determine the intended sense of a word or phrase.",
      "R04": "Derive a warranted implication from textual clues.",
      "R05": "Identify the function, order, or relationship of parts of the discourse.",
      "R06": "Resolve a referring expression or interpret a cohesive link.",
      "R07": "Identify the author's position or communicative intent from textual evidence.",
      "R08": "Explain the relationship between a claim, reason, and evidence using the text.",
      "R09": "Integrate information from separated parts of the same passage into a single supported interpretation."
    },
    "passage_plan": {
      "target_words": 675,
      "reading_opportunities": [
        "Identify the main message or summarize the text as a whole.",
        "Locate or paraphrase information expressly stated in the passage.",
        "Derive a warranted implication from textual clues.",
        "Explain the relationship between a claim, reason, and evidence using the text.",
        "Identify the function, order, or relationship of parts of the discourse.",
        "Resolve a referring expression or interpret a cohesive link.",
        "Use surrounding language to determine the intended sense of a word or phrase.",
        "Identify the author's position or communicative intent from textual evidence.",
        "Integrate information from separated parts of the same passage into a single supported interpretation."
      ],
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
      ]
    },
    "segment": "passage",
    "_http_reserve": 4
  }
}
```

### 2026-12-28 12:51:11 +0330 · passage · wire-body

[Event 5](events/000005-20261228-125111+0330-passage-wire-body.json)

```
{
  "status": 503,
  "complete": true,
  "body": "[{\n  \"error\": {\n    \"code\": 503,\n    \"message\": \"This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.\",\n    \"status\": \"UNAVAILABLE\"\n  }\n}\n]"
}
```

### 2026-12-28 12:51:14 +0330 · passage · operation-started

[Event 9](events/000009-20261228-125114+0330-passage-operation-started.json)

```
{
  "module_id": "0767d0d8-0d8b-44b9-a96c-6c1d9b9eea7d",
  "operation": "generate",
  "request": {
    "_candidate_id": "0767d0d8-0d8b-44b9-a96c-6c1d9b9eea7d",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "feature_article",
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
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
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
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-4",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R04",
            "difficulty": "B1",
            "group": "g-c"
          },
          {
            "slot": "q-a-5",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-c"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "C2",
            "group": "g-c"
          },
          {
            "slot": "q-a-7",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          },
          {
            "slot": "q-a-8",
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "A2"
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
            "ref": "g-c",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-4",
              "q-a-5",
              "q-a-6"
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
    "_reading_operations": {
      "R01": "Identify the main message or summarize the text as a whole.",
      "R02": "Locate or paraphrase information expressly stated in the passage.",
      "R03": "Use surrounding language to determine the intended sense of a word or phrase.",
      "R04": "Derive a warranted implication from textual clues.",
      "R05": "Identify the function, order, or relationship of parts of the discourse.",
      "R06": "Resolve a referring expression or interpret a cohesive link.",
      "R07": "Identify the author's position or communicative intent from textual evidence.",
      "R08": "Explain the relationship between a claim, reason, and evidence using the text.",
      "R09": "Integrate information from separated parts of the same passage into a single supported interpretation."
    },
    "passage_plan": {
      "target_words": 675,
      "reading_opportunities": [
        "Identify the main message or summarize the text as a whole.",
        "Locate or paraphrase information expressly stated in the passage.",
        "Derive a warranted implication from textual clues.",
        "Explain the relationship between a claim, reason, and evidence using the text.",
        "Identify the function, order, or relationship of parts of the discourse.",
        "Resolve a referring expression or interpret a cohesive link.",
        "Use surrounding language to determine the intended sense of a word or phrase.",
        "Identify the author's position or communicative intent from textual evidence.",
        "Integrate information from separated parts of the same passage into a single supported interpretation."
      ],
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
      ]
    },
    "segment": "passage",
    "_http_reserve": 4
  }
}
```

### 2026-12-28 12:51:18 +0330 · passage · wire-body

[Event 10](events/000010-20261228-125118+0330-passage-wire-body.json)

```
{
  "status": 503,
  "complete": true,
  "body": "[{\n  \"error\": {\n    \"code\": 503,\n    \"message\": \"This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.\",\n    \"status\": \"UNAVAILABLE\"\n  }\n}\n]"
}
```

## Rejection reasons

### 2026-12-28 12:51:11 +0330 · provider_transport · validation-rejected

[Event 8](events/000008-20261228-125111+0330-provider_transport-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "provider_transport",
      "code": "provider_error",
      "entity": "module",
      "path": [
        "module"
      ],
      "observed": "provider_error",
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

### 2026-12-28 12:51:18 +0330 · provider_transport · validation-rejected

[Event 13](events/000013-20261228-125118+0330-provider_transport-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "provider_transport",
      "code": "provider_error",
      "entity": "module",
      "path": [
        "module"
      ],
      "observed": "provider_error",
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
  "completed": "2026-12-28 12:51:18 +0330",
  "last_completed_stage": "configuration",
  "final_rejection_reason": "provider_error",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 2,
  "reason": "provider_error",
  "chain_operations": 2,
  "elapsed_ms": 9036,
  "usage": {
    "operations": 2,
    "requests_attempted": 2,
    "responses_received": 2,
    "validation_failures": 0
  },
  "stages": {
    "provider_transport": "failed"
  },
  "reported_cost": "Not available"
}
```
