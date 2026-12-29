# Reading attempt

## Attempt overview

Created 2026-12-28 12:59:50 +0330 (Asia/Tehran). Noted status: rejected.

```
{
  "logging_schema_version": 1,
  "attempt_id": "083ce521-d8e8-4fee-9a7a-64477322a3d7",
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
      "digest": "1835a8442279dd1a0c66bc236592c69a6e7051d7a66fcbbab5facd681739005f",
      "provider": "openrouter",
      "model": "particle-ai/particle-1:free"
    },
    "length_repair": {
      "digest": "1835a8442279dd1a0c66bc236592c69a6e7051d7a66fcbbab5facd681739005f",
      "provider": "openrouter",
      "model": "particle-ai/particle-1:free"
    },
    "questions": {
      "digest": "eb3aed15603e3219da9854237123f33ad4bc1548297d076027941cd3b6c9dcbd",
      "provider": "openrouter",
      "model": "particle-ai/particle-1:free"
    },
    "review": {
      "digest": "b47583b5f0b813dc3fc850c1800e10cb93f5fbf3652e8b1ee873193ec07e1c0e",
      "provider": "openrouter",
      "model": "particle-ai/particle-1:free"
    },
    "refine": {
      "digest": "a06263bb421b726231958d3ca0e4f3e74dd480acf158644866940e53358459cb",
      "provider": "openrouter",
      "model": "particle-ai/particle-1:free"
    }
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-28 12:59:50 +0330 · configuration · stage-routes

[Event 2](events/000002-20261228-125950+0330-configuration-stage-routes.json)

```
{
  "passage": {
    "digest": "1835a8442279dd1a0c66bc236592c69a6e7051d7a66fcbbab5facd681739005f",
    "provider": "openrouter",
    "model": "particle-ai/particle-1:free"
  },
  "length_repair": {
    "digest": "1835a8442279dd1a0c66bc236592c69a6e7051d7a66fcbbab5facd681739005f",
    "provider": "openrouter",
    "model": "particle-ai/particle-1:free"
  },
  "questions": {
    "digest": "eb3aed15603e3219da9854237123f33ad4bc1548297d076027941cd3b6c9dcbd",
    "provider": "openrouter",
    "model": "particle-ai/particle-1:free"
  },
  "review": {
    "digest": "b47583b5f0b813dc3fc850c1800e10cb93f5fbf3652e8b1ee873193ec07e1c0e",
    "provider": "openrouter",
    "model": "particle-ai/particle-1:free"
  },
  "refine": {
    "digest": "a06263bb421b726231958d3ca0e4f3e74dd480acf158644866940e53358459cb",
    "provider": "openrouter",
    "model": "particle-ai/particle-1:free"
  }
}
```

### 2026-12-28 12:59:50 +0330 · configuration · allocation-resolved

[Event 3](events/000003-20261228-125950+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "6bcb8a4e-10ff-4c1d-9c96-6249ea9defce",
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
      "genre": "reflective_narrative",
      "topic": "community decisions",
      "purpose": "leisure",
      "words": {
        "min": 600,
        "max": 750,
        "target": 675
      },
      "questions": [
        {
          "slot": "q-a-1",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R04",
          "difficulty": "B1",
          "group": "g-a"
        },
        {
          "slot": "q-a-2",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "group": "g-a"
        },
        {
          "slot": "q-a-3",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "C2",
          "group": "g-a"
        },
        {
          "slot": "q-a-4",
          "family": "VOCABULARY_IN_CONTEXT",
          "competency": "R03",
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
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4
        },
        {
          "slot": "q-a-7",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4
        },
        {
          "slot": "q-a-8",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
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
          "ref": "g-a",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "questions": [
            "q-a-1",
            "q-a-2",
            "q-a-3"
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
      "digest": "1835a8442279dd1a0c66bc236592c69a6e7051d7a66fcbbab5facd681739005f",
      "provider": "openrouter",
      "model": "particle-ai/particle-1:free"
    },
    "length_repair": {
      "digest": "1835a8442279dd1a0c66bc236592c69a6e7051d7a66fcbbab5facd681739005f",
      "provider": "openrouter",
      "model": "particle-ai/particle-1:free"
    },
    "questions": {
      "digest": "eb3aed15603e3219da9854237123f33ad4bc1548297d076027941cd3b6c9dcbd",
      "provider": "openrouter",
      "model": "particle-ai/particle-1:free"
    },
    "review": {
      "digest": "b47583b5f0b813dc3fc850c1800e10cb93f5fbf3652e8b1ee873193ec07e1c0e",
      "provider": "openrouter",
      "model": "particle-ai/particle-1:free"
    },
    "refine": {
      "digest": "a06263bb421b726231958d3ca0e4f3e74dd480acf158644866940e53358459cb",
      "provider": "openrouter",
      "model": "particle-ai/particle-1:free"
    }
  },
  "budgets": {
    "operations": 10,
    "http": 10,
    "recovery_attempts": 3,
    "deadline_at": "2026-12-28T09:44:50.717158+00:00"
  }
}
```

