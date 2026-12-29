# Reading attempt

## Attempt overview

Created 2026-12-28 23:17:31 +0330 (Asia/Tehran). Noted status: rejected.

```
{
  "logging_schema_version": 1,
  "attempt_id": "ccec4b70-920b-4cab-91fd-cf153e31b56f",
  "parent_attempt_id": "eda305af-57df-4a2f-8202-5080e6f3d227",
  "retry_number": 1,
  "timezone": "Asia/Tehran",
  "source_host": "AryanDesktop",
  "reading_skill_version": "2.6.0",
  "blueprint_version": "2.6.0",
  "cefr_level": "C1",
  "language": "en",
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

### 2026-12-28 23:17:31 +0330 · configuration · allocation-resolved

[Event 2](events/000002-20261228-231731+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "42f0d202-0472-41a7-92dc-1af4d6d13739",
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
        "difficulty_bands": {
          "R02": "A1",
          "R06": "A2",
          "R01": "B1",
          "R08": "B2",
          "R05": "B2",
          "R07": "C1",
          "R04": "C1",
          "R09": "C2",
          "R03": "C2"
        },
        "paragraphs": {
          "min": 7,
          "max": 9
        },
        "blocks": [
          "short:02,02",
          "ref:06",
          "choice:01",
          "endings:08,05",
          "features:07,04",
          "choice:09",
          "vocab:03"
        ],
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
        "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 question slots.",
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
          "REFERENCE_IDENTIFICATION": 4,
          "MULTIPLE_CHOICE": 4,
          "MATCHING_SENTENCE_ENDINGS": 4,
          "MATCHING_FEATURES": 4,
          "VOCABULARY_IN_CONTEXT": 4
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
      "genre": "criticism",
      "topic": "work and social change",
      "purpose": "information_and_argument",
      "words": {
        "min": 600,
        "max": 750,
        "target": 675
      },
      "questions": [
        {
          "slot": "q-a-1",
          "family": "VOCABULARY_IN_CONTEXT",
          "competency": "R03",
          "difficulty": "C2"
        },
        {
          "slot": "q-a-2",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "group": "g-b"
        },
        {
          "slot": "q-a-3",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "B2",
          "group": "g-b"
        },
        {
          "slot": "q-a-4",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4
        },
        {
          "slot": "q-a-5",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4
        },
        {
          "slot": "q-a-6",
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1"
        },
        {
          "slot": "q-a-7",
          "family": "MATCHING_FEATURES",
          "competency": "R07",
          "difficulty": "C1",
          "group": "g-e"
        },
        {
          "slot": "q-a-8",
          "family": "MATCHING_FEATURES",
          "competency": "R04",
          "difficulty": "C1",
          "group": "g-e"
        },
        {
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "competency": "R09",
          "difficulty": "C2"
        },
        {
          "slot": "q-a-10",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2"
        }
      ],
      "word_budget": [
        67,
        83
      ],
      "groups": [
        {
          "ref": "g-b",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "questions": [
            "q-a-2",
            "q-a-3"
          ]
        },
        {
          "ref": "g-e",
          "family": "MATCHING_FEATURES",
          "questions": [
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
    "operations": 16,
    "http": 16,
    "recovery_attempts": 3,
    "deadline_at": "2026-12-28T20:01:45.835783+00:00"
  }
}
```

## Passage generation

### 2026-12-28 23:17:31 +0330 · passage · operation-started

[Event 4](events/000004-20261228-231731+0330-passage-operation-started.json)

```
{
  "module_id": "42f0d202-0472-41a7-92dc-1af4d6d13739",
  "operation": "generate",
  "request": {
    "_candidate_id": "42f0d202-0472-41a7-92dc-1af4d6d13739",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "criticism",
        "topic": "work and social change",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "questions": [
          {
            "slot": "q-a-1",
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "C2"
          },
          {
            "slot": "q-a-2",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-b"
          },
          {
            "slot": "q-a-3",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-b"
          },
          {
            "slot": "q-a-4",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-5",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-6",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-8",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2"
          },
          {
            "slot": "q-a-10",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          }
        ],
        "word_budget": [
          67,
          83
        ],
        "groups": [
          {
            "ref": "g-b",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-2",
              "q-a-3"
            ]
          },
          {
            "ref": "g-e",
            "family": "MATCHING_FEATURES",
            "questions": [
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
    "defects": [
      {
        "stage": "passage_length_check",
        "code": "passage_repair_no_progress",
        "entity": "passage-a",
        "path": [
          "passages",
          0,
          "paragraphs"
        ],
        "observed": {
          "paragraph_words": [
            100,
            122,
            137,
            140,
            135,
            134,
            139,
            130
          ],
          "passage_words": 1037,
          "distance_to_range": 287,
          "improved": false
        },
        "category": "structural",
        "severity": null,
        "expected": "600–750 prose words; aim for 675",
        "required_correction": "600–750 prose words; aim for 675",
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
      "required_opportunities": [
        {
          "slot": "q-a-1",
          "family": "VOCABULARY_IN_CONTEXT",
          "competency": "R03",
          "difficulty": "C2",
          "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase.",
          "evidence_scope": "contextual",
          "requirement": "A word or phrase whose intended sense is recoverable from surrounding language."
        },
        {
          "slot": "q-a-2",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "group": "g-b",
          "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
          "evidence_scope": "contextual",
          "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
        },
        {
          "slot": "q-a-3",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "B2",
          "group": "g-b",
          "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
          "evidence_scope": "contextual",
          "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
        },
        {
          "slot": "q-a-4",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4,
          "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
          "evidence_scope": "opening",
          "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
        },
        {
          "slot": "q-a-5",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4,
          "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
          "evidence_scope": "opening",
          "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
        },
        {
          "slot": "q-a-6",
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1",
          "reading_operation": "Identify the main message or summarize the text as a whole.",
          "evidence_scope": "whole_passage",
          "requirement": "A coherent central message developed across the passage."
        },
        {
          "slot": "q-a-7",
          "family": "MATCHING_FEATURES",
          "competency": "R07",
          "difficulty": "C1",
          "group": "g-e",
          "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
          "evidence_scope": "whole_passage_search",
          "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views. Make the relevant people, viewpoints or categories distinguishable."
        },
        {
          "slot": "q-a-8",
          "family": "MATCHING_FEATURES",
          "competency": "R04",
          "difficulty": "C1",
          "group": "g-e",
          "reading_operation": "Derive a warranted implication from textual clues.",
          "evidence_scope": "contextual",
          "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Make the relevant people, viewpoints or categories distinguishable."
        },
        {
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "competency": "R09",
          "difficulty": "C2",
          "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
          "evidence_scope": "cross_paragraph",
          "requirement": "Complementary information in separate paragraphs that must be combined."
        },
        {
          "slot": "q-a-10",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2",
          "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
          "evidence_scope": "target_and_antecedent",
          "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
          "requirement": "A referring expression with one defensible antecedent and three credible, difficulty-appropriate alternatives that passage evidence eliminates. Include a prior antecedent of at most four words and three genuine competing antecedents that the text rules out. Integrate the competing entities or concepts naturally in the discourse."
        }
      ]
    },
    "segment": "passage",
    "_http_reserve": 4
  }
}
```

### 2026-12-28 23:17:43 +0330 · passage · wire-body

[Event 5](events/000005-20261228-231743+0330-passage-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229034732-8d7a5339-5f18-4f8e-b5f9-c6fd2800ab4a\",\"object\":\"chat.completion\",\"created\":1798487263,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"passages\\\":{\\\"passage-a\\\":{\\\"slot\\\":\\\"passage-a\\\",\\\"title\\\":\\\"The Hinge That Would Not Close\\\",\\\"paragraphs\\\":[{\\\"ref\\\":\\\"a\\\",\\\"text\\\":\\\"Marta repairs doors in an old factory. She fixes locks, hinges and frames. On Monday she found a note. It said: \\\\\\\"Gate B will stay open.\\\\\\\" The gate was heavy. It had hung there for sixty years. Marta put the note in her pocket and started work.\\\"},{\\\"ref\\\":\\\"b\\\",\\\"text\\\":\\\"The factory once made rope for ships. Then the ships changed, and the rope orders stopped. The owners sold the building to a city agency. The agency rents space to small workshops. Marta is paid by the agency. Her job is to keep the doors safe. Everyone agrees the building must stay open. Nobody agrees on what \\\\\\\"open\\\\\\\" should mean.\\\"},{\\\"ref\\\":\\\"c\\\",\\\"text\\\":\\\"Marta's contract says she repairs damage. It does not say she guards the building. When a hinge breaks, she replaces it. When a lock sticks, she oils it. This work is clear. But the note about Gate B was not a repair order. It was a plan. The agency wanted to remove the gate and widen the entrance. Trucks could then enter. The workshops could receive larger machines. This was progress, the agency said.\\\"},{\\\"ref\\\":\\\"d\\\",\\\"text\\\":\\\"Consider the pottery workshop on the second floor. Its kiln needs a wide, flat route. The potters cannot carry clay up the narrow stairs. Last year they broke forty pieces while moving stock. A new gate would help them. So the plan had a good reason. Even Marta admitted that the potters deserved a fair chance. Their craft was old. Their problem was new.\\\"},{\\\"ref\\\":\\\"e\\\",\\\"text\\\":\\\"But the gate was also a record. It held the marks of every shift worked there. On its lower bar, workers had scratched their names. Children had measured their height against it. When Marta touched the metal, she felt the past. The agency saw a wall that blocked trucks. Marta saw a wall that held memory. Neither view was wrong. They simply looked at different things.\\\"},{\\\"ref\\\":\\\"f\\\",\\\"text\\\":\\\"There was one more difficulty. The gate was not only a gate. It supported the roof above it. Engineers said the wall could come down, but the roof needed new supports first. That would cost more than the agency had planned. So the order to keep the gate open was a delay, not a decision. Marta was told to wait. She was to prevent any repair that might change the gate. This made her uneasy. Her job was to fix things. Now she had to leave something alone.\\\"},{\\\"ref\\\":\\\"g\\\",\\\"text\\\":\\\"Marta wrote a report. She listed the hinge, the roof and the kiln. She did not choose sides. Instead she asked a question. Could the gate remain, and a new entrance be built beside it? The engineers studied the plan. It would cost more, but it would keep the roof safe. It would also let the trucks in. The potters liked this. The agency did not like the cost. Still, it agreed to think about it.\\\"},{\\\"ref\\\":\\\"h\\\",\\\"text\\\":\\\"Social change often looks like a simple choice. Keep the old or build the new. But the choice here was not simple. The gate had a use. The workshops had a need. The roof had a limit. Marta's report did not settle the matter. It only made the parts visible. In the end, the agency chose the slower plan. The gate stayed. A new entrance rose beside it. The potters still had their old mark. And the trucks could finally reach them.\\\"}]}},\\\"blueprint_id\\\":\\\"C1\\\",\\\"blueprint_version\\\":\\\"2.6.0\\\",\\\"draft_version\\\":\\\"2.6.0\\\",\\\"status\\\":\\\"ok\\\"}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":1971,\"completion_tokens\":785,\"total_tokens\":2756,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.000766},\"service_tier\":\"default\"}"
}
```

### 2026-12-28 23:17:43 +0330 · passage · wire-response

[Event 6](events/000006-20261228-231743+0330-passage-wire-response.json)

```
{"passages":{"passage-a":{"slot":"passage-a","title":"The Hinge That Would Not Close","paragraphs":[{"ref":"a","text":"Marta repairs doors in an old factory. She fixes locks, hinges and frames. On Monday she found a note. It said: \"Gate B will stay open.\" The gate was heavy. It had hung there for sixty years. Marta put the note in her pocket and started work."},{"ref":"b","text":"The factory once made rope for ships. Then the ships changed, and the rope orders stopped. The owners sold the building to a city agency. The agency rents space to small workshops. Marta is paid by the agency. Her job is to keep the doors safe. Everyone agrees the building must stay open. Nobody agrees on what \"open\" should mean."},{"ref":"c","text":"Marta's contract says she repairs damage. It does not say she guards the building. When a hinge breaks, she replaces it. When a lock sticks, she oils it. This work is clear. But the note about Gate B was not a repair order. It was a plan. The agency wanted to remove the gate and widen the entrance. Trucks could then enter. The workshops could receive larger machines. This was progress, the agency said."},{"ref":"d","text":"Consider the pottery workshop on the second floor. Its kiln needs a wide, flat route. The potters cannot carry clay up the narrow stairs. Last year they broke forty pieces while moving stock. A new gate would help them. So the plan had a good reason. Even Marta admitted that the potters deserved a fair chance. Their craft was old. Their problem was new."},{"ref":"e","text":"But the gate was also a record. It held the marks of every shift worked there. On its lower bar, workers had scratched their names. Children had measured their height against it. When Marta touched the metal, she felt the past. The agency saw a wall that blocked trucks. Marta saw a wall that held memory. Neither view was wrong. They simply looked at different things."},{"ref":"f","text":"There was one more difficulty. The gate was not only a gate. It supported the roof above it. Engineers said the wall could come down, but the roof needed new supports first. That would cost more than the agency had planned. So the order to keep the gate open was a delay, not a decision. Marta was told to wait. She was to prevent any repair that might change the gate. This made her uneasy. Her job was to fix things. Now she had to leave something alone."},{"ref":"g","text":"Marta wrote a report. She listed the hinge, the roof and the kiln. She did not choose sides. Instead she asked a question. Could the gate remain, and a new entrance be built beside it? The engineers studied the plan. It would cost more, but it would keep the roof safe. It would also let the trucks in. The potters liked this. The agency did not like the cost. Still, it agreed to think about it."},{"ref":"h","text":"Social change often looks like a simple choice. Keep the old or build the new. But the choice here was not simple. The gate had a use. The workshops had a need. The roof had a limit. Marta's report did not settle the matter. It only made the parts visible. In the end, the agency chose the slower plan. The gate stayed. A new entrance rose beside it. The potters still had their old mark. And the trucks could finally reach them."}]}},"blueprint_id":"C1","blueprint_version":"2.6.0","draft_version":"2.6.0","status":"ok"}
```

### 2026-12-28 23:17:43 +0330 · passage · decoded-response

[Event 8](events/000008-20261228-231743+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "The Hinge That Would Not Close",
      "paragraphs": [
        {
          "ref": "a",
          "text": "Marta repairs doors in an old factory. She fixes locks, hinges and frames. On Monday she found a note. It said: \"Gate B will stay open.\" The gate was heavy. It had hung there for sixty years. Marta put the note in her pocket and started work."
        },
        {
          "ref": "b",
          "text": "The factory once made rope for ships. Then the ships changed, and the rope orders stopped. The owners sold the building to a city agency. The agency rents space to small workshops. Marta is paid by the agency. Her job is to keep the doors safe. Everyone agrees the building must stay open. Nobody agrees on what \"open\" should mean."
        },
        {
          "ref": "c",
          "text": "Marta's contract says she repairs damage. It does not say she guards the building. When a hinge breaks, she replaces it. When a lock sticks, she oils it. This work is clear. But the note about Gate B was not a repair order. It was a plan. The agency wanted to remove the gate and widen the entrance. Trucks could then enter. The workshops could receive larger machines. This was progress, the agency said."
        },
        {
          "ref": "d",
          "text": "Consider the pottery workshop on the second floor. Its kiln needs a wide, flat route. The potters cannot carry clay up the narrow stairs. Last year they broke forty pieces while moving stock. A new gate would help them. So the plan had a good reason. Even Marta admitted that the potters deserved a fair chance. Their craft was old. Their problem was new."
        },
        {
          "ref": "e",
          "text": "But the gate was also a record. It held the marks of every shift worked there. On its lower bar, workers had scratched their names. Children had measured their height against it. When Marta touched the metal, she felt the past. The agency saw a wall that blocked trucks. Marta saw a wall that held memory. Neither view was wrong. They simply looked at different things."
        },
        {
          "ref": "f",
          "text": "There was one more difficulty. The gate was not only a gate. It supported the roof above it. Engineers said the wall could come down, but the roof needed new supports first. That would cost more than the agency had planned. So the order to keep the gate open was a delay, not a decision. Marta was told to wait. She was to prevent any repair that might change the gate. This made her uneasy. Her job was to fix things. Now she had to leave something alone."
        },
        {
          "ref": "g",
          "text": "Marta wrote a report. She listed the hinge, the roof and the kiln. She did not choose sides. Instead she asked a question. Could the gate remain, and a new entrance be built beside it? The engineers studied the plan. It would cost more, but it would keep the roof safe. It would also let the trucks in. The potters liked this. The agency did not like the cost. Still, it agreed to think about it."
        },
        {
          "ref": "h",
          "text": "Social change often looks like a simple choice. Keep the old or build the new. But the choice here was not simple. The gate had a use. The workshops had a need. The roof had a limit. Marta's report did not settle the matter. It only made the parts visible. In the end, the agency chose the slower plan. The gate stayed. A new entrance rose beside it. The potters still had their old mark. And the trucks could finally reach them."
        }
      ]
    }
  ],
  "blueprint_id": "C1",
  "blueprint_version": "2.6.0",
  "draft_version": "2.6.0",
  "status": "ok"
}
```

### 2026-12-28 23:17:43 +0330 · passage · operation-started

[Event 11](events/000011-20261228-231743+0330-passage-operation-started.json)

```
{
  "module_id": "42f0d202-0472-41a7-92dc-1af4d6d13739",
  "operation": "generate",
  "request": {
    "_candidate_id": "42f0d202-0472-41a7-92dc-1af4d6d13739",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "criticism",
        "topic": "work and social change",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "questions": [
          {
            "slot": "q-a-1",
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "C2"
          },
          {
            "slot": "q-a-2",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-b"
          },
          {
            "slot": "q-a-3",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-b"
          },
          {
            "slot": "q-a-4",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-5",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-6",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-8",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2"
          },
          {
            "slot": "q-a-10",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          }
        ],
        "word_budget": [
          67,
          83
        ],
        "groups": [
          {
            "ref": "g-b",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-2",
              "q-a-3"
            ]
          },
          {
            "ref": "g-e",
            "family": "MATCHING_FEATURES",
            "questions": [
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
    "defects": [
      {
        "stage": "draft_schema",
        "code": "schema_validation",
        "entity": "module",
        "path": [
          "<field>"
        ],
        "observed": "extra_forbidden",
        "category": "contract",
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
        "recoverability": "retry_response"
      },
      {
        "stage": "draft_schema",
        "code": "schema_validation",
        "entity": "module",
        "path": [
          "module"
        ],
        "observed": "extra_forbidden",
        "category": "contract",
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
        "recoverability": "retry_response"
      },
      {
        "stage": "draft_schema",
        "code": "schema_validation",
        "entity": "module",
        "path": [
          "<field>"
        ],
        "observed": "extra_forbidden",
        "category": "contract",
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
        "recoverability": "retry_response"
      },
      {
        "stage": "draft_schema",
        "code": "schema_validation",
        "entity": "module",
        "path": [
          "module"
        ],
        "observed": "extra_forbidden",
        "category": "contract",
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
        "recoverability": "retry_response"
      }
    ],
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
      "required_opportunities": [
        {
          "slot": "q-a-1",
          "family": "VOCABULARY_IN_CONTEXT",
          "competency": "R03",
          "difficulty": "C2",
          "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase.",
          "evidence_scope": "contextual",
          "requirement": "A word or phrase whose intended sense is recoverable from surrounding language."
        },
        {
          "slot": "q-a-2",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "group": "g-b",
          "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
          "evidence_scope": "contextual",
          "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
        },
        {
          "slot": "q-a-3",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "B2",
          "group": "g-b",
          "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
          "evidence_scope": "contextual",
          "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
        },
        {
          "slot": "q-a-4",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4,
          "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
          "evidence_scope": "opening",
          "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
        },
        {
          "slot": "q-a-5",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4,
          "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
          "evidence_scope": "opening",
          "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
        },
        {
          "slot": "q-a-6",
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1",
          "reading_operation": "Identify the main message or summarize the text as a whole.",
          "evidence_scope": "whole_passage",
          "requirement": "A coherent central message developed across the passage."
        },
        {
          "slot": "q-a-7",
          "family": "MATCHING_FEATURES",
          "competency": "R07",
          "difficulty": "C1",
          "group": "g-e",
          "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
          "evidence_scope": "whole_passage_search",
          "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views. Make the relevant people, viewpoints or categories distinguishable."
        },
        {
          "slot": "q-a-8",
          "family": "MATCHING_FEATURES",
          "competency": "R04",
          "difficulty": "C1",
          "group": "g-e",
          "reading_operation": "Derive a warranted implication from textual clues.",
          "evidence_scope": "contextual",
          "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Make the relevant people, viewpoints or categories distinguishable."
        },
        {
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "competency": "R09",
          "difficulty": "C2",
          "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
          "evidence_scope": "cross_paragraph",
          "requirement": "Complementary information in separate paragraphs that must be combined."
        },
        {
          "slot": "q-a-10",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2",
          "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
          "evidence_scope": "target_and_antecedent",
          "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
          "requirement": "A referring expression with one defensible antecedent and three credible, difficulty-appropriate alternatives that passage evidence eliminates. Include a prior antecedent of at most four words and three genuine competing antecedents that the text rules out. Integrate the competing entities or concepts naturally in the discourse."
        }
      ]
    },
    "segment": "passage",
    "_http_reserve": 4
  }
}
```

### 2026-12-28 23:17:59 +0330 · passage · wire-body

