# Reading attempt

## Attempt overview

Created 2026-12-29 10:56:20 +0330 (Asia/Tehran). Noted status: rejected.

```
{
  "logging_schema_version": 1,
  "attempt_id": "a7336609-70b1-49ec-ac78-566c9db6128f",
  "parent_attempt_id": null,
  "retry_number": 0,
  "timezone": "Asia/Tehran",
  "source_host": "AryanDesktop",
  "reading_skill_version": "2.6.0",
  "blueprint_version": "2.6.0",
  "cefr_level": "C1",
  "language": "en",
  "provider_and_model": {
    "passage": {
      "digest": "3d50f48fa8701db7c31efbc330a0041b2a8bc8ade9bbcf4db689ee3bb54fdcec",
      "provider": "kilo",
      "model": "particle-ai/particle-1:free"
    },
    "length_repair": {
      "digest": "3d50f48fa8701db7c31efbc330a0041b2a8bc8ade9bbcf4db689ee3bb54fdcec",
      "provider": "kilo",
      "model": "particle-ai/particle-1:free"
    },
    "questions": {
      "digest": "3c877888ab3a5b8b2f6ad3892495a94a07aae8d4e41f0a761404a62c3594fb61",
      "provider": "kilo",
      "model": "particle-ai/particle-1:free"
    },
    "question_feasibility": {
      "digest": "bff9ee36891cc05213fb97c1f93fb54b5d887e25feeed13ac39309b85ec5e5e0",
      "provider": "kilo",
      "model": "particle-ai/particle-1:free"
    },
    "opportunity_review": {
      "digest": "3fac645b48d689f4b3a344a761e4e433d371bfe0c870ea93622a4eb786220ac5",
      "provider": "kilo",
      "model": "particle-ai/particle-1:free"
    },
    "review": {
      "digest": "9b8cdafcd7f5927cba86e96d8324a3e993ff34d6b0e9c566abcf88ce41839ad5",
      "provider": "kilo",
      "model": "particle-ai/particle-1:free"
    },
    "refine": {
      "digest": "b7fcdb4e047def34879dd492280d1d2ef0b19abde33a50b24ea547d377709ac2",
      "provider": "kilo",
      "model": "particle-ai/particle-1:free"
    }
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-29 10:56:21 +0330 · configuration · stage-routes

[Event 2](events/000002-20261229-105621+0330-configuration-stage-routes.json)

```
{
  "passage": {
    "digest": "3d50f48fa8701db7c31efbc330a0041b2a8bc8ade9bbcf4db689ee3bb54fdcec",
    "provider": "kilo",
    "model": "particle-ai/particle-1:free"
  },
  "length_repair": {
    "digest": "3d50f48fa8701db7c31efbc330a0041b2a8bc8ade9bbcf4db689ee3bb54fdcec",
    "provider": "kilo",
    "model": "particle-ai/particle-1:free"
  },
  "questions": {
    "digest": "3c877888ab3a5b8b2f6ad3892495a94a07aae8d4e41f0a761404a62c3594fb61",
    "provider": "kilo",
    "model": "particle-ai/particle-1:free"
  },
  "question_feasibility": {
    "digest": "bff9ee36891cc05213fb97c1f93fb54b5d887e25feeed13ac39309b85ec5e5e0",
    "provider": "kilo",
    "model": "particle-ai/particle-1:free"
  },
  "opportunity_review": {
    "digest": "3fac645b48d689f4b3a344a761e4e433d371bfe0c870ea93622a4eb786220ac5",
    "provider": "kilo",
    "model": "particle-ai/particle-1:free"
  },
  "review": {
    "digest": "9b8cdafcd7f5927cba86e96d8324a3e993ff34d6b0e9c566abcf88ce41839ad5",
    "provider": "kilo",
    "model": "particle-ai/particle-1:free"
  },
  "refine": {
    "digest": "b7fcdb4e047def34879dd492280d1d2ef0b19abde33a50b24ea547d377709ac2",
    "provider": "kilo",
    "model": "particle-ai/particle-1:free"
  }
}
```

### 2026-12-29 10:56:21 +0330 · configuration · assessment-contract

[Event 3](events/000003-20261229-105621+0330-configuration-assessment-contract.json)

```
{
  "module_id": "f9a9318f-7166-47c1-8ce8-3eeffa9978b9",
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
          "max": 750,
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
      "genre": "analytical_essay",
      "topic": "collective memory",
      "purpose": "information_and_argument",
      "words": {
        "min": 600,
        "max": 750,
        "target": 675
      },
      "questions": [],
      "word_budget": [
        67,
        83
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
      "digest": "3d50f48fa8701db7c31efbc330a0041b2a8bc8ade9bbcf4db689ee3bb54fdcec",
      "provider": "kilo",
      "model": "particle-ai/particle-1:free"
    },
    "length_repair": {
      "digest": "3d50f48fa8701db7c31efbc330a0041b2a8bc8ade9bbcf4db689ee3bb54fdcec",
      "provider": "kilo",
      "model": "particle-ai/particle-1:free"
    },
    "questions": {
      "digest": "3c877888ab3a5b8b2f6ad3892495a94a07aae8d4e41f0a761404a62c3594fb61",
      "provider": "kilo",
      "model": "particle-ai/particle-1:free"
    },
    "question_feasibility": {
      "digest": "bff9ee36891cc05213fb97c1f93fb54b5d887e25feeed13ac39309b85ec5e5e0",
      "provider": "kilo",
      "model": "particle-ai/particle-1:free"
    },
    "opportunity_review": {
      "digest": "3fac645b48d689f4b3a344a761e4e433d371bfe0c870ea93622a4eb786220ac5",
      "provider": "kilo",
      "model": "particle-ai/particle-1:free"
    },
    "review": {
      "digest": "9b8cdafcd7f5927cba86e96d8324a3e993ff34d6b0e9c566abcf88ce41839ad5",
      "provider": "kilo",
      "model": "particle-ai/particle-1:free"
    },
    "refine": {
      "digest": "b7fcdb4e047def34879dd492280d1d2ef0b19abde33a50b24ea547d377709ac2",
      "provider": "kilo",
      "model": "particle-ai/particle-1:free"
    }
  },
  "budgets": {
    "operations": 10,
    "http": 10,
    "recovery_attempts": 3,
    "deadline_at": "2026-12-29T07:41:21.227993+00:00"
  }
}
```

## Passage generation

### 2026-12-29 10:56:21 +0330 · passage · operation-started

[Event 5](events/000005-20261229-105621+0330-passage-operation-started.json)

```
{
  "module_id": "f9a9318f-7166-47c1-8ce8-3eeffa9978b9",
  "operation": "generate",
  "request": {
    "_candidate_id": "f9a9318f-7166-47c1-8ce8-3eeffa9978b9",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "analytical_essay",
        "topic": "collective memory",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "questions": [],
        "word_budget": [
          67,
          83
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

### 2026-12-29 10:56:27 +0330 · passage · wire-body

[Event 6](events/000006-20261229-105627+0330-passage-wire-body.json)

```
{
  "status": 429,
  "complete": true,
  "body": "{\"error\":{\"message\":\"Provider returned error\",\"code\":429,\"metadata\":{\"raw\":\"particle-ai/particle-1:free is temporarily rate-limited upstream. Please retry shortly, or add your own provider key to use your own limits: [redacted URL]\",\"provider_name\":\"Particle AI\",\"is_byok\":false,\"provider_error_code\":\"fleet_capacity_exhausted\",\"limit_source\":\"upstream_provider_shared_pool\",\"remedy_hint\":\"Retry shortly, add your own provider key to use your own limits ([redacted URL] or route to another provider with provider routing: [redacted URL]\",\"retry_after_seconds\":1,\"retry_after_seconds_raw\":1,\"headers\":{\"Retry-After\":\"1\"}}},\"user_id\":\"org_2uwFc1szZKyZweUX7pX97kXQf2O\"}"
}
```

## Rejection reasons

### 2026-12-29 10:56:27 +0330 · provider_transport · validation-rejected

[Event 9](events/000009-20261229-105627+0330-provider_transport-validation-rejected.json)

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
  "completed": "2026-12-29 10:56:27 +0330",
  "last_completed_stage": "configuration",
  "final_rejection_reason": "rate_limit",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 1,
  "reason": "rate_limit",
  "chain_operations": 0,
  "elapsed_ms": 6774,
  "usage": {
    "operations": 1,
    "requests_attempted": 1,
    "responses_received": 1,
    "validation_failures": 0
  },
  "stages": {
    "provider_transport": "failed"
  },
  "reported_cost": "Not available"
}
```