## Passage generation

### 2026-12-28 12:59:50 +0330 · passage · operation-started

[Event 4](events/000004-20261228-125950+0330-passage-operation-started.json)

```
{
  "module_id": "6bcb8a4e-10ff-4c1d-9c96-6249ea9defce",
  "operation": "generate",
  "request": {
    "_candidate_id": "6bcb8a4e-10ff-4c1d-9c96-6249ea9defce",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "reflective_narrative",
        "topic": "community decisions",
        "purpose": "leisure",
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "questions": [
          {
            "slot": "q-a-1",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R04",
            "difficulty": "B1",
            "group": "g-a"
          },
          {
            "slot": "q-a-2",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-a"
          },
          {
            "slot": "q-a-3",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "C2",
            "group": "g-a"
          },
          {
            "slot": "q-a-4",
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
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
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-7",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-8",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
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
            "ref": "g-a",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-1",
              "q-a-2",
              "q-a-3"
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
        "Derive a warranted implication from textual clues.",
        "Explain the relationship between a claim, reason, and evidence using the text.",
        "Identify the function, order, or relationship of parts of the discourse.",
        "Use surrounding language to determine the intended sense of a word or phrase.",
        "Identify the main message or summarize the text as a whole.",
        "Locate or paraphrase information expressly stated in the passage.",
        "Resolve a referring expression or interpret a cohesive link.",
        "Identify the author's position or communicative intent from textual evidence.",
        "Integrate information from separated parts of the same passage into a single supported interpretation."
      ],
      "paragraphs": [
        {
          "ref": "a",
          "objective": "Establish the setting, viewpoint and stakes",
          "advisory_words": 85
        },
        {
          "ref": "b",
          "objective": "Show the initial situation through a concrete detail",
          "advisory_words": 85
        },
        {
          "ref": "c",
          "objective": "Develop an event and its cause",
          "advisory_words": 85
        },
        {
          "ref": "d",
          "objective": "Show a character's choice through action",
          "advisory_words": 84
        },
        {
          "ref": "e",
          "objective": "Develop the consequences of that choice",
          "advisory_words": 84
        },
        {
          "ref": "f",
          "objective": "Complicate the situation with a new constraint",
          "advisory_words": 84
        },
        {
          "ref": "g",
          "objective": "Connect the turning point to earlier clues",
          "advisory_words": 84
        },
        {
          "ref": "h",
          "objective": "Resolve the sequence and show what changed",
          "advisory_words": 84
        }
      ]
    },
    "segment": "passage",
    "_http_reserve": 4
  }
}
```

### 2026-12-28 12:59:52 +0330 · passage · wire-body

[Event 5](events/000005-20261228-125952+0330-passage-wire-body.json)

```
{
  "status": 429,
  "complete": true,
  "body": "{\"error\":{\"message\":\"Provider returned error\",\"code\":429,\"metadata\":{\"raw\":\"particle-ai/particle-1:free is temporarily rate-limited upstream. Please retry shortly, or add your own provider key to use your own limits: [redacted URL]\",\"provider_name\":\"Particle AI\",\"is_byok\":false,\"provider_error_code\":\"fleet_capacity_exhausted\",\"limit_source\":\"upstream_provider_shared_pool\",\"remedy_hint\":\"Retry shortly, add your own provider key to use your own limits ([redacted URL] or route to another provider with provider routing: [redacted URL]\",\"retry_after_seconds\":1,\"retry_after_seconds_raw\":1,\"headers\":{\"Retry-After\":\"1\"}}},\"user_id\":\"user_3JXcoeti8C3vub7SkhY9YcT88fb\"}"
}
```

### 2026-12-28 12:59:54 +0330 · passage · operation-started