[Event 12](events/000012-20261228-231759+0330-passage-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229034745-78505250-7d8b-4e00-90ae-8819ae108d7c\",\"object\":\"chat.completion\",\"created\":1798487278,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"passages\\\":{\\\"passage-a\\\":{\\\"slot\\\":\\\"passage-a\\\",\\\"title\\\":\\\"Rebuilding Work After the Factory Gates Close\\\",\\\"paragraphs\\\":[{\\\"ref\\\":\\\"a\\\",\\\"text\\\":\\\"Rosa turned off the sewing machine and heard the plant hooter die. That was at four o'clock on a Friday. By six, she had signed for a severance envelope and joined the queue at the benefits office. Her town, named Meridan, once made upholstery fabric for half the furniture chains in the country. The mill counted three thousand workers in 1990 and now counts none.\\\"},{\\\"ref\\\":\\\"b\\\",\\\"text\\\":\\\"Carmakers automated. Cheap imports arrived by container. Furniture firms moved their orders to towns where labour was cheaper and unions weaker, and Meridan's advantage in skilled hands dissolved almost overnight. Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse. Her story is not unusual, and that is precisely what makes it a public problem rather than a private misfortune.\\\"},{\\\"ref\\\":\\\"c\\\",\\\"text\\\":\\\"The question that policy tends to frame as a shortage of jobs is in fact a shortage of transition. When a single employer collapses, the skills of hundreds of people do not become worthless; they become unreadable to the systems that hire. A former supervisor's twenty years of coordinating shifts rarely appears on an online application form, because the form asks for keywords, not judgment. What Meridan lacked was not capability but a mechanism for converting capability into recognisable credentials and credible introductions.\\\"},{\\\"ref\\\":\\\"d\\\",\\\"text\\\":\\\"Consider the training centre that opened beside the old mill in 2004. It promised to 'future-proof' the town with courses in coding and logistics. Enrolment was high for two years; completion was low. Trainees who had spent decades on production lines found sitting at screens all day alien, and local employers rarely hired graduates over applicants with recent experience. The centre's director later admitted that the curriculum had been designed by consultants who had never visited the town, a mistake that turned a reasonable idea into a wasted building.\\\"},{\\\"ref\\\":\\\"e\\\",\\\"text\\\":\\\"Contrast this with the credit union two streets away. It began offering small loans to laid-off workers in the same year. The staff knew every borrower; they assessed character and repair skills rather than credit scores alone. Several of those borrowers started small repair garages and upholstery workshops that survived when the large plants did not. The credit union did not create more jobs in the aggregate, but it changed who got to try, and that changed who succeeded.\\\"},{\\\"ref\\\":\\\"f\\\",\\\"text\\\":\\\"This is not an argument for cutting job-search obligations, nor for sentimentalising small business. Some workers cannot retrain, some towns cannot diversify, and the credit union's loans carried real risk. What it suggests is narrower but sharper: transition programmes succeed when they preserve a person's history instead of asking them to discard it. A curriculum aimed at strangers may raise enrolment figures while quietly wasting both public money and the remaining working years of people who were never given a fair assessment of what they already knew.\\\"},{\\\"ref\\\":\\\"g\\\",\\\"text\\\":\\\"Rosa eventually became a shift leader at the warehouse, the same role she had held at the mill under a different name. The work did not pay enough, and it did not restore the town. Yet it preserved her habits of planning and teaching others, and those habits kept a crew together through two difficult winters. Her dignity survived not because a programme rescued her but because one employer, briefly and imperfectly, recognised what her previous employers had trained and then abandoned.\\\"},{\\\"ref\\\":\\\"h\\\",\\\"text\\\":\\\"Places like Meridan are often discussed as problems of economic geography: capital moves, workers stay, and the two drift apart. A more honest account treats the gap as a failure of translation. The skills are there; the forums, references and institutions that once made them legible have gone. Rebuilding them is slower, less photogenic and more dependent on local judgment than most policy announcements admit. Yet without that work, the next plant closure will not merely end jobs. It will render the next Rosa unreadable to every employer who might have hired her.\\\"}]}}}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":2268,\"completion_tokens\":857,\"total_tokens\":3125,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.000854},\"service_tier\":\"default\"}"
}
```

### 2026-12-28 23:17:59 +0330 · passage · wire-response

[Event 13](events/000013-20261228-231759+0330-passage-wire-response.json)

```
{"passages":{"passage-a":{"slot":"passage-a","title":"Rebuilding Work After the Factory Gates Close","paragraphs":[{"ref":"a","text":"Rosa turned off the sewing machine and heard the plant hooter die. That was at four o'clock on a Friday. By six, she had signed for a severance envelope and joined the queue at the benefits office. Her town, named Meridan, once made upholstery fabric for half the furniture chains in the country. The mill counted three thousand workers in 1990 and now counts none."},{"ref":"b","text":"Carmakers automated. Cheap imports arrived by container. Furniture firms moved their orders to towns where labour was cheaper and unions weaker, and Meridan's advantage in skilled hands dissolved almost overnight. Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse. Her story is not unusual, and that is precisely what makes it a public problem rather than a private misfortune."},{"ref":"c","text":"The question that policy tends to frame as a shortage of jobs is in fact a shortage of transition. When a single employer collapses, the skills of hundreds of people do not become worthless; they become unreadable to the systems that hire. A former supervisor's twenty years of coordinating shifts rarely appears on an online application form, because the form asks for keywords, not judgment. What Meridan lacked was not capability but a mechanism for converting capability into recognisable credentials and credible introductions."},{"ref":"d","text":"Consider the training centre that opened beside the old mill in 2004. It promised to 'future-proof' the town with courses in coding and logistics. Enrolment was high for two years; completion was low. Trainees who had spent decades on production lines found sitting at screens all day alien, and local employers rarely hired graduates over applicants with recent experience. The centre's director later admitted that the curriculum had been designed by consultants who had never visited the town, a mistake that turned a reasonable idea into a wasted building."},{"ref":"e","text":"Contrast this with the credit union two streets away. It began offering small loans to laid-off workers in the same year. The staff knew every borrower; they assessed character and repair skills rather than credit scores alone. Several of those borrowers started small repair garages and upholstery workshops that survived when the large plants did not. The credit union did not create more jobs in the aggregate, but it changed who got to try, and that changed who succeeded."},{"ref":"f","text":"This is not an argument for cutting job-search obligations, nor for sentimentalising small business. Some workers cannot retrain, some towns cannot diversify, and the credit union's loans carried real risk. What it suggests is narrower but sharper: transition programmes succeed when they preserve a person's history instead of asking them to discard it. A curriculum aimed at strangers may raise enrolment figures while quietly wasting both public money and the remaining working years of people who were never given a fair assessment of what they already knew."},{"ref":"g","text":"Rosa eventually became a shift leader at the warehouse, the same role she had held at the mill under a different name. The work did not pay enough, and it did not restore the town. Yet it preserved her habits of planning and teaching others, and those habits kept a crew together through two difficult winters. Her dignity survived not because a programme rescued her but because one employer, briefly and imperfectly, recognised what her previous employers had trained and then abandoned."},{"ref":"h","text":"Places like Meridan are often discussed as problems of economic geography: capital moves, workers stay, and the two drift apart. A more honest account treats the gap as a failure of translation. The skills are there; the forums, references and institutions that once made them legible have gone. Rebuilding them is slower, less photogenic and more dependent on local judgment than most policy announcements admit. Yet without that work, the next plant closure will not merely end jobs. It will render the next Rosa unreadable to every employer who might have hired her."}]}}}
```

### 2026-12-28 23:17:59 +0330 · passage · decoded-response

[Event 15](events/000015-20261228-231759+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "Rebuilding Work After the Factory Gates Close",
      "paragraphs": [
        {
          "ref": "a",
          "text": "Rosa turned off the sewing machine and heard the plant hooter die. That was at four o'clock on a Friday. By six, she had signed for a severance envelope and joined the queue at the benefits office. Her town, named Meridan, once made upholstery fabric for half the furniture chains in the country. The mill counted three thousand workers in 1990 and now counts none."
        },
        {
          "ref": "b",
          "text": "Carmakers automated. Cheap imports arrived by container. Furniture firms moved their orders to towns where labour was cheaper and unions weaker, and Meridan's advantage in skilled hands dissolved almost overnight. Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse. Her story is not unusual, and that is precisely what makes it a public problem rather than a private misfortune."
        },
        {
          "ref": "c",
          "text": "The question that policy tends to frame as a shortage of jobs is in fact a shortage of transition. When a single employer collapses, the skills of hundreds of people do not become worthless; they become unreadable to the systems that hire. A former supervisor's twenty years of coordinating shifts rarely appears on an online application form, because the form asks for keywords, not judgment. What Meridan lacked was not capability but a mechanism for converting capability into recognisable credentials and credible introductions."
        },
        {
          "ref": "d",
          "text": "Consider the training centre that opened beside the old mill in 2004. It promised to 'future-proof' the town with courses in coding and logistics. Enrolment was high for two years; completion was low. Trainees who had spent decades on production lines found sitting at screens all day alien, and local employers rarely hired graduates over applicants with recent experience. The centre's director later admitted that the curriculum had been designed by consultants who had never visited the town, a mistake that turned a reasonable idea into a wasted building."
        },
        {
          "ref": "e",
          "text": "Contrast this with the credit union two streets away. It began offering small loans to laid-off workers in the same year. The staff knew every borrower; they assessed character and repair skills rather than credit scores alone. Several of those borrowers started small repair garages and upholstery workshops that survived when the large plants did not. The credit union did not create more jobs in the aggregate, but it changed who got to try, and that changed who succeeded."
        },
        {
          "ref": "f",
          "text": "This is not an argument for cutting job-search obligations, nor for sentimentalising small business. Some workers cannot retrain, some towns cannot diversify, and the credit union's loans carried real risk. What it suggests is narrower but sharper: transition programmes succeed when they preserve a person's history instead of asking them to discard it. A curriculum aimed at strangers may raise enrolment figures while quietly wasting both public money and the remaining working years of people who were never given a fair assessment of what they already knew."
        },
        {
          "ref": "g",
          "text": "Rosa eventually became a shift leader at the warehouse, the same role she had held at the mill under a different name. The work did not pay enough, and it did not restore the town. Yet it preserved her habits of planning and teaching others, and those habits kept a crew together through two difficult winters. Her dignity survived not because a programme rescued her but because one employer, briefly and imperfectly, recognised what her previous employers had trained and then abandoned."
        },
        {
          "ref": "h",
          "text": "Places like Meridan are often discussed as problems of economic geography: capital moves, workers stay, and the two drift apart. A more honest account treats the gap as a failure of translation. The skills are there; the forums, references and institutions that once made them legible have gone. Rebuilding them is slower, less photogenic and more dependent on local judgment than most policy announcements admit. Yet without that work, the next plant closure will not merely end jobs. It will render the next Rosa unreadable to every employer who might have hired her."
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:17:59 +0330 · passage · validated-response

[Event 16](events/000016-20261228-231759+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "Rebuilding Work After the Factory Gates Close",
      "paragraphs": [
        {
          "ref": "a",
          "text": "Rosa turned off the sewing machine and heard the plant hooter die. That was at four o'clock on a Friday. By six, she had signed for a severance envelope and joined the queue at the benefits office. Her town, named Meridan, once made upholstery fabric for half the furniture chains in the country. The mill counted three thousand workers in 1990 and now counts none."
        },
        {
          "ref": "b",
          "text": "Carmakers automated. Cheap imports arrived by container. Furniture firms moved their orders to towns where labour was cheaper and unions weaker, and Meridan's advantage in skilled hands dissolved almost overnight. Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse. Her story is not unusual, and that is precisely what makes it a public problem rather than a private misfortune."
        },
        {
          "ref": "c",
          "text": "The question that policy tends to frame as a shortage of jobs is in fact a shortage of transition. When a single employer collapses, the skills of hundreds of people do not become worthless; they become unreadable to the systems that hire. A former supervisor's twenty years of coordinating shifts rarely appears on an online application form, because the form asks for keywords, not judgment. What Meridan lacked was not capability but a mechanism for converting capability into recognisable credentials and credible introductions."
        },
        {
          "ref": "d",
          "text": "Consider the training centre that opened beside the old mill in 2004. It promised to 'future-proof' the town with courses in coding and logistics. Enrolment was high for two years; completion was low. Trainees who had spent decades on production lines found sitting at screens all day alien, and local employers rarely hired graduates over applicants with recent experience. The centre's director later admitted that the curriculum had been designed by consultants who had never visited the town, a mistake that turned a reasonable idea into a wasted building."
        },
        {
          "ref": "e",
          "text": "Contrast this with the credit union two streets away. It began offering small loans to laid-off workers in the same year. The staff knew every borrower; they assessed character and repair skills rather than credit scores alone. Several of those borrowers started small repair garages and upholstery workshops that survived when the large plants did not. The credit union did not create more jobs in the aggregate, but it changed who got to try, and that changed who succeeded."
        },
        {
          "ref": "f",
          "text": "This is not an argument for cutting job-search obligations, nor for sentimentalising small business. Some workers cannot retrain, some towns cannot diversify, and the credit union's loans carried real risk. What it suggests is narrower but sharper: transition programmes succeed when they preserve a person's history instead of asking them to discard it. A curriculum aimed at strangers may raise enrolment figures while quietly wasting both public money and the remaining working years of people who were never given a fair assessment of what they already knew."
        },
        {
          "ref": "g",
          "text": "Rosa eventually became a shift leader at the warehouse, the same role she had held at the mill under a different name. The work did not pay enough, and it did not restore the town. Yet it preserved her habits of planning and teaching others, and those habits kept a crew together through two difficult winters. Her dignity survived not because a programme rescued her but because one employer, briefly and imperfectly, recognised what her previous employers had trained and then abandoned."
        },
        {
          "ref": "h",
          "text": "Places like Meridan are often discussed as problems of economic geography: capital moves, workers stay, and the two drift apart. A more honest account treats the gap as a failure of translation. The skills are there; the forums, references and institutions that once made them legible have gone. Rebuilding them is slower, less photogenic and more dependent on local judgment than most policy announcements admit. Yet without that work, the next plant closure will not merely end jobs. It will render the next Rosa unreadable to every employer who might have hired her."
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:17:59 +0330 · passage · passage-validation

[Event 18](events/000018-20261228-231759+0330-passage-passage-validation.json)

```
{
  "paragraph_words": [
    65,
    75,
    83,
    89,
    79,
    87,
    82,
    93
  ],
  "passage_words": 653,
  "paragraph_count": 8,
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

## Question generation

### 2026-12-28 23:18:00 +0330 · question_feasibility · operation-started

[Event 19](events/000019-20261228-231800+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "42f0d202-0472-41a7-92dc-1af4d6d13739",
  "operation": "generate",
  "request": {
    "_candidate_id": "42f0d202-0472-41a7-92dc-1af4d6d13739",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "criticism",
        "topic": "work and social change",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "questions": [
          {
            "slot": "q-a-1",
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "C2"
          },
          {
            "slot": "q-a-2",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-b"
          },
          {
            "slot": "q-a-3",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-b"
          },
          {
            "slot": "q-a-4",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-5",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-6",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-8",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2"
          },
          {
            "slot": "q-a-10",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          }
        ],
        "word_budget": [
          67,
          83
        ],
        "groups": [
          {
            "ref": "g-b",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-2",
              "q-a-3"
            ]
          },
          {
            "ref": "g-e",
            "family": "MATCHING_FEATURES",
            "questions": [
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
    "defects": [
      {
        "stage": "passage_length_check",
        "code": "passage_repair_no_progress",
        "entity": "passage-a",
        "path": [
          "passages",
          0,
          "paragraphs"
        ],
        "observed": {
          "paragraph_words": [
            100,
            122,
            137,
            140,
            135,
            134,
            139,
            130
          ],
          "passage_words": 1037,
          "distance_to_range": 287,
          "improved": false
        },
        "category": "structural",
        "severity": null,
        "expected": "600–750 prose words; aim for 675",
        "required_correction": "600–750 prose words; aim for 675",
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
    "frozen_passages": [
      {
        "slot": "passage-a",
        "title": "Rebuilding Work After the Factory Gates Close",
        "paragraphs": [
          {
            "ref": "a",
            "text": "Rosa turned off the sewing machine and heard the plant hooter die. That was at four o'clock on a Friday. By six, she had signed for a severance envelope and joined the queue at the benefits office. Her town, named Meridan, once made upholstery fabric for half the furniture chains in the country. The mill counted three thousand workers in 1990 and now counts none."
          },
          {
            "ref": "b",
            "text": "Carmakers automated. Cheap imports arrived by container. Furniture firms moved their orders to towns where labour was cheaper and unions weaker, and Meridan's advantage in skilled hands dissolved almost overnight. Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse. Her story is not unusual, and that is precisely what makes it a public problem rather than a private misfortune."
          },
          {
            "ref": "c",
            "text": "The question that policy tends to frame as a shortage of jobs is in fact a shortage of transition. When a single employer collapses, the skills of hundreds of people do not become worthless; they become unreadable to the systems that hire. A former supervisor's twenty years of coordinating shifts rarely appears on an online application form, because the form asks for keywords, not judgment. What Meridan lacked was not capability but a mechanism for converting capability into recognisable credentials and credible introductions."
          },
          {
            "ref": "d",
            "text": "Consider the training centre that opened beside the old mill in 2004. It promised to 'future-proof' the town with courses in coding and logistics. Enrolment was high for two years; completion was low. Trainees who had spent decades on production lines found sitting at screens all day alien, and local employers rarely hired graduates over applicants with recent experience. The centre's director later admitted that the curriculum had been designed by consultants who had never visited the town, a mistake that turned a reasonable idea into a wasted building."
          },
          {
            "ref": "e",
            "text": "Contrast this with the credit union two streets away. It began offering small loans to laid-off workers in the same year. The staff knew every borrower; they assessed character and repair skills rather than credit scores alone. Several of those borrowers started small repair garages and upholstery workshops that survived when the large plants did not. The credit union did not create more jobs in the aggregate, but it changed who got to try, and that changed who succeeded."
          },
          {
            "ref": "f",
            "text": "This is not an argument for cutting job-search obligations, nor for sentimentalising small business. Some workers cannot retrain, some towns cannot diversify, and the credit union's loans carried real risk. What it suggests is narrower but sharper: transition programmes succeed when they preserve a person's history instead of asking them to discard it. A curriculum aimed at strangers may raise enrolment figures while quietly wasting both public money and the remaining working years of people who were never given a fair assessment of what they already knew."
          },
          {
            "ref": "g",
            "text": "Rosa eventually became a shift leader at the warehouse, the same role she had held at the mill under a different name. The work did not pay enough, and it did not restore the town. Yet it preserved her habits of planning and teaching others, and those habits kept a crew together through two difficult winters. Her dignity survived not because a programme rescued her but because one employer, briefly and imperfectly, recognised what her previous employers had trained and then abandoned."
          },
          {
            "ref": "h",
            "text": "Places like Meridan are often discussed as problems of economic geography: capital moves, workers stay, and the two drift apart. A more honest account treats the gap as a failure of translation. The skills are there; the forums, references and institutions that once made them legible have gone. Rebuilding them is slower, less photogenic and more dependent on local judgment than most policy announcements admit. Yet without that work, the next plant closure will not merely end jobs. It will render the next Rosa unreadable to every employer who might have hired her."
          }
        ]
      }
    ],
    "passage_version": "75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 66,
        "text": "Rosa turned off the sewing machine and heard the plant hooter die."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 67,
        "end": 104,
        "text": "That was at four o'clock on a Friday."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 105,
        "end": 197,
        "text": "By six, she had signed for a severance envelope and joined the queue at the benefits office."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 198,
        "end": 296,
        "text": "Her town, named Meridan, once made upholstery fabric for half the furniture chains in the country."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 297,
        "end": 365,
        "text": "The mill counted three thousand workers in 1990 and now counts none."
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 20,
        "text": "Carmakers automated."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 21,
        "end": 56,
        "text": "Cheap imports arrived by container."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 57,
        "end": 213,
        "text": "Furniture firms moved their orders to towns where labour was cheaper and unions weaker, and Meridan's advantage in skilled hands dissolved almost overnight."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 214,
        "end": 377,
        "text": "Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 378,
        "end": 490,
        "text": "Her story is not unusual, and that is precisely what makes it a public problem rather than a private misfortune."
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 98,
        "text": "The question that policy tends to frame as a shortage of jobs is in fact a shortage of transition."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 99,
        "end": 239,
        "text": "When a single employer collapses, the skills of hundreds of people do not become worthless; they become unreadable to the systems that hire."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 240,
        "end": 393,
        "text": "A former supervisor's twenty years of coordinating shifts rarely appears on an online application form, because the form asks for keywords, not judgment."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 394,
        "end": 532,
        "text": "What Meridan lacked was not capability but a mechanism for converting capability into recognisable credentials and credible introductions."
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 69,
        "text": "Consider the training centre that opened beside the old mill in 2004."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 70,
        "end": 146,
        "text": "It promised to 'future-proof' the town with courses in coding and logistics."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 147,
        "end": 200,
        "text": "Enrolment was high for two years; completion was low."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 201,
        "end": 374,
        "text": "Trainees who had spent decades on production lines found sitting at screens all day alien, and local employers rarely hired graduates over applicants with recent experience."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 375,
        "end": 560,
        "text": "The centre's director later admitted that the curriculum had been designed by consultants who had never visited the town, a mistake that turned a reasonable idea into a wasted building."
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 53,
        "text": "Contrast this with the credit union two streets away."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 54,
        "end": 121,
        "text": "It began offering small loans to laid-off workers in the same year."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 122,
        "end": 227,
        "text": "The staff knew every borrower; they assessed character and repair skills rather than credit scores alone."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 228,
        "end": 353,
        "text": "Several of those borrowers started small repair garages and upholstery workshops that survived when the large plants did not."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 354,
        "end": 476,
        "text": "The credit union did not create more jobs in the aggregate, but it changed who got to try, and that changed who succeeded."
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 100,
        "text": "This is not an argument for cutting job-search obligations, nor for sentimentalising small business."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 101,
        "end": 206,
        "text": "Some workers cannot retrain, some towns cannot diversify, and the credit union's loans carried real risk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 207,
        "end": 354,
        "text": "What it suggests is narrower but sharper: transition programmes succeed when they preserve a person's history instead of asking them to discard it."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 355,
        "end": 562,
        "text": "A curriculum aimed at strangers may raise enrolment figures while quietly wasting both public money and the remaining working years of people who were never given a fair assessment of what they already knew."
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 118,
        "text": "Rosa eventually became a shift leader at the warehouse, the same role she had held at the mill under a different name."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 119,
        "end": 180,
        "text": "The work did not pay enough, and it did not restore the town."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 181,
        "end": 310,
        "text": "Yet it preserved her habits of planning and teaching others, and those habits kept a crew together through two difficult winters."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 311,
        "end": 489,
        "text": "Her dignity survived not because a programme rescued her but because one employer, briefly and imperfectly, recognised what her previous employers had trained and then abandoned."
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 128,
        "text": "Places like Meridan are often discussed as problems of economic geography: capital moves, workers stay, and the two drift apart."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 129,
        "end": 194,
        "text": "A more honest account treats the gap as a failure of translation."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 195,
        "end": 295,
        "text": "The skills are there; the forums, references and institutions that once made them legible have gone."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 296,
        "end": 413,
        "text": "Rebuilding them is slower, less photogenic and more dependent on local judgment than most policy announcements admit."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 414,
        "end": 485,
        "text": "Yet without that work, the next plant closure will not merely end jobs."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 486,
        "end": 569,
        "text": "It will render the next Rosa unreadable to every employer who might have hired her."
      }
    ],
    "slot_requirements": [
      {
        "slot": "q-a-1",
        "family": "VOCABULARY_IN_CONTEXT",
        "competency": "R03",
        "difficulty": "C2",
        "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase.",
        "evidence_scope": "contextual",
        "requirement": "A word or phrase whose intended sense is recoverable from surrounding language."
      },
      {
        "slot": "q-a-2",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R08",
        "difficulty": "B2",
        "group": "g-b",
        "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
        "evidence_scope": "contextual",
        "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-3",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R05",
        "difficulty": "B2",
        "group": "g-b",
        "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
        "evidence_scope": "contextual",
        "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-4",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "max_words": 4,
        "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
        "evidence_scope": "opening",
        "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
      },
      {
        "slot": "q-a-5",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "max_words": 4,
        "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
        "evidence_scope": "opening",
        "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
      },
      {
        "slot": "q-a-6",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "reading_operation": "Identify the main message or summarize the text as a whole.",
        "evidence_scope": "whole_passage",
        "requirement": "A coherent central message developed across the passage."
      },
      {
        "slot": "q-a-7",
        "family": "MATCHING_FEATURES",
        "competency": "R07",
        "difficulty": "C1",
        "group": "g-e",
        "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
        "evidence_scope": "whole_passage_search",
        "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-8",
        "family": "MATCHING_FEATURES",
        "competency": "R04",
        "difficulty": "C1",
        "group": "g-e",
        "reading_operation": "Derive a warranted implication from textual clues.",
        "evidence_scope": "contextual",
        "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-9",
        "family": "MULTIPLE_CHOICE",
        "competency": "R09",
        "difficulty": "C2",
        "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
        "evidence_scope": "cross_paragraph",
        "requirement": "Complementary information in separate paragraphs that must be combined."
      },
      {
        "slot": "q-a-10",
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "A2",
        "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
        "evidence_scope": "target_and_antecedent",
        "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
        "requirement": "A referring expression with one defensible antecedent and three credible, difficulty-appropriate alternatives that passage evidence eliminates. Include a prior antecedent of at most four words and three genuine competing antecedents that the text rules out. Integrate the competing entities or concepts naturally in the discourse."
      }
    ],
    "pronoun_coordinates": {
      "a2": [
        [
          67,
          71,
          "That"
        ]
      ],
      "a3": [
        [
          113,
          116,
          "she"
        ]
      ],
      "a4": [
        [
          198,
          201,
          "Her"
        ]
      ],
      "b3": [
        [
          79,
          84,
          "their"
        ]
      ],
      "b4": [
        [
          219,
          226,
          "herself"
        ],
        [
          244,
          247,
          "she"
        ],
        [
          325,
          328,
          "she"
        ]
      ],
      "b5": [
        [
          378,
          381,
          "Her"
        ],
        [
          408,
          412,
          "that"
        ],
        [
          437,
          439,
          "it"
        ]
      ],
      "c1": [
        [
          13,
          17,
          "that"
        ]
      ],
      "c2": [
        [
          191,
          195,
          "they"
        ],
        [
          229,
          233,
          "that"
        ]
      ],
      "d1": [
        [
          29,
          33,
          "that"
        ]
      ],
      "d2": [
        [
          70,
          72,
          "It"
        ]
      ],
      "d4": [
        [
          210,
          213,
          "who"
        ]
      ],
      "d5": [
        [
          412,
          416,
          "that"
        ],
        [
          465,
          468,
          "who"
        ],
        [
          507,
          511,
          "that"
        ]
      ],
      "e1": [
        [
          9,
          13,
          "this"
        ]
      ],
      "e2": [
        [
          54,
          56,
          "It"
        ]
      ],
      "e3": [
        [
          153,
          157,
          "they"
        ]
      ],
      "e4": [
        [
          239,
          244,
          "those"
        ],
        [
          309,
          313,
          "that"
        ]
      ],
      "e5": [
        [
          418,
          420,
          "it"
        ],
        [
          429,
          432,
          "who"
        ],
        [
          449,
          453,
          "that"
        ],
        [
          462,
          465,
          "who"
        ]
      ],
      "f1": [
        [
          0,
          4,
          "This"
        ]
      ],
      "f3": [
        [
          212,
          214,
          "it"
        ],
        [
          284,
          288,
          "they"
        ],
        [
          335,
          339,
          "them"
        ],
        [
          351,
          353,
          "it"
        ]
      ],
      "f4": [
        [
          497,
          500,
          "who"
        ],
        [
          544,
          548,
          "they"
        ]
      ],
      "g1": [
        [
          70,
          73,
          "she"
        ]
      ],
      "g2": [
        [
          152,
          154,
          "it"
        ]
      ],
      "g3": [
        [
          185,
          187,
          "it"
        ],
        [
          198,
          201,
          "her"
        ],
        [
          246,
          251,
          "those"
        ]
      ],
      "g4": [
        [
          311,
          314,
          "Her"
        ],
        [
          364,
          367,
          "her"
        ],
        [
          435,
          438,
          "her"
        ]
      ],
      "h3": [
        [
          257,
          261,
          "that"
        ],
        [
          272,
          276,
          "them"
        ]
      ],
      "h4": [
        [
          307,
          311,
          "them"
        ]
      ],
      "h5": [
        [
          426,
          430,
          "that"
        ]
      ],
      "h6": [
        [
          486,
          488,
          "It"
        ],
        [
          544,
          547,
          "who"
        ],
        [
          565,
          568,
          "her"
        ]
      ]
    },
    "segment": "question_feasibility",
    "_http_reserve": 3
  }
}
```

### 2026-12-28 23:18:30 +0330 · question_feasibility · wire-body

[Event 20](events/000020-20261228-231830+0330-question_feasibility-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229034801-ee8caa12-4841-4cc6-9959-10f75e1fde85\",\"object\":\"chat.completion\",\"created\":1798487309,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\n  \\\"passage_version\\\": \\\"75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2\\\",\\n  \\\"slots\\\": {\\n    \\\"q-a-1\\\": {\\n    \\\"feasible\\\": true,\\n    \\\"evidence_sentence_ids\\\": [\\n    \\\"c3\\\",\\n    \\\"c2\\\",\\n    \\\"c4\\\"\\n    ],\\n    \\\"rationale\\\": \\\"Paragraph c contains several words whose intended sense requires contextual inference. In c3, 'unreadable' is used metaphorically: 'they become unreadable to the systems that hire' is glossed by c3's contrast between 'an online application form' asking for 'keywords, not judgment', and c2's statement that skills 'become unreadable to the systems that hire'. The surrounding language in c2-c4 even provides corrective paraphrases ('recognisable credentials and credible introductions'), so a C2 vocabulary question can target 'unreadable' (or 'recognisable') and require the reader to infer the meaning 'not recognised/not legible to hiring systems' from the paragraph's explanatory language rather than from the word's physical sense.\\\",\\n    \\\"repair\\\": null\\n    },\\n    \\\"q-a-2\\\": {\\n    \\\"feasible\\\": true,\\n    \\\"evidence_sentence_ids\\\": [\\n    \\\"c1\\\",\\n    \\\"c2\\\",\\n    \\\"c4\\\"\\n    ],\\n    \\\"rationale\\\": \\\"Paragraph c supplies an explicit claim-and-reason structure that a B2 matching sentence-endings task can develop. c1 states the central claim that the problem is 'a shortage of transition'; c2 supplies the supporting reason/evidence that collapsed firms leave skills 'unreadable to the systems that hire'; c4 states the consequence that Meridan lacked 'a mechanism for converting capability into recognisable credentials and credible introductions'. The paragraph thus contains a defensible claim (c1/c4), evidence (c2), and a causal link (the absence of translation mechanisms), which can support distinct completions. A second defensible relationship is available in d3-d4 or f3-f4, where claims about training outcomes are paired with explanatory evidence, so the group can avoid a single ambiguous answer.\\\",\\n    \\\"repair\\\": null\\n    },\\n    \\\"q-a-3\\\": {\\n    \\\"feasible\\\": true,\\n    \\\"evidence_sentence_ids\\\": [\\n    \\\"d3\\\",\\n    \\\"d4\\\",\\n    \\\"d5\\\",\\n    \\\"e1\\\",\\n    \\\"e5\\\"\\n    ],\\n    \\\"rationale\\\": \\\"The passage develops a clear contrast between the failed training centre in paragraph d and the credit union in paragraph e. e1 explicitly signals the contrast with 'Contrast this', and the surrounding sentences present the two institutions as differing in function and outcome: d2-d5 describe a curriculum designed by outsiders leading to wasted completion and money, while e2-e5 describe local knowledge and loans that changed who succeeded. B2 matching sentence-endings can target the function/relationship of these discourse parts (for example, the contrast between external curriculum and local assessment) by linking sentences from both paragraphs.\\\",\\n    \\\"repair\\\": null\\n    },\\n    \\\"q-a-4\\\": {\\n    \\\"feasible\\\": true,\\n    \\\"evidence_sentence_ids\\\": [\\n    \\\"a4\\\",\\n    \\\"a5\\\"\\n    ],\\n    \\\"rationale\\\": \\\"The opening paragraph states explicit, concrete facts suitable for a four-word short answer. a4 names the town 'Meridan' and states it 'once made upholstery fabric for half the furniture chains in the country'. a5 states that the mill 'counted three thousand workers in 1990 and now counts none'. Either fact provides a unique, contiguous extract within the word limit: 'Meridan' or 'upholstery fabric' or 'three thousand workers' or '1990'. Input from 'opening' scope is satisfied by paragraphs a-b, and the wording is non-ambiguous enough for A1.\\\",\\n    \\\"repair\\\": null\\n    },\\n    \\\"q-a-5\\\": {\\n    \\\"feasible\\\": true,\\n    \\\"evidence_sentence_ids\\\": [\\n    \\\"a1\\\",\\n    \\\"a2\\\",\\n    \\\"a3\\\"\\n    ],\\n    \\\"rationale\\\": \\\"A distinct explicit fact is available in the opening for a second A1 short-answer item. a2 states the exact time and day: 'at four o'clock on a Friday'; a3 states that by six Rosa had signed for a severance envelope and joined the benefits queue; a1 states she turned off the sewing machine and heard the plant hooter die. Within four words, a question can ask for the day ('Friday'), the time ('four o'clock'), or the workplace action ('sewing machine'). Because q-a-4 already uses the mill/town facts, q-a-5 should target the time/day or activity to remain distinct and non-overlapping.\\\",\\n    \\\"repair\\\": null\\n    },\\n    \\\"q-a-6\\\": {\\n    \\\"feasible\\\": true,\\n    \\\"evidence_sentence_ids\\\": [\\n    \\\"b5\\\",\\n    \\\"c1\\\",\\n    \\\"c4\\\",\\n    \\\"f3\\\",\\n    \\\"h2\\\",\\n    \\\"h3\\\",\\n    \\\"h6\\\"\\n    ],\\n    \\\"rationale\\\": \\\"A coherent central message runs through the passage: plant closures are not simply job shortages but failures in the mechanisms that make workers' existing skills visible and credible. b5 establishes the public-problem frame; c1 reframes the issue as 'a shortage of transition'; c4 specifies the missing 'mechanism for converting capability into recognisable credentials'; f3 generalizes that programmes must 'preserve a person's history'; h3-h6 conclude that the skills remain but the institutions that made them legible are gone. This is a whole-passage message with distributed support, suitable for B1 multiple choice among plausible summaries.\\\",\\n    \\\"repair\\\": null\\n    },\\n    \\\"q-a-7\\\": {\\n    \\\"feasible\\\": true,\\n    \\\"evidence_sentence_ids\\\": [\\n    \\\"c1\\\",\\n    \\\"c2\\\",\\n    \\\"d5\\\",\\n    \\\"f1\\\",\\n    \\\"f3\\\",\\n    \\\"h2\\\",\\n    \\\"h4\\\"\\n    ],\\n    \\\"rationale\\\": \\\"The author's stance is discernible and distinct from the views presented in the passage. c1 rejects the 'shortage of jobs' frame; f1 qualifies that this is not an argument for cutting job-search obligations or sentimentalising small business; f3 states the narrower claim that transition programmes should preserve history; h2 calls for a 'more honest account' treating the gap as 'a failure of translation'; d5 criticizes the consultant-designed curriculum; h4 warns that rebuilding is slower and less photogenic than policy announcements admit. This supplies a defensible author attitude/purpose suitable for C1 matching features, with categories such as 'the author', 'policy announcements', and 'local employers' distinguishable.\\\",\\n    \\\"repair\\\": null\\n    },\\n    \\\"q-a-8\\\": {\\n    \\\"feasible\\\": true,\\n    \\\"evidence_sentence_ids\\\": [\\n    \\\"e3\\\",\\n    \\\"e4\\\",\\n    \\\"e5\\\",\\n    \\\"d5\\\",\\n    \\\"f4\\\"\\n    ],\\n    \\\"rationale\\\": \\\"Complementary textual clues in paragraph e warrant an unstated implication: the credit union's local assessment of 'character and repair skills' (e3) is linked to borrowers starting repair garages and upholstery workshops (e4), and e5 explicitly states that it 'changed who got to try, and that changed who succeeded'. From these clues a reader can infer that local, person-specific judgment can succeed where centralized or externally designed training failed, a conclusion mirrored by d5 and f4. This supports a C1 inference question, though the implication is close to being stated in e5, so the question should target the inferred distinction between local judgment and remote/standardized assessment rather than repeat e5's explicit wording.\\\",\\n    \\\"repair\\\": null\\n    },\\n    \\\"q-a-9\\\": {\\n    \\\"feasible\\\": true,\\n    \\\"evidence_sentence_ids\\\": [\\n    \\\"c2\\\",\\n    \\\"c3\\\",\\n    \\\"c4\\\",\\n    \\\"d5\\\",\\n    \\\"e5\\\",\\n    \\\"f3\\\",\\n    \\\"f4\\\",\\n    \\\"h3\\\",\\n    \\\"h6\\\"\\n    ],\\n    \\\"rationale\\\": \\\"A C2 cross-paragraph integration question can ask the reader to combine paragraphs c, d/e, f, and h. Paragraph c states that collapsed-firm workers' skills become 'unreadable to the systems that hire' (c2) and lack a 'mechanism for converting capability into recognisable credentials' (c4). Paragraph d supplies evidence that externally designed training failed because the curriculum was made by consultants who had never visited the town (d5). Paragraph e shows an alternative where local knowledge changed who got to try (e3, e5). Paragraph f generalizes that programmes should 'preserve a person's history' (f3) and warns against curricula aimed at strangers (f4). Paragraph h concludes that skills remain while the forums and references that made them legible are gone (h3) and that without such work the next Rosa will be 'unreadable' (h6). Together these paragraphs support an interpretation not fully stated in any one of them, making a defensible C2 multiple-choice item possible.\\\",\\n    \\\"repair\\\": null\\n    },\\n    \\\"q-a-10\\\": {\\n    \\\"feasible\\\": true,\\n    \\\"evidence_sentence_ids\\\": [\\n    \\\"b4\\\",\\n    \\\"b3\\\"\\n    ],\\n    \\\"rationale\\\": \\\"A2-appropriate pronoun reference is available in b4. The pronoun 'Her' in b5 also has a clear antecedent, but b4's 'she' has a more immediate, easy-to-eliminate antecedent set. In b4, 'Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse', the pronoun 'she' at [244,247] refers to Rosa, the immediately preceding named agent and the subject of 'Rosa herself retrained'. The passage supplies credible local alternatives for a simple distractor set: 'a clinic' and 'medical records' are nearby noun phrases, and 'inventory software' is a program rather than a person; these can be eliminated because the grammar and semantics require a human agent who retrains, learns and returns to shifts. This supports one defensible antecedent and three straightforward alternatives.\\\",\\n    \\\"repair\\\": null\\n    }\\n  },\\n  \\\"reference_candidates\\\": [\\n    {\\n    \\\"id\\\": \\\"q-a-10-rc1\\\",\\n    \\\"slot\\\": \\\"q-a-10\\\",\\n    \\\"reference_type\\\": \\\"pronoun\\\",\\n    \\\"target\\\": {\\n    \\\"paragraph\\\": \\\"b\\\",\\n    \\\"text\\\": \\\"she\\\",\\n    \\\"sentence_id\\\": \\\"b4\\\",\\n    \\\"start\\\": 244,\\n    \\\"end\\\": 247\\n    },\\n    \\\"antecedent\\\": {\\n    \\\"paragraph\\\": \\\"b\\\",\\n    \\\"text\\\": \\\"Rosa\\\",\\n    \\\"sentence_id\\\": \\\"b4\\\"\\n    },\\n    \\\"context_sentence_ids\\\": [\\\"b4\\\"],\\n    \\\"grammatical_explanation\\\": \\\"In b4, 'Rosa herself retrained twice: she learned inventory software... before... she returned...' the target 'she' is the subject of the clause 'she learned inventory software' and is anaphorically linked to the same person as the immediately preceding proper name 'Rosa'. Agreement, clause structure and the semantics of retraining/learning/returning to shifts all require a human agent; no other noun phrase in b4 is a plausible subject for learning or returning to shifts. The prior antecedent 'Rosa' is a single word, within the four-word limit.\\\",\\n    \\\"distractors\\\": [\\n    {\\n    \\\"text\\\": \\\"a clinic\\\",\\n    \\\"initial_plausibility\\\": \\\"Introduced in the same sentence before the second 'she' clause, so a reader scanning nearby nouns might briefly consider it as the subject of 'returned to short shifts'.\\\",\\n    \\\"shared_features\\\": \\\"It is a singular noun phrase in b4 and appears immediately before the target clause; it is also associated with an employment disruption event (closing).\\\",\\n    \\\"elimination\\\": \\\"'A clinic' is an institution, not a person, and cannot learn inventory software or medical records, nor return to short shifts as a worker. The grammar and meaning require a human agent, so the clinic cannot be the antecedent.\\\",\\n    \\\"evidence_sentence_ids\\\": [\\\"b4\\\"]\\n    },\\n    {\\n    \\\"text\\\": \\\"medical records\\\",\\n    \\\"initial_plausibility\\\": \\\"It is the object of 'learned' in the first 'she' clause and is a plural noun phrase near the target, so a reader might momentarily connect it with the following clause.\\\",\\n    \\\"shared_features\\\": \\\"It is a noun phrase in b4 and part of Rosa's retraining sequence; it occupies a grammatically salient object position.\\\",\\n    \\\"elimination\\\": \\\"'Medical records' is a plural inanimate noun phrase and cannot be the subject of 'returned to short shifts'. Number agreement and semantic role rule it out.\\\",\\n    \\\"evidence_sentence_ids\\\": [\\\"b4\\\"]\\n    },\\n    {\\n    \\\"text\\\": \\\"inventory software\\\",\\n    \\\"initial_plausibility\\\": \\\"It is the first object of 'learned' in the same sentence and could be seen as a nearby entity associated with the retraining process.\\\",\\n    \\\"shared_features\\\": \\\"It is a noun phrase in b4 and part of the same list of things Rosa learned; it shares the sentence with the target pronoun.\\\",\\n    \\\"elimination\\\": \\\"'Inventory software' is an inanimate object and cannot perform the human action 'returned to short shifts'. Its grammatical role as object rather than subject also makes it unavailable as the antecedent of the subject pronoun.\\\",\\n    \\\"evidence_sentence_ids\\\": [\\\"b4\\\"]\\n    }\\n    ]\\n    }\\n  ],\\n  \\\"coherence_issue\\\": null\\n}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":6019,\"completion_tokens\":2919,\"total_tokens\":8938,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.002654},\"service_tier\":\"default\"}"
}
```

### 2026-12-28 23:18:30 +0330 · question_feasibility · wire-response

[Event 21](events/000021-20261228-231830+0330-question_feasibility-wire-response.json)

```
{
  "passage_version": "75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2",
  "slots": {
    "q-a-1": {
    "feasible": true,
    "evidence_sentence_ids": [
    "c3",
    "c2",
    "c4"
    ],
    "rationale": "Paragraph c contains several words whose intended sense requires contextual inference. In c3, 'unreadable' is used metaphorically: 'they become unreadable to the systems that hire' is glossed by c3's contrast between 'an online application form' asking for 'keywords, not judgment', and c2's statement that skills 'become unreadable to the systems that hire'. The surrounding language in c2-c4 even provides corrective paraphrases ('recognisable credentials and credible introductions'), so a C2 vocabulary question can target 'unreadable' (or 'recognisable') and require the reader to infer the meaning 'not recognised/not legible to hiring systems' from the paragraph's explanatory language rather than from the word's physical sense.",
    "repair": null
    },
    "q-a-2": {
    "feasible": true,
    "evidence_sentence_ids": [
    "c1",
    "c2",
    "c4"
    ],
    "rationale": "Paragraph c supplies an explicit claim-and-reason structure that a B2 matching sentence-endings task can develop. c1 states the central claim that the problem is 'a shortage of transition'; c2 supplies the supporting reason/evidence that collapsed firms leave skills 'unreadable to the systems that hire'; c4 states the consequence that Meridan lacked 'a mechanism for converting capability into recognisable credentials and credible introductions'. The paragraph thus contains a defensible claim (c1/c4), evidence (c2), and a causal link (the absence of translation mechanisms), which can support distinct completions. A second defensible relationship is available in d3-d4 or f3-f4, where claims about training outcomes are paired with explanatory evidence, so the group can avoid a single ambiguous answer.",
    "repair": null
    },
    "q-a-3": {
    "feasible": true,
    "evidence_sentence_ids": [
    "d3",
    "d4",
    "d5",
    "e1",
    "e5"
    ],
    "rationale": "The passage develops a clear contrast between the failed training centre in paragraph d and the credit union in paragraph e. e1 explicitly signals the contrast with 'Contrast this', and the surrounding sentences present the two institutions as differing in function and outcome: d2-d5 describe a curriculum designed by outsiders leading to wasted completion and money, while e2-e5 describe local knowledge and loans that changed who succeeded. B2 matching sentence-endings can target the function/relationship of these discourse parts (for example, the contrast between external curriculum and local assessment) by linking sentences from both paragraphs.",
    "repair": null
    },
    "q-a-4": {
    "feasible": true,
    "evidence_sentence_ids": [
    "a4",
    "a5"
    ],
    "rationale": "The opening paragraph states explicit, concrete facts suitable for a four-word short answer. a4 names the town 'Meridan' and states it 'once made upholstery fabric for half the furniture chains in the country'. a5 states that the mill 'counted three thousand workers in 1990 and now counts none'. Either fact provides a unique, contiguous extract within the word limit: 'Meridan' or 'upholstery fabric' or 'three thousand workers' or '1990'. Input from 'opening' scope is satisfied by paragraphs a-b, and the wording is non-ambiguous enough for A1.",
    "repair": null
    },
    "q-a-5": {
    "feasible": true,
    "evidence_sentence_ids": [
    "a1",
    "a2",
    "a3"
    ],
    "rationale": "A distinct explicit fact is available in the opening for a second A1 short-answer item. a2 states the exact time and day: 'at four o'clock on a Friday'; a3 states that by six Rosa had signed for a severance envelope and joined the benefits queue; a1 states she turned off the sewing machine and heard the plant hooter die. Within four words, a question can ask for the day ('Friday'), the time ('four o'clock'), or the workplace action ('sewing machine'). Because q-a-4 already uses the mill/town facts, q-a-5 should target the time/day or activity to remain distinct and non-overlapping.",
    "repair": null
    },
    "q-a-6": {
    "feasible": true,
    "evidence_sentence_ids": [
    "b5",
    "c1",
    "c4",
    "f3",
    "h2",
    "h3",
    "h6"
    ],
    "rationale": "A coherent central message runs through the passage: plant closures are not simply job shortages but failures in the mechanisms that make workers' existing skills visible and credible. b5 establishes the public-problem frame; c1 reframes the issue as 'a shortage of transition'; c4 specifies the missing 'mechanism for converting capability into recognisable credentials'; f3 generalizes that programmes must 'preserve a person's history'; h3-h6 conclude that the skills remain but the institutions that made them legible are gone. This is a whole-passage message with distributed support, suitable for B1 multiple choice among plausible summaries.",
    "repair": null
    },
    "q-a-7": {
    "feasible": true,
    "evidence_sentence_ids": [
    "c1",
    "c2",
    "d5",
    "f1",
    "f3",
    "h2",
    "h4"
    ],
    "rationale": "The author's stance is discernible and distinct from the views presented in the passage. c1 rejects the 'shortage of jobs' frame; f1 qualifies that this is not an argument for cutting job-search obligations or sentimentalising small business; f3 states the narrower claim that transition programmes should preserve history; h2 calls for a 'more honest account' treating the gap as 'a failure of translation'; d5 criticizes the consultant-designed curriculum; h4 warns that rebuilding is slower and less photogenic than policy announcements admit. This supplies a defensible author attitude/purpose suitable for C1 matching features, with categories such as 'the author', 'policy announcements', and 'local employers' distinguishable.",
    "repair": null
    },
    "q-a-8": {
    "feasible": true,
    "evidence_sentence_ids": [
    "e3",
    "e4",
    "e5",
    "d5",
    "f4"
    ],
    "rationale": "Complementary textual clues in paragraph e warrant an unstated implication: the credit union's local assessment of 'character and repair skills' (e3) is linked to borrowers starting repair garages and upholstery workshops (e4), and e5 explicitly states that it 'changed who got to try, and that changed who succeeded'. From these clues a reader can infer that local, person-specific judgment can succeed where centralized or externally designed training failed, a conclusion mirrored by d5 and f4. This supports a C1 inference question, though the implication is close to being stated in e5, so the question should target the inferred distinction between local judgment and remote/standardized assessment rather than repeat e5's explicit wording.",
    "repair": null
    },
    "q-a-9": {
    "feasible": true,
    "evidence_sentence_ids": [
    "c2",
    "c3",
    "c4",
    "d5",
    "e5",
    "f3",
    "f4",
    "h3",
    "h6"
    ],
    "rationale": "A C2 cross-paragraph integration question can ask the reader to combine paragraphs c, d/e, f, and h. Paragraph c states that collapsed-firm workers' skills become 'unreadable to the systems that hire' (c2) and lack a 'mechanism for converting capability into recognisable credentials' (c4). Paragraph d supplies evidence that externally designed training failed because the curriculum was made by consultants who had never visited the town (d5). Paragraph e shows an alternative where local knowledge changed who got to try (e3, e5). Paragraph f generalizes that programmes should 'preserve a person's history' (f3) and warns against curricula aimed at strangers (f4). Paragraph h concludes that skills remain while the forums and references that made them legible are gone (h3) and that without such work the next Rosa will be 'unreadable' (h6). Together these paragraphs support an interpretation not fully stated in any one of them, making a defensible C2 multiple-choice item possible.",
    "repair": null
    },
    "q-a-10": {
    "feasible": true,
    "evidence_sentence_ids": [
    "b4",
    "b3"
    ],
    "rationale": "A2-appropriate pronoun reference is available in b4. The pronoun 'Her' in b5 also has a clear antecedent, but b4's 'she' has a more immediate, easy-to-eliminate antecedent set. In b4, 'Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse', the pronoun 'she' at [244,247] refers to Rosa, the immediately preceding named agent and the subject of 'Rosa herself retrained'. The passage supplies credible local alternatives for a simple distractor set: 'a clinic' and 'medical records' are nearby noun phrases, and 'inventory software' is a program rather than a person; these can be eliminated because the grammar and semantics require a human agent who retrains, learns and returns to shifts. This supports one defensible antecedent and three straightforward alternatives.",
    "repair": null
    }
  },
  "reference_candidates": [
    {
    "id": "q-a-10-rc1",
    "slot": "q-a-10",
    "reference_type": "pronoun",
    "target": {
    "paragraph": "b",
    "text": "she",
    "sentence_id": "b4",
    "start": 244,
    "end": 247
    },
    "antecedent": {
    "paragraph": "b",
    "text": "Rosa",
    "sentence_id": "b4"
    },
    "context_sentence_ids": ["b4"],
    "grammatical_explanation": "In b4, 'Rosa herself retrained twice: she learned inventory software... before... she returned...' the target 'she' is the subject of the clause 'she learned inventory software' and is anaphorically linked to the same person as the immediately preceding proper name 'Rosa'. Agreement, clause structure and the semantics of retraining/learning/returning to shifts all require a human agent; no other noun phrase in b4 is a plausible subject for learning or returning to shifts. The prior antecedent 'Rosa' is a single word, within the four-word limit.",
    "distractors": [
    {
    "text": "a clinic",
    "initial_plausibility": "Introduced in the same sentence before the second 'she' clause, so a reader scanning nearby nouns might briefly consider it as the subject of 'returned to short shifts'.",
    "shared_features": "It is a singular noun phrase in b4 and appears immediately before the target clause; it is also associated with an employment disruption event (closing).",
    "elimination": "'A clinic' is an institution, not a person, and cannot learn inventory software or medical records, nor return to short shifts as a worker. The grammar and meaning require a human agent, so the clinic cannot be the antecedent.",
    "evidence_sentence_ids": ["b4"]
    },
    {
    "text": "medical records",
    "initial_plausibility": "It is the object of 'learned' in the first 'she' clause and is a plural noun phrase near the target, so a reader might momentarily connect it with the following clause.",
    "shared_features": "It is a noun phrase in b4 and part of Rosa's retraining sequence; it occupies a grammatically salient object position.",
    "elimination": "'Medical records' is a plural inanimate noun phrase and cannot be the subject of 'returned to short shifts'. Number agreement and semantic role rule it out.",
    "evidence_sentence_ids": ["b4"]
    },
    {
    "text": "inventory software",
    "initial_plausibility": "It is the first object of 'learned' in the same sentence and could be seen as a nearby entity associated with the retraining process.",
    "shared_features": "It is a noun phrase in b4 and part of the same list of things Rosa learned; it shares the sentence with the target pronoun.",
    "elimination": "'Inventory software' is an inanimate object and cannot perform the human action 'returned to short shifts'. Its grammatical role as object rather than subject also makes it unavailable as the antecedent of the subject pronoun.",
    "evidence_sentence_ids": ["b4"]
    }
    ]
    }
  ],
  "coherence_issue": null
}
```

### 2026-12-28 23:18:30 +0330 · question_feasibility · decoded-response

[Event 23](events/000023-20261228-231830+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2",
  "slots": [
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "c3",
        "c2",
        "c4"
      ],
      "rationale": "Paragraph c contains several words whose intended sense requires contextual inference. In c3, 'unreadable' is used metaphorically: 'they become unreadable to the systems that hire' is glossed by c3's contrast between 'an online application form' asking for 'keywords, not judgment', and c2's statement that skills 'become unreadable to the systems that hire'. The surrounding language in c2-c4 even provides corrective paraphrases ('recognisable credentials and credible introductions'), so a C2 vocabulary question can target 'unreadable' (or 'recognisable') and require the reader to infer the meaning 'not recognised/not legible to hiring systems' from the paragraph's explanatory language rather than from the word's physical sense.",
      "repair": null,
      "slot": "q-a-1"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "c1",
        "c2",
        "c4"
      ],
      "rationale": "Paragraph c supplies an explicit claim-and-reason structure that a B2 matching sentence-endings task can develop. c1 states the central claim that the problem is 'a shortage of transition'; c2 supplies the supporting reason/evidence that collapsed firms leave skills 'unreadable to the systems that hire'; c4 states the consequence that Meridan lacked 'a mechanism for converting capability into recognisable credentials and credible introductions'. The paragraph thus contains a defensible claim (c1/c4), evidence (c2), and a causal link (the absence of translation mechanisms), which can support distinct completions. A second defensible relationship is available in d3-d4 or f3-f4, where claims about training outcomes are paired with explanatory evidence, so the group can avoid a single ambiguous answer.",
      "repair": null,
      "slot": "q-a-2"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "d3",
        "d4",
        "d5",
        "e1",
        "e5"
      ],
      "rationale": "The passage develops a clear contrast between the failed training centre in paragraph d and the credit union in paragraph e. e1 explicitly signals the contrast with 'Contrast this', and the surrounding sentences present the two institutions as differing in function and outcome: d2-d5 describe a curriculum designed by outsiders leading to wasted completion and money, while e2-e5 describe local knowledge and loans that changed who succeeded. B2 matching sentence-endings can target the function/relationship of these discourse parts (for example, the contrast between external curriculum and local assessment) by linking sentences from both paragraphs.",
      "repair": null,
      "slot": "q-a-3"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "a4",
        "a5"
      ],
      "rationale": "The opening paragraph states explicit, concrete facts suitable for a four-word short answer. a4 names the town 'Meridan' and states it 'once made upholstery fabric for half the furniture chains in the country'. a5 states that the mill 'counted three thousand workers in 1990 and now counts none'. Either fact provides a unique, contiguous extract within the word limit: 'Meridan' or 'upholstery fabric' or 'three thousand workers' or '1990'. Input from 'opening' scope is satisfied by paragraphs a-b, and the wording is non-ambiguous enough for A1.",
      "repair": null,
      "slot": "q-a-4"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "a1",
        "a2",
        "a3"
      ],
      "rationale": "A distinct explicit fact is available in the opening for a second A1 short-answer item. a2 states the exact time and day: 'at four o'clock on a Friday'; a3 states that by six Rosa had signed for a severance envelope and joined the benefits queue; a1 states she turned off the sewing machine and heard the plant hooter die. Within four words, a question can ask for the day ('Friday'), the time ('four o'clock'), or the workplace action ('sewing machine'). Because q-a-4 already uses the mill/town facts, q-a-5 should target the time/day or activity to remain distinct and non-overlapping.",
      "repair": null,
      "slot": "q-a-5"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "b5",
        "c1",
        "c4",
        "f3",
        "h2",
        "h3",
        "h6"
      ],
      "rationale": "A coherent central message runs through the passage: plant closures are not simply job shortages but failures in the mechanisms that make workers' existing skills visible and credible. b5 establishes the public-problem frame; c1 reframes the issue as 'a shortage of transition'; c4 specifies the missing 'mechanism for converting capability into recognisable credentials'; f3 generalizes that programmes must 'preserve a person's history'; h3-h6 conclude that the skills remain but the institutions that made them legible are gone. This is a whole-passage message with distributed support, suitable for B1 multiple choice among plausible summaries.",
      "repair": null,
      "slot": "q-a-6"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "c1",
        "c2",
        "d5",
        "f1",
        "f3",
        "h2",
        "h4"
      ],
      "rationale": "The author's stance is discernible and distinct from the views presented in the passage. c1 rejects the 'shortage of jobs' frame; f1 qualifies that this is not an argument for cutting job-search obligations or sentimentalising small business; f3 states the narrower claim that transition programmes should preserve history; h2 calls for a 'more honest account' treating the gap as 'a failure of translation'; d5 criticizes the consultant-designed curriculum; h4 warns that rebuilding is slower and less photogenic than policy announcements admit. This supplies a defensible author attitude/purpose suitable for C1 matching features, with categories such as 'the author', 'policy announcements', and 'local employers' distinguishable.",
      "repair": null,
      "slot": "q-a-7"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "e3",
        "e4",
        "e5",
        "d5",
        "f4"
      ],
      "rationale": "Complementary textual clues in paragraph e warrant an unstated implication: the credit union's local assessment of 'character and repair skills' (e3) is linked to borrowers starting repair garages and upholstery workshops (e4), and e5 explicitly states that it 'changed who got to try, and that changed who succeeded'. From these clues a reader can infer that local, person-specific judgment can succeed where centralized or externally designed training failed, a conclusion mirrored by d5 and f4. This supports a C1 inference question, though the implication is close to being stated in e5, so the question should target the inferred distinction between local judgment and remote/standardized assessment rather than repeat e5's explicit wording.",
      "repair": null,
      "slot": "q-a-8"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "c2",
        "c3",
        "c4",
        "d5",
        "e5",
        "f3",
        "f4",
        "h3",
        "h6"
      ],
      "rationale": "A C2 cross-paragraph integration question can ask the reader to combine paragraphs c, d/e, f, and h. Paragraph c states that collapsed-firm workers' skills become 'unreadable to the systems that hire' (c2) and lack a 'mechanism for converting capability into recognisable credentials' (c4). Paragraph d supplies evidence that externally designed training failed because the curriculum was made by consultants who had never visited the town (d5). Paragraph e shows an alternative where local knowledge changed who got to try (e3, e5). Paragraph f generalizes that programmes should 'preserve a person's history' (f3) and warns against curricula aimed at strangers (f4). Paragraph h concludes that skills remain while the forums and references that made them legible are gone (h3) and that without such work the next Rosa will be 'unreadable' (h6). Together these paragraphs support an interpretation not fully stated in any one of them, making a defensible C2 multiple-choice item possible.",
      "repair": null,
      "slot": "q-a-9"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "b4",
        "b3"
      ],
      "rationale": "A2-appropriate pronoun reference is available in b4. The pronoun 'Her' in b5 also has a clear antecedent, but b4's 'she' has a more immediate, easy-to-eliminate antecedent set. In b4, 'Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse', the pronoun 'she' at [244,247] refers to Rosa, the immediately preceding named agent and the subject of 'Rosa herself retrained'. The passage supplies credible local alternatives for a simple distractor set: 'a clinic' and 'medical records' are nearby noun phrases, and 'inventory software' is a program rather than a person; these can be eliminated because the grammar and semantics require a human agent who retrains, learns and returns to shifts. This supports one defensible antecedent and three straightforward alternatives.",
      "repair": null,
      "slot": "q-a-10"
    }
  ],
  "reference_candidates": [
    {
      "id": "q-a-10-rc1",
      "slot": "q-a-10",
      "reference_type": "pronoun",
      "target": {
        "paragraph": "b",
        "text": "she",
        "sentence_id": "b4",
        "start": 244,
        "end": 247
      },
      "antecedent": {
        "paragraph": "b",
        "text": "Rosa",
        "sentence_id": "b4"
      },
      "context_sentence_ids": [
        "b4"
      ],
      "grammatical_explanation": "In b4, 'Rosa herself retrained twice: she learned inventory software... before... she returned...' the target 'she' is the subject of the clause 'she learned inventory software' and is anaphorically linked to the same person as the immediately preceding proper name 'Rosa'. Agreement, clause structure and the semantics of retraining/learning/returning to shifts all require a human agent; no other noun phrase in b4 is a plausible subject for learning or returning to shifts. The prior antecedent 'Rosa' is a single word, within the four-word limit.",
      "distractors": [
        {
          "text": "a clinic",
          "initial_plausibility": "Introduced in the same sentence before the second 'she' clause, so a reader scanning nearby nouns might briefly consider it as the subject of 'returned to short shifts'.",
          "shared_features": "It is a singular noun phrase in b4 and appears immediately before the target clause; it is also associated with an employment disruption event (closing).",
          "elimination": "'A clinic' is an institution, not a person, and cannot learn inventory software or medical records, nor return to short shifts as a worker. The grammar and meaning require a human agent, so the clinic cannot be the antecedent.",
          "evidence_sentence_ids": [
            "b4"
          ]
        },
        {
          "text": "medical records",
          "initial_plausibility": "It is the object of 'learned' in the first 'she' clause and is a plural noun phrase near the target, so a reader might momentarily connect it with the following clause.",
          "shared_features": "It is a noun phrase in b4 and part of Rosa's retraining sequence; it occupies a grammatically salient object position.",
          "elimination": "'Medical records' is a plural inanimate noun phrase and cannot be the subject of 'returned to short shifts'. Number agreement and semantic role rule it out.",
          "evidence_sentence_ids": [
            "b4"
          ]
        },
        {
          "text": "inventory software",
          "initial_plausibility": "It is the first object of 'learned' in the same sentence and could be seen as a nearby entity associated with the retraining process.",
          "shared_features": "It is a noun phrase in b4 and part of the same list of things Rosa learned; it shares the sentence with the target pronoun.",
          "elimination": "'Inventory software' is an inanimate object and cannot perform the human action 'returned to short shifts'. Its grammatical role as object rather than subject also makes it unavailable as the antecedent of the subject pronoun.",
          "evidence_sentence_ids": [
            "b4"
          ]
        }
      ]
    }
  ],
  "coherence_issue": null
}
```

### 2026-12-28 23:18:30 +0330 · question_feasibility · validated-response

[Event 24](events/000024-20261228-231830+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2",
  "slots": [
    {
      "slot": "q-a-1",
      "feasible": true,
      "evidence_sentence_ids": [
        "c3",
        "c2",
        "c4"
      ],
      "rationale": "Paragraph c contains several words whose intended sense requires contextual inference. In c3, 'unreadable' is used metaphorically: 'they become unreadable to the systems that hire' is glossed by c3's contrast between 'an online application form' asking for 'keywords, not judgment', and c2's statement that skills 'become unreadable to the systems that hire'. The surrounding language in c2-c4 even provides corrective paraphrases ('recognisable credentials and credible introductions'), so a C2 vocabulary question can target 'unreadable' (or 'recognisable') and require the reader to infer the meaning 'not recognised/not legible to hiring systems' from the paragraph's explanatory language rather than from the word's physical sense.",
      "repair": null
    },
    {
      "slot": "q-a-2",
      "feasible": true,
      "evidence_sentence_ids": [
        "c1",
        "c2",
        "c4"
      ],
      "rationale": "Paragraph c supplies an explicit claim-and-reason structure that a B2 matching sentence-endings task can develop. c1 states the central claim that the problem is 'a shortage of transition'; c2 supplies the supporting reason/evidence that collapsed firms leave skills 'unreadable to the systems that hire'; c4 states the consequence that Meridan lacked 'a mechanism for converting capability into recognisable credentials and credible introductions'. The paragraph thus contains a defensible claim (c1/c4), evidence (c2), and a causal link (the absence of translation mechanisms), which can support distinct completions. A second defensible relationship is available in d3-d4 or f3-f4, where claims about training outcomes are paired with explanatory evidence, so the group can avoid a single ambiguous answer.",
      "repair": null
    },
    {
      "slot": "q-a-3",
      "feasible": true,
      "evidence_sentence_ids": [
        "d3",
        "d4",
        "d5",
        "e1",
        "e5"
      ],
      "rationale": "The passage develops a clear contrast between the failed training centre in paragraph d and the credit union in paragraph e. e1 explicitly signals the contrast with 'Contrast this', and the surrounding sentences present the two institutions as differing in function and outcome: d2-d5 describe a curriculum designed by outsiders leading to wasted completion and money, while e2-e5 describe local knowledge and loans that changed who succeeded. B2 matching sentence-endings can target the function/relationship of these discourse parts (for example, the contrast between external curriculum and local assessment) by linking sentences from both paragraphs.",
      "repair": null
    },
    {
      "slot": "q-a-4",
      "feasible": true,
      "evidence_sentence_ids": [
        "a4",
        "a5"
      ],
      "rationale": "The opening paragraph states explicit, concrete facts suitable for a four-word short answer. a4 names the town 'Meridan' and states it 'once made upholstery fabric for half the furniture chains in the country'. a5 states that the mill 'counted three thousand workers in 1990 and now counts none'. Either fact provides a unique, contiguous extract within the word limit: 'Meridan' or 'upholstery fabric' or 'three thousand workers' or '1990'. Input from 'opening' scope is satisfied by paragraphs a-b, and the wording is non-ambiguous enough for A1.",
      "repair": null
    },
    {
      "slot": "q-a-5",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1",
        "a2",
        "a3"
      ],
      "rationale": "A distinct explicit fact is available in the opening for a second A1 short-answer item. a2 states the exact time and day: 'at four o'clock on a Friday'; a3 states that by six Rosa had signed for a severance envelope and joined the benefits queue; a1 states she turned off the sewing machine and heard the plant hooter die. Within four words, a question can ask for the day ('Friday'), the time ('four o'clock'), or the workplace action ('sewing machine'). Because q-a-4 already uses the mill/town facts, q-a-5 should target the time/day or activity to remain distinct and non-overlapping.",
      "repair": null
    },
    {
      "slot": "q-a-6",
      "feasible": true,
      "evidence_sentence_ids": [
        "b5",
        "c1",
        "c4",
        "f3",
        "h2",
        "h3",
        "h6"
      ],
      "rationale": "A coherent central message runs through the passage: plant closures are not simply job shortages but failures in the mechanisms that make workers' existing skills visible and credible. b5 establishes the public-problem frame; c1 reframes the issue as 'a shortage of transition'; c4 specifies the missing 'mechanism for converting capability into recognisable credentials'; f3 generalizes that programmes must 'preserve a person's history'; h3-h6 conclude that the skills remain but the institutions that made them legible are gone. This is a whole-passage message with distributed support, suitable for B1 multiple choice among plausible summaries.",
      "repair": null
    },
    {
      "slot": "q-a-7",
      "feasible": true,
      "evidence_sentence_ids": [
        "c1",
        "c2",
        "d5",
        "f1",
        "f3",
        "h2",
        "h4"
      ],
      "rationale": "The author's stance is discernible and distinct from the views presented in the passage. c1 rejects the 'shortage of jobs' frame; f1 qualifies that this is not an argument for cutting job-search obligations or sentimentalising small business; f3 states the narrower claim that transition programmes should preserve history; h2 calls for a 'more honest account' treating the gap as 'a failure of translation'; d5 criticizes the consultant-designed curriculum; h4 warns that rebuilding is slower and less photogenic than policy announcements admit. This supplies a defensible author attitude/purpose suitable for C1 matching features, with categories such as 'the author', 'policy announcements', and 'local employers' distinguishable.",
      "repair": null
    },
    {
      "slot": "q-a-8",
      "feasible": true,
      "evidence_sentence_ids": [
        "e3",
        "e4",
        "e5",
        "d5",
        "f4"
      ],
      "rationale": "Complementary textual clues in paragraph e warrant an unstated implication: the credit union's local assessment of 'character and repair skills' (e3) is linked to borrowers starting repair garages and upholstery workshops (e4), and e5 explicitly states that it 'changed who got to try, and that changed who succeeded'. From these clues a reader can infer that local, person-specific judgment can succeed where centralized or externally designed training failed, a conclusion mirrored by d5 and f4. This supports a C1 inference question, though the implication is close to being stated in e5, so the question should target the inferred distinction between local judgment and remote/standardized assessment rather than repeat e5's explicit wording.",
      "repair": null
    },
    {
      "slot": "q-a-9",
      "feasible": true,
      "evidence_sentence_ids": [
        "c2",
        "c3",
        "c4",
        "d5",
        "e5",
        "f3",
        "f4",
        "h3",
        "h6"
      ],
      "rationale": "A C2 cross-paragraph integration question can ask the reader to combine paragraphs c, d/e, f, and h. Paragraph c states that collapsed-firm workers' skills become 'unreadable to the systems that hire' (c2) and lack a 'mechanism for converting capability into recognisable credentials' (c4). Paragraph d supplies evidence that externally designed training failed because the curriculum was made by consultants who had never visited the town (d5). Paragraph e shows an alternative where local knowledge changed who got to try (e3, e5). Paragraph f generalizes that programmes should 'preserve a person's history' (f3) and warns against curricula aimed at strangers (f4). Paragraph h concludes that skills remain while the forums and references that made them legible are gone (h3) and that without such work the next Rosa will be 'unreadable' (h6). Together these paragraphs support an interpretation not fully stated in any one of them, making a defensible C2 multiple-choice item possible.",
      "repair": null
    },
    {
      "slot": "q-a-10",
      "feasible": true,
      "evidence_sentence_ids": [
        "b4",
        "b3"
      ],
      "rationale": "A2-appropriate pronoun reference is available in b4. The pronoun 'Her' in b5 also has a clear antecedent, but b4's 'she' has a more immediate, easy-to-eliminate antecedent set. In b4, 'Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse', the pronoun 'she' at [244,247] refers to Rosa, the immediately preceding named agent and the subject of 'Rosa herself retrained'. The passage supplies credible local alternatives for a simple distractor set: 'a clinic' and 'medical records' are nearby noun phrases, and 'inventory software' is a program rather than a person; these can be eliminated because the grammar and semantics require a human agent who retrains, learns and returns to shifts. This supports one defensible antecedent and three straightforward alternatives.",
      "repair": null
    }
  ],
  "reference_candidates": [
    {
      "id": "q-a-10-rc1",
      "slot": "q-a-10",
      "reference_type": "pronoun",
      "target": {
        "paragraph": "b",
        "text": "she",
        "sentence_id": "b4",
        "start": 244,
        "end": 247
      },
      "antecedent": {
        "paragraph": "b",
        "text": "Rosa",
        "sentence_id": "b4"
      },
      "context_sentence_ids": [
        "b4"
      ],
      "grammatical_explanation": "In b4, 'Rosa herself retrained twice: she learned inventory software... before... she returned...' the target 'she' is the subject of the clause 'she learned inventory software' and is anaphorically linked to the same person as the immediately preceding proper name 'Rosa'. Agreement, clause structure and the semantics of retraining/learning/returning to shifts all require a human agent; no other noun phrase in b4 is a plausible subject for learning or returning to shifts. The prior antecedent 'Rosa' is a single word, within the four-word limit.",
      "distractors": [
        {
          "text": "a clinic",
          "initial_plausibility": "Introduced in the same sentence before the second 'she' clause, so a reader scanning nearby nouns might briefly consider it as the subject of 'returned to short shifts'.",
          "shared_features": "It is a singular noun phrase in b4 and appears immediately before the target clause; it is also associated with an employment disruption event (closing).",
          "elimination": "'A clinic' is an institution, not a person, and cannot learn inventory software or medical records, nor return to short shifts as a worker. The grammar and meaning require a human agent, so the clinic cannot be the antecedent.",
          "evidence_sentence_ids": [
            "b4"
          ]
        },
        {
          "text": "medical records",
          "initial_plausibility": "It is the object of 'learned' in the first 'she' clause and is a plural noun phrase near the target, so a reader might momentarily connect it with the following clause.",
          "shared_features": "It is a noun phrase in b4 and part of Rosa's retraining sequence; it occupies a grammatically salient object position.",
          "elimination": "'Medical records' is a plural inanimate noun phrase and cannot be the subject of 'returned to short shifts'. Number agreement and semantic role rule it out.",
          "evidence_sentence_ids": [
            "b4"
          ]
        },
        {
          "text": "inventory software",
          "initial_plausibility": "It is the first object of 'learned' in the same sentence and could be seen as a nearby entity associated with the retraining process.",
          "shared_features": "It is a noun phrase in b4 and part of the same list of things Rosa learned; it shares the sentence with the target pronoun.",
          "elimination": "'Inventory software' is an inanimate object and cannot perform the human action 'returned to short shifts'. Its grammatical role as object rather than subject also makes it unavailable as the antecedent of the subject pronoun.",
          "evidence_sentence_ids": [
            "b4"
          ]
        }
      ]
    }
  ],
  "coherence_issue": null
}
```

### 2026-12-28 23:18:30 +0330 · reference_review · operation-started

[Event 26](events/000026-20261228-231830+0330-reference_review-operation-started.json)

```
{
  "module_id": "42f0d202-0472-41a7-92dc-1af4d6d13739",
  "operation": "generate",
  "request": {
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "criticism",
        "topic": "work and social change",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "questions": [
          {
            "slot": "q-a-1",
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "C2"
          },
          {
            "slot": "q-a-2",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-b"
          },
          {
            "slot": "q-a-3",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-b"
          },
          {
            "slot": "q-a-4",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-5",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-6",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-8",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2"
          },
          {
            "slot": "q-a-10",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          }
        ],
        "word_budget": [
          67,
          83
        ],
        "groups": [
          {
            "ref": "g-b",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-2",
              "q-a-3"
            ]
          },
          {
            "ref": "g-e",
            "family": "MATCHING_FEATURES",
            "questions": [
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
    "passage_version": "75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 66,
        "text": "Rosa turned off the sewing machine and heard the plant hooter die."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 67,
        "end": 104,
        "text": "That was at four o'clock on a Friday."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 105,
        "end": 197,
        "text": "By six, she had signed for a severance envelope and joined the queue at the benefits office."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 198,
        "end": 296,
        "text": "Her town, named Meridan, once made upholstery fabric for half the furniture chains in the country."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 297,
        "end": 365,
        "text": "The mill counted three thousand workers in 1990 and now counts none."
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 20,
        "text": "Carmakers automated."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 21,
        "end": 56,
        "text": "Cheap imports arrived by container."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 57,
        "end": 213,
        "text": "Furniture firms moved their orders to towns where labour was cheaper and unions weaker, and Meridan's advantage in skilled hands dissolved almost overnight."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 214,
        "end": 377,
        "text": "Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 378,
        "end": 490,
        "text": "Her story is not unusual, and that is precisely what makes it a public problem rather than a private misfortune."
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 98,
        "text": "The question that policy tends to frame as a shortage of jobs is in fact a shortage of transition."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 99,
        "end": 239,
        "text": "When a single employer collapses, the skills of hundreds of people do not become worthless; they become unreadable to the systems that hire."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 240,
        "end": 393,
        "text": "A former supervisor's twenty years of coordinating shifts rarely appears on an online application form, because the form asks for keywords, not judgment."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 394,
        "end": 532,
        "text": "What Meridan lacked was not capability but a mechanism for converting capability into recognisable credentials and credible introductions."
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 69,
        "text": "Consider the training centre that opened beside the old mill in 2004."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 70,
        "end": 146,
        "text": "It promised to 'future-proof' the town with courses in coding and logistics."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 147,
        "end": 200,
        "text": "Enrolment was high for two years; completion was low."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 201,
        "end": 374,
        "text": "Trainees who had spent decades on production lines found sitting at screens all day alien, and local employers rarely hired graduates over applicants with recent experience."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 375,
        "end": 560,
        "text": "The centre's director later admitted that the curriculum had been designed by consultants who had never visited the town, a mistake that turned a reasonable idea into a wasted building."
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 53,
        "text": "Contrast this with the credit union two streets away."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 54,
        "end": 121,
        "text": "It began offering small loans to laid-off workers in the same year."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 122,
        "end": 227,
        "text": "The staff knew every borrower; they assessed character and repair skills rather than credit scores alone."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 228,
        "end": 353,
        "text": "Several of those borrowers started small repair garages and upholstery workshops that survived when the large plants did not."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 354,
        "end": 476,
        "text": "The credit union did not create more jobs in the aggregate, but it changed who got to try, and that changed who succeeded."
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 100,
        "text": "This is not an argument for cutting job-search obligations, nor for sentimentalising small business."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 101,
        "end": 206,
        "text": "Some workers cannot retrain, some towns cannot diversify, and the credit union's loans carried real risk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 207,
        "end": 354,
        "text": "What it suggests is narrower but sharper: transition programmes succeed when they preserve a person's history instead of asking them to discard it."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 355,
        "end": 562,
        "text": "A curriculum aimed at strangers may raise enrolment figures while quietly wasting both public money and the remaining working years of people who were never given a fair assessment of what they already knew."
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 118,
        "text": "Rosa eventually became a shift leader at the warehouse, the same role she had held at the mill under a different name."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 119,
        "end": 180,
        "text": "The work did not pay enough, and it did not restore the town."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 181,
        "end": 310,
        "text": "Yet it preserved her habits of planning and teaching others, and those habits kept a crew together through two difficult winters."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 311,
        "end": 489,
        "text": "Her dignity survived not because a programme rescued her but because one employer, briefly and imperfectly, recognised what her previous employers had trained and then abandoned."
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 128,
        "text": "Places like Meridan are often discussed as problems of economic geography: capital moves, workers stay, and the two drift apart."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 129,
        "end": 194,
        "text": "A more honest account treats the gap as a failure of translation."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 195,
        "end": 295,
        "text": "The skills are there; the forums, references and institutions that once made them legible have gone."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 296,
        "end": 413,
        "text": "Rebuilding them is slower, less photogenic and more dependent on local judgment than most policy announcements admit."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 414,
        "end": 485,
        "text": "Yet without that work, the next plant closure will not merely end jobs."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 486,
        "end": 569,
        "text": "It will render the next Rosa unreadable to every employer who might have hired her."
      }
    ],
    "reference_candidates": [
      {
        "id": "q-a-10-rc1",
        "slot": "q-a-10",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "b",
          "text": "she",
          "sentence_id": "b4",
          "start": 244,
          "end": 247
        },
        "difficulty": "A2",
        "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
        "options": [
          {
            "option_id": "A",
            "text": "a clinic"
          },
          {
            "option_id": "B",
            "text": "inventory software"
          },
          {
            "option_id": "C",
            "text": "medical records"
          },
          {
            "option_id": "D",
            "text": "Rosa"
          }
        ],
        "passage": {
          "title": "Rebuilding Work After the Factory Gates Close",
          "paragraphs": [
            {
              "ref": "a",
              "text": "Rosa turned off the sewing machine and heard the plant hooter die. That was at four o'clock on a Friday. By six, she had signed for a severance envelope and joined the queue at the benefits office. Her town, named Meridan, once made upholstery fabric for half the furniture chains in the country. The mill counted three thousand workers in 1990 and now counts none."
            },
            {
              "ref": "b",
              "text": "Carmakers automated. Cheap imports arrived by container. Furniture firms moved their orders to towns where labour was cheaper and unions weaker, and Meridan's advantage in skilled hands dissolved almost overnight. Rosa herself retrained twice: <u>she</u> learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse. Her story is not unusual, and that is precisely what makes it a public problem rather than a private misfortune."
            },
            {
              "ref": "c",
              "text": "The question that policy tends to frame as a shortage of jobs is in fact a shortage of transition. When a single employer collapses, the skills of hundreds of people do not become worthless; they become unreadable to the systems that hire. A former supervisor's twenty years of coordinating shifts rarely appears on an online application form, because the form asks for keywords, not judgment. What Meridan lacked was not capability but a mechanism for converting capability into recognisable credentials and credible introductions."
            },
            {
              "ref": "d",
              "text": "Consider the training centre that opened beside the old mill in 2004. It promised to 'future-proof' the town with courses in coding and logistics. Enrolment was high for two years; completion was low. Trainees who had spent decades on production lines found sitting at screens all day alien, and local employers rarely hired graduates over applicants with recent experience. The centre's director later admitted that the curriculum had been designed by consultants who had never visited the town, a mistake that turned a reasonable idea into a wasted building."
            },
            {
              "ref": "e",
              "text": "Contrast this with the credit union two streets away. It began offering small loans to laid-off workers in the same year. The staff knew every borrower; they assessed character and repair skills rather than credit scores alone. Several of those borrowers started small repair garages and upholstery workshops that survived when the large plants did not. The credit union did not create more jobs in the aggregate, but it changed who got to try, and that changed who succeeded."
            },
            {
              "ref": "f",
              "text": "This is not an argument for cutting job-search obligations, nor for sentimentalising small business. Some workers cannot retrain, some towns cannot diversify, and the credit union's loans carried real risk. What it suggests is narrower but sharper: transition programmes succeed when they preserve a person's history instead of asking them to discard it. A curriculum aimed at strangers may raise enrolment figures while quietly wasting both public money and the remaining working years of people who were never given a fair assessment of what they already knew."
            },
            {
              "ref": "g",
              "text": "Rosa eventually became a shift leader at the warehouse, the same role she had held at the mill under a different name. The work did not pay enough, and it did not restore the town. Yet it preserved her habits of planning and teaching others, and those habits kept a crew together through two difficult winters. Her dignity survived not because a programme rescued her but because one employer, briefly and imperfectly, recognised what her previous employers had trained and then abandoned."
            },
            {
              "ref": "h",
              "text": "Places like Meridan are often discussed as problems of economic geography: capital moves, workers stay, and the two drift apart. A more honest account treats the gap as a failure of translation. The skills are there; the forums, references and institutions that once made them legible have gone. Rebuilding them is slower, less photogenic and more dependent on local judgment than most policy announcements admit. Yet without that work, the next plant closure will not merely end jobs. It will render the next Rosa unreadable to every employer who might have hired her."
            }
          ]
        }
      }
    ],
    "segment": "reference_review",
    "_http_reserve": 2
  }
}
```