[Event 9](events/000009-20261228-125954+0330-passage-operation-started.json)

```
{
  "module_id": "6bcb8a4e-10ff-4c1d-9c96-6249ea9defce",
  "operation": "generate",
  "request": {
    "_candidate_id": "6bcb8a4e-10ff-4c1d-9c96-6249ea9defce",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "reflective_narrative",
        "topic": "community decisions",
        "purpose": "leisure",
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "questions": [
          {
            "slot": "q-a-1",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R04",
            "difficulty": "B1",
            "group": "g-a"
          },
          {
            "slot": "q-a-2",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-a"
          },
          {
            "slot": "q-a-3",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "C2",
            "group": "g-a"
          },
          {
            "slot": "q-a-4",
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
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
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-7",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-8",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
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
            "ref": "g-a",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-1",
              "q-a-2",
              "q-a-3"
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
        "Derive a warranted implication from textual clues.",
        "Explain the relationship between a claim, reason, and evidence using the text.",
        "Identify the function, order, or relationship of parts of the discourse.",
        "Use surrounding language to determine the intended sense of a word or phrase.",
        "Identify the main message or summarize the text as a whole.",
        "Locate or paraphrase information expressly stated in the passage.",
        "Resolve a referring expression or interpret a cohesive link.",
        "Identify the author's position or communicative intent from textual evidence.",
        "Integrate information from separated parts of the same passage into a single supported interpretation."
      ],
      "paragraphs": [
        {
          "ref": "a",
          "objective": "Establish the setting, viewpoint and stakes",
          "advisory_words": 85
        },
        {
          "ref": "b",
          "objective": "Show the initial situation through a concrete detail",
          "advisory_words": 85
        },
        {
          "ref": "c",
          "objective": "Develop an event and its cause",
          "advisory_words": 85
        },
        {
          "ref": "d",
          "objective": "Show a character's choice through action",
          "advisory_words": 84
        },
        {
          "ref": "e",
          "objective": "Develop the consequences of that choice",
          "advisory_words": 84
        },
        {
          "ref": "f",
          "objective": "Complicate the situation with a new constraint",
          "advisory_words": 84
        },
        {
          "ref": "g",
          "objective": "Connect the turning point to earlier clues",
          "advisory_words": 84
        },
        {
          "ref": "h",
          "objective": "Resolve the sequence and show what changed",
          "advisory_words": 84
        }
      ]
    },
    "segment": "passage",
    "_http_reserve": 4
  }
}
```

### 2026-12-28 12:59:55 +0330 · passage · wire-body

[Event 10](events/000010-20261228-125955+0330-passage-wire-body.json)

```
{
  "status": 429,
  "complete": true,
  "body": "{\"error\":{\"message\":\"Provider returned error\",\"code\":429,\"metadata\":{\"raw\":\"particle-ai/particle-1:free is temporarily rate-limited upstream. Please retry shortly, or add your own provider key to use your own limits: [redacted URL]\",\"provider_name\":\"Particle AI\",\"is_byok\":false,\"provider_error_code\":\"fleet_capacity_exhausted\",\"limit_source\":\"upstream_provider_shared_pool\",\"remedy_hint\":\"Retry shortly, add your own provider key to use your own limits ([redacted URL] or route to another provider with provider routing: [redacted URL]\",\"retry_after_seconds\":1,\"retry_after_seconds_raw\":1,\"headers\":{\"Retry-After\":\"1\"}}},\"user_id\":\"user_3JXcoeti8C3vub7SkhY9YcT88fb\"}"
}
```

## Rejection reasons

### 2026-12-28 12:59:52 +0330 · provider_transport · validation-rejected

[Event 8](events/000008-20261228-125952+0330-provider_transport-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "provider_transport",
      "code": "rate_limit",
      "entity": "module",
      "path": [
        "module"
      ],
      "observed": "rate_limit",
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

### 2026-12-28 12:59:55 +0330 · provider_transport · validation-rejected

[Event 13](events/000013-20261228-125955+0330-provider_transport-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "provider_transport",
      "code": "rate_limit",
      "entity": "module",
      "path": [
        "module"
      ],
      "observed": "rate_limit",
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
  "completed": "2026-12-28 12:59:55 +0330",
  "last_completed_stage": "configuration",
  "final_rejection_reason": "rate_limit",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 2,
  "reason": "rate_limit",
  "chain_operations": 0,
  "elapsed_ms": 5165,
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