### 2026-12-28 23:18:39 +0330 · reference_review · wire-body

[Event 27](events/000027-20261228-231839+0330-reference_review-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229034833-6b65244a-00ab-427a-93fb-24225124697d\",\"object\":\"chat.completion\",\"created\":1798487318,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"passage_version\\\":\\\"75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2\\\",\\\"verdicts\\\":[{\\\"id\\\":\\\"q-a-10-rc1\\\",\\\"verdict\\\":\\\"unique\\\",\\\"resolved_antecedent\\\":{\\\"paragraph\\\":\\\"b\\\",\\\"text\\\":\\\"Rosa\\\",\\\"sentence_id\\\":\\\"b4\\\"},\\\"explanation\\\":\\\"The pronoun 'she' in b4 occurs in the clause 'she learned inventory software, then medical records', immediately following the proper name 'Rosa' in the same sentence ('Rosa herself retrained twice: she learned...'). Because 'herself' is an emphatic appositive tied directly to Rosa as subject, the following 'she' can only refer to Rosa. The nearest feminine candidates in the coordinate noun phrases ('inventory software', 'medical records') are inanimate and cannot perform learning, and 'a clinic' appears only later in a subordinate clause ('before a clinic closed'). So a single defensible antecedent exists: Rosa mentioned in b4.\\\",\\\"distractors\\\":[{\\\"option_id\\\":\\\"A\\\",\\\"grammatically_compatible\\\":false,\\\"semantically_compatible\\\":false,\\\"contextually_plausible\\\":false,\\\"ruled_out\\\":true,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'a clinic' is singular and could in principle be referred to by a pronoun, but it appears later in b4 inside the subordinate clause 'before a clinic closed' and is inanimate; it cannot be the subject who 'learned inventory software, then medical records'. The pronoun precedes this mention, so a cataphoric reading is also excluded by the coordinate verb sequence.\\\",\\\"evidence_sentence_ids\\\":[\\\"b4\\\"]},{\\\"option_id\\\":\\\"B\\\",\\\"grammatically_compatible\\\":false,\\\"semantically_compatible\\\":false,\\\"contextually_plausible\\\":false,\\\"ruled_out\\\":true,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'inventory software' is an inanimate noun phrase and cannot serve as the subject of 'learned' in the clause 'she learned inventory software'. It is the object of the learning verb, not its agent, and cannot antecede 'she'.\\\",\\\"evidence_sentence_ids\\\":[\\\"b4\\\"]},{\\\"option_id\\\":\\\"C\\\",\\\"grammatically_compatible\\\":false,\\\"semantically_compatible\\\":false,\\\"contextually_plausible\\\":false,\\\"ruled_out\\\":true,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'medical records' is likewise inanimate and appears as the object of 'learned' after 'then'. It cannot be the agent of learning or the referent of the preceding 'she'.\\\",\\\"evidence_sentence_ids\\\":[\\\"b4\\\"]},{\\\"option_id\\\":\\\"D\\\",\\\"grammatically_compatible\\\":true,\\\"semantically_compatible\\\":true,\\\"contextually_plausible\\\":true,\\\"ruled_out\\\":false,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'Rosa' is the only compatible antecedent: feminine singular, animate, agentive, and directly linked to the emphatic 'herself' in the same clause. The passage's opening establishes Rosa as the central worker figure, and b4 continues her retraining narrative.\\\",\\\"evidence_sentence_ids\\\":[\\\"a1\\\",\\\"b4\\\"]}]}]}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":3900,\"completion_tokens\":673,\"total_tokens\":4573,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.000988},\"service_tier\":\"default\"}"
}
```

### 2026-12-28 23:18:39 +0330 · reference_review · wire-response

[Event 28](events/000028-20261228-231839+0330-reference_review-wire-response.json)

```
{"passage_version":"75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2","verdicts":[{"id":"q-a-10-rc1","verdict":"unique","resolved_antecedent":{"paragraph":"b","text":"Rosa","sentence_id":"b4"},"explanation":"The pronoun 'she' in b4 occurs in the clause 'she learned inventory software, then medical records', immediately following the proper name 'Rosa' in the same sentence ('Rosa herself retrained twice: she learned...'). Because 'herself' is an emphatic appositive tied directly to Rosa as subject, the following 'she' can only refer to Rosa. The nearest feminine candidates in the coordinate noun phrases ('inventory software', 'medical records') are inanimate and cannot perform learning, and 'a clinic' appears only later in a subordinate clause ('before a clinic closed'). So a single defensible antecedent exists: Rosa mentioned in b4.","distractors":[{"option_id":"A","grammatically_compatible":false,"semantically_compatible":false,"contextually_plausible":false,"ruled_out":true,"difficulty_appropriate":true,"explanation":"'a clinic' is singular and could in principle be referred to by a pronoun, but it appears later in b4 inside the subordinate clause 'before a clinic closed' and is inanimate; it cannot be the subject who 'learned inventory software, then medical records'. The pronoun precedes this mention, so a cataphoric reading is also excluded by the coordinate verb sequence.","evidence_sentence_ids":["b4"]},{"option_id":"B","grammatically_compatible":false,"semantically_compatible":false,"contextually_plausible":false,"ruled_out":true,"difficulty_appropriate":true,"explanation":"'inventory software' is an inanimate noun phrase and cannot serve as the subject of 'learned' in the clause 'she learned inventory software'. It is the object of the learning verb, not its agent, and cannot antecede 'she'.","evidence_sentence_ids":["b4"]},{"option_id":"C","grammatically_compatible":false,"semantically_compatible":false,"contextually_plausible":false,"ruled_out":true,"difficulty_appropriate":true,"explanation":"'medical records' is likewise inanimate and appears as the object of 'learned' after 'then'. It cannot be the agent of learning or the referent of the preceding 'she'.","evidence_sentence_ids":["b4"]},{"option_id":"D","grammatically_compatible":true,"semantically_compatible":true,"contextually_plausible":true,"ruled_out":false,"difficulty_appropriate":true,"explanation":"'Rosa' is the only compatible antecedent: feminine singular, animate, agentive, and directly linked to the emphatic 'herself' in the same clause. The passage's opening establishes Rosa as the central worker figure, and b4 continues her retraining narrative.","evidence_sentence_ids":["a1","b4"]}]}]}
```

### 2026-12-28 23:18:39 +0330 · reference_review · decoded-response

[Event 30](events/000030-20261228-231839+0330-reference_review-decoded-response.json)

```
{
  "passage_version": "75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2",
  "verdicts": [
    {
      "id": "q-a-10-rc1",
      "verdict": "unique",
      "resolved_antecedent": {
        "paragraph": "b",
        "text": "Rosa",
        "sentence_id": "b4"
      },
      "explanation": "The pronoun 'she' in b4 occurs in the clause 'she learned inventory software, then medical records', immediately following the proper name 'Rosa' in the same sentence ('Rosa herself retrained twice: she learned...'). Because 'herself' is an emphatic appositive tied directly to Rosa as subject, the following 'she' can only refer to Rosa. The nearest feminine candidates in the coordinate noun phrases ('inventory software', 'medical records') are inanimate and cannot perform learning, and 'a clinic' appears only later in a subordinate clause ('before a clinic closed'). So a single defensible antecedent exists: Rosa mentioned in b4.",
      "distractors": [
        {
          "option_id": "A",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'a clinic' is singular and could in principle be referred to by a pronoun, but it appears later in b4 inside the subordinate clause 'before a clinic closed' and is inanimate; it cannot be the subject who 'learned inventory software, then medical records'. The pronoun precedes this mention, so a cataphoric reading is also excluded by the coordinate verb sequence.",
          "evidence_sentence_ids": [
            "b4"
          ]
        },
        {
          "option_id": "B",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'inventory software' is an inanimate noun phrase and cannot serve as the subject of 'learned' in the clause 'she learned inventory software'. It is the object of the learning verb, not its agent, and cannot antecede 'she'.",
          "evidence_sentence_ids": [
            "b4"
          ]
        },
        {
          "option_id": "C",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'medical records' is likewise inanimate and appears as the object of 'learned' after 'then'. It cannot be the agent of learning or the referent of the preceding 'she'.",
          "evidence_sentence_ids": [
            "b4"
          ]
        },
        {
          "option_id": "D",
          "grammatically_compatible": true,
          "semantically_compatible": true,
          "contextually_plausible": true,
          "ruled_out": false,
          "difficulty_appropriate": true,
          "explanation": "'Rosa' is the only compatible antecedent: feminine singular, animate, agentive, and directly linked to the emphatic 'herself' in the same clause. The passage's opening establishes Rosa as the central worker figure, and b4 continues her retraining narrative.",
          "evidence_sentence_ids": [
            "a1",
            "b4"
          ]
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:18:39 +0330 · reference_review · validated-response

[Event 31](events/000031-20261228-231839+0330-reference_review-validated-response.json)

```
{
  "passage_version": "75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2",
  "verdicts": [
    {
      "id": "q-a-10-rc1",
      "verdict": "unique",
      "resolved_antecedent": {
        "paragraph": "b",
        "text": "Rosa",
        "sentence_id": "b4"
      },
      "explanation": "The pronoun 'she' in b4 occurs in the clause 'she learned inventory software, then medical records', immediately following the proper name 'Rosa' in the same sentence ('Rosa herself retrained twice: she learned...'). Because 'herself' is an emphatic appositive tied directly to Rosa as subject, the following 'she' can only refer to Rosa. The nearest feminine candidates in the coordinate noun phrases ('inventory software', 'medical records') are inanimate and cannot perform learning, and 'a clinic' appears only later in a subordinate clause ('before a clinic closed'). So a single defensible antecedent exists: Rosa mentioned in b4.",
      "distractors": [
        {
          "option_id": "A",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'a clinic' is singular and could in principle be referred to by a pronoun, but it appears later in b4 inside the subordinate clause 'before a clinic closed' and is inanimate; it cannot be the subject who 'learned inventory software, then medical records'. The pronoun precedes this mention, so a cataphoric reading is also excluded by the coordinate verb sequence.",
          "evidence_sentence_ids": [
            "b4"
          ]
        },
        {
          "option_id": "B",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'inventory software' is an inanimate noun phrase and cannot serve as the subject of 'learned' in the clause 'she learned inventory software'. It is the object of the learning verb, not its agent, and cannot antecede 'she'.",
          "evidence_sentence_ids": [
            "b4"
          ]
        },
        {
          "option_id": "C",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'medical records' is likewise inanimate and appears as the object of 'learned' after 'then'. It cannot be the agent of learning or the referent of the preceding 'she'.",
          "evidence_sentence_ids": [
            "b4"
          ]
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:18:39 +0330 · questions · reference-repair-plan

[Event 33](events/000033-20261228-231839+0330-questions-reference-repair-plan.json)

```
{
  "passage_version": "75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2",
  "candidates": {
    "q-a-10-rc1": {
      "candidate": {
        "id": "q-a-10-rc1",
        "slot": "q-a-10",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "b",
          "text": "she",
          "sentence_id": "b4",
          "start": 244,
          "end": 247
        },
        "antecedent": {
          "paragraph": "b",
          "text": "Rosa",
          "sentence_id": "b4"
        },
        "context_sentence_ids": [
          "b4"
        ],
        "grammatical_explanation": "In b4, 'Rosa herself retrained twice: she learned inventory software... before... she returned...' the target 'she' is the subject of the clause 'she learned inventory software' and is anaphorically linked to the same person as the immediately preceding proper name 'Rosa'. Agreement, clause structure and the semantics of retraining/learning/returning to shifts all require a human agent; no other noun phrase in b4 is a plausible subject for learning or returning to shifts. The prior antecedent 'Rosa' is a single word, within the four-word limit.",
        "distractors": [
          {
            "text": "a clinic",
            "initial_plausibility": "Introduced in the same sentence before the second 'she' clause, so a reader scanning nearby nouns might briefly consider it as the subject of 'returned to short shifts'.",
            "shared_features": "It is a singular noun phrase in b4 and appears immediately before the target clause; it is also associated with an employment disruption event (closing).",
            "elimination": "'A clinic' is an institution, not a person, and cannot learn inventory software or medical records, nor return to short shifts as a worker. The grammar and meaning require a human agent, so the clinic cannot be the antecedent.",
            "evidence_sentence_ids": [
              "b4"
            ]
          },
          {
            "text": "medical records",
            "initial_plausibility": "It is the object of 'learned' in the first 'she' clause and is a plural noun phrase near the target, so a reader might momentarily connect it with the following clause.",
            "shared_features": "It is a noun phrase in b4 and part of Rosa's retraining sequence; it occupies a grammatically salient object position.",
            "elimination": "'Medical records' is a plural inanimate noun phrase and cannot be the subject of 'returned to short shifts'. Number agreement and semantic role rule it out.",
            "evidence_sentence_ids": [
              "b4"
            ]
          },
          {
            "text": "inventory software",
            "initial_plausibility": "It is the first object of 'learned' in the same sentence and could be seen as a nearby entity associated with the retraining process.",
            "shared_features": "It is a noun phrase in b4 and part of the same list of things Rosa learned; it shares the sentence with the target pronoun.",
            "elimination": "'Inventory software' is an inanimate object and cannot perform the human action 'returned to short shifts'. Its grammatical role as object rather than subject also makes it unavailable as the antecedent of the subject pronoun.",
            "evidence_sentence_ids": [
              "b4"
            ]
          }
        ]
      },
      "difficulty": "A2",
      "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
      "defects": [
        {
          "stage": "reference_review",
          "code": "grammatical_distractor_mismatch",
          "entity": "q-a-10",
          "path": [
            "distractors",
            "B"
          ],
          "observed": "'a clinic' is singular and could in principle be referred to by a pronoun, but it appears later in b4 inside the subordinate clause 'before a clinic closed' and is inanimate; it cannot be the subject who 'learned inventory software, then medical records'. The pronoun precedes this mention, so a cataphoric reading is also excluded by the coordinate verb sequence.",
          "category": "educational",
          "severity": null,
          "expected": "Replace the option with a grammatically compatible phrase.",
          "required_correction": "Replace the option with a grammatically compatible phrase.",
          "immutable_fields": [
            "passage",
            "paragraph_ids",
            "sentence_ids",
            "group_banks",
            "question_ids",
            "allocation",
            "unaffected_slots"
          ],
          "available_identifiers": [],
          "passage_context": {
            "paragraphs": [],
            "sentence_ids": []
          },
          "recoverability": "refine_question",
          "repair_action": "replace_distractor"
        },
        {
          "stage": "reference_review",
          "code": "semantic_distractor_mismatch",
          "entity": "q-a-10",
          "path": [
            "distractors",
            "B"
          ],
          "observed": "'a clinic' is singular and could in principle be referred to by a pronoun, but it appears later in b4 inside the subordinate clause 'before a clinic closed' and is inanimate; it cannot be the subject who 'learned inventory software, then medical records'. The pronoun precedes this mention, so a cataphoric reading is also excluded by the coordinate verb sequence.",
          "category": "educational",
          "severity": null,
          "expected": "Replace the option with one that can plausibly fill the role.",
          "required_correction": "Replace the option with one that can plausibly fill the role.",
          "immutable_fields": [
            "passage",
            "paragraph_ids",
            "sentence_ids",
            "group_banks",
            "question_ids",
            "allocation",
            "unaffected_slots"
          ],
          "available_identifiers": [],
          "passage_context": {
            "paragraphs": [],
            "sentence_ids": []
          },
          "recoverability": "refine_question",
          "repair_action": "replace_distractor"
        },
        {
          "stage": "reference_review",
          "code": "implausible_distractor",
          "entity": "q-a-10",
          "path": [
            "distractors",
            "B"
          ],
          "observed": "'a clinic' is singular and could in principle be referred to by a pronoun, but it appears later in b4 inside the subordinate clause 'before a clinic closed' and is inanimate; it cannot be the subject who 'learned inventory software, then medical records'. The pronoun precedes this mention, so a cataphoric reading is also excluded by the coordinate verb sequence.",
          "category": "educational",
          "severity": null,
          "expected": "Choose a competing interpretation that the context can eliminate.",
          "required_correction": "Choose a competing interpretation that the context can eliminate.",
          "immutable_fields": [
            "passage",
            "paragraph_ids",
            "sentence_ids",
            "group_banks",
            "question_ids",
            "allocation",
            "unaffected_slots"
          ],
          "available_identifiers": [],
          "passage_context": {
            "paragraphs": [],
            "sentence_ids": []
          },
          "recoverability": "refine_question",
          "repair_action": "strengthen_distractor"
        },
        {
          "stage": "reference_review",
          "code": "grammatical_distractor_mismatch",
          "entity": "q-a-10",
          "path": [
            "distractors",
            "D"
          ],
          "observed": "'inventory software' is an inanimate noun phrase and cannot serve as the subject of 'learned' in the clause 'she learned inventory software'. It is the object of the learning verb, not its agent, and cannot antecede 'she'.",
          "category": "educational",
          "severity": null,
          "expected": "Replace the option with a grammatically compatible phrase.",
          "required_correction": "Replace the option with a grammatically compatible phrase.",
          "immutable_fields": [
            "passage",
            "paragraph_ids",
            "sentence_ids",
            "group_banks",
            "question_ids",
            "allocation",
            "unaffected_slots"
          ],
          "available_identifiers": [],
          "passage_context": {
            "paragraphs": [],
            "sentence_ids": []
          },
          "recoverability": "refine_question",
          "repair_action": "replace_distractor"
        },
        {
          "stage": "reference_review",
          "code": "semantic_distractor_mismatch",
          "entity": "q-a-10",
          "path": [
            "distractors",
            "D"
          ],
          "observed": "'inventory software' is an inanimate noun phrase and cannot serve as the subject of 'learned' in the clause 'she learned inventory software'. It is the object of the learning verb, not its agent, and cannot antecede 'she'.",
          "category": "educational",
          "severity": null,
          "expected": "Replace the option with one that can plausibly fill the role.",
          "required_correction": "Replace the option with one that can plausibly fill the role.",
          "immutable_fields": [
            "passage",
            "paragraph_ids",
            "sentence_ids",
            "group_banks",
            "question_ids",
            "allocation",
            "unaffected_slots"
          ],
          "available_identifiers": [],
          "passage_context": {
            "paragraphs": [],
            "sentence_ids": []
          },
          "recoverability": "refine_question",
          "repair_action": "replace_distractor"
        },
        {
          "stage": "reference_review",
          "code": "implausible_distractor",
          "entity": "q-a-10",
          "path": [
            "distractors",
            "D"
          ],
          "observed": "'inventory software' is an inanimate noun phrase and cannot serve as the subject of 'learned' in the clause 'she learned inventory software'. It is the object of the learning verb, not its agent, and cannot antecede 'she'.",
          "category": "educational",
          "severity": null,
          "expected": "Choose a competing interpretation that the context can eliminate.",
          "required_correction": "Choose a competing interpretation that the context can eliminate.",
          "immutable_fields": [
            "passage",
            "paragraph_ids",
            "sentence_ids",
            "group_banks",
            "question_ids",
            "allocation",
            "unaffected_slots"
          ],
          "available_identifiers": [],
          "passage_context": {
            "paragraphs": [],
            "sentence_ids": []
          },
          "recoverability": "refine_question",
          "repair_action": "strengthen_distractor"
        },
        {
          "stage": "reference_review",
          "code": "grammatical_distractor_mismatch",
          "entity": "q-a-10",
          "path": [
            "distractors",
            "C"
          ],
          "observed": "'medical records' is likewise inanimate and appears as the object of 'learned' after 'then'. It cannot be the agent of learning or the referent of the preceding 'she'.",
          "category": "educational",
          "severity": null,
          "expected": "Replace the option with a grammatically compatible phrase.",
          "required_correction": "Replace the option with a grammatically compatible phrase.",
          "immutable_fields": [
            "passage",
            "paragraph_ids",
            "sentence_ids",
            "group_banks",
            "question_ids",
            "allocation",
            "unaffected_slots"
          ],
          "available_identifiers": [],
          "passage_context": {
            "paragraphs": [],
            "sentence_ids": []
          },
          "recoverability": "refine_question",
          "repair_action": "replace_distractor"
        },
        {
          "stage": "reference_review",
          "code": "semantic_distractor_mismatch",
          "entity": "q-a-10",
          "path": [
            "distractors",
            "C"
          ],
          "observed": "'medical records' is likewise inanimate and appears as the object of 'learned' after 'then'. It cannot be the agent of learning or the referent of the preceding 'she'.",
          "category": "educational",
          "severity": null,
          "expected": "Replace the option with one that can plausibly fill the role.",
          "required_correction": "Replace the option with one that can plausibly fill the role.",
          "immutable_fields": [
            "passage",
            "paragraph_ids",
            "sentence_ids",
            "group_banks",
            "question_ids",
            "allocation",
            "unaffected_slots"
          ],
          "available_identifiers": [],
          "passage_context": {
            "paragraphs": [],
            "sentence_ids": []
          },
          "recoverability": "refine_question",
          "repair_action": "replace_distractor"
        },
        {
          "stage": "reference_review",
          "code": "implausible_distractor",
          "entity": "q-a-10",
          "path": [
            "distractors",
            "C"
          ],
          "observed": "'medical records' is likewise inanimate and appears as the object of 'learned' after 'then'. It cannot be the agent of learning or the referent of the preceding 'she'.",
          "category": "educational",
          "severity": null,
          "expected": "Choose a competing interpretation that the context can eliminate.",
          "required_correction": "Choose a competing interpretation that the context can eliminate.",
          "immutable_fields": [
            "passage",
            "paragraph_ids",
            "sentence_ids",
            "group_banks",
            "question_ids",
            "allocation",
            "unaffected_slots"
          ],
          "available_identifiers": [],
          "passage_context": {
            "paragraphs": [],
            "sentence_ids": []
          },
          "recoverability": "refine_question",
          "repair_action": "strengthen_distractor"
        }
      ]
    }
  }
}
```

### 2026-12-28 23:18:39 +0330 · question_feasibility · operation-started

[Event 34](events/000034-20261228-231839+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "42f0d202-0472-41a7-92dc-1af4d6d13739",
  "operation": "generate",
  "request": {
    "_candidate_id": "42f0d202-0472-41a7-92dc-1af4d6d13739",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "criticism",
        "topic": "work and social change",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "questions": [
          {
            "slot": "q-a-1",
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "C2"
          },
          {
            "slot": "q-a-2",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-b"
          },
          {
            "slot": "q-a-3",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-b"
          },
          {
            "slot": "q-a-4",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-5",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-6",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-8",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2"
          },
          {
            "slot": "q-a-10",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          }
        ],
        "word_budget": [
          67,
          83
        ],
        "groups": [
          {
            "ref": "g-b",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-2",
              "q-a-3"
            ]
          },
          {
            "ref": "g-e",
            "family": "MATCHING_FEATURES",
            "questions": [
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
    "defects": [
      {
        "stage": "passage_length_check",
        "code": "passage_repair_no_progress",
        "entity": "passage-a",
        "path": [
          "passages",
          0,
          "paragraphs"
        ],
        "observed": {
          "paragraph_words": [
            100,
            122,
            137,
            140,
            135,
            134,
            139,
            130
          ],
          "passage_words": 1037,
          "distance_to_range": 287,
          "improved": false
        },
        "category": "structural",
        "severity": null,
        "expected": "600–750 prose words; aim for 675",
        "required_correction": "600–750 prose words; aim for 675",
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
    "frozen_passages": [
      {
        "slot": "passage-a",
        "title": "Rebuilding Work After the Factory Gates Close",
        "paragraphs": [
          {
            "ref": "a",
            "text": "Rosa turned off the sewing machine and heard the plant hooter die. That was at four o'clock on a Friday. By six, she had signed for a severance envelope and joined the queue at the benefits office. Her town, named Meridan, once made upholstery fabric for half the furniture chains in the country. The mill counted three thousand workers in 1990 and now counts none."
          },
          {
            "ref": "b",
            "text": "Carmakers automated. Cheap imports arrived by container. Furniture firms moved their orders to towns where labour was cheaper and unions weaker, and Meridan's advantage in skilled hands dissolved almost overnight. Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse. Her story is not unusual, and that is precisely what makes it a public problem rather than a private misfortune."
          },
          {
            "ref": "c",
            "text": "The question that policy tends to frame as a shortage of jobs is in fact a shortage of transition. When a single employer collapses, the skills of hundreds of people do not become worthless; they become unreadable to the systems that hire. A former supervisor's twenty years of coordinating shifts rarely appears on an online application form, because the form asks for keywords, not judgment. What Meridan lacked was not capability but a mechanism for converting capability into recognisable credentials and credible introductions."
          },
          {
            "ref": "d",
            "text": "Consider the training centre that opened beside the old mill in 2004. It promised to 'future-proof' the town with courses in coding and logistics. Enrolment was high for two years; completion was low. Trainees who had spent decades on production lines found sitting at screens all day alien, and local employers rarely hired graduates over applicants with recent experience. The centre's director later admitted that the curriculum had been designed by consultants who had never visited the town, a mistake that turned a reasonable idea into a wasted building."
          },
          {
            "ref": "e",
            "text": "Contrast this with the credit union two streets away. It began offering small loans to laid-off workers in the same year. The staff knew every borrower; they assessed character and repair skills rather than credit scores alone. Several of those borrowers started small repair garages and upholstery workshops that survived when the large plants did not. The credit union did not create more jobs in the aggregate, but it changed who got to try, and that changed who succeeded."
          },
          {
            "ref": "f",
            "text": "This is not an argument for cutting job-search obligations, nor for sentimentalising small business. Some workers cannot retrain, some towns cannot diversify, and the credit union's loans carried real risk. What it suggests is narrower but sharper: transition programmes succeed when they preserve a person's history instead of asking them to discard it. A curriculum aimed at strangers may raise enrolment figures while quietly wasting both public money and the remaining working years of people who were never given a fair assessment of what they already knew."
          },
          {
            "ref": "g",
            "text": "Rosa eventually became a shift leader at the warehouse, the same role she had held at the mill under a different name. The work did not pay enough, and it did not restore the town. Yet it preserved her habits of planning and teaching others, and those habits kept a crew together through two difficult winters. Her dignity survived not because a programme rescued her but because one employer, briefly and imperfectly, recognised what her previous employers had trained and then abandoned."
          },
          {
            "ref": "h",
            "text": "Places like Meridan are often discussed as problems of economic geography: capital moves, workers stay, and the two drift apart. A more honest account treats the gap as a failure of translation. The skills are there; the forums, references and institutions that once made them legible have gone. Rebuilding them is slower, less photogenic and more dependent on local judgment than most policy announcements admit. Yet without that work, the next plant closure will not merely end jobs. It will render the next Rosa unreadable to every employer who might have hired her."
          }
        ]
      }
    ],
    "passage_version": "75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 66,
        "text": "Rosa turned off the sewing machine and heard the plant hooter die."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 67,
        "end": 104,
        "text": "That was at four o'clock on a Friday."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 105,
        "end": 197,
        "text": "By six, she had signed for a severance envelope and joined the queue at the benefits office."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 198,
        "end": 296,
        "text": "Her town, named Meridan, once made upholstery fabric for half the furniture chains in the country."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 297,
        "end": 365,
        "text": "The mill counted three thousand workers in 1990 and now counts none."
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 20,
        "text": "Carmakers automated."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 21,
        "end": 56,
        "text": "Cheap imports arrived by container."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 57,
        "end": 213,
        "text": "Furniture firms moved their orders to towns where labour was cheaper and unions weaker, and Meridan's advantage in skilled hands dissolved almost overnight."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 214,
        "end": 377,
        "text": "Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 378,
        "end": 490,
        "text": "Her story is not unusual, and that is precisely what makes it a public problem rather than a private misfortune."
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 98,
        "text": "The question that policy tends to frame as a shortage of jobs is in fact a shortage of transition."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 99,
        "end": 239,
        "text": "When a single employer collapses, the skills of hundreds of people do not become worthless; they become unreadable to the systems that hire."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 240,
        "end": 393,
        "text": "A former supervisor's twenty years of coordinating shifts rarely appears on an online application form, because the form asks for keywords, not judgment."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 394,
        "end": 532,
        "text": "What Meridan lacked was not capability but a mechanism for converting capability into recognisable credentials and credible introductions."
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 69,
        "text": "Consider the training centre that opened beside the old mill in 2004."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 70,
        "end": 146,
        "text": "It promised to 'future-proof' the town with courses in coding and logistics."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 147,
        "end": 200,
        "text": "Enrolment was high for two years; completion was low."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 201,
        "end": 374,
        "text": "Trainees who had spent decades on production lines found sitting at screens all day alien, and local employers rarely hired graduates over applicants with recent experience."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 375,
        "end": 560,
        "text": "The centre's director later admitted that the curriculum had been designed by consultants who had never visited the town, a mistake that turned a reasonable idea into a wasted building."
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 53,
        "text": "Contrast this with the credit union two streets away."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 54,
        "end": 121,
        "text": "It began offering small loans to laid-off workers in the same year."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 122,
        "end": 227,
        "text": "The staff knew every borrower; they assessed character and repair skills rather than credit scores alone."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 228,
        "end": 353,
        "text": "Several of those borrowers started small repair garages and upholstery workshops that survived when the large plants did not."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 354,
        "end": 476,
        "text": "The credit union did not create more jobs in the aggregate, but it changed who got to try, and that changed who succeeded."
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 100,
        "text": "This is not an argument for cutting job-search obligations, nor for sentimentalising small business."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 101,
        "end": 206,
        "text": "Some workers cannot retrain, some towns cannot diversify, and the credit union's loans carried real risk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 207,
        "end": 354,
        "text": "What it suggests is narrower but sharper: transition programmes succeed when they preserve a person's history instead of asking them to discard it."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 355,
        "end": 562,
        "text": "A curriculum aimed at strangers may raise enrolment figures while quietly wasting both public money and the remaining working years of people who were never given a fair assessment of what they already knew."
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 118,
        "text": "Rosa eventually became a shift leader at the warehouse, the same role she had held at the mill under a different name."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 119,
        "end": 180,
        "text": "The work did not pay enough, and it did not restore the town."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 181,
        "end": 310,
        "text": "Yet it preserved her habits of planning and teaching others, and those habits kept a crew together through two difficult winters."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 311,
        "end": 489,
        "text": "Her dignity survived not because a programme rescued her but because one employer, briefly and imperfectly, recognised what her previous employers had trained and then abandoned."
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 128,
        "text": "Places like Meridan are often discussed as problems of economic geography: capital moves, workers stay, and the two drift apart."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 129,
        "end": 194,
        "text": "A more honest account treats the gap as a failure of translation."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 195,
        "end": 295,
        "text": "The skills are there; the forums, references and institutions that once made them legible have gone."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 296,
        "end": 413,
        "text": "Rebuilding them is slower, less photogenic and more dependent on local judgment than most policy announcements admit."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 414,
        "end": 485,
        "text": "Yet without that work, the next plant closure will not merely end jobs."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 486,
        "end": 569,
        "text": "It will render the next Rosa unreadable to every employer who might have hired her."
      }
    ],
    "slot_requirements": [
      {
        "slot": "q-a-1",
        "family": "VOCABULARY_IN_CONTEXT",
        "competency": "R03",
        "difficulty": "C2",
        "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase.",
        "evidence_scope": "contextual",
        "requirement": "A word or phrase whose intended sense is recoverable from surrounding language."
      },
      {
        "slot": "q-a-2",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R08",
        "difficulty": "B2",
        "group": "g-b",
        "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
        "evidence_scope": "contextual",
        "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-3",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R05",
        "difficulty": "B2",
        "group": "g-b",
        "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
        "evidence_scope": "contextual",
        "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-4",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "max_words": 4,
        "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
        "evidence_scope": "opening",
        "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
      },
      {
        "slot": "q-a-5",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "max_words": 4,
        "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
        "evidence_scope": "opening",
        "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
      },
      {
        "slot": "q-a-6",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "reading_operation": "Identify the main message or summarize the text as a whole.",
        "evidence_scope": "whole_passage",
        "requirement": "A coherent central message developed across the passage."
      },
      {
        "slot": "q-a-7",
        "family": "MATCHING_FEATURES",
        "competency": "R07",
        "difficulty": "C1",
        "group": "g-e",
        "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
        "evidence_scope": "whole_passage_search",
        "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-8",
        "family": "MATCHING_FEATURES",
        "competency": "R04",
        "difficulty": "C1",
        "group": "g-e",
        "reading_operation": "Derive a warranted implication from textual clues.",
        "evidence_scope": "contextual",
        "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-9",
        "family": "MULTIPLE_CHOICE",
        "competency": "R09",
        "difficulty": "C2",
        "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
        "evidence_scope": "cross_paragraph",
        "requirement": "Complementary information in separate paragraphs that must be combined."
      },
      {
        "slot": "q-a-10",
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "A2",
        "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
        "evidence_scope": "target_and_antecedent",
        "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
        "requirement": "A referring expression with one defensible antecedent and three credible, difficulty-appropriate alternatives that passage evidence eliminates. Include a prior antecedent of at most four words and three genuine competing antecedents that the text rules out. Integrate the competing entities or concepts naturally in the discourse."
      }
    ],
    "pronoun_coordinates": {
      "a2": [
        [
          67,
          71,
          "That"
        ]
      ],
      "a3": [
        [
          113,
          116,
          "she"
        ]
      ],
      "a4": [
        [
          198,
          201,
          "Her"
        ]
      ],
      "b3": [
        [
          79,
          84,
          "their"
        ]
      ],
      "b4": [
        [
          219,
          226,
          "herself"
        ],
        [
          244,
          247,
          "she"
        ],
        [
          325,
          328,
          "she"
        ]
      ],
      "b5": [
        [
          378,
          381,
          "Her"
        ],
        [
          408,
          412,
          "that"
        ],
        [
          437,
          439,
          "it"
        ]
      ],
      "c1": [
        [
          13,
          17,
          "that"
        ]
      ],
      "c2": [
        [
          191,
          195,
          "they"
        ],
        [
          229,
          233,
          "that"
        ]
      ],
      "d1": [
        [
          29,
          33,
          "that"
        ]
      ],
      "d2": [
        [
          70,
          72,
          "It"
        ]
      ],
      "d4": [
        [
          210,
          213,
          "who"
        ]
      ],
      "d5": [
        [
          412,
          416,
          "that"
        ],
        [
          465,
          468,
          "who"
        ],
        [
          507,
          511,
          "that"
        ]
      ],
      "e1": [
        [
          9,
          13,
          "this"
        ]
      ],
      "e2": [
        [
          54,
          56,
          "It"
        ]
      ],
      "e3": [
        [
          153,
          157,
          "they"
        ]
      ],
      "e4": [
        [
          239,
          244,
          "those"
        ],
        [
          309,
          313,
          "that"
        ]
      ],
      "e5": [
        [
          418,
          420,
          "it"
        ],
        [
          429,
          432,
          "who"
        ],
        [
          449,
          453,
          "that"
        ],
        [
          462,
          465,
          "who"
        ]
      ],
      "f1": [
        [
          0,
          4,
          "This"
        ]
      ],
      "f3": [
        [
          212,
          214,
          "it"
        ],
        [
          284,
          288,
          "they"
        ],
        [
          335,
          339,
          "them"
        ],
        [
          351,
          353,
          "it"
        ]
      ],
      "f4": [
        [
          497,
          500,
          "who"
        ],
        [
          544,
          548,
          "they"
        ]
      ],
      "g1": [
        [
          70,
          73,
          "she"
        ]
      ],
      "g2": [
        [
          152,
          154,
          "it"
        ]
      ],
      "g3": [
        [
          185,
          187,
          "it"
        ],
        [
          198,
          201,
          "her"
        ],
        [
          246,
          251,
          "those"
        ]
      ],
      "g4": [
        [
          311,
          314,
          "Her"
        ],
        [
          364,
          367,
          "her"
        ],
        [
          435,
          438,
          "her"
        ]
      ],
      "h3": [
        [
          257,
          261,
          "that"
        ],
        [
          272,
          276,
          "them"
        ]
      ],
      "h4": [
        [
          307,
          311,
          "them"
        ]
      ],
      "h5": [
        [
          426,
          430,
          "that"
        ]
      ],
      "h6": [
        [
          486,
          488,
          "It"
        ],
        [
          544,
          547,
          "who"
        ],
        [
          565,
          568,
          "her"
        ]
      ]
    },
    "reference_repairs": [
      {
        "candidate": {
          "id": "q-a-10-rc1",
          "slot": "q-a-10",
          "reference_type": "pronoun",
          "target": {
            "paragraph": "b",
            "text": "she",
            "sentence_id": "b4",
            "start": 244,
            "end": 247
          },
          "antecedent": {
            "paragraph": "b",
            "text": "Rosa",
            "sentence_id": "b4"
          },
          "context_sentence_ids": [
            "b4"
          ],
          "grammatical_explanation": "In b4, 'Rosa herself retrained twice: she learned inventory software... before... she returned...' the target 'she' is the subject of the clause 'she learned inventory software' and is anaphorically linked to the same person as the immediately preceding proper name 'Rosa'. Agreement, clause structure and the semantics of retraining/learning/returning to shifts all require a human agent; no other noun phrase in b4 is a plausible subject for learning or returning to shifts. The prior antecedent 'Rosa' is a single word, within the four-word limit.",
          "distractors": [
            {
              "text": "a clinic",
              "initial_plausibility": "Introduced in the same sentence before the second 'she' clause, so a reader scanning nearby nouns might briefly consider it as the subject of 'returned to short shifts'.",
              "shared_features": "It is a singular noun phrase in b4 and appears immediately before the target clause; it is also associated with an employment disruption event (closing).",
              "elimination": "'A clinic' is an institution, not a person, and cannot learn inventory software or medical records, nor return to short shifts as a worker. The grammar and meaning require a human agent, so the clinic cannot be the antecedent.",
              "evidence_sentence_ids": [
                "b4"
              ]
            },
            {
              "text": "medical records",
              "initial_plausibility": "It is the object of 'learned' in the first 'she' clause and is a plural noun phrase near the target, so a reader might momentarily connect it with the following clause.",
              "shared_features": "It is a noun phrase in b4 and part of Rosa's retraining sequence; it occupies a grammatically salient object position.",
              "elimination": "'Medical records' is a plural inanimate noun phrase and cannot be the subject of 'returned to short shifts'. Number agreement and semantic role rule it out.",
              "evidence_sentence_ids": [
                "b4"
              ]
            },
            {
              "text": "inventory software",
              "initial_plausibility": "It is the first object of 'learned' in the same sentence and could be seen as a nearby entity associated with the retraining process.",
              "shared_features": "It is a noun phrase in b4 and part of the same list of things Rosa learned; it shares the sentence with the target pronoun.",
              "elimination": "'Inventory software' is an inanimate object and cannot perform the human action 'returned to short shifts'. Its grammatical role as object rather than subject also makes it unavailable as the antecedent of the subject pronoun.",
              "evidence_sentence_ids": [
                "b4"
              ]
            }
          ]
        },
        "difficulty": "A2",
        "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
        "defects": [
          {
            "stage": "reference_review",
            "code": "grammatical_distractor_mismatch",
            "entity": "q-a-10",
            "path": [
              "distractors",
              "B"
            ],
            "observed": "'a clinic' is singular and could in principle be referred to by a pronoun, but it appears later in b4 inside the subordinate clause 'before a clinic closed' and is inanimate; it cannot be the subject who 'learned inventory software, then medical records'. The pronoun precedes this mention, so a cataphoric reading is also excluded by the coordinate verb sequence.",
            "category": "educational",
            "severity": null,
            "expected": "Replace the option with a grammatically compatible phrase.",
            "required_correction": "Replace the option with a grammatically compatible phrase.",
            "immutable_fields": [
              "passage",
              "paragraph_ids",
              "sentence_ids",
              "group_banks",
              "question_ids",
              "allocation",
              "unaffected_slots"
            ],
            "available_identifiers": [],
            "passage_context": {
              "paragraphs": [],
              "sentence_ids": []
            },
            "recoverability": "refine_question",
            "repair_action": "replace_distractor"
          },
          {
            "stage": "reference_review",
            "code": "semantic_distractor_mismatch",
            "entity": "q-a-10",
            "path": [
              "distractors",
              "B"
            ],
            "observed": "'a clinic' is singular and could in principle be referred to by a pronoun, but it appears later in b4 inside the subordinate clause 'before a clinic closed' and is inanimate; it cannot be the subject who 'learned inventory software, then medical records'. The pronoun precedes this mention, so a cataphoric reading is also excluded by the coordinate verb sequence.",
            "category": "educational",
            "severity": null,
            "expected": "Replace the option with one that can plausibly fill the role.",
            "required_correction": "Replace the option with one that can plausibly fill the role.",
            "immutable_fields": [
              "passage",
              "paragraph_ids",
              "sentence_ids",
              "group_banks",
              "question_ids",
              "allocation",
              "unaffected_slots"
            ],
            "available_identifiers": [],
            "passage_context": {
              "paragraphs": [],
              "sentence_ids": []
            },
            "recoverability": "refine_question",
            "repair_action": "replace_distractor"
          },
          {
            "stage": "reference_review",
            "code": "implausible_distractor",
            "entity": "q-a-10",
            "path": [
              "distractors",
              "B"
            ],
            "observed": "'a clinic' is singular and could in principle be referred to by a pronoun, but it appears later in b4 inside the subordinate clause 'before a clinic closed' and is inanimate; it cannot be the subject who 'learned inventory software, then medical records'. The pronoun precedes this mention, so a cataphoric reading is also excluded by the coordinate verb sequence.",
            "category": "educational",
            "severity": null,
            "expected": "Choose a competing interpretation that the context can eliminate.",
            "required_correction": "Choose a competing interpretation that the context can eliminate.",
            "immutable_fields": [
              "passage",
              "paragraph_ids",
              "sentence_ids",
              "group_banks",
              "question_ids",
              "allocation",
              "unaffected_slots"
            ],
            "available_identifiers": [],
            "passage_context": {
              "paragraphs": [],
              "sentence_ids": []
            },
            "recoverability": "refine_question",
            "repair_action": "strengthen_distractor"
          },
          {
            "stage": "reference_review",
            "code": "grammatical_distractor_mismatch",
            "entity": "q-a-10",
            "path": [
              "distractors",
              "D"
            ],
            "observed": "'inventory software' is an inanimate noun phrase and cannot serve as the subject of 'learned' in the clause 'she learned inventory software'. It is the object of the learning verb, not its agent, and cannot antecede 'she'.",
            "category": "educational",
            "severity": null,
            "expected": "Replace the option with a grammatically compatible phrase.",
            "required_correction": "Replace the option with a grammatically compatible phrase.",
            "immutable_fields": [
              "passage",
              "paragraph_ids",
              "sentence_ids",
              "group_banks",
              "question_ids",
              "allocation",
              "unaffected_slots"
            ],
            "available_identifiers": [],
            "passage_context": {
              "paragraphs": [],
              "sentence_ids": []
            },
            "recoverability": "refine_question",
            "repair_action": "replace_distractor"
          },
          {
            "stage": "reference_review",
            "code": "semantic_distractor_mismatch",
            "entity": "q-a-10",
            "path": [
              "distractors",
              "D"
            ],
            "observed": "'inventory software' is an inanimate noun phrase and cannot serve as the subject of 'learned' in the clause 'she learned inventory software'. It is the object of the learning verb, not its agent, and cannot antecede 'she'.",
            "category": "educational",
            "severity": null,
            "expected": "Replace the option with one that can plausibly fill the role.",
            "required_correction": "Replace the option with one that can plausibly fill the role.",
            "immutable_fields": [
              "passage",
              "paragraph_ids",
              "sentence_ids",
              "group_banks",
              "question_ids",
              "allocation",
              "unaffected_slots"
            ],
            "available_identifiers": [],
            "passage_context": {
              "paragraphs": [],
              "sentence_ids": []
            },
            "recoverability": "refine_question",
            "repair_action": "replace_distractor"
          },
          {
            "stage": "reference_review",
            "code": "implausible_distractor",
            "entity": "q-a-10",
            "path": [
              "distractors",
              "D"
            ],
            "observed": "'inventory software' is an inanimate noun phrase and cannot serve as the subject of 'learned' in the clause 'she learned inventory software'. It is the object of the learning verb, not its agent, and cannot antecede 'she'.",
            "category": "educational",
            "severity": null,
            "expected": "Choose a competing interpretation that the context can eliminate.",
            "required_correction": "Choose a competing interpretation that the context can eliminate.",
            "immutable_fields": [
              "passage",
              "paragraph_ids",
              "sentence_ids",
              "group_banks",
              "question_ids",
              "allocation",
              "unaffected_slots"
            ],
            "available_identifiers": [],
            "passage_context": {
              "paragraphs": [],
              "sentence_ids": []
            },
            "recoverability": "refine_question",
            "repair_action": "strengthen_distractor"
          },
          {
            "stage": "reference_review",
            "code": "grammatical_distractor_mismatch",
            "entity": "q-a-10",
            "path": [
              "distractors",
              "C"
            ],
            "observed": "'medical records' is likewise inanimate and appears as the object of 'learned' after 'then'. It cannot be the agent of learning or the referent of the preceding 'she'.",
            "category": "educational",
            "severity": null,
            "expected": "Replace the option with a grammatically compatible phrase.",
            "required_correction": "Replace the option with a grammatically compatible phrase.",
            "immutable_fields": [
              "passage",
              "paragraph_ids",
              "sentence_ids",
              "group_banks",
              "question_ids",
              "allocation",
              "unaffected_slots"
            ],
            "available_identifiers": [],
            "passage_context": {
              "paragraphs": [],
              "sentence_ids": []
            },
            "recoverability": "refine_question",
            "repair_action": "replace_distractor"
          },
          {
            "stage": "reference_review",
            "code": "semantic_distractor_mismatch",
            "entity": "q-a-10",
            "path": [
              "distractors",
              "C"
            ],
            "observed": "'medical records' is likewise inanimate and appears as the object of 'learned' after 'then'. It cannot be the agent of learning or the referent of the preceding 'she'.",
            "category": "educational",
            "severity": null,
            "expected": "Replace the option with one that can plausibly fill the role.",
            "required_correction": "Replace the option with one that can plausibly fill the role.",
            "immutable_fields": [
              "passage",
              "paragraph_ids",
              "sentence_ids",
              "group_banks",
              "question_ids",
              "allocation",
              "unaffected_slots"
            ],
            "available_identifiers": [],
            "passage_context": {
              "paragraphs": [],
              "sentence_ids": []
            },
            "recoverability": "refine_question",
            "repair_action": "replace_distractor"
          },
          {
            "stage": "reference_review",
            "code": "implausible_distractor",
            "entity": "q-a-10",
            "path": [
              "distractors",
              "C"
            ],
            "observed": "'medical records' is likewise inanimate and appears as the object of 'learned' after 'then'. It cannot be the agent of learning or the referent of the preceding 'she'.",
            "category": "educational",
            "severity": null,
            "expected": "Choose a competing interpretation that the context can eliminate.",
            "required_correction": "Choose a competing interpretation that the context can eliminate.",
            "immutable_fields": [
              "passage",
              "paragraph_ids",
              "sentence_ids",
              "group_banks",
              "question_ids",
              "allocation",
              "unaffected_slots"
            ],
            "available_identifiers": [],
            "passage_context": {
              "paragraphs": [],
              "sentence_ids": []
            },
            "recoverability": "refine_question",
            "repair_action": "strengthen_distractor"
          }
        ]
      }
    ],
    "segment": "question_feasibility",
    "_http_reserve": 3
  }
}
```

### 2026-12-28 23:18:47 +0330 · question_feasibility · wire-body

[Event 35](events/000035-20261228-231847+0330-question_feasibility-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229034840-d6d4d157-36f0-4896-b2d1-2af8facd1bd7\",\"object\":\"chat.completion\",\"created\":1798487327,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"passage_version\\\":\\\"75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2\\\",\\\"repairs\\\":[{\\\"id\\\":\\\"q-a-10-rc1\\\",\\\"target\\\":null,\\\"antecedent\\\":null,\\\"context_sentence_ids\\\":null,\\\"distractors\\\":[{\\\"option_id\\\":\\\"B\\\",\\\"distractor\\\":{\\\"text\\\":\\\"the benefits office\\\",\\\"initial_plausibility\\\":\\\"It is a singular place people go to after job loss and appears near the start of Rosa's story, so a reader tracking who or what 'she' refers to might briefly consider it as the entity returning to work.\\\",\\\"shared_features\\\":\\\"It is a singular, definite noun phrase associated with a workplace/employment disruption in paragraph a3 and is prominent early in Rosa's narrative.\\\",\\\"elimination\\\":\\\"'The benefits office' is a place, not a person, and cannot learn inventory software, learn medical records, or return to short shifts as a worker. The verb sequence in b4 requires a human agent, so the office cannot be the antecedent.\\\",\\\"evidence_sentence_ids\\\":[\\\"a3\\\",\\\"b4\\\"]}},{\\\"option_id\\\":\\\"D\\\",\\\"distractor\\\":{\\\"text\\\":\\\"the grocery warehouse\\\",\\\"initial_plausibility\\\":\\\"It is the place where Rosa takes shifts and appears in the same sentence as the referenced 'she', so it could momentarily seem like the referent of 'she'.\\\",\\\"shared_features\\\":\\\"It is a singular noun phrase in b4 connected to employment and short shifts, and it appears very close to the target pronoun.\\\",\\\"elimination\\\":\\\"'The grocery warehouse' is a workplace, not a woman, and cannot be the subject who retrained twice or learned inventory software. The pronoun needs a human antecedent, which rules out the location in place of its worker.\\\",\\\"evidence_sentence_ids\\\":[\\\"b4\\\"]}},{\\\"option_id\\\":\\\"C\\\",\\\"distractor\\\":{\\\"text\\\":\\\"a former supervisor\\\",\\\"initial_plausibility\\\":\\\"It is a singular human noun phrase, and supervisors coordinate shifts, so a reader might briefly consider a supervisory person as the referent of 'she'.\\\",\\\"shared_features\\\":\\\"It is a singular, occupation-related human role that coordinates shifts and could plausibly be female; it is also linked to the same world of mill work as Rosa.\\\",\\\"elimination\\\":\\\"'A former supervisor' appears in c3, not in b4, and refers to a different person; the sentence b4 already introduces Rosa by name immediately before 'she', so the pronoun most naturally refers to Rosa, not to a supervisor mentioned in another paragraph.\\\",\\\"evidence_sentence_ids\\\":[\\\"b4\\\",\\\"c3\\\"]}}]}]}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":7855,\"completion_tokens\":547,\"total_tokens\":8402,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.001506},\"service_tier\":\"default\"}"
}
```

### 2026-12-28 23:18:47 +0330 · question_feasibility · wire-response

[Event 36](events/000036-20261228-231847+0330-question_feasibility-wire-response.json)

```
{"passage_version":"75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2","repairs":[{"id":"q-a-10-rc1","target":null,"antecedent":null,"context_sentence_ids":null,"distractors":[{"option_id":"B","distractor":{"text":"the benefits office","initial_plausibility":"It is a singular place people go to after job loss and appears near the start of Rosa's story, so a reader tracking who or what 'she' refers to might briefly consider it as the entity returning to work.","shared_features":"It is a singular, definite noun phrase associated with a workplace/employment disruption in paragraph a3 and is prominent early in Rosa's narrative.","elimination":"'The benefits office' is a place, not a person, and cannot learn inventory software, learn medical records, or return to short shifts as a worker. The verb sequence in b4 requires a human agent, so the office cannot be the antecedent.","evidence_sentence_ids":["a3","b4"]}},{"option_id":"D","distractor":{"text":"the grocery warehouse","initial_plausibility":"It is the place where Rosa takes shifts and appears in the same sentence as the referenced 'she', so it could momentarily seem like the referent of 'she'.","shared_features":"It is a singular noun phrase in b4 connected to employment and short shifts, and it appears very close to the target pronoun.","elimination":"'The grocery warehouse' is a workplace, not a woman, and cannot be the subject who retrained twice or learned inventory software. The pronoun needs a human antecedent, which rules out the location in place of its worker.","evidence_sentence_ids":["b4"]}},{"option_id":"C","distractor":{"text":"a former supervisor","initial_plausibility":"It is a singular human noun phrase, and supervisors coordinate shifts, so a reader might briefly consider a supervisory person as the referent of 'she'.","shared_features":"It is a singular, occupation-related human role that coordinates shifts and could plausibly be female; it is also linked to the same world of mill work as Rosa.","elimination":"'A former supervisor' appears in c3, not in b4, and refers to a different person; the sentence b4 already introduces Rosa by name immediately before 'she', so the pronoun most naturally refers to Rosa, not to a supervisor mentioned in another paragraph.","evidence_sentence_ids":["b4","c3"]}}]}]}
```

### 2026-12-28 23:18:47 +0330 · question_feasibility · decoded-response

[Event 38](events/000038-20261228-231847+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2",
  "repairs": [
    {
      "id": "q-a-10-rc1",
      "target": null,
      "antecedent": null,
      "context_sentence_ids": null,
      "distractors": [
        {
          "option_id": "B",
          "distractor": {
            "text": "the benefits office",
            "initial_plausibility": "It is a singular place people go to after job loss and appears near the start of Rosa's story, so a reader tracking who or what 'she' refers to might briefly consider it as the entity returning to work.",
            "shared_features": "It is a singular, definite noun phrase associated with a workplace/employment disruption in paragraph a3 and is prominent early in Rosa's narrative.",
            "elimination": "'The benefits office' is a place, not a person, and cannot learn inventory software, learn medical records, or return to short shifts as a worker. The verb sequence in b4 requires a human agent, so the office cannot be the antecedent.",
            "evidence_sentence_ids": [
              "a3",
              "b4"
            ]
          }
        },
        {
          "option_id": "D",
          "distractor": {
            "text": "the grocery warehouse",
            "initial_plausibility": "It is the place where Rosa takes shifts and appears in the same sentence as the referenced 'she', so it could momentarily seem like the referent of 'she'.",
            "shared_features": "It is a singular noun phrase in b4 connected to employment and short shifts, and it appears very close to the target pronoun.",
            "elimination": "'The grocery warehouse' is a workplace, not a woman, and cannot be the subject who retrained twice or learned inventory software. The pronoun needs a human antecedent, which rules out the location in place of its worker.",
            "evidence_sentence_ids": [
              "b4"
            ]
          }
        },
        {
          "option_id": "C",
          "distractor": {
            "text": "a former supervisor",
            "initial_plausibility": "It is a singular human noun phrase, and supervisors coordinate shifts, so a reader might briefly consider a supervisory person as the referent of 'she'.",
            "shared_features": "It is a singular, occupation-related human role that coordinates shifts and could plausibly be female; it is also linked to the same world of mill work as Rosa.",
            "elimination": "'A former supervisor' appears in c3, not in b4, and refers to a different person; the sentence b4 already introduces Rosa by name immediately before 'she', so the pronoun most naturally refers to Rosa, not to a supervisor mentioned in another paragraph.",
            "evidence_sentence_ids": [
              "b4",
              "c3"
            ]
          }
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:18:47 +0330 · question_feasibility · validated-response

[Event 39](events/000039-20261228-231847+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2",
  "repairs": [
    {
      "id": "q-a-10-rc1",
      "target": null,
      "antecedent": null,
      "context_sentence_ids": null,
      "distractors": [
        {
          "option_id": "B",
          "distractor": {
            "text": "the benefits office",
            "initial_plausibility": "It is a singular place people go to after job loss and appears near the start of Rosa's story, so a reader tracking who or what 'she' refers to might briefly consider it as the entity returning to work.",
            "shared_features": "It is a singular, definite noun phrase associated with a workplace/employment disruption in paragraph a3 and is prominent early in Rosa's narrative.",
            "elimination": "'The benefits office' is a place, not a person, and cannot learn inventory software, learn medical records, or return to short shifts as a worker. The verb sequence in b4 requires a human agent, so the office cannot be the antecedent.",
            "evidence_sentence_ids": [
              "a3",
              "b4"
            ]
          }
        },
        {
          "option_id": "D",
          "distractor": {
            "text": "the grocery warehouse",
            "initial_plausibility": "It is the place where Rosa takes shifts and appears in the same sentence as the referenced 'she', so it could momentarily seem like the referent of 'she'.",
            "shared_features": "It is a singular noun phrase in b4 connected to employment and short shifts, and it appears very close to the target pronoun.",
            "elimination": "'The grocery warehouse' is a workplace, not a woman, and cannot be the subject who retrained twice or learned inventory software. The pronoun needs a human antecedent, which rules out the location in place of its worker.",
            "evidence_sentence_ids": [
              "b4"
            ]
          }
        },
        {
          "option_id": "C",
          "distractor": {
            "text": "a former supervisor",
            "initial_plausibility": "It is a singular human noun phrase, and supervisors coordinate shifts, so a reader might briefly consider a supervisory person as the referent of 'she'.",
            "shared_features": "It is a singular, occupation-related human role that coordinates shifts and could plausibly be female; it is also linked to the same world of mill work as Rosa.",
            "elimination": "'A former supervisor' appears in c3, not in b4, and refers to a different person; the sentence b4 already introduces Rosa by name immediately before 'she', so the pronoun most naturally refers to Rosa, not to a supervisor mentioned in another paragraph.",
            "evidence_sentence_ids": [
              "b4",
              "c3"
            ]
          }
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:18:47 +0330 · questions · reference-repair-verdict

[Event 41](events/000041-20261228-231847+0330-questions-reference-repair-verdict.json)

```
{
  "passage_version": "75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2",
  "approved": [],
  "rejected": {
    "q-a-10-rc1": [
      "Defect(stage='question_feasibility', code='distractor_missing_from_passage', entity='q-a-10', path=('distractors', 'D'), observed=None, category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)"
    ]
  }
}
```

### 2026-12-28 23:18:47 +0330 · questions · preflight-verdict

[Event 42](events/000042-20261228-231847+0330-questions-preflight-verdict.json)

```
{
  "passage_version": "75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2",
  "slots": [
    {
      "slot": "q-a-1",
      "feasible": true,
      "evidence_sentence_ids": [
        "c3",
        "c2",
        "c4"
      ],
      "rationale": "Paragraph c contains several words whose intended sense requires contextual inference. In c3, 'unreadable' is used metaphorically: 'they become unreadable to the systems that hire' is glossed by c3's contrast between 'an online application form' asking for 'keywords, not judgment', and c2's statement that skills 'become unreadable to the systems that hire'. The surrounding language in c2-c4 even provides corrective paraphrases ('recognisable credentials and credible introductions'), so a C2 vocabulary question can target 'unreadable' (or 'recognisable') and require the reader to infer the meaning 'not recognised/not legible to hiring systems' from the paragraph's explanatory language rather than from the word's physical sense.",
      "repair": null
    },
    {
      "slot": "q-a-2",
      "feasible": true,
      "evidence_sentence_ids": [
        "c1",
        "c2",
        "c4"
      ],
      "rationale": "Paragraph c supplies an explicit claim-and-reason structure that a B2 matching sentence-endings task can develop. c1 states the central claim that the problem is 'a shortage of transition'; c2 supplies the supporting reason/evidence that collapsed firms leave skills 'unreadable to the systems that hire'; c4 states the consequence that Meridan lacked 'a mechanism for converting capability into recognisable credentials and credible introductions'. The paragraph thus contains a defensible claim (c1/c4), evidence (c2), and a causal link (the absence of translation mechanisms), which can support distinct completions. A second defensible relationship is available in d3-d4 or f3-f4, where claims about training outcomes are paired with explanatory evidence, so the group can avoid a single ambiguous answer.",
      "repair": null
    },
    {
      "slot": "q-a-3",
      "feasible": true,
      "evidence_sentence_ids": [
        "d3",
        "d4",
        "d5",
        "e1",
        "e5"
      ],
      "rationale": "The passage develops a clear contrast between the failed training centre in paragraph d and the credit union in paragraph e. e1 explicitly signals the contrast with 'Contrast this', and the surrounding sentences present the two institutions as differing in function and outcome: d2-d5 describe a curriculum designed by outsiders leading to wasted completion and money, while e2-e5 describe local knowledge and loans that changed who succeeded. B2 matching sentence-endings can target the function/relationship of these discourse parts (for example, the contrast between external curriculum and local assessment) by linking sentences from both paragraphs.",
      "repair": null
    },
    {
      "slot": "q-a-4",
      "feasible": true,
      "evidence_sentence_ids": [
        "a4",
        "a5"
      ],
      "rationale": "The opening paragraph states explicit, concrete facts suitable for a four-word short answer. a4 names the town 'Meridan' and states it 'once made upholstery fabric for half the furniture chains in the country'. a5 states that the mill 'counted three thousand workers in 1990 and now counts none'. Either fact provides a unique, contiguous extract within the word limit: 'Meridan' or 'upholstery fabric' or 'three thousand workers' or '1990'. Input from 'opening' scope is satisfied by paragraphs a-b, and the wording is non-ambiguous enough for A1.",
      "repair": null
    },
    {
      "slot": "q-a-5",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1",
        "a2",
        "a3"
      ],
      "rationale": "A distinct explicit fact is available in the opening for a second A1 short-answer item. a2 states the exact time and day: 'at four o'clock on a Friday'; a3 states that by six Rosa had signed for a severance envelope and joined the benefits queue; a1 states she turned off the sewing machine and heard the plant hooter die. Within four words, a question can ask for the day ('Friday'), the time ('four o'clock'), or the workplace action ('sewing machine'). Because q-a-4 already uses the mill/town facts, q-a-5 should target the time/day or activity to remain distinct and non-overlapping.",
      "repair": null
    },
    {
      "slot": "q-a-6",
      "feasible": true,
      "evidence_sentence_ids": [
        "b5",
        "c1",
        "c4",
        "f3",
        "h2",
        "h3",
        "h6"
      ],
      "rationale": "A coherent central message runs through the passage: plant closures are not simply job shortages but failures in the mechanisms that make workers' existing skills visible and credible. b5 establishes the public-problem frame; c1 reframes the issue as 'a shortage of transition'; c4 specifies the missing 'mechanism for converting capability into recognisable credentials'; f3 generalizes that programmes must 'preserve a person's history'; h3-h6 conclude that the skills remain but the institutions that made them legible are gone. This is a whole-passage message with distributed support, suitable for B1 multiple choice among plausible summaries.",
      "repair": null
    },
    {
      "slot": "q-a-7",
      "feasible": true,
      "evidence_sentence_ids": [
        "c1",
        "c2",
        "d5",
        "f1",
        "f3",
        "h2",
        "h4"
      ],
      "rationale": "The author's stance is discernible and distinct from the views presented in the passage. c1 rejects the 'shortage of jobs' frame; f1 qualifies that this is not an argument for cutting job-search obligations or sentimentalising small business; f3 states the narrower claim that transition programmes should preserve history; h2 calls for a 'more honest account' treating the gap as 'a failure of translation'; d5 criticizes the consultant-designed curriculum; h4 warns that rebuilding is slower and less photogenic than policy announcements admit. This supplies a defensible author attitude/purpose suitable for C1 matching features, with categories such as 'the author', 'policy announcements', and 'local employers' distinguishable.",
      "repair": null
    },
    {
      "slot": "q-a-8",
      "feasible": true,
      "evidence_sentence_ids": [
        "e3",
        "e4",
        "e5",
        "d5",
        "f4"
      ],
      "rationale": "Complementary textual clues in paragraph e warrant an unstated implication: the credit union's local assessment of 'character and repair skills' (e3) is linked to borrowers starting repair garages and upholstery workshops (e4), and e5 explicitly states that it 'changed who got to try, and that changed who succeeded'. From these clues a reader can infer that local, person-specific judgment can succeed where centralized or externally designed training failed, a conclusion mirrored by d5 and f4. This supports a C1 inference question, though the implication is close to being stated in e5, so the question should target the inferred distinction between local judgment and remote/standardized assessment rather than repeat e5's explicit wording.",
      "repair": null
    },
    {
      "slot": "q-a-9",
      "feasible": true,
      "evidence_sentence_ids": [
        "c2",
        "c3",
        "c4",
        "d5",
        "e5",
        "f3",
        "f4",
        "h3",
        "h6"
      ],
      "rationale": "A C2 cross-paragraph integration question can ask the reader to combine paragraphs c, d/e, f, and h. Paragraph c states that collapsed-firm workers' skills become 'unreadable to the systems that hire' (c2) and lack a 'mechanism for converting capability into recognisable credentials' (c4). Paragraph d supplies evidence that externally designed training failed because the curriculum was made by consultants who had never visited the town (d5). Paragraph e shows an alternative where local knowledge changed who got to try (e3, e5). Paragraph f generalizes that programmes should 'preserve a person's history' (f3) and warns against curricula aimed at strangers (f4). Paragraph h concludes that skills remain while the forums and references that made them legible are gone (h3) and that without such work the next Rosa will be 'unreadable' (h6). Together these paragraphs support an interpretation not fully stated in any one of them, making a defensible C2 multiple-choice item possible.",
      "repair": null
    },
    {
      "slot": "q-a-10",
      "feasible": true,
      "evidence_sentence_ids": [
        "b4",
        "b3"
      ],
      "rationale": "A2-appropriate pronoun reference is available in b4. The pronoun 'Her' in b5 also has a clear antecedent, but b4's 'she' has a more immediate, easy-to-eliminate antecedent set. In b4, 'Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse', the pronoun 'she' at [244,247] refers to Rosa, the immediately preceding named agent and the subject of 'Rosa herself retrained'. The passage supplies credible local alternatives for a simple distractor set: 'a clinic' and 'medical records' are nearby noun phrases, and 'inventory software' is a program rather than a person; these can be eliminated because the grammar and semantics require a human agent who retrains, learns and returns to shifts. This supports one defensible antecedent and three straightforward alternatives.",
      "repair": null
    }
  ],
  "approved": [],
  "rejected": {
    "q-a-10-rc1": [
      "Defect(stage='question_feasibility', code='distractor_missing_from_passage', entity='q-a-10', path=('distractors', 'D'), observed=None, category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)"
    ]
  }
}
```

## Rejection reasons

### 2026-12-28 23:17:43 +0330 · draft_schema · validation-rejected

[Event 10](events/000010-20261228-231743+0330-draft_schema-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "draft_schema",
      "code": "schema_validation",
      "entity": "module",
      "path": [
        "<field>"
      ],
      "observed": "extra_forbidden",
      "category": "contract",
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
      "recoverability": "retry_response"
    },
    {
      "stage": "draft_schema",
      "code": "schema_validation",
      "entity": "module",
      "path": [
        "module"
      ],
      "observed": "extra_forbidden",
      "category": "contract",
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
      "recoverability": "retry_response"
    },
    {
      "stage": "draft_schema",
      "code": "schema_validation",
      "entity": "module",
      "path": [
        "<field>"
      ],
      "observed": "extra_forbidden",
      "category": "contract",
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
      "recoverability": "retry_response"
    },
    {
      "stage": "draft_schema",
      "code": "schema_validation",
      "entity": "module",
      "path": [
        "module"
      ],
      "observed": "extra_forbidden",
      "category": "contract",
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
      "recoverability": "retry_response"
    }
  ],
  "retrying_stage": true,
  "recovery": "normalize_or_retry_contract"
}
```

### 2026-12-28 23:18:48 +0330 · question_feasibility · validation-rejected

[Event 43](events/000043-20261228-231848+0330-question_feasibility-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "question_feasibility",
      "code": "infeasible_question_slot",
      "entity": "q-a-10",
      "path": [
        "questions",
        "q-a-10"
      ],
      "observed": {
        "reason": "no_defensible_reference",
        "candidates": {
          "q-a-10-rc1": [
            {
              "stage": "question_feasibility",
              "code": "distractor_missing_from_passage",
              "entity": "q-a-10",
              "path": [
                "distractors",
                "D"
              ],
              "observed": "distractor_missing_from_passage",
              "category": "structural",
              "severity": null,
              "expected": "Conform to the supplied contract and blueprint.",
              "required_correction": "Conform to the supplied contract and blueprint.",
              "immutable_fields": [
                "passage",
                "paragraph_ids",
                "sentence_ids",
                "group_banks",
                "question_ids",
                "allocation",
                "unaffected_slots"
              ],
              "available_identifiers": [],
              "passage_context": {
                "paragraphs": [],
                "sentence_ids": []
              },
              "recoverability": "repair_component"
            }
          ]
        },
        "repair": null
      },
      "category": "structural",
      "severity": null,
      "expected": "Develop passage support for the allocated reading operation.",
      "required_correction": "Develop passage support for the allocated reading operation.",
      "immutable_fields": [
        "passage",
        "paragraph_ids",
        "sentence_ids",
        "group_banks",
        "question_ids",
        "allocation",
        "unaffected_slots"
      ],
      "available_identifiers": [],
      "passage_context": {
        "paragraphs": [],
        "sentence_ids": []
      },
      "recoverability": "repair_component"
    }
  ],
  "retrying_stage": false,
  "recovery": "repair_component"
}
```

## Refinement

### 2026-12-28 23:18:48 +0330 · refine · repair-exhausted

[Event 44](events/000044-20261228-231848+0330-refine-repair-exhausted.json)

```
{
  "scope": [
    "q-a-10"
  ],
  "reason": "infeasible_question_slot",
  "defects": [
    {
      "stage": "question_feasibility",
      "code": "infeasible_question_slot",
      "entity": "q-a-10",
      "path": [
        "questions",
        "q-a-10"
      ],
      "observed": {
        "reason": "no_defensible_reference",
        "candidates": {
          "q-a-10-rc1": [
            {
              "stage": "question_feasibility",
              "code": "distractor_missing_from_passage",
              "entity": "q-a-10",
              "path": [
                "distractors",
                "D"
              ],
              "observed": "distractor_missing_from_passage",
              "category": "structural",
              "severity": null,
              "expected": "Conform to the supplied contract and blueprint.",
              "required_correction": "Conform to the supplied contract and blueprint.",
              "immutable_fields": [
                "passage",
                "paragraph_ids",
                "sentence_ids",
                "group_banks",
                "question_ids",
                "allocation",
                "unaffected_slots"
              ],
              "available_identifiers": [],
              "passage_context": {
                "paragraphs": [],
                "sentence_ids": []
              },
              "recoverability": "repair_component"
            }
          ]
        },
        "repair": null
      },
      "category": "structural",
      "severity": null,
      "expected": "Develop passage support for the allocated reading operation.",
      "required_correction": "Develop passage support for the allocated reading operation.",
      "immutable_fields": [
        "passage",
        "paragraph_ids",
        "sentence_ids",
        "group_banks",
        "question_ids",
        "allocation",
        "unaffected_slots"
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
```

## Final result

```
{
  "status": "rejected",
  "completed": "2026-12-28 23:18:48 +0330",
  "last_completed_stage": "question_feasibility",
  "final_rejection_reason": "infeasible_question_slot",
  "retry_number": 1,
  "recovery_count": 0,
  "inference_operations_started": 5,
  "reason": "infeasible_question_slot",
  "chain_operations": 8,
  "elapsed_ms": 76834,
  "usage": {
    "operations": 5,
    "requests_attempted": 5,
    "responses_received": 5,
    "validation_failures": 1,
    "input_tokens": {
      "sum": 22013,
      "observations": 5
    },
    "output_tokens": {
      "sum": 5781,
      "observations": 5
    },
    "total_tokens": {
      "sum": 27794,
      "observations": 5
    },
    "reported_total_tokens": {
      "sum": 27794,
      "observations": 5
    },
    "cached_input_tokens": {
      "sum": 0,
      "observations": 5
    },
    "uncached_input_tokens": {
      "sum": 22013,
      "observations": 5
    },
    "cache_write_tokens": {
      "sum": 0,
      "observations": 5
    },
    "reasoning_tokens": {
      "sum": 0,
      "observations": 5
    },
    "non_reasoning_output_tokens": {
      "sum": 5781,
      "observations": 5
    },
    "estimated_cost": {
      "sum": 0.00677055,
      "observations": 5
    }
  },
  "stages": {
    "passage_draft": "passed",
    "passage_length_check": "passed",
    "question_feasibility_draft": "passed",
    "reference_review_draft": "passed",
    "question_feasibility": "failed"
  },
  "reported_cost": "Not available"
}
```
