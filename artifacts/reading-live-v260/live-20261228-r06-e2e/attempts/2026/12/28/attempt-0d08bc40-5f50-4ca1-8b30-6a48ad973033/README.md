# Reading attempt

## Attempt overview

Created 2026-12-28 23:13:21 +0330 (Asia/Tehran). Noted status: rejected.

```
{
  "logging_schema_version": 1,
  "attempt_id": "0d08bc40-5f50-4ca1-8b30-6a48ad973033",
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

### 2026-12-28 23:13:21 +0330 · configuration · stage-routes

[Event 2](events/000002-20261228-231321+0330-configuration-stage-routes.json)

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

### 2026-12-28 23:13:21 +0330 · configuration · allocation-resolved

[Event 3](events/000003-20261228-231321+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "25ebc233-00c5-4783-bdda-073ad9ceb32d",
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
      "genre": "analytical_essay",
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
          "family": "MATCHING_FEATURES",
          "competency": "R07",
          "difficulty": "C1",
          "group": "g-c"
        },
        {
          "slot": "q-a-5",
          "family": "MATCHING_FEATURES",
          "competency": "R04",
          "difficulty": "C1",
          "group": "g-c"
        },
        {
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "group": "g-d"
        },
        {
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "B2",
          "group": "g-d"
        },
        {
          "slot": "q-a-8",
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1"
        },
        {
          "slot": "q-a-9",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2"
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
          "family": "MATCHING_FEATURES",
          "questions": [
            "q-a-4",
            "q-a-5"
          ]
        },
        {
          "ref": "g-d",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "questions": [
            "q-a-6",
            "q-a-7"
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
    "operations": 10,
    "http": 10,
    "recovery_attempts": 3,
    "deadline_at": "2026-12-28T19:58:21.669294+00:00"
  }
}
```

## Passage generation

### 2026-12-28 23:13:21 +0330 · passage · operation-started

[Event 5](events/000005-20261228-231321+0330-passage-operation-started.json)

```
{
  "module_id": "25ebc233-00c5-4783-bdda-073ad9ceb32d",
  "operation": "generate",
  "request": {
    "_candidate_id": "25ebc233-00c5-4783-bdda-073ad9ceb32d",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "analytical_essay",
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
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-c"
          },
          {
            "slot": "q-a-5",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-c"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-8",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-9",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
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
            "family": "MATCHING_FEATURES",
            "questions": [
              "q-a-4",
              "q-a-5"
            ]
          },
          {
            "ref": "g-d",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-6",
              "q-a-7"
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
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4,
          "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
          "evidence_scope": "opening",
          "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
        },
        {
          "slot": "q-a-4",
          "family": "MATCHING_FEATURES",
          "competency": "R07",
          "difficulty": "C1",
          "group": "g-c",
          "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
          "evidence_scope": "whole_passage_search",
          "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views. Make the relevant people, viewpoints or categories distinguishable."
        },
        {
          "slot": "q-a-5",
          "family": "MATCHING_FEATURES",
          "competency": "R04",
          "difficulty": "C1",
          "group": "g-c",
          "reading_operation": "Derive a warranted implication from textual clues.",
          "evidence_scope": "contextual",
          "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Make the relevant people, viewpoints or categories distinguishable."
        },
        {
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "group": "g-d",
          "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
          "evidence_scope": "contextual",
          "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
        },
        {
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "B2",
          "group": "g-d",
          "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
          "evidence_scope": "contextual",
          "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
        },
        {
          "slot": "q-a-8",
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1",
          "reading_operation": "Identify the main message or summarize the text as a whole.",
          "evidence_scope": "whole_passage",
          "requirement": "A coherent central message developed across the passage."
        },
        {
          "slot": "q-a-9",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2",
          "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
          "evidence_scope": "target_and_antecedent",
          "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
          "requirement": "A referring expression with one defensible antecedent and three credible, difficulty-appropriate alternatives that passage evidence eliminates. Include a prior antecedent of at most four words and three genuine competing antecedents that the text rules out. Integrate the competing entities or concepts naturally in the discourse."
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

### 2026-12-28 23:13:34 +0330 · passage · wire-body

[Event 6](events/000006-20261228-231334+0330-passage-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229034324-bf1db3e1-e09b-4257-9aee-6253df25cedf\",\"object\":\"chat.completion\",\"created\":1798487014,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\n  \\\"passages\\\": {\\n    \\\"passage-a\\\": {\\n    \\\"slot\\\": \\\"passage-a\\\",\\n    \\\"title\\\": \\\"Work, Worth, and the Claims of Change\\\",\\n    \\\"paragraphs\\\": [\\n    {\\n    \\\"ref\\\": \\\"a\\\",\\n    \\\"text\\\": \\\"Factories close. Offices empty. A manager posts the news at noon. Ana reads it and calls her mother. This is the everyday face of economic change. We often treat change as progress. I do not. I see work as more than income. It is also a place where people make a self. That view drives the argument here.\\\"\\n    },\\n    {\\n    \\\"ref\\\": \\\"b\\\",\\n    \\\"text\\\": \\\"The background matters. For a century, steady jobs gave millions a firm footing. Then automation and trade shifted the ground. Some gains went to owners and consumers. Some costs fell on workers and towns. Both stories are true. Fair argument must hold them together. I try to do that.\\\"\\n    },\\n    {\\n    \\\"ref\\\": \\\"c\\\",\\n    \\\"text\\\": \\\"My first reason is simple. Work builds skill, pride, and belonging. A job teaches a person how to be useful. It also places that person among others. When the job goes, those goods often go too. They do not appear in paychecks. Yet they shape a life. This loss is real.\\\"\\n    },\\n    {\\n    \\\"ref\\\": \\\"d\\\",\\n    \\\"text\\\": \\\"Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week. It gave neighbors a shared purpose. Some workers retrain and move. Others stay and search. The skills remain. The setting does not. A call center opens. The pay is lower. The work is watched. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”\\\"\\n    },\\n    {\\n    \\\"ref\\\": \\\"e\\\",\\n    \\\"text\\\": \\\"An alternative view deserves a fair hearing. Economists say change creates new roles. They point to cheaper goods for everyone. They also note that workers can retrain. This view has force. It explains why many people gain. It does not explain why some places lose twice. First they lose the work. Then they lose the young. The claim is true in part. It misses local weight.\\\"\\n    },\\n    {\\n    \\\"ref\\\": \\\"f\\\",\\n    \\\"text\\\": \\\"Yet I must qualify my own claim. Not every loss deserves a rescue. Sometimes a job is bad. It can be dangerous, dull, or demeaning. In that case, closing may help. The question is not “old or new.” It is who bears the cost and who gets the gain. The passage must ask that question carefully. Otherwise the argument becomes sentiment.\\\"\\n    },\\n    {\\n    \\\"ref\\\": \\\"g\\\",\\n    \\\"text\\\": \\\"The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter. If work is also identity, then a town can lose more than wages. It can lose its story. The economist counts the first. The worker lives the second. A good reading of this issue must count both. That is the test.\\\"\\n    },\\n    {\\n    \\\"ref\\\": \\\"h\\\",\\n    \\\"text\\\": \\\"My conclusion is therefore qualified. I do not oppose change. I oppose cost-blind change. Policy should protect income and dignity. It should help people move, but also help places last. It should treat work as a material fact and a social one. Change is welcome. Its costs must be named. That is the argument I offer.\\\"\\n    }\\n    ]\\n    }\\n  }\\n}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":1821,\"completion_tokens\":753,\"total_tokens\":2574,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.000724},\"service_tier\":\"default\"}"
}
```

### 2026-12-28 23:13:34 +0330 · passage · wire-response

[Event 7](events/000007-20261228-231334+0330-passage-wire-response.json)

```
{
  "passages": {
    "passage-a": {
    "slot": "passage-a",
    "title": "Work, Worth, and the Claims of Change",
    "paragraphs": [
    {
    "ref": "a",
    "text": "Factories close. Offices empty. A manager posts the news at noon. Ana reads it and calls her mother. This is the everyday face of economic change. We often treat change as progress. I do not. I see work as more than income. It is also a place where people make a self. That view drives the argument here."
    },
    {
    "ref": "b",
    "text": "The background matters. For a century, steady jobs gave millions a firm footing. Then automation and trade shifted the ground. Some gains went to owners and consumers. Some costs fell on workers and towns. Both stories are true. Fair argument must hold them together. I try to do that."
    },
    {
    "ref": "c",
    "text": "My first reason is simple. Work builds skill, pride, and belonging. A job teaches a person how to be useful. It also places that person among others. When the job goes, those goods often go too. They do not appear in paychecks. Yet they shape a life. This loss is real."
    },
    {
    "ref": "d",
    "text": "Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week. It gave neighbors a shared purpose. Some workers retrain and move. Others stay and search. The skills remain. The setting does not. A call center opens. The pay is lower. The work is watched. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"
    },
    {
    "ref": "e",
    "text": "An alternative view deserves a fair hearing. Economists say change creates new roles. They point to cheaper goods for everyone. They also note that workers can retrain. This view has force. It explains why many people gain. It does not explain why some places lose twice. First they lose the work. Then they lose the young. The claim is true in part. It misses local weight."
    },
    {
    "ref": "f",
    "text": "Yet I must qualify my own claim. Not every loss deserves a rescue. Sometimes a job is bad. It can be dangerous, dull, or demeaning. In that case, closing may help. The question is not “old or new.” It is who bears the cost and who gets the gain. The passage must ask that question carefully. Otherwise the argument becomes sentiment."
    },
    {
    "ref": "g",
    "text": "The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter. If work is also identity, then a town can lose more than wages. It can lose its story. The economist counts the first. The worker lives the second. A good reading of this issue must count both. That is the test."
    },
    {
    "ref": "h",
    "text": "My conclusion is therefore qualified. I do not oppose change. I oppose cost-blind change. Policy should protect income and dignity. It should help people move, but also help places last. It should treat work as a material fact and a social one. Change is welcome. Its costs must be named. That is the argument I offer."
    }
    ]
    }
  }
}
```

### 2026-12-28 23:13:34 +0330 · passage · decoded-response

[Event 9](events/000009-20261228-231334+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "Work, Worth, and the Claims of Change",
      "paragraphs": [
        {
          "ref": "a",
          "text": "Factories close. Offices empty. A manager posts the news at noon. Ana reads it and calls her mother. This is the everyday face of economic change. We often treat change as progress. I do not. I see work as more than income. It is also a place where people make a self. That view drives the argument here."
        },
        {
          "ref": "b",
          "text": "The background matters. For a century, steady jobs gave millions a firm footing. Then automation and trade shifted the ground. Some gains went to owners and consumers. Some costs fell on workers and towns. Both stories are true. Fair argument must hold them together. I try to do that."
        },
        {
          "ref": "c",
          "text": "My first reason is simple. Work builds skill, pride, and belonging. A job teaches a person how to be useful. It also places that person among others. When the job goes, those goods often go too. They do not appear in paychecks. Yet they shape a life. This loss is real."
        },
        {
          "ref": "d",
          "text": "Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week. It gave neighbors a shared purpose. Some workers retrain and move. Others stay and search. The skills remain. The setting does not. A call center opens. The pay is lower. The work is watched. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"
        },
        {
          "ref": "e",
          "text": "An alternative view deserves a fair hearing. Economists say change creates new roles. They point to cheaper goods for everyone. They also note that workers can retrain. This view has force. It explains why many people gain. It does not explain why some places lose twice. First they lose the work. Then they lose the young. The claim is true in part. It misses local weight."
        },
        {
          "ref": "f",
          "text": "Yet I must qualify my own claim. Not every loss deserves a rescue. Sometimes a job is bad. It can be dangerous, dull, or demeaning. In that case, closing may help. The question is not “old or new.” It is who bears the cost and who gets the gain. The passage must ask that question carefully. Otherwise the argument becomes sentiment."
        },
        {
          "ref": "g",
          "text": "The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter. If work is also identity, then a town can lose more than wages. It can lose its story. The economist counts the first. The worker lives the second. A good reading of this issue must count both. That is the test."
        },
        {
          "ref": "h",
          "text": "My conclusion is therefore qualified. I do not oppose change. I oppose cost-blind change. Policy should protect income and dignity. It should help people move, but also help places last. It should treat work as a material fact and a social one. Change is welcome. Its costs must be named. That is the argument I offer."
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:13:34 +0330 · passage · validated-response

[Event 10](events/000010-20261228-231334+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "Work, Worth, and the Claims of Change",
      "paragraphs": [
        {
          "ref": "a",
          "text": "Factories close. Offices empty. A manager posts the news at noon. Ana reads it and calls her mother. This is the everyday face of economic change. We often treat change as progress. I do not. I see work as more than income. It is also a place where people make a self. That view drives the argument here."
        },
        {
          "ref": "b",
          "text": "The background matters. For a century, steady jobs gave millions a firm footing. Then automation and trade shifted the ground. Some gains went to owners and consumers. Some costs fell on workers and towns. Both stories are true. Fair argument must hold them together. I try to do that."
        },
        {
          "ref": "c",
          "text": "My first reason is simple. Work builds skill, pride, and belonging. A job teaches a person how to be useful. It also places that person among others. When the job goes, those goods often go too. They do not appear in paychecks. Yet they shape a life. This loss is real."
        },
        {
          "ref": "d",
          "text": "Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week. It gave neighbors a shared purpose. Some workers retrain and move. Others stay and search. The skills remain. The setting does not. A call center opens. The pay is lower. The work is watched. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"
        },
        {
          "ref": "e",
          "text": "An alternative view deserves a fair hearing. Economists say change creates new roles. They point to cheaper goods for everyone. They also note that workers can retrain. This view has force. It explains why many people gain. It does not explain why some places lose twice. First they lose the work. Then they lose the young. The claim is true in part. It misses local weight."
        },
        {
          "ref": "f",
          "text": "Yet I must qualify my own claim. Not every loss deserves a rescue. Sometimes a job is bad. It can be dangerous, dull, or demeaning. In that case, closing may help. The question is not “old or new.” It is who bears the cost and who gets the gain. The passage must ask that question carefully. Otherwise the argument becomes sentiment."
        },
        {
          "ref": "g",
          "text": "The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter. If work is also identity, then a town can lose more than wages. It can lose its story. The economist counts the first. The worker lives the second. A good reading of this issue must count both. That is the test."
        },
        {
          "ref": "h",
          "text": "My conclusion is therefore qualified. I do not oppose change. I oppose cost-blind change. Policy should protect income and dignity. It should help people move, but also help places last. It should treat work as a material fact and a social one. Change is welcome. Its costs must be named. That is the argument I offer."
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:13:35 +0330 · passage · passage-validation

[Event 12](events/000012-20261228-231335+0330-passage-passage-validation.json)

```
{
  "paragraph_words": [
    58,
    49,
    51,
    74,
    66,
    61,
    62,
    56
  ],
  "passage_words": 477,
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

### 2026-12-28 23:13:45 +0330 · passage · passage-validation

[Event 21](events/000021-20261228-231345+0330-passage-passage-validation.json)

```
{
  "paragraph_words": [
    117,
    91,
    101,
    99,
    104,
    98,
    96,
    100
  ],
  "passage_words": 806,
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

### 2026-12-28 23:13:55 +0330 · passage · passage-validation

[Event 30](events/000030-20261228-231355+0330-passage-passage-validation.json)

```
{
  "paragraph_words": [
    88,
    83,
    92,
    96,
    98,
    93,
    89,
    91
  ],
  "passage_words": 730,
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

## Passage revisions

### 2026-12-28 23:13:35 +0330 · length_repair · operation-started

[Event 14](events/000014-20261228-231335+0330-length_repair-operation-started.json)

```
{
  "module_id": "25ebc233-00c5-4783-bdda-073ad9ceb32d",
  "operation": "generate",
  "request": {
    "_candidate_id": "25ebc233-00c5-4783-bdda-073ad9ceb32d",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "analytical_essay",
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
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-c"
          },
          {
            "slot": "q-a-5",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-c"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-8",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-9",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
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
            "family": "MATCHING_FEATURES",
            "questions": [
              "q-a-4",
              "q-a-5"
            ]
          },
          {
            "ref": "g-d",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-6",
              "q-a-7"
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
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "max_words": 4,
        "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
        "evidence_scope": "opening",
        "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
      },
      {
        "slot": "q-a-4",
        "family": "MATCHING_FEATURES",
        "competency": "R07",
        "difficulty": "C1",
        "group": "g-c",
        "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
        "evidence_scope": "whole_passage_search",
        "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-5",
        "family": "MATCHING_FEATURES",
        "competency": "R04",
        "difficulty": "C1",
        "group": "g-c",
        "reading_operation": "Derive a warranted implication from textual clues.",
        "evidence_scope": "contextual",
        "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-6",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R08",
        "difficulty": "B2",
        "group": "g-d",
        "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
        "evidence_scope": "contextual",
        "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-7",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R05",
        "difficulty": "B2",
        "group": "g-d",
        "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
        "evidence_scope": "contextual",
        "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-8",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "reading_operation": "Identify the main message or summarize the text as a whole.",
        "evidence_scope": "whole_passage",
        "requirement": "A coherent central message developed across the passage."
      },
      {
        "slot": "q-a-9",
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "A2",
        "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
        "evidence_scope": "target_and_antecedent",
        "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
        "requirement": "A referring expression with one defensible antecedent and three credible, difficulty-appropriate alternatives that passage evidence eliminates. Include a prior antecedent of at most four words and three genuine competing antecedents that the text rules out. Integrate the competing entities or concepts naturally in the discourse."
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
    "segment": "length_repair",
    "_http_reserve": 4,
    "previous_passages": [
      {
        "slot": "passage-a",
        "title": "Work, Worth, and the Claims of Change",
        "paragraphs": [
          {
            "ref": "a",
            "text": "Factories close. Offices empty. A manager posts the news at noon. Ana reads it and calls her mother. This is the everyday face of economic change. We often treat change as progress. I do not. I see work as more than income. It is also a place where people make a self. That view drives the argument here."
          },
          {
            "ref": "b",
            "text": "The background matters. For a century, steady jobs gave millions a firm footing. Then automation and trade shifted the ground. Some gains went to owners and consumers. Some costs fell on workers and towns. Both stories are true. Fair argument must hold them together. I try to do that."
          },
          {
            "ref": "c",
            "text": "My first reason is simple. Work builds skill, pride, and belonging. A job teaches a person how to be useful. It also places that person among others. When the job goes, those goods often go too. They do not appear in paychecks. Yet they shape a life. This loss is real."
          },
          {
            "ref": "d",
            "text": "Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week. It gave neighbors a shared purpose. Some workers retrain and move. Others stay and search. The skills remain. The setting does not. A call center opens. The pay is lower. The work is watched. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"
          },
          {
            "ref": "e",
            "text": "An alternative view deserves a fair hearing. Economists say change creates new roles. They point to cheaper goods for everyone. They also note that workers can retrain. This view has force. It explains why many people gain. It does not explain why some places lose twice. First they lose the work. Then they lose the young. The claim is true in part. It misses local weight."
          },
          {
            "ref": "f",
            "text": "Yet I must qualify my own claim. Not every loss deserves a rescue. Sometimes a job is bad. It can be dangerous, dull, or demeaning. In that case, closing may help. The question is not “old or new.” It is who bears the cost and who gets the gain. The passage must ask that question carefully. Otherwise the argument becomes sentiment."
          },
          {
            "ref": "g",
            "text": "The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter. If work is also identity, then a town can lose more than wages. It can lose its story. The economist counts the first. The worker lives the second. A good reading of this issue must count both. That is the test."
          },
          {
            "ref": "h",
            "text": "My conclusion is therefore qualified. I do not oppose change. I oppose cost-blind change. Policy should protect income and dignity. It should help people move, but also help places last. It should treat work as a material fact and a social one. Change is welcome. Its costs must be named. That is the argument I offer."
          }
        ]
      }
    ],
    "passage_repair": {
      "original_words": 477,
      "target_words": 675,
      "target_change": 198,
      "minimum_change": 123,
      "unchanged_words": 0,
      "paragraphs": [
        {
          "ref": "a",
          "objective": "Frame the question and establish the writer's position",
          "original_words": 58,
          "change": 27,
          "target_words": 85
        },
        {
          "ref": "b",
          "objective": "Explain the background and competing interests",
          "original_words": 49,
          "change": 36,
          "target_words": 85
        },
        {
          "ref": "c",
          "objective": "Develop the first reason and its basis",
          "original_words": 51,
          "change": 34,
          "target_words": 85
        },
        {
          "ref": "d",
          "objective": "Show how a concrete example supports the reason",
          "original_words": 74,
          "change": 10,
          "target_words": 84
        },
        {
          "ref": "e",
          "objective": "Develop an alternative view fairly",
          "original_words": 66,
          "change": 18,
          "target_words": 84
        },
        {
          "ref": "f",
          "objective": "Qualify the claim in light of a limitation",
          "original_words": 61,
          "change": 23,
          "target_words": 84
        },
        {
          "ref": "g",
          "objective": "Compare the implications of the two views",
          "original_words": 62,
          "change": 22,
          "target_words": 84
        },
        {
          "ref": "h",
          "objective": "Draw a qualified conclusion from the preceding reasons",
          "original_words": 56,
          "change": 28,
          "target_words": 84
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
        "observed": "477",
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
    ]
  }
}
```

### 2026-12-28 23:13:45 +0330 · length_repair · wire-body

[Event 15](events/000015-20261228-231345+0330-length_repair-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229034336-97b45691-7a4d-46f3-bf81-63ce0234a3fd\",\"object\":\"chat.completion\",\"created\":1798487024,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"replacements\\\":[{\\\"ref\\\":\\\"a\\\",\\\"text\\\":\\\"Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message on her phone and calls her mother. This is the everyday face of economic change. We often treat such change as progress, a wave that inevitably lifts everyone. I do not. I see work as more than income. It is also a place where people make a self. A wage buys food and rent, but a job also gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here.\\\"},{\\\"ref\\\":\\\"b\\\",\\\"text\\\":\\\"The background matters. For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half. I try to do that.\\\"},{\\\"ref\\\":\\\"c\\\",\\\"text\\\":\\\"My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is not only a private feeling; it is confirmed by other people who depend on the work being done. It also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, quietly and continuously. This loss is real even when the bank balance looks the same.\\\"},{\\\"ref\\\":\\\"d\\\",\\\"text\\\":\\\"Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle. It gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. The skills remain. They simply have no setting in which to be used. A call center opens. The pay is lower. The work is watched, timed, and scripted. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”\\\"},{\\\"ref\\\":\\\"e\\\",\\\"text\\\":\\\"An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force. It explains why many people gain and why blocking change can protect the wrong things. It does not explain why some places lose twice. First they lose the work. Then they lose the young, who leave for cities and do not return. The claim is true in part. It misses local weight.\\\"},{\\\"ref\\\":\\\"f\\\",\\\"text\\\":\\\"Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad. It can be dangerous, dull, or demeaning, and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded.\\\"},{\\\"ref\\\":\\\"g\\\",\\\"text\\\":\\\"The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading of this issue must count both. That is the test.\\\"},{\\\"ref\\\":\\\"h\\\",\\\"text\\\":\\\"My conclusion is therefore qualified. I do not oppose change, and I do not pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done. That is the argument I offer.\\\"}]}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":2554,\"completion_tokens\":1017,\"total_tokens\":3571,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.000994},\"service_tier\":\"default\"}"
}
```

### 2026-12-28 23:13:45 +0330 · length_repair · wire-response

[Event 16](events/000016-20261228-231345+0330-length_repair-wire-response.json)

```
{"replacements":[{"ref":"a","text":"Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message on her phone and calls her mother. This is the everyday face of economic change. We often treat such change as progress, a wave that inevitably lifts everyone. I do not. I see work as more than income. It is also a place where people make a self. A wage buys food and rent, but a job also gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here."},{"ref":"b","text":"The background matters. For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half. I try to do that."},{"ref":"c","text":"My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is not only a private feeling; it is confirmed by other people who depend on the work being done. It also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, quietly and continuously. This loss is real even when the bank balance looks the same."},{"ref":"d","text":"Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle. It gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. The skills remain. They simply have no setting in which to be used. A call center opens. The pay is lower. The work is watched, timed, and scripted. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"},{"ref":"e","text":"An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force. It explains why many people gain and why blocking change can protect the wrong things. It does not explain why some places lose twice. First they lose the work. Then they lose the young, who leave for cities and do not return. The claim is true in part. It misses local weight."},{"ref":"f","text":"Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad. It can be dangerous, dull, or demeaning, and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."},{"ref":"g","text":"The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading of this issue must count both. That is the test."},{"ref":"h","text":"My conclusion is therefore qualified. I do not oppose change, and I do not pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done. That is the argument I offer."}]}
```

### 2026-12-28 23:13:45 +0330 · length_repair · decoded-response

[Event 18](events/000018-20261228-231345+0330-length_repair-decoded-response.json)

```
{
  "replacements": [
    {
      "ref": "a",
      "text": "Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message on her phone and calls her mother. This is the everyday face of economic change. We often treat such change as progress, a wave that inevitably lifts everyone. I do not. I see work as more than income. It is also a place where people make a self. A wage buys food and rent, but a job also gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here."
    },
    {
      "ref": "b",
      "text": "The background matters. For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half. I try to do that."
    },
    {
      "ref": "c",
      "text": "My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is not only a private feeling; it is confirmed by other people who depend on the work being done. It also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, quietly and continuously. This loss is real even when the bank balance looks the same."
    },
    {
      "ref": "d",
      "text": "Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle. It gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. The skills remain. They simply have no setting in which to be used. A call center opens. The pay is lower. The work is watched, timed, and scripted. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"
    },
    {
      "ref": "e",
      "text": "An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force. It explains why many people gain and why blocking change can protect the wrong things. It does not explain why some places lose twice. First they lose the work. Then they lose the young, who leave for cities and do not return. The claim is true in part. It misses local weight."
    },
    {
      "ref": "f",
      "text": "Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad. It can be dangerous, dull, or demeaning, and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."
    },
    {
      "ref": "g",
      "text": "The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading of this issue must count both. That is the test."
    },
    {
      "ref": "h",
      "text": "My conclusion is therefore qualified. I do not oppose change, and I do not pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done. That is the argument I offer."
    }
  ]
}
```

### 2026-12-28 23:13:45 +0330 · length_repair · validated-response

[Event 19](events/000019-20261228-231345+0330-length_repair-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "Work, Worth, and the Claims of Change",
      "paragraphs": [
        {
          "ref": "a",
          "text": "Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message on her phone and calls her mother. This is the everyday face of economic change. We often treat such change as progress, a wave that inevitably lifts everyone. I do not. I see work as more than income. It is also a place where people make a self. A wage buys food and rent, but a job also gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here."
        },
        {
          "ref": "b",
          "text": "The background matters. For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half. I try to do that."
        },
        {
          "ref": "c",
          "text": "My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is not only a private feeling; it is confirmed by other people who depend on the work being done. It also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, quietly and continuously. This loss is real even when the bank balance looks the same."
        },
        {
          "ref": "d",
          "text": "Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle. It gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. The skills remain. They simply have no setting in which to be used. A call center opens. The pay is lower. The work is watched, timed, and scripted. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"
        },
        {
          "ref": "e",
          "text": "An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force. It explains why many people gain and why blocking change can protect the wrong things. It does not explain why some places lose twice. First they lose the work. Then they lose the young, who leave for cities and do not return. The claim is true in part. It misses local weight."
        },
        {
          "ref": "f",
          "text": "Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad. It can be dangerous, dull, or demeaning, and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."
        },
        {
          "ref": "g",
          "text": "The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading of this issue must count both. That is the test."
        },
        {
          "ref": "h",
          "text": "My conclusion is therefore qualified. I do not oppose change, and I do not pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done. That is the argument I offer."
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:13:45 +0330 · length_repair · operation-started

[Event 23](events/000023-20261228-231345+0330-length_repair-operation-started.json)

```
{
  "module_id": "25ebc233-00c5-4783-bdda-073ad9ceb32d",
  "operation": "generate",
  "request": {
    "_candidate_id": "25ebc233-00c5-4783-bdda-073ad9ceb32d",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "analytical_essay",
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
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-c"
          },
          {
            "slot": "q-a-5",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-c"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-8",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-9",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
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
            "family": "MATCHING_FEATURES",
            "questions": [
              "q-a-4",
              "q-a-5"
            ]
          },
          {
            "ref": "g-d",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-6",
              "q-a-7"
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
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "max_words": 4,
        "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
        "evidence_scope": "opening",
        "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
      },
      {
        "slot": "q-a-4",
        "family": "MATCHING_FEATURES",
        "competency": "R07",
        "difficulty": "C1",
        "group": "g-c",
        "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
        "evidence_scope": "whole_passage_search",
        "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-5",
        "family": "MATCHING_FEATURES",
        "competency": "R04",
        "difficulty": "C1",
        "group": "g-c",
        "reading_operation": "Derive a warranted implication from textual clues.",
        "evidence_scope": "contextual",
        "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-6",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R08",
        "difficulty": "B2",
        "group": "g-d",
        "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
        "evidence_scope": "contextual",
        "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-7",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R05",
        "difficulty": "B2",
        "group": "g-d",
        "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
        "evidence_scope": "contextual",
        "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-8",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "reading_operation": "Identify the main message or summarize the text as a whole.",
        "evidence_scope": "whole_passage",
        "requirement": "A coherent central message developed across the passage."
      },
      {
        "slot": "q-a-9",
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "A2",
        "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
        "evidence_scope": "target_and_antecedent",
        "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
        "requirement": "A referring expression with one defensible antecedent and three credible, difficulty-appropriate alternatives that passage evidence eliminates. Include a prior antecedent of at most four words and three genuine competing antecedents that the text rules out. Integrate the competing entities or concepts naturally in the discourse."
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
    "segment": "length_repair",
    "_http_reserve": 4,
    "previous_passages": [
      {
        "slot": "passage-a",
        "title": "Work, Worth, and the Claims of Change",
        "paragraphs": [
          {
            "ref": "a",
            "text": "Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message on her phone and calls her mother. This is the everyday face of economic change. We often treat such change as progress, a wave that inevitably lifts everyone. I do not. I see work as more than income. It is also a place where people make a self. A wage buys food and rent, but a job also gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here."
          },
          {
            "ref": "b",
            "text": "The background matters. For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half. I try to do that."
          },
          {
            "ref": "c",
            "text": "My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is not only a private feeling; it is confirmed by other people who depend on the work being done. It also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, quietly and continuously. This loss is real even when the bank balance looks the same."
          },
          {
            "ref": "d",
            "text": "Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle. It gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. The skills remain. They simply have no setting in which to be used. A call center opens. The pay is lower. The work is watched, timed, and scripted. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"
          },
          {
            "ref": "e",
            "text": "An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force. It explains why many people gain and why blocking change can protect the wrong things. It does not explain why some places lose twice. First they lose the work. Then they lose the young, who leave for cities and do not return. The claim is true in part. It misses local weight."
          },
          {
            "ref": "f",
            "text": "Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad. It can be dangerous, dull, or demeaning, and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."
          },
          {
            "ref": "g",
            "text": "The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading of this issue must count both. That is the test."
          },
          {
            "ref": "h",
            "text": "My conclusion is therefore qualified. I do not oppose change, and I do not pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done. That is the argument I offer."
          }
        ]
      }
    ],
    "passage_repair": {
      "original_words": 806,
      "target_words": 675,
      "target_change": -131,
      "minimum_change": 56,
      "unchanged_words": 0,
      "paragraphs": [
        {
          "ref": "a",
          "objective": "Frame the question and establish the writer's position",
          "original_words": 117,
          "change": -32,
          "target_words": 85
        },
        {
          "ref": "b",
          "objective": "Explain the background and competing interests",
          "original_words": 91,
          "change": -6,
          "target_words": 85
        },
        {
          "ref": "c",
          "objective": "Develop the first reason and its basis",
          "original_words": 101,
          "change": -16,
          "target_words": 85
        },
        {
          "ref": "d",
          "objective": "Show how a concrete example supports the reason",
          "original_words": 99,
          "change": -15,
          "target_words": 84
        },
        {
          "ref": "e",
          "objective": "Develop an alternative view fairly",
          "original_words": 104,
          "change": -20,
          "target_words": 84
        },
        {
          "ref": "f",
          "objective": "Qualify the claim in light of a limitation",
          "original_words": 98,
          "change": -14,
          "target_words": 84
        },
        {
          "ref": "g",
          "objective": "Compare the implications of the two views",
          "original_words": 96,
          "change": -12,
          "target_words": 84
        },
        {
          "ref": "h",
          "objective": "Draw a qualified conclusion from the preceding reasons",
          "original_words": 100,
          "change": -16,
          "target_words": 84
        }
      ],
      "last_attempt": {
        "paragraph_words": [
          117,
          91,
          101,
          99,
          104,
          98,
          96,
          100
        ],
        "passage_words": 806,
        "distance_to_range": 56,
        "improved": true
      }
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
        "observed": {
          "paragraph_words": [
            117,
            91,
            101,
            99,
            104,
            98,
            96,
            100
          ],
          "passage_words": 806,
          "distance_to_range": 56,
          "improved": true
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
    ]
  }
}
```

### 2026-12-28 23:13:55 +0330 · length_repair · wire-body

[Event 24](events/000024-20261228-231355+0330-length_repair-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229034347-1b616e27-2962-4e37-b372-e1ab247188eb\",\"object\":\"chat.completion\",\"created\":1798487034,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"replacements\\\":[{\\\"ref\\\":\\\"a\\\",\\\"text\\\":\\\"Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message and calls her mother. This is the everyday face of economic change, often treated as progress that inevitably lifts everyone. I do not. Work is more than income: it gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here.\\\"},{\\\"ref\\\":\\\"b\\\",\\\"text\\\":\\\"For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half.\\\"},{\\\"ref\\\":\\\"c\\\",\\\"text\\\":\\\"My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is confirmed by other people who depend on the work being done. It also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, and this loss is real even when the bank balance looks the same.\\\"},{\\\"ref\\\":\\\"d\\\",\\\"text\\\":\\\"Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle, and gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. The skills remain. They simply have no setting in which to be used. A call center opens with lower pay and watched, timed, scripted work. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”\\\"},{\\\"ref\\\":\\\"e\\\",\\\"text\\\":\\\"An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force: it explains why many gain and why blocking change can protect the wrong things. It does not explain why some places lose twice—first the work, then the young, who leave for cities and do not return. The claim is true in part but misses local weight.\\\"},{\\\"ref\\\":\\\"f\\\",\\\"text\\\":\\\"Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad—dangerous, dull, or demeaning—and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded.\\\"},{\\\"ref\\\":\\\"g\\\",\\\"text\\\":\\\"The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading must count both.\\\"},{\\\"ref\\\":\\\"h\\\",\\\"text\\\":\\\"My conclusion is therefore qualified. I do not oppose change, nor pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done.\\\"}]}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":3021,\"completion_tokens\":933,\"total_tokens\":3954,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.001012},\"service_tier\":\"default\"}"
}
```

### 2026-12-28 23:13:55 +0330 · length_repair · wire-response

[Event 25](events/000025-20261228-231355+0330-length_repair-wire-response.json)

```
{"replacements":[{"ref":"a","text":"Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message and calls her mother. This is the everyday face of economic change, often treated as progress that inevitably lifts everyone. I do not. Work is more than income: it gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here."},{"ref":"b","text":"For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half."},{"ref":"c","text":"My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is confirmed by other people who depend on the work being done. It also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, and this loss is real even when the bank balance looks the same."},{"ref":"d","text":"Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle, and gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. The skills remain. They simply have no setting in which to be used. A call center opens with lower pay and watched, timed, scripted work. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"},{"ref":"e","text":"An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force: it explains why many gain and why blocking change can protect the wrong things. It does not explain why some places lose twice—first the work, then the young, who leave for cities and do not return. The claim is true in part but misses local weight."},{"ref":"f","text":"Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad—dangerous, dull, or demeaning—and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."},{"ref":"g","text":"The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading must count both."},{"ref":"h","text":"My conclusion is therefore qualified. I do not oppose change, nor pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done."}]}
```

### 2026-12-28 23:13:55 +0330 · length_repair · decoded-response

[Event 27](events/000027-20261228-231355+0330-length_repair-decoded-response.json)

```
{
  "replacements": [
    {
      "ref": "a",
      "text": "Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message and calls her mother. This is the everyday face of economic change, often treated as progress that inevitably lifts everyone. I do not. Work is more than income: it gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here."
    },
    {
      "ref": "b",
      "text": "For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half."
    },
    {
      "ref": "c",
      "text": "My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is confirmed by other people who depend on the work being done. It also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, and this loss is real even when the bank balance looks the same."
    },
    {
      "ref": "d",
      "text": "Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle, and gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. The skills remain. They simply have no setting in which to be used. A call center opens with lower pay and watched, timed, scripted work. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"
    },
    {
      "ref": "e",
      "text": "An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force: it explains why many gain and why blocking change can protect the wrong things. It does not explain why some places lose twice—first the work, then the young, who leave for cities and do not return. The claim is true in part but misses local weight."
    },
    {
      "ref": "f",
      "text": "Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad—dangerous, dull, or demeaning—and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."
    },
    {
      "ref": "g",
      "text": "The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading must count both."
    },
    {
      "ref": "h",
      "text": "My conclusion is therefore qualified. I do not oppose change, nor pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done."
    }
  ]
}
```

### 2026-12-28 23:13:55 +0330 · length_repair · validated-response

[Event 28](events/000028-20261228-231355+0330-length_repair-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "Work, Worth, and the Claims of Change",
      "paragraphs": [
        {
          "ref": "a",
          "text": "Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message and calls her mother. This is the everyday face of economic change, often treated as progress that inevitably lifts everyone. I do not. Work is more than income: it gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here."
        },
        {
          "ref": "b",
          "text": "For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half."
        },
        {
          "ref": "c",
          "text": "My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is confirmed by other people who depend on the work being done. It also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, and this loss is real even when the bank balance looks the same."
        },
        {
          "ref": "d",
          "text": "Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle, and gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. The skills remain. They simply have no setting in which to be used. A call center opens with lower pay and watched, timed, scripted work. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"
        },
        {
          "ref": "e",
          "text": "An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force: it explains why many gain and why blocking change can protect the wrong things. It does not explain why some places lose twice—first the work, then the young, who leave for cities and do not return. The claim is true in part but misses local weight."
        },
        {
          "ref": "f",
          "text": "Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad—dangerous, dull, or demeaning—and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."
        },
        {
          "ref": "g",
          "text": "The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading must count both."
        },
        {
          "ref": "h",
          "text": "My conclusion is therefore qualified. I do not oppose change, nor pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done."
        }
      ]
    }
  ]
}
```

## Question generation

### 2026-12-28 23:13:56 +0330 · question_feasibility · operation-started

[Event 31](events/000031-20261228-231356+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "25ebc233-00c5-4783-bdda-073ad9ceb32d",
  "operation": "generate",
  "request": {
    "_candidate_id": "25ebc233-00c5-4783-bdda-073ad9ceb32d",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "analytical_essay",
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
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-c"
          },
          {
            "slot": "q-a-5",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-c"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-8",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-9",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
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
            "family": "MATCHING_FEATURES",
            "questions": [
              "q-a-4",
              "q-a-5"
            ]
          },
          {
            "ref": "g-d",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-6",
              "q-a-7"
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
        "title": "Work, Worth, and the Claims of Change",
        "paragraphs": [
          {
            "ref": "a",
            "text": "Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message and calls her mother. This is the everyday face of economic change, often treated as progress that inevitably lifts everyone. I do not. Work is more than income: it gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here."
          },
          {
            "ref": "b",
            "text": "For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half."
          },
          {
            "ref": "c",
            "text": "My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is confirmed by other people who depend on the work being done. It also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, and this loss is real even when the bank balance looks the same."
          },
          {
            "ref": "d",
            "text": "Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle, and gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. The skills remain. They simply have no setting in which to be used. A call center opens with lower pay and watched, timed, scripted work. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"
          },
          {
            "ref": "e",
            "text": "An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force: it explains why many gain and why blocking change can protect the wrong things. It does not explain why some places lose twice—first the work, then the young, who leave for cities and do not return. The claim is true in part but misses local weight."
          },
          {
            "ref": "f",
            "text": "Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad—dangerous, dull, or demeaning—and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."
          },
          {
            "ref": "g",
            "text": "The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading must count both."
          },
          {
            "ref": "h",
            "text": "My conclusion is therefore qualified. I do not oppose change, nor pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done."
          }
        ]
      }
    ],
    "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 16,
        "text": "Factories close."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 17,
        "end": 31,
        "text": "Offices empty."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 32,
        "end": 115,
        "text": "A manager posts the news at noon, and within an hour the parking lot is half empty."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 116,
        "end": 159,
        "text": "Ana reads the message and calls her mother."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 160,
        "end": 263,
        "text": "This is the everyday face of economic change, often treated as progress that inevitably lifts everyone."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 264,
        "end": 273,
        "text": "I do not."
      },
      {
        "id": "a7",
        "paragraph": "a",
        "start": 274,
        "end": 390,
        "text": "Work is more than income: it gives a person a role, a routine, and a reason to be somewhere at eight in the morning."
      },
      {
        "id": "a8",
        "paragraph": "a",
        "start": 391,
        "end": 452,
        "text": "Take away the job, and something less visible disappears too."
      },
      {
        "id": "a9",
        "paragraph": "a",
        "start": 453,
        "end": 488,
        "text": "That view drives the argument here."
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 56,
        "text": "For a century, steady jobs gave millions a firm footing."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 57,
        "end": 156,
        "text": "A single factory could support a whole town: the school, the church, the diner, the hardware store."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 157,
        "end": 202,
        "text": "Then automation and trade shifted the ground."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 203,
        "end": 289,
        "text": "Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 290,
        "end": 373,
        "text": "Some costs fell on workers and towns, which lost wages, population, and confidence."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 374,
        "end": 427,
        "text": "Both stories are true, and neither cancels the other."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 428,
        "end": 508,
        "text": "A fair argument must hold them together rather than choose the comfortable half."
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 48,
        "text": "My first reason is simple but easily overlooked."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 49,
        "end": 89,
        "text": "Work builds skill, pride, and belonging."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 90,
        "end": 209,
        "text": "A job teaches a person how to be useful, and usefulness is confirmed by other people who depend on the work being done."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 210,
        "end": 298,
        "text": "It also places that person among others, in a shared schedule and a shared set of names."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 299,
        "end": 343,
        "text": "When the job goes, those goods often go too."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 344,
        "end": 407,
        "text": "They do not appear in paychecks, and no statistic records them."
      },
      {
        "id": "c7",
        "paragraph": "c",
        "start": 408,
        "end": 495,
        "text": "Yet they shape a life, and this loss is real even when the bank balance looks the same."
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 25,
        "text": "Consider a concrete case."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 26,
        "end": 67,
        "text": "A plant closes in a town built around it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 68,
        "end": 94,
        "text": "The factory job paid well."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 95,
        "end": 204,
        "text": "It also organized the week, from the Monday shift to the Friday whistle, and gave neighbors a shared purpose."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 205,
        "end": 235,
        "text": "Some workers retrain and move."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 236,
        "end": 309,
        "text": "Others stay and search, driving an hour for interviews that lead nowhere."
      },
      {
        "id": "d7",
        "paragraph": "d",
        "start": 310,
        "end": 328,
        "text": "The skills remain."
      },
      {
        "id": "d8",
        "paragraph": "d",
        "start": 329,
        "end": 377,
        "text": "They simply have no setting in which to be used."
      },
      {
        "id": "d9",
        "paragraph": "d",
        "start": 378,
        "end": 447,
        "text": "A call center opens with lower pay and watched, timed, scripted work."
      },
      {
        "id": "d10",
        "paragraph": "d",
        "start": 448,
        "end": 469,
        "text": "That is not the same."
      },
      {
        "id": "d11",
        "paragraph": "d",
        "start": 470,
        "end": 541,
        "text": "Ana learns this when her mother says, “Your father was somebody there.”"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 44,
        "text": "An alternative view deserves a fair hearing."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 45,
        "end": 116,
        "text": "Economists say change creates new roles, and historically it often has."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 117,
        "end": 191,
        "text": "They point to cheaper goods for everyone, which help the poor most of all."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 192,
        "end": 286,
        "text": "They also note that workers can retrain, and many do, finding better-paid work in new sectors."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 287,
        "end": 387,
        "text": "This view has force: it explains why many gain and why blocking change can protect the wrong things."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 388,
        "end": 506,
        "text": "It does not explain why some places lose twice—first the work, then the young, who leave for cities and do not return."
      },
      {
        "id": "e7",
        "paragraph": "e",
        "start": 507,
        "end": 557,
        "text": "The claim is true in part but misses local weight."
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 32,
        "text": "Yet I must qualify my own claim."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 33,
        "end": 107,
        "text": "Not every loss deserves a rescue, and nostalgia is a poor guide to policy."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 108,
        "end": 220,
        "text": "Sometimes a job is bad—dangerous, dull, or demeaning—and its disappearance may be a release rather than a wound."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 221,
        "end": 252,
        "text": "In that case, closing may help."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 253,
        "end": 390,
        "text": "The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 391,
        "end": 437,
        "text": "The argument must ask that question carefully."
      },
      {
        "id": "f7",
        "paragraph": "f",
        "start": 438,
        "end": 531,
        "text": "Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The two views differ in implication."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 162,
        "text": "If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 163,
        "end": 226,
        "text": "If work is also identity, then a town can lose more than wages."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 227,
        "end": 347,
        "text": "It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 348,
        "end": 401,
        "text": "The economist counts the first and calls it complete."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 402,
        "end": 463,
        "text": "The worker lives the second and is told it cannot be counted."
      },
      {
        "id": "g7",
        "paragraph": "g",
        "start": 464,
        "end": 495,
        "text": "A good reading must count both."
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 37,
        "text": "My conclusion is therefore qualified."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 38,
        "end": 111,
        "text": "I do not oppose change, nor pretend that old jobs can be frozen in place."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 112,
        "end": 185,
        "text": "I oppose cost-blind change that records the gains and forgets the losses."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 186,
        "end": 273,
        "text": "Policy should protect income and dignity together, not one at the expense of the other."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 274,
        "end": 351,
        "text": "It should help people move, but also help places last through the transition."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 352,
        "end": 426,
        "text": "It should treat work as a material fact and a social one at the same time."
      },
      {
        "id": "h7",
        "paragraph": "h",
        "start": 427,
        "end": 445,
        "text": "Change is welcome."
      },
      {
        "id": "h8",
        "paragraph": "h",
        "start": 446,
        "end": 507,
        "text": "Its costs must be named, and named before the damage is done."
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
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "max_words": 4,
        "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
        "evidence_scope": "opening",
        "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
      },
      {
        "slot": "q-a-4",
        "family": "MATCHING_FEATURES",
        "competency": "R07",
        "difficulty": "C1",
        "group": "g-c",
        "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
        "evidence_scope": "whole_passage_search",
        "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-5",
        "family": "MATCHING_FEATURES",
        "competency": "R04",
        "difficulty": "C1",
        "group": "g-c",
        "reading_operation": "Derive a warranted implication from textual clues.",
        "evidence_scope": "contextual",
        "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-6",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R08",
        "difficulty": "B2",
        "group": "g-d",
        "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
        "evidence_scope": "contextual",
        "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-7",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R05",
        "difficulty": "B2",
        "group": "g-d",
        "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
        "evidence_scope": "contextual",
        "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-8",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "reading_operation": "Identify the main message or summarize the text as a whole.",
        "evidence_scope": "whole_passage",
        "requirement": "A coherent central message developed across the passage."
      },
      {
        "slot": "q-a-9",
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "A2",
        "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
        "evidence_scope": "target_and_antecedent",
        "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
        "requirement": "A referring expression with one defensible antecedent and three credible, difficulty-appropriate alternatives that passage evidence eliminates. Include a prior antecedent of at most four words and three genuine competing antecedents that the text rules out. Integrate the competing entities or concepts naturally in the discourse."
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
    "pronoun_coordinates": {
      "a4": [
        [
          148,
          151,
          "her"
        ]
      ],
      "a5": [
        [
          160,
          164,
          "This"
        ],
        [
          232,
          236,
          "that"
        ]
      ],
      "a7": [
        [
          300,
          302,
          "it"
        ]
      ],
      "a9": [
        [
          453,
          457,
          "That"
        ]
      ],
      "b4": [
        [
          244,
          247,
          "who"
        ]
      ],
      "b5": [
        [
          328,
          333,
          "which"
        ]
      ],
      "b7": [
        [
          454,
          458,
          "them"
        ]
      ],
      "c3": [
        [
          175,
          178,
          "who"
        ]
      ],
      "c4": [
        [
          210,
          212,
          "It"
        ],
        [
          225,
          229,
          "that"
        ]
      ],
      "c5": [
        [
          318,
          323,
          "those"
        ]
      ],
      "c6": [
        [
          344,
          348,
          "They"
        ],
        [
          402,
          406,
          "them"
        ]
      ],
      "c7": [
        [
          412,
          416,
          "they"
        ],
        [
          435,
          439,
          "this"
        ]
      ],
      "d2": [
        [
          64,
          66,
          "it"
        ]
      ],
      "d4": [
        [
          95,
          97,
          "It"
        ]
      ],
      "d6": [
        [
          291,
          295,
          "that"
        ]
      ],
      "d8": [
        [
          329,
          333,
          "They"
        ],
        [
          360,
          365,
          "which"
        ]
      ],
      "d10": [
        [
          448,
          452,
          "That"
        ]
      ],
      "d11": [
        [
          481,
          485,
          "this"
        ],
        [
          491,
          494,
          "her"
        ]
      ],
      "e2": [
        [
          103,
          105,
          "it"
        ]
      ],
      "e3": [
        [
          117,
          121,
          "They"
        ],
        [
          159,
          164,
          "which"
        ]
      ],
      "e4": [
        [
          192,
          196,
          "They"
        ],
        [
          207,
          211,
          "that"
        ]
      ],
      "e5": [
        [
          287,
          291,
          "This"
        ],
        [
          308,
          310,
          "it"
        ]
      ],
      "e6": [
        [
          388,
          390,
          "It"
        ],
        [
          467,
          470,
          "who"
        ]
      ],
      "f3": [
        [
          165,
          168,
          "its"
        ]
      ],
      "f4": [
        [
          224,
          228,
          "that"
        ]
      ],
      "f5": [
        [
          311,
          313,
          "It"
        ],
        [
          317,
          320,
          "who"
        ],
        [
          340,
          343,
          "who"
        ]
      ],
      "f6": [
        [
          413,
          417,
          "that"
        ]
      ],
      "f7": [
        [
          448,
          450,
          "it"
        ],
        [
          501,
          504,
          "who"
        ]
      ],
      "g4": [
        [
          227,
          229,
          "It"
        ],
        [
          239,
          242,
          "its"
        ],
        [
          274,
          284,
          "themselves"
        ],
        [
          298,
          302,
          "they"
        ]
      ],
      "g5": [
        [
          389,
          391,
          "it"
        ]
      ],
      "g6": [
        [
          442,
          444,
          "it"
        ]
      ],
      "h2": [
        [
          74,
          78,
          "that"
        ]
      ],
      "h3": [
        [
          139,
          143,
          "that"
        ]
      ],
      "h5": [
        [
          274,
          276,
          "It"
        ]
      ],
      "h6": [
        [
          352,
          354,
          "It"
        ]
      ],
      "h8": [
        [
          446,
          449,
          "Its"
        ]
      ]
    },
    "segment": "question_feasibility",
    "_http_reserve": 3
  }
}
```

### 2026-12-28 23:14:27 +0330 · question_feasibility · wire-body

[Event 32](events/000032-20261228-231427+0330-question_feasibility-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229034357-b379846f-c9d1-498d-be88-bb0f41c4636b\",\"object\":\"chat.completion\",\"created\":1798487067,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"passage_version\\\":\\\"7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23\\\",\\\"slots\\\":{\\\"q-a-1\\\":{\\\"feasible\\\":true,\\\"evidence_sentence_ids\\\":[\\\"a6\\\",\\\"a7\\\",\\\"a8\\\"],\\\"rationale\\\":\\\"The phrase \\\\\\\"happy\\\\\\\" is literal, but the C2 reading demands resolving \\\\\\\"progress that inevitably lifts everyone\\\\\\\" in a5 against a6 \\\\\\\"I do not.\\\\\\\" and the concrete \\\\\\\"role, a routine, and a reason to be somewhere at eight\\\\\\\" gloss in a7, plus the \\\\\\\"something less visible\\\\\\\" clue in a8. The intended sense of a phrase such as \\\\\\\"lifts\\\\\\\" (a5) or \\\\\\\"less visible\\\\\\\" (a8) is recoverable only by integrating the concession in a5 with the correction in a6/a7/a8. High lexical inference required, distinct from C1 vocabulary work.\\\",\\\"repair\\\":null},\\\"q-a-2\\\":{\\\"feasible\\\":true,\\\"evidence_sentence_ids\\\":[\\\"a1\\\",\\\"a2\\\"],\\\"rationale\\\":\\\"a1 \\\\\\\"Factories close.\\\\\\\" and a2 \\\\\\\"Offices empty.\\\\\\\" are two distinct, explicitly stated, opening facts, each expressible in two words (\\\\\\\"Factories close\\\\\\\"; \\\\\\\"Offices empty\\\\\\\"), cleanly distinguished by subject and verb. Both are within the four-word limit and can be answered by direct location.\\\",\\\"repair\\\":null},\\\"q-a-3\\\":{\\\"feasible\\\":true,\\\"evidence_sentence_ids\\\":[\\\"a3\\\",\\\"a4\\\"],\\\"rationale\\\":\\\"a3 states that the manager posts the news at noon and within an hour the parking lot is half empty; a4 states that Ana reads the message and calls her mother. These are distinct, explicit facts with clear subjects (the manager; Ana) and concrete outcomes, each reducible to a contiguous extract of four words or fewer, e.g., \\\\\\\"posts the news at noon\\\\\\\" and \\\\\\\"calls her mother.\\\\\\\"\\\",\\\"repair\\\":null},\\\"q-a-4\\\":{\\\"feasible\\\":true,\\\"evidence_sentence_ids\\\":[\\\"a5\\\",\\\"a6\\\",\\\"b6\\\",\\\"b7\\\",\\\"e1\\\",\\\"e4\\\",\\\"e5\\\",\\\"e6\\\",\\\"e7\\\",\\\"g1\\\",\\\"g2\\\",\\\"g3\\\",\\\"h1\\\",\\\"h2\\\",\\\"h3\\\",\\\"h4\\\"],\\\"rationale\\\":\\\"The essay constructs at least three distinguishable stances: the complacent view in a5 (change as inevitable universal progress), the author's own qualified position in a6/b7/e7/g3/h2-h4 (both income and identity count, costs must be named), and the economists' view in e1-e5 (change creates new roles, cheaper goods, retraining, blocking change protects the wrong things). Each is developed with textual evidence and mutually distinguishable, so a matching-features question can separate authorial intent from rival views.\\\",\\\"repair\\\":null},\\\"q-a-5\\\":{\\\"feasible\\\":true,\\\"evidence_sentence_ids\\\":[\\\"a7\\\",\\\"a8\\\",\\\"c3\\\",\\\"c4\\\",\\\"c5\\\",\\\"c6\\\",\\\"c7\\\",\\\"d7\\\",\\\"d8\\\",\\\"d9\\\",\\\"d10\\\",\\\"g3\\\",\\\"g4\\\",\\\"g5\\\",\\\"g6\\\",\\\"g7\\\"],\\\"rationale\\\":\\\"Two sets of complementary clues jointly warrant the unstated conclusion that retraining cannot restore what the old job provided: c5-c7 note invisible goods and unrecovered losses when the job goes; d7-d10 show skills surviving without a setting, then contrast the call center; g3-g7 state that identity loss is real but uncounted. Together these imply a conclusion the passage never states in one sentence, and the people/categories (workers, economists, the author; income loss vs identity loss) are distinguishable.\\\",\\\"repair\\\":null},\\\"q-a-6\\\":{\\\"feasible\\\":true,\\\"evidence_sentence_ids\\\":[\\\"c1\\\",\\\"c2\\\",\\\"c3\\\",\\\"c4\\\",\\\"c5\\\",\\\"e2\\\",\\\"e3\\\",\\\"e4\\\",\\\"e5\\\",\\\"f3\\\",\\\"f4\\\",\\\"f5\\\",\\\"f6\\\"],\\\"rationale\\\":\\\"The passage contains multiple identifiable claim-plus-reason/evidence structures: c1-c2 claim work builds skill, pride and belonging, with c3-c4 supplying evidence (usefulness confirmed by dependents; shared schedule and names); e2 claims new roles are created, with e3-e4 evidence (cheaper goods; retraining); f3-f4 claim some job losses are a release rather than a wound, with f5-f6 reframing the operative question. Each supports distinct, defensible sentence-ending completions.\\\",\\\"repair\\\":null},\\\"q-a-7\\\":{\\\"feasible\\\":true,\\\"evidence_sentence_ids\\\":[\\\"b3\\\",\\\"b4\\\",\\\"b5\\\",\\\"b6\\\",\\\"b7\\\",\\\"f1\\\",\\\"f2\\\",\\\"f3\\\",\\\"f5\\\",\\\"f6\\\",\\\"g1\\\",\\\"g2\\\",\\\"g3\\\",\\\"g7\\\",\\\"h1\\\",\\\"h2\\\",\\\"h3\\\",\\\"h8\\\"],\\\"rationale\\\":\\\"The discourse moves through identifiable functions and relationships: b6-b7 hold both stories together; f1-f7 qualify the author's own claim and reframe the question; g1-g3 sharpen the contrast between income-only and identity views; h1-h8 conclude and qualify the thesis. Each relation (contrast, qualification, progression, conclusion) yields a distinct defensible completion, and the sequence is unambiguous from paragraph order.\\\",\\\"repair\\\":null},\\\"q-a-8\\\":{\\\"feasible\\\":true,\\\"evidence_sentence_ids\\\":[\\\"a5\\\",\\\"a6\\\",\\\"a7\\\",\\\"a8\\\",\\\"b6\\\",\\\"b7\\\",\\\"c5\\\",\\\"c6\\\",\\\"c7\\\",\\\"g3\\\",\\\"g4\\\",\\\"g7\\\",\\\"h1\\\",\\\"h2\\\",\\\"h3\\\",\\\"h4\\\",\\\"h5\\\",\\\"h6\\\",\\\"h8\\\"],\\\"rationale\\\":\\\"A coherent central message runs across the whole text: economic change produces real gains, but its costs include non-monetary and social losses, so a fair argument and policy must protect both income and dignity and name the costs. The opening a5-a8, the both-stories-true line b6-b7, the invisible-goods claim c5-c7, the identity reading g3-g4/g7, and the conclusion h1-h6/h8 all converge on this message, so a B1 main-message item is supported.\\\",\\\"repair\\\":null},\\\"q-a-9\\\":{\\\"feasible\\\":true,\\\"evidence_sentence_ids\\\":[\\\"d2\\\",\\\"d3\\\",\\\"d4\\\",\\\"d7\\\",\\\"d8\\\",\\\"c5\\\",\\\"c6\\\",\\\"c7\\\"],\\\"rationale\\\":\\\"Several referring expressions have one defensible antecedent and credible alternatives. The nominal reference \\\\\\\"The skills\\\\\\\" in d7 is uniquely bound to the worker skills implied through d2-d4 and foregrounded in c2-c4; the pronoun \\\\\\\"It\\\\\\\" in c4 (offset 210) refers to \\\\\\\"A job\\\\\\\" in c3; and \\\\\\\"those goods\\\\\\\" in c5 refers to skill, pride and belonging in c2/c3. Each has at least three textually eliminable competitors (the plant/factory, the town, the call center, the schedule, wages). A2-level pronoun resolution is available with clear contextual elimination.\\\",\\\"repair\\\":null},\\\"q-a-10\\\":{\\\"feasible\\\":true,\\\"evidence_sentence_ids\\\":[\\\"a5\\\",\\\"a6\\\",\\\"b6\\\",\\\"b7\\\",\\\"d2\\\",\\\"d3\\\",\\\"d4\\\",\\\"d7\\\",\\\"d8\\\",\\\"d9\\\",\\\"e2\\\",\\\"e3\\\",\\\"e4\\\",\\\"e5\\\",\\\"e6\\\",\\\"e7\\\",\\\"g2\\\",\\\"g3\\\",\\\"g4\\\",\\\"g5\\\",\\\"g6\\\",\\\"g7\\\",\\\"h3\\\",\\\"h4\\\",\\\"h6\\\",\\\"h8\\\"],\\\"rationale\\\":\\\"Integration is required across separated parts: a5-a6 (progress claim vs rejection), d2-d10 (the plant closes, skills survive without a setting, the call center differs), e2-e7 (economists' gains-and-retraining case and its admitted gap on places losing twice), g2-g7 (income-only versus identity readings), and h3-h8 (cost-blind change versus protecting income and dignity; naming costs before damage). Combining these lets a reader conclude that the retraining case and the identity case are not rivals but jointly true, and that the correct remedy is dual accounting, an interpretation no single paragraph states alone.\\\",\\\"repair\\\":null}},\\\"reference_candidates\\\":[{\\\"id\\\":\\\"rc-q-a-9-1\\\",\\\"slot\\\":\\\"q-a-9\\\",\\\"reference_type\\\":\\\"pronoun\\\",\\\"target\\\":{\\\"paragraph\\\":\\\"c\\\",\\\"text\\\":\\\"It\\\",\\\"sentence_id\\\":\\\"c4\\\",\\\"start\\\":210,\\\"end\\\":212},\\\"antecedent\\\":{\\\"paragraph\\\":\\\"c\\\",\\\"text\\\":\\\"A job\\\",\\\"sentence_id\\\":\\\"c3\\\"},\\\"context_sentence_ids\\\":[\\\"c2\\\",\\\"c3\\\",\\\"c4\\\"],\\\"grammatical_explanation\\\":\\\"In c4, \\\\\\\"It also places that person among others...\\\\\\\" the subject pronoun is singular and non-human, and its predicate must describe what a job does in addition to \\\\\\\"teaches\\\\\\\" (c3). \\\\\\\"A job\\\\\\\" (c3) is the singular inanimate subject of the immediately preceding clause and supplies the parallel action (also places... alongside teaches...). No intervening plural or competing singular noun (skill, pride, belonging, usefulness, other people) fits a predicate about placing someone among others.\\\",\\\"distractors\\\":[{\\\"text\\\":\\\"skill\\\",\\\"initial_plausibility\\\":\\\"c2 lists \\\\\\\"skill, pride, and belonging\\\\\\\" as things work builds, so a reader may carry the nearest of those nouns forward as the referent of \\\\\\\"It.\\\\\\\"\\\",\\\"shared_features\\\":\\\"Both are singular and are associated with the same sentence about work; both can be seen as something a job \\\\u201cplaces\\\\u201d among people.\\\",\\\"elimination\\\":\\\"\\\\\\\"Skill\\\\\\\" is not a place, agent, or setting and cannot literally \\\\\\\"place that person among others\\\\\\\"; the coordinated list is plural material, and \\\\\\\"skill\\\\\\\" alone is never the subject of a placing action.\\\",\\\"evidence_sentence_ids\\\":[\\\"c2\\\",\\\"c3\\\",\\\"c4\\\"]},{\\\"text\\\":\\\"usefulness\\\",\\\"initial_plausibility\\\":\\\"\\\\\\\"Usefulness\\\\\\\" is the immediately preceding noun in c3 and is confirmed by other people, so it is temporally closest and semantically tied to the workplace.\\\",\\\"shared_features\\\":\\\"Both are singular abstract/entity nouns in c3-c4 with a workplace role, and both can notionally involve other people.\\\",\\\"elimination\\\":\\\"\\\\\\\"Usefulness\\\\\\\" is confirmed by others and cannot \\\\\\\"place that person among others\\\\\\\"; the pronoun's predicate is about social placement, which is the specific action ascribed to the job, not to usefulness.\\\",\\\"evidence_sentence_ids\\\":[\\\"c3\\\",\\\"c4\\\"]},{\\\"text\\\":\\\"the work\\\",\\\"initial_plausibility\\\":\\\"c3 ends with \\\\\\\"the work being done,\\\\\\\" a singular noun phrase that could be read as the antecedent of the following \\\\\\\"It.\\\\\\\"\\\",\\\"shared_features\\\":\\\"Both are singular noun phrases in adjacent clauses and both are job-related, so either could appear in a place-and-people sentence.\\\",\\\"elimination\\\":\\\"\\\\\\\"The work\\\\\\\" is the object inside a dependent clause describing what others depend on, not an entity that places the person into a schedule; only the job, as the subject of c3, performs the placing action.\\\",\\\"evidence_sentence_ids\\\":[\\\"c3\\\",\\\"c4\\\"]}]},{\\\"id\\\":\\\"rc-q-a-9-2\\\",\\\"slot\\\":\\\"q-a-9\\\",\\\"reference_type\\\":\\\"nominal\\\",\\\"target\\\":{\\\"paragraph\\\":\\\"d\\\",\\\"text\\\":\\\"The skills\\\",\\\"sentence_id\\\":\\\"d7\\\",\\\"start\\\":310,\\\"end\\\":320},\\\"antecedent\\\":{\\\"paragraph\\\":\\\"c\\\",\\\"text\\\":\\\"Work builds skill\\\",\\\"sentence_id\\\":\\\"c2\\\"},\\\"context_sentence_ids\\\":[\\\"c2\\\",\\\"c3\\\",\\\"d2\\\",\\\"d3\\\",\\\"d4\\\",\\\"d7\\\",\\\"d8\\\"],\\\"grammatical_explanation\\\":\\\"\\\\\\\"The skills\\\\\\\" in d7 is a definite nominal with a missing plural antecedent: c2 says \\\\\\\"Work builds skill,\\\\\\\" and c3-c4 specify that a job teaches usefulness and places the worker in shared routines. Unlike \\\\\\\"the factory job,\\\\\\\" which is an active agent that pays and organizes, or \\\\\\\"the town,\\\\\\\" which is a place, skills are the worker-held capacities that can survive a plant closing and have \\\\\\\"no setting in which to be used\\\\\\\" (d8). The definite article signals an entity already introduced by the conceptual antecedent in c2.\\\",\\\"distractors\\\":[{\\\"text\\\":\\\"the factory job\\\",\\\"initial_plausibility\\\":\\\"d3-d4 describe the factory job as paying well and organizing the week, so a reader may treat the closing plant's job as the subject of d7.\\\",\\\"shared_features\\\":\\\"Both are definite noun phrases in the case narrative, and both are things that can be described as remaining after the plant closes.\\\",\\\"elimination\\\":\\\"d7 says the skills remain and d8 says they have no setting; a job cannot remain yet lack a setting in which to be used \\\\u2014 only concrete capacities can be unused. The job has already ended and cannot be a retained capacity.\\\",\\\"evidence_sentence_ids\\\":[\\\"d2\\\",\\\"d3\\\",\\\"d4\\\",\\\"d7\\\",\\\"d8\\\"]},{\\\"text\\\":\\\"some workers\\\",\\\"initial_plausibility\\\":\\\"d5 begins \\\\\\\"Some workers retrain and move,\\\\\\\" and multitudes stand in as the people associated with the surviving capacity.\\\",\\\"shared_features\\\":\\\"Both are plural noun phrases connected to the plant closing, and both are plausibly the subject of a sentence about what remains.\\\",\\\"elimination\\\":\\\"d6 contrasts \\\\\\\"Others\\\\\\\" who stay, and d7 shifts to what remains of the skill set, not which people remain: workers can drive an hour for interviews, but they are not \\\\\\\"used\\\\\\\" in a setting. The plural people referent does not fit the inanimate passive \\\\\\\"to be used.\\\\\\\"\\\",\\\"evidence_sentence_ids\\\":[\\\"d5\\\",\\\"d6\\\",\\\"d7\\\",\\\"d8\\\"]},{\\\"text\\\":\\\"a call center\\\",\\\"initial_plausibility\\\":\\\"d9 introduces \\\\\\\"A call center\\\\\\\" with \\\\\\\"watched, timed, scripted work,\\\\\\\" which is itself a setting the following sentences discuss.\\\",\\\"shared_features\\\":\\\"Both are work-related nouns and d7/d8 speak of a setting for work, so the call center looks like a candidate target.\\\",\\\"elimination\\\":\\\"A call center is a place, not something that remains without a setting; d8's relative clause \\\\\\\"no setting in which to be used\\\\\\\" describes what the skills lack, not what the call center is. The call center opens later and supplies a different, lesser setting, not an unused capacity.\\\",\\\"evidence_sentence_ids\\\":[\\\"d7\\\",\\\"d8\\\",\\\"d9\\\",\\\"d10\\\"]}]}],\\\"coherence_issue\\\":null}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":6609,\"completion_tokens\":3064,\"total_tokens\":9673,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.00283},\"service_tier\":\"default\"}"
}
```

### 2026-12-28 23:14:27 +0330 · question_feasibility · wire-response

[Event 33](events/000033-20261228-231427+0330-question_feasibility-wire-response.json)

```
{"passage_version":"7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23","slots":{"q-a-1":{"feasible":true,"evidence_sentence_ids":["a6","a7","a8"],"rationale":"The phrase \"happy\" is literal, but the C2 reading demands resolving \"progress that inevitably lifts everyone\" in a5 against a6 \"I do not.\" and the concrete \"role, a routine, and a reason to be somewhere at eight\" gloss in a7, plus the \"something less visible\" clue in a8. The intended sense of a phrase such as \"lifts\" (a5) or \"less visible\" (a8) is recoverable only by integrating the concession in a5 with the correction in a6/a7/a8. High lexical inference required, distinct from C1 vocabulary work.","repair":null},"q-a-2":{"feasible":true,"evidence_sentence_ids":["a1","a2"],"rationale":"a1 \"Factories close.\" and a2 \"Offices empty.\" are two distinct, explicitly stated, opening facts, each expressible in two words (\"Factories close\"; \"Offices empty\"), cleanly distinguished by subject and verb. Both are within the four-word limit and can be answered by direct location.","repair":null},"q-a-3":{"feasible":true,"evidence_sentence_ids":["a3","a4"],"rationale":"a3 states that the manager posts the news at noon and within an hour the parking lot is half empty; a4 states that Ana reads the message and calls her mother. These are distinct, explicit facts with clear subjects (the manager; Ana) and concrete outcomes, each reducible to a contiguous extract of four words or fewer, e.g., \"posts the news at noon\" and \"calls her mother.\"","repair":null},"q-a-4":{"feasible":true,"evidence_sentence_ids":["a5","a6","b6","b7","e1","e4","e5","e6","e7","g1","g2","g3","h1","h2","h3","h4"],"rationale":"The essay constructs at least three distinguishable stances: the complacent view in a5 (change as inevitable universal progress), the author's own qualified position in a6/b7/e7/g3/h2-h4 (both income and identity count, costs must be named), and the economists' view in e1-e5 (change creates new roles, cheaper goods, retraining, blocking change protects the wrong things). Each is developed with textual evidence and mutually distinguishable, so a matching-features question can separate authorial intent from rival views.","repair":null},"q-a-5":{"feasible":true,"evidence_sentence_ids":["a7","a8","c3","c4","c5","c6","c7","d7","d8","d9","d10","g3","g4","g5","g6","g7"],"rationale":"Two sets of complementary clues jointly warrant the unstated conclusion that retraining cannot restore what the old job provided: c5-c7 note invisible goods and unrecovered losses when the job goes; d7-d10 show skills surviving without a setting, then contrast the call center; g3-g7 state that identity loss is real but uncounted. Together these imply a conclusion the passage never states in one sentence, and the people/categories (workers, economists, the author; income loss vs identity loss) are distinguishable.","repair":null},"q-a-6":{"feasible":true,"evidence_sentence_ids":["c1","c2","c3","c4","c5","e2","e3","e4","e5","f3","f4","f5","f6"],"rationale":"The passage contains multiple identifiable claim-plus-reason/evidence structures: c1-c2 claim work builds skill, pride and belonging, with c3-c4 supplying evidence (usefulness confirmed by dependents; shared schedule and names); e2 claims new roles are created, with e3-e4 evidence (cheaper goods; retraining); f3-f4 claim some job losses are a release rather than a wound, with f5-f6 reframing the operative question. Each supports distinct, defensible sentence-ending completions.","repair":null},"q-a-7":{"feasible":true,"evidence_sentence_ids":["b3","b4","b5","b6","b7","f1","f2","f3","f5","f6","g1","g2","g3","g7","h1","h2","h3","h8"],"rationale":"The discourse moves through identifiable functions and relationships: b6-b7 hold both stories together; f1-f7 qualify the author's own claim and reframe the question; g1-g3 sharpen the contrast between income-only and identity views; h1-h8 conclude and qualify the thesis. Each relation (contrast, qualification, progression, conclusion) yields a distinct defensible completion, and the sequence is unambiguous from paragraph order.","repair":null},"q-a-8":{"feasible":true,"evidence_sentence_ids":["a5","a6","a7","a8","b6","b7","c5","c6","c7","g3","g4","g7","h1","h2","h3","h4","h5","h6","h8"],"rationale":"A coherent central message runs across the whole text: economic change produces real gains, but its costs include non-monetary and social losses, so a fair argument and policy must protect both income and dignity and name the costs. The opening a5-a8, the both-stories-true line b6-b7, the invisible-goods claim c5-c7, the identity reading g3-g4/g7, and the conclusion h1-h6/h8 all converge on this message, so a B1 main-message item is supported.","repair":null},"q-a-9":{"feasible":true,"evidence_sentence_ids":["d2","d3","d4","d7","d8","c5","c6","c7"],"rationale":"Several referring expressions have one defensible antecedent and credible alternatives. The nominal reference \"The skills\" in d7 is uniquely bound to the worker skills implied through d2-d4 and foregrounded in c2-c4; the pronoun \"It\" in c4 (offset 210) refers to \"A job\" in c3; and \"those goods\" in c5 refers to skill, pride and belonging in c2/c3. Each has at least three textually eliminable competitors (the plant/factory, the town, the call center, the schedule, wages). A2-level pronoun resolution is available with clear contextual elimination.","repair":null},"q-a-10":{"feasible":true,"evidence_sentence_ids":["a5","a6","b6","b7","d2","d3","d4","d7","d8","d9","e2","e3","e4","e5","e6","e7","g2","g3","g4","g5","g6","g7","h3","h4","h6","h8"],"rationale":"Integration is required across separated parts: a5-a6 (progress claim vs rejection), d2-d10 (the plant closes, skills survive without a setting, the call center differs), e2-e7 (economists' gains-and-retraining case and its admitted gap on places losing twice), g2-g7 (income-only versus identity readings), and h3-h8 (cost-blind change versus protecting income and dignity; naming costs before damage). Combining these lets a reader conclude that the retraining case and the identity case are not rivals but jointly true, and that the correct remedy is dual accounting, an interpretation no single paragraph states alone.","repair":null}},"reference_candidates":[{"id":"rc-q-a-9-1","slot":"q-a-9","reference_type":"pronoun","target":{"paragraph":"c","text":"It","sentence_id":"c4","start":210,"end":212},"antecedent":{"paragraph":"c","text":"A job","sentence_id":"c3"},"context_sentence_ids":["c2","c3","c4"],"grammatical_explanation":"In c4, \"It also places that person among others...\" the subject pronoun is singular and non-human, and its predicate must describe what a job does in addition to \"teaches\" (c3). \"A job\" (c3) is the singular inanimate subject of the immediately preceding clause and supplies the parallel action (also places... alongside teaches...). No intervening plural or competing singular noun (skill, pride, belonging, usefulness, other people) fits a predicate about placing someone among others.","distractors":[{"text":"skill","initial_plausibility":"c2 lists \"skill, pride, and belonging\" as things work builds, so a reader may carry the nearest of those nouns forward as the referent of \"It.\"","shared_features":"Both are singular and are associated with the same sentence about work; both can be seen as something a job \u201cplaces\u201d among people.","elimination":"\"Skill\" is not a place, agent, or setting and cannot literally \"place that person among others\"; the coordinated list is plural material, and \"skill\" alone is never the subject of a placing action.","evidence_sentence_ids":["c2","c3","c4"]},{"text":"usefulness","initial_plausibility":"\"Usefulness\" is the immediately preceding noun in c3 and is confirmed by other people, so it is temporally closest and semantically tied to the workplace.","shared_features":"Both are singular abstract/entity nouns in c3-c4 with a workplace role, and both can notionally involve other people.","elimination":"\"Usefulness\" is confirmed by others and cannot \"place that person among others\"; the pronoun's predicate is about social placement, which is the specific action ascribed to the job, not to usefulness.","evidence_sentence_ids":["c3","c4"]},{"text":"the work","initial_plausibility":"c3 ends with \"the work being done,\" a singular noun phrase that could be read as the antecedent of the following \"It.\"","shared_features":"Both are singular noun phrases in adjacent clauses and both are job-related, so either could appear in a place-and-people sentence.","elimination":"\"The work\" is the object inside a dependent clause describing what others depend on, not an entity that places the person into a schedule; only the job, as the subject of c3, performs the placing action.","evidence_sentence_ids":["c3","c4"]}]},{"id":"rc-q-a-9-2","slot":"q-a-9","reference_type":"nominal","target":{"paragraph":"d","text":"The skills","sentence_id":"d7","start":310,"end":320},"antecedent":{"paragraph":"c","text":"Work builds skill","sentence_id":"c2"},"context_sentence_ids":["c2","c3","d2","d3","d4","d7","d8"],"grammatical_explanation":"\"The skills\" in d7 is a definite nominal with a missing plural antecedent: c2 says \"Work builds skill,\" and c3-c4 specify that a job teaches usefulness and places the worker in shared routines. Unlike \"the factory job,\" which is an active agent that pays and organizes, or \"the town,\" which is a place, skills are the worker-held capacities that can survive a plant closing and have \"no setting in which to be used\" (d8). The definite article signals an entity already introduced by the conceptual antecedent in c2.","distractors":[{"text":"the factory job","initial_plausibility":"d3-d4 describe the factory job as paying well and organizing the week, so a reader may treat the closing plant's job as the subject of d7.","shared_features":"Both are definite noun phrases in the case narrative, and both are things that can be described as remaining after the plant closes.","elimination":"d7 says the skills remain and d8 says they have no setting; a job cannot remain yet lack a setting in which to be used \u2014 only concrete capacities can be unused. The job has already ended and cannot be a retained capacity.","evidence_sentence_ids":["d2","d3","d4","d7","d8"]},{"text":"some workers","initial_plausibility":"d5 begins \"Some workers retrain and move,\" and multitudes stand in as the people associated with the surviving capacity.","shared_features":"Both are plural noun phrases connected to the plant closing, and both are plausibly the subject of a sentence about what remains.","elimination":"d6 contrasts \"Others\" who stay, and d7 shifts to what remains of the skill set, not which people remain: workers can drive an hour for interviews, but they are not \"used\" in a setting. The plural people referent does not fit the inanimate passive \"to be used.\"","evidence_sentence_ids":["d5","d6","d7","d8"]},{"text":"a call center","initial_plausibility":"d9 introduces \"A call center\" with \"watched, timed, scripted work,\" which is itself a setting the following sentences discuss.","shared_features":"Both are work-related nouns and d7/d8 speak of a setting for work, so the call center looks like a candidate target.","elimination":"A call center is a place, not something that remains without a setting; d8's relative clause \"no setting in which to be used\" describes what the skills lack, not what the call center is. The call center opens later and supplies a different, lesser setting, not an unused capacity.","evidence_sentence_ids":["d7","d8","d9","d10"]}]}],"coherence_issue":null}
```

### 2026-12-28 23:14:28 +0330 · question_feasibility · decoded-response

[Event 35](events/000035-20261228-231428+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
  "slots": [
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "a6",
        "a7",
        "a8"
      ],
      "rationale": "The phrase \"happy\" is literal, but the C2 reading demands resolving \"progress that inevitably lifts everyone\" in a5 against a6 \"I do not.\" and the concrete \"role, a routine, and a reason to be somewhere at eight\" gloss in a7, plus the \"something less visible\" clue in a8. The intended sense of a phrase such as \"lifts\" (a5) or \"less visible\" (a8) is recoverable only by integrating the concession in a5 with the correction in a6/a7/a8. High lexical inference required, distinct from C1 vocabulary work.",
      "repair": null,
      "slot": "q-a-1"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "a1",
        "a2"
      ],
      "rationale": "a1 \"Factories close.\" and a2 \"Offices empty.\" are two distinct, explicitly stated, opening facts, each expressible in two words (\"Factories close\"; \"Offices empty\"), cleanly distinguished by subject and verb. Both are within the four-word limit and can be answered by direct location.",
      "repair": null,
      "slot": "q-a-2"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "a3",
        "a4"
      ],
      "rationale": "a3 states that the manager posts the news at noon and within an hour the parking lot is half empty; a4 states that Ana reads the message and calls her mother. These are distinct, explicit facts with clear subjects (the manager; Ana) and concrete outcomes, each reducible to a contiguous extract of four words or fewer, e.g., \"posts the news at noon\" and \"calls her mother.\"",
      "repair": null,
      "slot": "q-a-3"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "a5",
        "a6",
        "b6",
        "b7",
        "e1",
        "e4",
        "e5",
        "e6",
        "e7",
        "g1",
        "g2",
        "g3",
        "h1",
        "h2",
        "h3",
        "h4"
      ],
      "rationale": "The essay constructs at least three distinguishable stances: the complacent view in a5 (change as inevitable universal progress), the author's own qualified position in a6/b7/e7/g3/h2-h4 (both income and identity count, costs must be named), and the economists' view in e1-e5 (change creates new roles, cheaper goods, retraining, blocking change protects the wrong things). Each is developed with textual evidence and mutually distinguishable, so a matching-features question can separate authorial intent from rival views.",
      "repair": null,
      "slot": "q-a-4"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "a7",
        "a8",
        "c3",
        "c4",
        "c5",
        "c6",
        "c7",
        "d7",
        "d8",
        "d9",
        "d10",
        "g3",
        "g4",
        "g5",
        "g6",
        "g7"
      ],
      "rationale": "Two sets of complementary clues jointly warrant the unstated conclusion that retraining cannot restore what the old job provided: c5-c7 note invisible goods and unrecovered losses when the job goes; d7-d10 show skills surviving without a setting, then contrast the call center; g3-g7 state that identity loss is real but uncounted. Together these imply a conclusion the passage never states in one sentence, and the people/categories (workers, economists, the author; income loss vs identity loss) are distinguishable.",
      "repair": null,
      "slot": "q-a-5"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "c1",
        "c2",
        "c3",
        "c4",
        "c5",
        "e2",
        "e3",
        "e4",
        "e5",
        "f3",
        "f4",
        "f5",
        "f6"
      ],
      "rationale": "The passage contains multiple identifiable claim-plus-reason/evidence structures: c1-c2 claim work builds skill, pride and belonging, with c3-c4 supplying evidence (usefulness confirmed by dependents; shared schedule and names); e2 claims new roles are created, with e3-e4 evidence (cheaper goods; retraining); f3-f4 claim some job losses are a release rather than a wound, with f5-f6 reframing the operative question. Each supports distinct, defensible sentence-ending completions.",
      "repair": null,
      "slot": "q-a-6"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "b3",
        "b4",
        "b5",
        "b6",
        "b7",
        "f1",
        "f2",
        "f3",
        "f5",
        "f6",
        "g1",
        "g2",
        "g3",
        "g7",
        "h1",
        "h2",
        "h3",
        "h8"
      ],
      "rationale": "The discourse moves through identifiable functions and relationships: b6-b7 hold both stories together; f1-f7 qualify the author's own claim and reframe the question; g1-g3 sharpen the contrast between income-only and identity views; h1-h8 conclude and qualify the thesis. Each relation (contrast, qualification, progression, conclusion) yields a distinct defensible completion, and the sequence is unambiguous from paragraph order.",
      "repair": null,
      "slot": "q-a-7"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "a5",
        "a6",
        "a7",
        "a8",
        "b6",
        "b7",
        "c5",
        "c6",
        "c7",
        "g3",
        "g4",
        "g7",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "h8"
      ],
      "rationale": "A coherent central message runs across the whole text: economic change produces real gains, but its costs include non-monetary and social losses, so a fair argument and policy must protect both income and dignity and name the costs. The opening a5-a8, the both-stories-true line b6-b7, the invisible-goods claim c5-c7, the identity reading g3-g4/g7, and the conclusion h1-h6/h8 all converge on this message, so a B1 main-message item is supported.",
      "repair": null,
      "slot": "q-a-8"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "d2",
        "d3",
        "d4",
        "d7",
        "d8",
        "c5",
        "c6",
        "c7"
      ],
      "rationale": "Several referring expressions have one defensible antecedent and credible alternatives. The nominal reference \"The skills\" in d7 is uniquely bound to the worker skills implied through d2-d4 and foregrounded in c2-c4; the pronoun \"It\" in c4 (offset 210) refers to \"A job\" in c3; and \"those goods\" in c5 refers to skill, pride and belonging in c2/c3. Each has at least three textually eliminable competitors (the plant/factory, the town, the call center, the schedule, wages). A2-level pronoun resolution is available with clear contextual elimination.",
      "repair": null,
      "slot": "q-a-9"
    },
    {
      "feasible": true,
      "evidence_sentence_ids": [
        "a5",
        "a6",
        "b6",
        "b7",
        "d2",
        "d3",
        "d4",
        "d7",
        "d8",
        "d9",
        "e2",
        "e3",
        "e4",
        "e5",
        "e6",
        "e7",
        "g2",
        "g3",
        "g4",
        "g5",
        "g6",
        "g7",
        "h3",
        "h4",
        "h6",
        "h8"
      ],
      "rationale": "Integration is required across separated parts: a5-a6 (progress claim vs rejection), d2-d10 (the plant closes, skills survive without a setting, the call center differs), e2-e7 (economists' gains-and-retraining case and its admitted gap on places losing twice), g2-g7 (income-only versus identity readings), and h3-h8 (cost-blind change versus protecting income and dignity; naming costs before damage). Combining these lets a reader conclude that the retraining case and the identity case are not rivals but jointly true, and that the correct remedy is dual accounting, an interpretation no single paragraph states alone.",
      "repair": null,
      "slot": "q-a-10"
    }
  ],
  "reference_candidates": [
    {
      "id": "rc-q-a-9-1",
      "slot": "q-a-9",
      "reference_type": "pronoun",
      "target": {
        "paragraph": "c",
        "text": "It",
        "sentence_id": "c4",
        "start": 210,
        "end": 212
      },
      "antecedent": {
        "paragraph": "c",
        "text": "A job",
        "sentence_id": "c3"
      },
      "context_sentence_ids": [
        "c2",
        "c3",
        "c4"
      ],
      "grammatical_explanation": "In c4, \"It also places that person among others...\" the subject pronoun is singular and non-human, and its predicate must describe what a job does in addition to \"teaches\" (c3). \"A job\" (c3) is the singular inanimate subject of the immediately preceding clause and supplies the parallel action (also places... alongside teaches...). No intervening plural or competing singular noun (skill, pride, belonging, usefulness, other people) fits a predicate about placing someone among others.",
      "distractors": [
        {
          "text": "skill",
          "initial_plausibility": "c2 lists \"skill, pride, and belonging\" as things work builds, so a reader may carry the nearest of those nouns forward as the referent of \"It.\"",
          "shared_features": "Both are singular and are associated with the same sentence about work; both can be seen as something a job “places” among people.",
          "elimination": "\"Skill\" is not a place, agent, or setting and cannot literally \"place that person among others\"; the coordinated list is plural material, and \"skill\" alone is never the subject of a placing action.",
          "evidence_sentence_ids": [
            "c2",
            "c3",
            "c4"
          ]
        },
        {
          "text": "usefulness",
          "initial_plausibility": "\"Usefulness\" is the immediately preceding noun in c3 and is confirmed by other people, so it is temporally closest and semantically tied to the workplace.",
          "shared_features": "Both are singular abstract/entity nouns in c3-c4 with a workplace role, and both can notionally involve other people.",
          "elimination": "\"Usefulness\" is confirmed by others and cannot \"place that person among others\"; the pronoun's predicate is about social placement, which is the specific action ascribed to the job, not to usefulness.",
          "evidence_sentence_ids": [
            "c3",
            "c4"
          ]
        },
        {
          "text": "the work",
          "initial_plausibility": "c3 ends with \"the work being done,\" a singular noun phrase that could be read as the antecedent of the following \"It.\"",
          "shared_features": "Both are singular noun phrases in adjacent clauses and both are job-related, so either could appear in a place-and-people sentence.",
          "elimination": "\"The work\" is the object inside a dependent clause describing what others depend on, not an entity that places the person into a schedule; only the job, as the subject of c3, performs the placing action.",
          "evidence_sentence_ids": [
            "c3",
            "c4"
          ]
        }
      ]
    },
    {
      "id": "rc-q-a-9-2",
      "slot": "q-a-9",
      "reference_type": "nominal",
      "target": {
        "paragraph": "d",
        "text": "The skills",
        "sentence_id": "d7",
        "start": 310,
        "end": 320
      },
      "antecedent": {
        "paragraph": "c",
        "text": "Work builds skill",
        "sentence_id": "c2"
      },
      "context_sentence_ids": [
        "c2",
        "c3",
        "d2",
        "d3",
        "d4",
        "d7",
        "d8"
      ],
      "grammatical_explanation": "\"The skills\" in d7 is a definite nominal with a missing plural antecedent: c2 says \"Work builds skill,\" and c3-c4 specify that a job teaches usefulness and places the worker in shared routines. Unlike \"the factory job,\" which is an active agent that pays and organizes, or \"the town,\" which is a place, skills are the worker-held capacities that can survive a plant closing and have \"no setting in which to be used\" (d8). The definite article signals an entity already introduced by the conceptual antecedent in c2.",
      "distractors": [
        {
          "text": "the factory job",
          "initial_plausibility": "d3-d4 describe the factory job as paying well and organizing the week, so a reader may treat the closing plant's job as the subject of d7.",
          "shared_features": "Both are definite noun phrases in the case narrative, and both are things that can be described as remaining after the plant closes.",
          "elimination": "d7 says the skills remain and d8 says they have no setting; a job cannot remain yet lack a setting in which to be used — only concrete capacities can be unused. The job has already ended and cannot be a retained capacity.",
          "evidence_sentence_ids": [
            "d2",
            "d3",
            "d4",
            "d7",
            "d8"
          ]
        },
        {
          "text": "some workers",
          "initial_plausibility": "d5 begins \"Some workers retrain and move,\" and multitudes stand in as the people associated with the surviving capacity.",
          "shared_features": "Both are plural noun phrases connected to the plant closing, and both are plausibly the subject of a sentence about what remains.",
          "elimination": "d6 contrasts \"Others\" who stay, and d7 shifts to what remains of the skill set, not which people remain: workers can drive an hour for interviews, but they are not \"used\" in a setting. The plural people referent does not fit the inanimate passive \"to be used.\"",
          "evidence_sentence_ids": [
            "d5",
            "d6",
            "d7",
            "d8"
          ]
        },
        {
          "text": "a call center",
          "initial_plausibility": "d9 introduces \"A call center\" with \"watched, timed, scripted work,\" which is itself a setting the following sentences discuss.",
          "shared_features": "Both are work-related nouns and d7/d8 speak of a setting for work, so the call center looks like a candidate target.",
          "elimination": "A call center is a place, not something that remains without a setting; d8's relative clause \"no setting in which to be used\" describes what the skills lack, not what the call center is. The call center opens later and supplies a different, lesser setting, not an unused capacity.",
          "evidence_sentence_ids": [
            "d7",
            "d8",
            "d9",
            "d10"
          ]
        }
      ]
    }
  ],
  "coherence_issue": null
}
```

### 2026-12-28 23:14:28 +0330 · question_feasibility · validated-response

[Event 36](events/000036-20261228-231428+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
  "slots": [
    {
      "slot": "q-a-1",
      "feasible": true,
      "evidence_sentence_ids": [
        "a6",
        "a7",
        "a8"
      ],
      "rationale": "The phrase \"happy\" is literal, but the C2 reading demands resolving \"progress that inevitably lifts everyone\" in a5 against a6 \"I do not.\" and the concrete \"role, a routine, and a reason to be somewhere at eight\" gloss in a7, plus the \"something less visible\" clue in a8. The intended sense of a phrase such as \"lifts\" (a5) or \"less visible\" (a8) is recoverable only by integrating the concession in a5 with the correction in a6/a7/a8. High lexical inference required, distinct from C1 vocabulary work.",
      "repair": null
    },
    {
      "slot": "q-a-2",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1",
        "a2"
      ],
      "rationale": "a1 \"Factories close.\" and a2 \"Offices empty.\" are two distinct, explicitly stated, opening facts, each expressible in two words (\"Factories close\"; \"Offices empty\"), cleanly distinguished by subject and verb. Both are within the four-word limit and can be answered by direct location.",
      "repair": null
    },
    {
      "slot": "q-a-3",
      "feasible": true,
      "evidence_sentence_ids": [
        "a3",
        "a4"
      ],
      "rationale": "a3 states that the manager posts the news at noon and within an hour the parking lot is half empty; a4 states that Ana reads the message and calls her mother. These are distinct, explicit facts with clear subjects (the manager; Ana) and concrete outcomes, each reducible to a contiguous extract of four words or fewer, e.g., \"posts the news at noon\" and \"calls her mother.\"",
      "repair": null
    },
    {
      "slot": "q-a-4",
      "feasible": true,
      "evidence_sentence_ids": [
        "a5",
        "a6",
        "b6",
        "b7",
        "e1",
        "e4",
        "e5",
        "e6",
        "e7",
        "g1",
        "g2",
        "g3",
        "h1",
        "h2",
        "h3",
        "h4"
      ],
      "rationale": "The essay constructs at least three distinguishable stances: the complacent view in a5 (change as inevitable universal progress), the author's own qualified position in a6/b7/e7/g3/h2-h4 (both income and identity count, costs must be named), and the economists' view in e1-e5 (change creates new roles, cheaper goods, retraining, blocking change protects the wrong things). Each is developed with textual evidence and mutually distinguishable, so a matching-features question can separate authorial intent from rival views.",
      "repair": null
    },
    {
      "slot": "q-a-5",
      "feasible": true,
      "evidence_sentence_ids": [
        "a7",
        "a8",
        "c3",
        "c4",
        "c5",
        "c6",
        "c7",
        "d7",
        "d8",
        "d9",
        "d10",
        "g3",
        "g4",
        "g5",
        "g6",
        "g7"
      ],
      "rationale": "Two sets of complementary clues jointly warrant the unstated conclusion that retraining cannot restore what the old job provided: c5-c7 note invisible goods and unrecovered losses when the job goes; d7-d10 show skills surviving without a setting, then contrast the call center; g3-g7 state that identity loss is real but uncounted. Together these imply a conclusion the passage never states in one sentence, and the people/categories (workers, economists, the author; income loss vs identity loss) are distinguishable.",
      "repair": null
    },
    {
      "slot": "q-a-6",
      "feasible": true,
      "evidence_sentence_ids": [
        "c1",
        "c2",
        "c3",
        "c4",
        "c5",
        "e2",
        "e3",
        "e4",
        "e5",
        "f3",
        "f4",
        "f5",
        "f6"
      ],
      "rationale": "The passage contains multiple identifiable claim-plus-reason/evidence structures: c1-c2 claim work builds skill, pride and belonging, with c3-c4 supplying evidence (usefulness confirmed by dependents; shared schedule and names); e2 claims new roles are created, with e3-e4 evidence (cheaper goods; retraining); f3-f4 claim some job losses are a release rather than a wound, with f5-f6 reframing the operative question. Each supports distinct, defensible sentence-ending completions.",
      "repair": null
    },
    {
      "slot": "q-a-7",
      "feasible": true,
      "evidence_sentence_ids": [
        "b3",
        "b4",
        "b5",
        "b6",
        "b7",
        "f1",
        "f2",
        "f3",
        "f5",
        "f6",
        "g1",
        "g2",
        "g3",
        "g7",
        "h1",
        "h2",
        "h3",
        "h8"
      ],
      "rationale": "The discourse moves through identifiable functions and relationships: b6-b7 hold both stories together; f1-f7 qualify the author's own claim and reframe the question; g1-g3 sharpen the contrast between income-only and identity views; h1-h8 conclude and qualify the thesis. Each relation (contrast, qualification, progression, conclusion) yields a distinct defensible completion, and the sequence is unambiguous from paragraph order.",
      "repair": null
    },
    {
      "slot": "q-a-8",
      "feasible": true,
      "evidence_sentence_ids": [
        "a5",
        "a6",
        "a7",
        "a8",
        "b6",
        "b7",
        "c5",
        "c6",
        "c7",
        "g3",
        "g4",
        "g7",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "h8"
      ],
      "rationale": "A coherent central message runs across the whole text: economic change produces real gains, but its costs include non-monetary and social losses, so a fair argument and policy must protect both income and dignity and name the costs. The opening a5-a8, the both-stories-true line b6-b7, the invisible-goods claim c5-c7, the identity reading g3-g4/g7, and the conclusion h1-h6/h8 all converge on this message, so a B1 main-message item is supported.",
      "repair": null
    },
    {
      "slot": "q-a-9",
      "feasible": true,
      "evidence_sentence_ids": [
        "d2",
        "d3",
        "d4",
        "d7",
        "d8",
        "c5",
        "c6",
        "c7"
      ],
      "rationale": "Several referring expressions have one defensible antecedent and credible alternatives. The nominal reference \"The skills\" in d7 is uniquely bound to the worker skills implied through d2-d4 and foregrounded in c2-c4; the pronoun \"It\" in c4 (offset 210) refers to \"A job\" in c3; and \"those goods\" in c5 refers to skill, pride and belonging in c2/c3. Each has at least three textually eliminable competitors (the plant/factory, the town, the call center, the schedule, wages). A2-level pronoun resolution is available with clear contextual elimination.",
      "repair": null
    },
    {
      "slot": "q-a-10",
      "feasible": true,
      "evidence_sentence_ids": [
        "a5",
        "a6",
        "b6",
        "b7",
        "d2",
        "d3",
        "d4",
        "d7",
        "d8",
        "d9",
        "e2",
        "e3",
        "e4",
        "e5",
        "e6",
        "e7",
        "g2",
        "g3",
        "g4",
        "g5",
        "g6",
        "g7",
        "h3",
        "h4",
        "h6",
        "h8"
      ],
      "rationale": "Integration is required across separated parts: a5-a6 (progress claim vs rejection), d2-d10 (the plant closes, skills survive without a setting, the call center differs), e2-e7 (economists' gains-and-retraining case and its admitted gap on places losing twice), g2-g7 (income-only versus identity readings), and h3-h8 (cost-blind change versus protecting income and dignity; naming costs before damage). Combining these lets a reader conclude that the retraining case and the identity case are not rivals but jointly true, and that the correct remedy is dual accounting, an interpretation no single paragraph states alone.",
      "repair": null
    }
  ],
  "reference_candidates": [
    {
      "id": "rc-q-a-9-1",
      "slot": "q-a-9",
      "reference_type": "pronoun",
      "target": {
        "paragraph": "c",
        "text": "It",
        "sentence_id": "c4",
        "start": 210,
        "end": 212
      },
      "antecedent": {
        "paragraph": "c",
        "text": "A job",
        "sentence_id": "c3"
      },
      "context_sentence_ids": [
        "c2",
        "c3",
        "c4"
      ],
      "grammatical_explanation": "In c4, \"It also places that person among others...\" the subject pronoun is singular and non-human, and its predicate must describe what a job does in addition to \"teaches\" (c3). \"A job\" (c3) is the singular inanimate subject of the immediately preceding clause and supplies the parallel action (also places... alongside teaches...). No intervening plural or competing singular noun (skill, pride, belonging, usefulness, other people) fits a predicate about placing someone among others.",
      "distractors": [
        {
          "text": "skill",
          "initial_plausibility": "c2 lists \"skill, pride, and belonging\" as things work builds, so a reader may carry the nearest of those nouns forward as the referent of \"It.\"",
          "shared_features": "Both are singular and are associated with the same sentence about work; both can be seen as something a job “places” among people.",
          "elimination": "\"Skill\" is not a place, agent, or setting and cannot literally \"place that person among others\"; the coordinated list is plural material, and \"skill\" alone is never the subject of a placing action.",
          "evidence_sentence_ids": [
            "c2",
            "c3",
            "c4"
          ]
        },
        {
          "text": "usefulness",
          "initial_plausibility": "\"Usefulness\" is the immediately preceding noun in c3 and is confirmed by other people, so it is temporally closest and semantically tied to the workplace.",
          "shared_features": "Both are singular abstract/entity nouns in c3-c4 with a workplace role, and both can notionally involve other people.",
          "elimination": "\"Usefulness\" is confirmed by others and cannot \"place that person among others\"; the pronoun's predicate is about social placement, which is the specific action ascribed to the job, not to usefulness.",
          "evidence_sentence_ids": [
            "c3",
            "c4"
          ]
        },
        {
          "text": "the work",
          "initial_plausibility": "c3 ends with \"the work being done,\" a singular noun phrase that could be read as the antecedent of the following \"It.\"",
          "shared_features": "Both are singular noun phrases in adjacent clauses and both are job-related, so either could appear in a place-and-people sentence.",
          "elimination": "\"The work\" is the object inside a dependent clause describing what others depend on, not an entity that places the person into a schedule; only the job, as the subject of c3, performs the placing action.",
          "evidence_sentence_ids": [
            "c3",
            "c4"
          ]
        }
      ]
    },
    {
      "id": "rc-q-a-9-2",
      "slot": "q-a-9",
      "reference_type": "nominal",
      "target": {
        "paragraph": "d",
        "text": "The skills",
        "sentence_id": "d7",
        "start": 310,
        "end": 320
      },
      "antecedent": {
        "paragraph": "c",
        "text": "Work builds skill",
        "sentence_id": "c2"
      },
      "context_sentence_ids": [
        "c2",
        "c3",
        "d2",
        "d3",
        "d4",
        "d7",
        "d8"
      ],
      "grammatical_explanation": "\"The skills\" in d7 is a definite nominal with a missing plural antecedent: c2 says \"Work builds skill,\" and c3-c4 specify that a job teaches usefulness and places the worker in shared routines. Unlike \"the factory job,\" which is an active agent that pays and organizes, or \"the town,\" which is a place, skills are the worker-held capacities that can survive a plant closing and have \"no setting in which to be used\" (d8). The definite article signals an entity already introduced by the conceptual antecedent in c2.",
      "distractors": [
        {
          "text": "the factory job",
          "initial_plausibility": "d3-d4 describe the factory job as paying well and organizing the week, so a reader may treat the closing plant's job as the subject of d7.",
          "shared_features": "Both are definite noun phrases in the case narrative, and both are things that can be described as remaining after the plant closes.",
          "elimination": "d7 says the skills remain and d8 says they have no setting; a job cannot remain yet lack a setting in which to be used — only concrete capacities can be unused. The job has already ended and cannot be a retained capacity.",
          "evidence_sentence_ids": [
            "d2",
            "d3",
            "d4",
            "d7",
            "d8"
          ]
        },
        {
          "text": "some workers",
          "initial_plausibility": "d5 begins \"Some workers retrain and move,\" and multitudes stand in as the people associated with the surviving capacity.",
          "shared_features": "Both are plural noun phrases connected to the plant closing, and both are plausibly the subject of a sentence about what remains.",
          "elimination": "d6 contrasts \"Others\" who stay, and d7 shifts to what remains of the skill set, not which people remain: workers can drive an hour for interviews, but they are not \"used\" in a setting. The plural people referent does not fit the inanimate passive \"to be used.\"",
          "evidence_sentence_ids": [
            "d5",
            "d6",
            "d7",
            "d8"
          ]
        },
        {
          "text": "a call center",
          "initial_plausibility": "d9 introduces \"A call center\" with \"watched, timed, scripted work,\" which is itself a setting the following sentences discuss.",
          "shared_features": "Both are work-related nouns and d7/d8 speak of a setting for work, so the call center looks like a candidate target.",
          "elimination": "A call center is a place, not something that remains without a setting; d8's relative clause \"no setting in which to be used\" describes what the skills lack, not what the call center is. The call center opens later and supplies a different, lesser setting, not an unused capacity.",
          "evidence_sentence_ids": [
            "d7",
            "d8",
            "d9",
            "d10"
          ]
        }
      ]
    }
  ],
  "coherence_issue": null
}
```

### 2026-12-28 23:14:28 +0330 · reference_review · operation-started

[Event 38](events/000038-20261228-231428+0330-reference_review-operation-started.json)

```
{
  "module_id": "25ebc233-00c5-4783-bdda-073ad9ceb32d",
  "operation": "generate",
  "request": {
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "analytical_essay",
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
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-c"
          },
          {
            "slot": "q-a-5",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-c"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-8",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-9",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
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
            "family": "MATCHING_FEATURES",
            "questions": [
              "q-a-4",
              "q-a-5"
            ]
          },
          {
            "ref": "g-d",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-6",
              "q-a-7"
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
    "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 16,
        "text": "Factories close."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 17,
        "end": 31,
        "text": "Offices empty."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 32,
        "end": 115,
        "text": "A manager posts the news at noon, and within an hour the parking lot is half empty."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 116,
        "end": 159,
        "text": "Ana reads the message and calls her mother."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 160,
        "end": 263,
        "text": "This is the everyday face of economic change, often treated as progress that inevitably lifts everyone."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 264,
        "end": 273,
        "text": "I do not."
      },
      {
        "id": "a7",
        "paragraph": "a",
        "start": 274,
        "end": 390,
        "text": "Work is more than income: it gives a person a role, a routine, and a reason to be somewhere at eight in the morning."
      },
      {
        "id": "a8",
        "paragraph": "a",
        "start": 391,
        "end": 452,
        "text": "Take away the job, and something less visible disappears too."
      },
      {
        "id": "a9",
        "paragraph": "a",
        "start": 453,
        "end": 488,
        "text": "That view drives the argument here."
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 56,
        "text": "For a century, steady jobs gave millions a firm footing."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 57,
        "end": 156,
        "text": "A single factory could support a whole town: the school, the church, the diner, the hardware store."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 157,
        "end": 202,
        "text": "Then automation and trade shifted the ground."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 203,
        "end": 289,
        "text": "Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 290,
        "end": 373,
        "text": "Some costs fell on workers and towns, which lost wages, population, and confidence."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 374,
        "end": 427,
        "text": "Both stories are true, and neither cancels the other."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 428,
        "end": 508,
        "text": "A fair argument must hold them together rather than choose the comfortable half."
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 48,
        "text": "My first reason is simple but easily overlooked."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 49,
        "end": 89,
        "text": "Work builds skill, pride, and belonging."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 90,
        "end": 209,
        "text": "A job teaches a person how to be useful, and usefulness is confirmed by other people who depend on the work being done."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 210,
        "end": 298,
        "text": "It also places that person among others, in a shared schedule and a shared set of names."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 299,
        "end": 343,
        "text": "When the job goes, those goods often go too."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 344,
        "end": 407,
        "text": "They do not appear in paychecks, and no statistic records them."
      },
      {
        "id": "c7",
        "paragraph": "c",
        "start": 408,
        "end": 495,
        "text": "Yet they shape a life, and this loss is real even when the bank balance looks the same."
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 25,
        "text": "Consider a concrete case."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 26,
        "end": 67,
        "text": "A plant closes in a town built around it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 68,
        "end": 94,
        "text": "The factory job paid well."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 95,
        "end": 204,
        "text": "It also organized the week, from the Monday shift to the Friday whistle, and gave neighbors a shared purpose."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 205,
        "end": 235,
        "text": "Some workers retrain and move."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 236,
        "end": 309,
        "text": "Others stay and search, driving an hour for interviews that lead nowhere."
      },
      {
        "id": "d7",
        "paragraph": "d",
        "start": 310,
        "end": 328,
        "text": "The skills remain."
      },
      {
        "id": "d8",
        "paragraph": "d",
        "start": 329,
        "end": 377,
        "text": "They simply have no setting in which to be used."
      },
      {
        "id": "d9",
        "paragraph": "d",
        "start": 378,
        "end": 447,
        "text": "A call center opens with lower pay and watched, timed, scripted work."
      },
      {
        "id": "d10",
        "paragraph": "d",
        "start": 448,
        "end": 469,
        "text": "That is not the same."
      },
      {
        "id": "d11",
        "paragraph": "d",
        "start": 470,
        "end": 541,
        "text": "Ana learns this when her mother says, “Your father was somebody there.”"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 44,
        "text": "An alternative view deserves a fair hearing."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 45,
        "end": 116,
        "text": "Economists say change creates new roles, and historically it often has."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 117,
        "end": 191,
        "text": "They point to cheaper goods for everyone, which help the poor most of all."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 192,
        "end": 286,
        "text": "They also note that workers can retrain, and many do, finding better-paid work in new sectors."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 287,
        "end": 387,
        "text": "This view has force: it explains why many gain and why blocking change can protect the wrong things."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 388,
        "end": 506,
        "text": "It does not explain why some places lose twice—first the work, then the young, who leave for cities and do not return."
      },
      {
        "id": "e7",
        "paragraph": "e",
        "start": 507,
        "end": 557,
        "text": "The claim is true in part but misses local weight."
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 32,
        "text": "Yet I must qualify my own claim."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 33,
        "end": 107,
        "text": "Not every loss deserves a rescue, and nostalgia is a poor guide to policy."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 108,
        "end": 220,
        "text": "Sometimes a job is bad—dangerous, dull, or demeaning—and its disappearance may be a release rather than a wound."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 221,
        "end": 252,
        "text": "In that case, closing may help."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 253,
        "end": 390,
        "text": "The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 391,
        "end": 437,
        "text": "The argument must ask that question carefully."
      },
      {
        "id": "f7",
        "paragraph": "f",
        "start": 438,
        "end": 531,
        "text": "Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The two views differ in implication."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 162,
        "text": "If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 163,
        "end": 226,
        "text": "If work is also identity, then a town can lose more than wages."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 227,
        "end": 347,
        "text": "It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 348,
        "end": 401,
        "text": "The economist counts the first and calls it complete."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 402,
        "end": 463,
        "text": "The worker lives the second and is told it cannot be counted."
      },
      {
        "id": "g7",
        "paragraph": "g",
        "start": 464,
        "end": 495,
        "text": "A good reading must count both."
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 37,
        "text": "My conclusion is therefore qualified."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 38,
        "end": 111,
        "text": "I do not oppose change, nor pretend that old jobs can be frozen in place."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 112,
        "end": 185,
        "text": "I oppose cost-blind change that records the gains and forgets the losses."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 186,
        "end": 273,
        "text": "Policy should protect income and dignity together, not one at the expense of the other."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 274,
        "end": 351,
        "text": "It should help people move, but also help places last through the transition."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 352,
        "end": 426,
        "text": "It should treat work as a material fact and a social one at the same time."
      },
      {
        "id": "h7",
        "paragraph": "h",
        "start": 427,
        "end": 445,
        "text": "Change is welcome."
      },
      {
        "id": "h8",
        "paragraph": "h",
        "start": 446,
        "end": 507,
        "text": "Its costs must be named, and named before the damage is done."
      }
    ],
    "reference_candidates": [
      {
        "id": "rc-q-a-9-1",
        "slot": "q-a-9",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "c",
          "text": "It",
          "sentence_id": "c4",
          "start": 210,
          "end": 212
        },
        "difficulty": "A2",
        "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
        "options": [
          {
            "option_id": "A",
            "text": "A job"
          },
          {
            "option_id": "B",
            "text": "skill"
          },
          {
            "option_id": "C",
            "text": "the work"
          },
          {
            "option_id": "D",
            "text": "usefulness"
          }
        ],
        "passage": {
          "title": "Work, Worth, and the Claims of Change",
          "paragraphs": [
            {
              "ref": "a",
              "text": "Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message and calls her mother. This is the everyday face of economic change, often treated as progress that inevitably lifts everyone. I do not. Work is more than income: it gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here."
            },
            {
              "ref": "b",
              "text": "For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half."
            },
            {
              "ref": "c",
              "text": "My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is confirmed by other people who depend on the work being done. <u>It</u> also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, and this loss is real even when the bank balance looks the same."
            },
            {
              "ref": "d",
              "text": "Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle, and gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. The skills remain. They simply have no setting in which to be used. A call center opens with lower pay and watched, timed, scripted work. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"
            },
            {
              "ref": "e",
              "text": "An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force: it explains why many gain and why blocking change can protect the wrong things. It does not explain why some places lose twice—first the work, then the young, who leave for cities and do not return. The claim is true in part but misses local weight."
            },
            {
              "ref": "f",
              "text": "Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad—dangerous, dull, or demeaning—and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."
            },
            {
              "ref": "g",
              "text": "The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading must count both."
            },
            {
              "ref": "h",
              "text": "My conclusion is therefore qualified. I do not oppose change, nor pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done."
            }
          ]
        }
      },
      {
        "id": "rc-q-a-9-2",
        "slot": "q-a-9",
        "reference_type": "nominal",
        "target": {
          "paragraph": "d",
          "text": "The skills",
          "sentence_id": "d7",
          "start": 310,
          "end": 320
        },
        "difficulty": "A2",
        "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
        "options": [
          {
            "option_id": "A",
            "text": "a call center"
          },
          {
            "option_id": "B",
            "text": "some workers"
          },
          {
            "option_id": "C",
            "text": "the factory job"
          },
          {
            "option_id": "D",
            "text": "Work builds skill"
          }
        ],
        "passage": {
          "title": "Work, Worth, and the Claims of Change",
          "paragraphs": [
            {
              "ref": "a",
              "text": "Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message and calls her mother. This is the everyday face of economic change, often treated as progress that inevitably lifts everyone. I do not. Work is more than income: it gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here."
            },
            {
              "ref": "b",
              "text": "For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half."
            },
            {
              "ref": "c",
              "text": "My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is confirmed by other people who depend on the work being done. It also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, and this loss is real even when the bank balance looks the same."
            },
            {
              "ref": "d",
              "text": "Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle, and gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. <u>The skills</u> remain. They simply have no setting in which to be used. A call center opens with lower pay and watched, timed, scripted work. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"
            },
            {
              "ref": "e",
              "text": "An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force: it explains why many gain and why blocking change can protect the wrong things. It does not explain why some places lose twice—first the work, then the young, who leave for cities and do not return. The claim is true in part but misses local weight."
            },
            {
              "ref": "f",
              "text": "Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad—dangerous, dull, or demeaning—and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."
            },
            {
              "ref": "g",
              "text": "The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading must count both."
            },
            {
              "ref": "h",
              "text": "My conclusion is therefore qualified. I do not oppose change, nor pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done."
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

### 2026-12-28 23:14:43 +0330 · reference_review · wire-body

[Event 39](events/000039-20261228-231443+0330-reference_review-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229034430-17f651a3-200f-436b-86ec-0d9a0ec00e0f\",\"object\":\"chat.completion\",\"created\":1798487083,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"passage_version\\\":\\\"7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23\\\",\\\"verdicts\\\":[{\\\"id\\\":\\\"rc-q-a-9-1\\\",\\\"verdict\\\":\\\"unique\\\",\\\"resolved_antecedent\\\":{\\\"paragraph\\\":\\\"c\\\",\\\"text\\\":\\\"A job\\\",\\\"sentence_id\\\":\\\"c3\\\"},\\\"explanation\\\":\\\"In c4, 'It also places that person among others, in a shared schedule and a shared set of names.' The subject pronoun 'It' must refer to something that can act as an agent placing a person among others, i.e. a job/role. The immediately preceding c3 describes 'A job' as teaching a person to be useful; c4 continues the same referent with additive 'also', and 'that person' matches 'a person' in c3. Thus 'A job' is the single defensible antecedent. Ana's mother is contextual, but she is not a job and the clause logic ('places that person among others') fits the job, not the mother. The other candidates name attributes or processes, not an entity doing the placing. Grammatically singular neuter 'It' matches 'A job' (singular). 'the work being done' and 'usefulness' are abstractions that do not naturally 'place that person among others'; 'skill' is part of the list in c2 but does not control c3's 'A job' predication and cannot bear the 'also' relation as an agent here.\\\",\\\"distractors\\\":[{\\\"option_id\\\":\\\"A\\\",\\\"grammatically_compatible\\\":true,\\\"semantically_compatible\\\":true,\\\"contextually_plausible\\\":true,\\\"ruled_out\\\":false,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"This is the resolved antecedent: singular 'A job' in c3, maintained by 'that person' and the additive 'also' in c4. It is not ruled out; it is the correct answer.\\\",\\\"evidence_sentence_ids\\\":[\\\"c3\\\",\\\"c4\\\"]},{\\\"option_id\\\":\\\"B\\\",\\\"grammatically_compatible\\\":false,\\\"semantically_compatible\\\":false,\\\"contextually_plausible\\\":false,\\\"ruled_out\\\":true,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'skill' appears in c2 as part of a coordinated list ('skill, pride, and belonging'). It is not the entity that teaches usefulness (c3: 'A job teaches...') or that places a person among others in a shared schedule (c4). A skill cannot plausibly act as the agent of 'places'.\\\",\\\"evidence_sentence_ids\\\":[\\\"c2\\\",\\\"c3\\\",\\\"c4\\\"]},{\\\"option_id\\\":\\\"C\\\",\\\"grammatically_compatible\\\":false,\\\"semantically_compatible\\\":false,\\\"contextually_plausible\\\":false,\\\"ruled_out\\\":true,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'the work being done' in c3 is the object of other people's dependence ('other people who depend on the work being done'). It is not an antecedent capable of placing a person among others; that role is assigned to 'A job' in c3 and continued in c4.\\\",\\\"evidence_sentence_ids\\\":[\\\"c3\\\",\\\"c4\\\"]},{\\\"option_id\\\":\\\"D\\\",\\\"grammatically_compatible\\\":false,\\\"semantically_compatible\\\":false,\\\"contextually_plausible\\\":false,\\\"ruled_out\\\":true,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'usefulness' in c3 is a quality confirmed by other people. It cannot plausibly serve as the subject of 'places that person among others, in a shared schedule and a shared set of names'. The agent in the discourse is 'A job'.\\\",\\\"evidence_sentence_ids\\\":[\\\"c3\\\",\\\"c4\\\"]}]},{\\\"id\\\":\\\"rc-q-a-9-2\\\",\\\"verdict\\\":\\\"unique\\\",\\\"resolved_antecedent\\\":{\\\"paragraph\\\":\\\"c\\\",\\\"text\\\":\\\"Work builds skill\\\",\\\"sentence_id\\\":\\\"c2\\\"},\\\"explanation\\\":\\\"The nominal target 'The skills' in d7, 'The skills remain.' must refer to skills established earlier. The nearest explicit skill noun phrase is 'skill' inside c2's 'Work builds skill, pride, and belonging.' c4 also mentions 'a shared set of names' and 'schedule', but not skills. In d7 the plural 'The skills' corresponds most plausibly to the skill content built by work (singular collective 'skill' generalized to plural in d7), and d6-d8 make the lack of a setting for those skills the point. The local candidates in d (a call center, some workers, the factory job) are either not skills or not entities that can remain in the required abstract sense. The option 'Work builds skill' is represented by c2 and is the only viable discourse antecedent for 'The skills'.\\\",\\\"distractors\\\":[{\\\"option_id\\\":\\\"A\\\",\\\"grammatically_compatible\\\":false,\\\"semantically_compatible\\\":false,\\\"contextually_plausible\\\":false,\\\"ruled_out\\\":true,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'a call center' is introduced only in d9, after d7, and is an institution, not a skill. It cannot be the antecedent of 'The skills' and is not available at d7 in the discourse order.\\\",\\\"evidence_sentence_ids\\\":[\\\"d7\\\",\\\"d9\\\"]},{\\\"option_id\\\":\\\"B\\\",\\\"grammatically_compatible\\\":false,\\\"semantically_compatible\\\":false,\\\"contextually_plausible\\\":false,\\\"ruled_out\\\":true,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'Some workers' in d5 is a group of people, not a skill, and d6 says others stay and search; 'skills' are attributes they possess, not 'some workers' themselves.\\\",\\\"evidence_sentence_ids\\\":[\\\"d5\\\",\\\"d6\\\",\\\"d7\\\"]},{\\\"option_id\\\":\\\"C\\\",\\\"grammatically_compatible\\\":false,\\\"semantically_compatible\\\":false,\\\"contextually_plausible\\\":false,\\\"ruled_out\\\":true,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'the factory job' in d3-d4 is a job, not a skill. It can give skills, but cannot be the referent of 'The skills' that remain and need a setting to be used.\\\",\\\"evidence_sentence_ids\\\":[\\\"d3\\\",\\\"d4\\\",\\\"d7\\\",\\\"d8\\\"]},{\\\"option_id\\\":\\\"D\\\",\\\"grammatically_compatible\\\":true,\\\"semantically_compatible\\\":true,\\\"contextually_plausible\\\":true,\\\"ruled_out\\\":false,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'Work builds skill' in c2 provides the only explicit skills antecedent. The plural 'The skills' in d7 refers back to that skill base; d8 then states they have no setting in which to be used. This is the resolved antecedent, not ruled out.\\\",\\\"evidence_sentence_ids\\\":[\\\"c2\\\",\\\"d7\\\",\\\"d8\\\"]}]}]}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":5677,\"completion_tokens\":1442,\"total_tokens\":7119,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.001716},\"service_tier\":\"default\"}"
}
```

### 2026-12-28 23:14:43 +0330 · reference_review · wire-response

[Event 40](events/000040-20261228-231443+0330-reference_review-wire-response.json)

```
{"passage_version":"7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23","verdicts":[{"id":"rc-q-a-9-1","verdict":"unique","resolved_antecedent":{"paragraph":"c","text":"A job","sentence_id":"c3"},"explanation":"In c4, 'It also places that person among others, in a shared schedule and a shared set of names.' The subject pronoun 'It' must refer to something that can act as an agent placing a person among others, i.e. a job/role. The immediately preceding c3 describes 'A job' as teaching a person to be useful; c4 continues the same referent with additive 'also', and 'that person' matches 'a person' in c3. Thus 'A job' is the single defensible antecedent. Ana's mother is contextual, but she is not a job and the clause logic ('places that person among others') fits the job, not the mother. The other candidates name attributes or processes, not an entity doing the placing. Grammatically singular neuter 'It' matches 'A job' (singular). 'the work being done' and 'usefulness' are abstractions that do not naturally 'place that person among others'; 'skill' is part of the list in c2 but does not control c3's 'A job' predication and cannot bear the 'also' relation as an agent here.","distractors":[{"option_id":"A","grammatically_compatible":true,"semantically_compatible":true,"contextually_plausible":true,"ruled_out":false,"difficulty_appropriate":true,"explanation":"This is the resolved antecedent: singular 'A job' in c3, maintained by 'that person' and the additive 'also' in c4. It is not ruled out; it is the correct answer.","evidence_sentence_ids":["c3","c4"]},{"option_id":"B","grammatically_compatible":false,"semantically_compatible":false,"contextually_plausible":false,"ruled_out":true,"difficulty_appropriate":true,"explanation":"'skill' appears in c2 as part of a coordinated list ('skill, pride, and belonging'). It is not the entity that teaches usefulness (c3: 'A job teaches...') or that places a person among others in a shared schedule (c4). A skill cannot plausibly act as the agent of 'places'.","evidence_sentence_ids":["c2","c3","c4"]},{"option_id":"C","grammatically_compatible":false,"semantically_compatible":false,"contextually_plausible":false,"ruled_out":true,"difficulty_appropriate":true,"explanation":"'the work being done' in c3 is the object of other people's dependence ('other people who depend on the work being done'). It is not an antecedent capable of placing a person among others; that role is assigned to 'A job' in c3 and continued in c4.","evidence_sentence_ids":["c3","c4"]},{"option_id":"D","grammatically_compatible":false,"semantically_compatible":false,"contextually_plausible":false,"ruled_out":true,"difficulty_appropriate":true,"explanation":"'usefulness' in c3 is a quality confirmed by other people. It cannot plausibly serve as the subject of 'places that person among others, in a shared schedule and a shared set of names'. The agent in the discourse is 'A job'.","evidence_sentence_ids":["c3","c4"]}]},{"id":"rc-q-a-9-2","verdict":"unique","resolved_antecedent":{"paragraph":"c","text":"Work builds skill","sentence_id":"c2"},"explanation":"The nominal target 'The skills' in d7, 'The skills remain.' must refer to skills established earlier. The nearest explicit skill noun phrase is 'skill' inside c2's 'Work builds skill, pride, and belonging.' c4 also mentions 'a shared set of names' and 'schedule', but not skills. In d7 the plural 'The skills' corresponds most plausibly to the skill content built by work (singular collective 'skill' generalized to plural in d7), and d6-d8 make the lack of a setting for those skills the point. The local candidates in d (a call center, some workers, the factory job) are either not skills or not entities that can remain in the required abstract sense. The option 'Work builds skill' is represented by c2 and is the only viable discourse antecedent for 'The skills'.","distractors":[{"option_id":"A","grammatically_compatible":false,"semantically_compatible":false,"contextually_plausible":false,"ruled_out":true,"difficulty_appropriate":true,"explanation":"'a call center' is introduced only in d9, after d7, and is an institution, not a skill. It cannot be the antecedent of 'The skills' and is not available at d7 in the discourse order.","evidence_sentence_ids":["d7","d9"]},{"option_id":"B","grammatically_compatible":false,"semantically_compatible":false,"contextually_plausible":false,"ruled_out":true,"difficulty_appropriate":true,"explanation":"'Some workers' in d5 is a group of people, not a skill, and d6 says others stay and search; 'skills' are attributes they possess, not 'some workers' themselves.","evidence_sentence_ids":["d5","d6","d7"]},{"option_id":"C","grammatically_compatible":false,"semantically_compatible":false,"contextually_plausible":false,"ruled_out":true,"difficulty_appropriate":true,"explanation":"'the factory job' in d3-d4 is a job, not a skill. It can give skills, but cannot be the referent of 'The skills' that remain and need a setting to be used.","evidence_sentence_ids":["d3","d4","d7","d8"]},{"option_id":"D","grammatically_compatible":true,"semantically_compatible":true,"contextually_plausible":true,"ruled_out":false,"difficulty_appropriate":true,"explanation":"'Work builds skill' in c2 provides the only explicit skills antecedent. The plural 'The skills' in d7 refers back to that skill base; d8 then states they have no setting in which to be used. This is the resolved antecedent, not ruled out.","evidence_sentence_ids":["c2","d7","d8"]}]}]}
```

### 2026-12-28 23:14:43 +0330 · reference_review · decoded-response

[Event 42](events/000042-20261228-231443+0330-reference_review-decoded-response.json)

```
{
  "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
  "verdicts": [
    {
      "id": "rc-q-a-9-1",
      "verdict": "unique",
      "resolved_antecedent": {
        "paragraph": "c",
        "text": "A job",
        "sentence_id": "c3"
      },
      "explanation": "In c4, 'It also places that person among others, in a shared schedule and a shared set of names.' The subject pronoun 'It' must refer to something that can act as an agent placing a person among others, i.e. a job/role. The immediately preceding c3 describes 'A job' as teaching a person to be useful; c4 continues the same referent with additive 'also', and 'that person' matches 'a person' in c3. Thus 'A job' is the single defensible antecedent. Ana's mother is contextual, but she is not a job and the clause logic ('places that person among others') fits the job, not the mother. The other candidates name attributes or processes, not an entity doing the placing. Grammatically singular neuter 'It' matches 'A job' (singular). 'the work being done' and 'usefulness' are abstractions that do not naturally 'place that person among others'; 'skill' is part of the list in c2 but does not control c3's 'A job' predication and cannot bear the 'also' relation as an agent here.",
      "distractors": [
        {
          "option_id": "A",
          "grammatically_compatible": true,
          "semantically_compatible": true,
          "contextually_plausible": true,
          "ruled_out": false,
          "difficulty_appropriate": true,
          "explanation": "This is the resolved antecedent: singular 'A job' in c3, maintained by 'that person' and the additive 'also' in c4. It is not ruled out; it is the correct answer.",
          "evidence_sentence_ids": [
            "c3",
            "c4"
          ]
        },
        {
          "option_id": "B",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'skill' appears in c2 as part of a coordinated list ('skill, pride, and belonging'). It is not the entity that teaches usefulness (c3: 'A job teaches...') or that places a person among others in a shared schedule (c4). A skill cannot plausibly act as the agent of 'places'.",
          "evidence_sentence_ids": [
            "c2",
            "c3",
            "c4"
          ]
        },
        {
          "option_id": "C",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'the work being done' in c3 is the object of other people's dependence ('other people who depend on the work being done'). It is not an antecedent capable of placing a person among others; that role is assigned to 'A job' in c3 and continued in c4.",
          "evidence_sentence_ids": [
            "c3",
            "c4"
          ]
        },
        {
          "option_id": "D",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'usefulness' in c3 is a quality confirmed by other people. It cannot plausibly serve as the subject of 'places that person among others, in a shared schedule and a shared set of names'. The agent in the discourse is 'A job'.",
          "evidence_sentence_ids": [
            "c3",
            "c4"
          ]
        }
      ]
    },
    {
      "id": "rc-q-a-9-2",
      "verdict": "unique",
      "resolved_antecedent": {
        "paragraph": "c",
        "text": "Work builds skill",
        "sentence_id": "c2"
      },
      "explanation": "The nominal target 'The skills' in d7, 'The skills remain.' must refer to skills established earlier. The nearest explicit skill noun phrase is 'skill' inside c2's 'Work builds skill, pride, and belonging.' c4 also mentions 'a shared set of names' and 'schedule', but not skills. In d7 the plural 'The skills' corresponds most plausibly to the skill content built by work (singular collective 'skill' generalized to plural in d7), and d6-d8 make the lack of a setting for those skills the point. The local candidates in d (a call center, some workers, the factory job) are either not skills or not entities that can remain in the required abstract sense. The option 'Work builds skill' is represented by c2 and is the only viable discourse antecedent for 'The skills'.",
      "distractors": [
        {
          "option_id": "A",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'a call center' is introduced only in d9, after d7, and is an institution, not a skill. It cannot be the antecedent of 'The skills' and is not available at d7 in the discourse order.",
          "evidence_sentence_ids": [
            "d7",
            "d9"
          ]
        },
        {
          "option_id": "B",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'Some workers' in d5 is a group of people, not a skill, and d6 says others stay and search; 'skills' are attributes they possess, not 'some workers' themselves.",
          "evidence_sentence_ids": [
            "d5",
            "d6",
            "d7"
          ]
        },
        {
          "option_id": "C",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'the factory job' in d3-d4 is a job, not a skill. It can give skills, but cannot be the referent of 'The skills' that remain and need a setting to be used.",
          "evidence_sentence_ids": [
            "d3",
            "d4",
            "d7",
            "d8"
          ]
        },
        {
          "option_id": "D",
          "grammatically_compatible": true,
          "semantically_compatible": true,
          "contextually_plausible": true,
          "ruled_out": false,
          "difficulty_appropriate": true,
          "explanation": "'Work builds skill' in c2 provides the only explicit skills antecedent. The plural 'The skills' in d7 refers back to that skill base; d8 then states they have no setting in which to be used. This is the resolved antecedent, not ruled out.",
          "evidence_sentence_ids": [
            "c2",
            "d7",
            "d8"
          ]
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:14:43 +0330 · reference_review · validated-response

[Event 43](events/000043-20261228-231443+0330-reference_review-validated-response.json)

```
{
  "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
  "verdicts": [
    {
      "id": "rc-q-a-9-1",
      "verdict": "unique",
      "resolved_antecedent": {
        "paragraph": "c",
        "text": "A job",
        "sentence_id": "c3"
      },
      "explanation": "In c4, 'It also places that person among others, in a shared schedule and a shared set of names.' The subject pronoun 'It' must refer to something that can act as an agent placing a person among others, i.e. a job/role. The immediately preceding c3 describes 'A job' as teaching a person to be useful; c4 continues the same referent with additive 'also', and 'that person' matches 'a person' in c3. Thus 'A job' is the single defensible antecedent. Ana's mother is contextual, but she is not a job and the clause logic ('places that person among others') fits the job, not the mother. The other candidates name attributes or processes, not an entity doing the placing. Grammatically singular neuter 'It' matches 'A job' (singular). 'the work being done' and 'usefulness' are abstractions that do not naturally 'place that person among others'; 'skill' is part of the list in c2 but does not control c3's 'A job' predication and cannot bear the 'also' relation as an agent here.",
      "distractors": [
        {
          "option_id": "B",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'skill' appears in c2 as part of a coordinated list ('skill, pride, and belonging'). It is not the entity that teaches usefulness (c3: 'A job teaches...') or that places a person among others in a shared schedule (c4). A skill cannot plausibly act as the agent of 'places'.",
          "evidence_sentence_ids": [
            "c2",
            "c3",
            "c4"
          ]
        },
        {
          "option_id": "C",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'the work being done' in c3 is the object of other people's dependence ('other people who depend on the work being done'). It is not an antecedent capable of placing a person among others; that role is assigned to 'A job' in c3 and continued in c4.",
          "evidence_sentence_ids": [
            "c3",
            "c4"
          ]
        },
        {
          "option_id": "D",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'usefulness' in c3 is a quality confirmed by other people. It cannot plausibly serve as the subject of 'places that person among others, in a shared schedule and a shared set of names'. The agent in the discourse is 'A job'.",
          "evidence_sentence_ids": [
            "c3",
            "c4"
          ]
        }
      ]
    },
    {
      "id": "rc-q-a-9-2",
      "verdict": "unique",
      "resolved_antecedent": {
        "paragraph": "c",
        "text": "Work builds skill",
        "sentence_id": "c2"
      },
      "explanation": "The nominal target 'The skills' in d7, 'The skills remain.' must refer to skills established earlier. The nearest explicit skill noun phrase is 'skill' inside c2's 'Work builds skill, pride, and belonging.' c4 also mentions 'a shared set of names' and 'schedule', but not skills. In d7 the plural 'The skills' corresponds most plausibly to the skill content built by work (singular collective 'skill' generalized to plural in d7), and d6-d8 make the lack of a setting for those skills the point. The local candidates in d (a call center, some workers, the factory job) are either not skills or not entities that can remain in the required abstract sense. The option 'Work builds skill' is represented by c2 and is the only viable discourse antecedent for 'The skills'.",
      "distractors": [
        {
          "option_id": "A",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'a call center' is introduced only in d9, after d7, and is an institution, not a skill. It cannot be the antecedent of 'The skills' and is not available at d7 in the discourse order.",
          "evidence_sentence_ids": [
            "d7",
            "d9"
          ]
        },
        {
          "option_id": "B",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'Some workers' in d5 is a group of people, not a skill, and d6 says others stay and search; 'skills' are attributes they possess, not 'some workers' themselves.",
          "evidence_sentence_ids": [
            "d5",
            "d6",
            "d7"
          ]
        },
        {
          "option_id": "C",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'the factory job' in d3-d4 is a job, not a skill. It can give skills, but cannot be the referent of 'The skills' that remain and need a setting to be used.",
          "evidence_sentence_ids": [
            "d3",
            "d4",
            "d7",
            "d8"
          ]
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:14:43 +0330 · questions · reference-repair-plan

[Event 45](events/000045-20261228-231443+0330-questions-reference-repair-plan.json)

```
{
  "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
  "candidates": {
    "rc-q-a-9-1": {
      "candidate": {
        "id": "rc-q-a-9-1",
        "slot": "q-a-9",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "c",
          "text": "It",
          "sentence_id": "c4",
          "start": 210,
          "end": 212
        },
        "antecedent": {
          "paragraph": "c",
          "text": "A job",
          "sentence_id": "c3"
        },
        "context_sentence_ids": [
          "c2",
          "c3",
          "c4"
        ],
        "grammatical_explanation": "In c4, \"It also places that person among others...\" the subject pronoun is singular and non-human, and its predicate must describe what a job does in addition to \"teaches\" (c3). \"A job\" (c3) is the singular inanimate subject of the immediately preceding clause and supplies the parallel action (also places... alongside teaches...). No intervening plural or competing singular noun (skill, pride, belonging, usefulness, other people) fits a predicate about placing someone among others.",
        "distractors": [
          {
            "text": "skill",
            "initial_plausibility": "c2 lists \"skill, pride, and belonging\" as things work builds, so a reader may carry the nearest of those nouns forward as the referent of \"It.\"",
            "shared_features": "Both are singular and are associated with the same sentence about work; both can be seen as something a job “places” among people.",
            "elimination": "\"Skill\" is not a place, agent, or setting and cannot literally \"place that person among others\"; the coordinated list is plural material, and \"skill\" alone is never the subject of a placing action.",
            "evidence_sentence_ids": [
              "c2",
              "c3",
              "c4"
            ]
          },
          {
            "text": "usefulness",
            "initial_plausibility": "\"Usefulness\" is the immediately preceding noun in c3 and is confirmed by other people, so it is temporally closest and semantically tied to the workplace.",
            "shared_features": "Both are singular abstract/entity nouns in c3-c4 with a workplace role, and both can notionally involve other people.",
            "elimination": "\"Usefulness\" is confirmed by others and cannot \"place that person among others\"; the pronoun's predicate is about social placement, which is the specific action ascribed to the job, not to usefulness.",
            "evidence_sentence_ids": [
              "c3",
              "c4"
            ]
          },
          {
            "text": "the work",
            "initial_plausibility": "c3 ends with \"the work being done,\" a singular noun phrase that could be read as the antecedent of the following \"It.\"",
            "shared_features": "Both are singular noun phrases in adjacent clauses and both are job-related, so either could appear in a place-and-people sentence.",
            "elimination": "\"The work\" is the object inside a dependent clause describing what others depend on, not an entity that places the person into a schedule; only the job, as the subject of c3, performs the placing action.",
            "evidence_sentence_ids": [
              "c3",
              "c4"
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "B"
          ],
          "observed": "'skill' appears in c2 as part of a coordinated list ('skill, pride, and belonging'). It is not the entity that teaches usefulness (c3: 'A job teaches...') or that places a person among others in a shared schedule (c4). A skill cannot plausibly act as the agent of 'places'.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "B"
          ],
          "observed": "'skill' appears in c2 as part of a coordinated list ('skill, pride, and belonging'). It is not the entity that teaches usefulness (c3: 'A job teaches...') or that places a person among others in a shared schedule (c4). A skill cannot plausibly act as the agent of 'places'.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "B"
          ],
          "observed": "'skill' appears in c2 as part of a coordinated list ('skill, pride, and belonging'). It is not the entity that teaches usefulness (c3: 'A job teaches...') or that places a person among others in a shared schedule (c4). A skill cannot plausibly act as the agent of 'places'.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "D"
          ],
          "observed": "'the work being done' in c3 is the object of other people's dependence ('other people who depend on the work being done'). It is not an antecedent capable of placing a person among others; that role is assigned to 'A job' in c3 and continued in c4.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "D"
          ],
          "observed": "'the work being done' in c3 is the object of other people's dependence ('other people who depend on the work being done'). It is not an antecedent capable of placing a person among others; that role is assigned to 'A job' in c3 and continued in c4.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "D"
          ],
          "observed": "'the work being done' in c3 is the object of other people's dependence ('other people who depend on the work being done'). It is not an antecedent capable of placing a person among others; that role is assigned to 'A job' in c3 and continued in c4.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "C"
          ],
          "observed": "'usefulness' in c3 is a quality confirmed by other people. It cannot plausibly serve as the subject of 'places that person among others, in a shared schedule and a shared set of names'. The agent in the discourse is 'A job'.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "C"
          ],
          "observed": "'usefulness' in c3 is a quality confirmed by other people. It cannot plausibly serve as the subject of 'places that person among others, in a shared schedule and a shared set of names'. The agent in the discourse is 'A job'.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "C"
          ],
          "observed": "'usefulness' in c3 is a quality confirmed by other people. It cannot plausibly serve as the subject of 'places that person among others, in a shared schedule and a shared set of names'. The agent in the discourse is 'A job'.",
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
    },
    "rc-q-a-9-2": {
      "candidate": {
        "id": "rc-q-a-9-2",
        "slot": "q-a-9",
        "reference_type": "nominal",
        "target": {
          "paragraph": "d",
          "text": "The skills",
          "sentence_id": "d7",
          "start": 310,
          "end": 320
        },
        "antecedent": {
          "paragraph": "c",
          "text": "Work builds skill",
          "sentence_id": "c2"
        },
        "context_sentence_ids": [
          "c2",
          "c3",
          "d2",
          "d3",
          "d4",
          "d7",
          "d8"
        ],
        "grammatical_explanation": "\"The skills\" in d7 is a definite nominal with a missing plural antecedent: c2 says \"Work builds skill,\" and c3-c4 specify that a job teaches usefulness and places the worker in shared routines. Unlike \"the factory job,\" which is an active agent that pays and organizes, or \"the town,\" which is a place, skills are the worker-held capacities that can survive a plant closing and have \"no setting in which to be used\" (d8). The definite article signals an entity already introduced by the conceptual antecedent in c2.",
        "distractors": [
          {
            "text": "the factory job",
            "initial_plausibility": "d3-d4 describe the factory job as paying well and organizing the week, so a reader may treat the closing plant's job as the subject of d7.",
            "shared_features": "Both are definite noun phrases in the case narrative, and both are things that can be described as remaining after the plant closes.",
            "elimination": "d7 says the skills remain and d8 says they have no setting; a job cannot remain yet lack a setting in which to be used — only concrete capacities can be unused. The job has already ended and cannot be a retained capacity.",
            "evidence_sentence_ids": [
              "d2",
              "d3",
              "d4",
              "d7",
              "d8"
            ]
          },
          {
            "text": "some workers",
            "initial_plausibility": "d5 begins \"Some workers retrain and move,\" and multitudes stand in as the people associated with the surviving capacity.",
            "shared_features": "Both are plural noun phrases connected to the plant closing, and both are plausibly the subject of a sentence about what remains.",
            "elimination": "d6 contrasts \"Others\" who stay, and d7 shifts to what remains of the skill set, not which people remain: workers can drive an hour for interviews, but they are not \"used\" in a setting. The plural people referent does not fit the inanimate passive \"to be used.\"",
            "evidence_sentence_ids": [
              "d5",
              "d6",
              "d7",
              "d8"
            ]
          },
          {
            "text": "a call center",
            "initial_plausibility": "d9 introduces \"A call center\" with \"watched, timed, scripted work,\" which is itself a setting the following sentences discuss.",
            "shared_features": "Both are work-related nouns and d7/d8 speak of a setting for work, so the call center looks like a candidate target.",
            "elimination": "A call center is a place, not something that remains without a setting; d8's relative clause \"no setting in which to be used\" describes what the skills lack, not what the call center is. The call center opens later and supplies a different, lesser setting, not an unused capacity.",
            "evidence_sentence_ids": [
              "d7",
              "d8",
              "d9",
              "d10"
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "D"
          ],
          "observed": "'a call center' is introduced only in d9, after d7, and is an institution, not a skill. It cannot be the antecedent of 'The skills' and is not available at d7 in the discourse order.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "D"
          ],
          "observed": "'a call center' is introduced only in d9, after d7, and is an institution, not a skill. It cannot be the antecedent of 'The skills' and is not available at d7 in the discourse order.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "D"
          ],
          "observed": "'a call center' is introduced only in d9, after d7, and is an institution, not a skill. It cannot be the antecedent of 'The skills' and is not available at d7 in the discourse order.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "C"
          ],
          "observed": "'Some workers' in d5 is a group of people, not a skill, and d6 says others stay and search; 'skills' are attributes they possess, not 'some workers' themselves.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "C"
          ],
          "observed": "'Some workers' in d5 is a group of people, not a skill, and d6 says others stay and search; 'skills' are attributes they possess, not 'some workers' themselves.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "C"
          ],
          "observed": "'Some workers' in d5 is a group of people, not a skill, and d6 says others stay and search; 'skills' are attributes they possess, not 'some workers' themselves.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "B"
          ],
          "observed": "'the factory job' in d3-d4 is a job, not a skill. It can give skills, but cannot be the referent of 'The skills' that remain and need a setting to be used.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "B"
          ],
          "observed": "'the factory job' in d3-d4 is a job, not a skill. It can give skills, but cannot be the referent of 'The skills' that remain and need a setting to be used.",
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
          "entity": "q-a-9",
          "path": [
            "distractors",
            "B"
          ],
          "observed": "'the factory job' in d3-d4 is a job, not a skill. It can give skills, but cannot be the referent of 'The skills' that remain and need a setting to be used.",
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

### 2026-12-28 23:14:44 +0330 · question_feasibility · operation-started

[Event 46](events/000046-20261228-231444+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "25ebc233-00c5-4783-bdda-073ad9ceb32d",
  "operation": "generate",
  "request": {
    "_candidate_id": "25ebc233-00c5-4783-bdda-073ad9ceb32d",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "analytical_essay",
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
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-c"
          },
          {
            "slot": "q-a-5",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-c"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-8",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-9",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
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
            "family": "MATCHING_FEATURES",
            "questions": [
              "q-a-4",
              "q-a-5"
            ]
          },
          {
            "ref": "g-d",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-6",
              "q-a-7"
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
        "title": "Work, Worth, and the Claims of Change",
        "paragraphs": [
          {
            "ref": "a",
            "text": "Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message and calls her mother. This is the everyday face of economic change, often treated as progress that inevitably lifts everyone. I do not. Work is more than income: it gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here."
          },
          {
            "ref": "b",
            "text": "For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half."
          },
          {
            "ref": "c",
            "text": "My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is confirmed by other people who depend on the work being done. It also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, and this loss is real even when the bank balance looks the same."
          },
          {
            "ref": "d",
            "text": "Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle, and gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. The skills remain. They simply have no setting in which to be used. A call center opens with lower pay and watched, timed, scripted work. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"
          },
          {
            "ref": "e",
            "text": "An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force: it explains why many gain and why blocking change can protect the wrong things. It does not explain why some places lose twice—first the work, then the young, who leave for cities and do not return. The claim is true in part but misses local weight."
          },
          {
            "ref": "f",
            "text": "Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad—dangerous, dull, or demeaning—and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."
          },
          {
            "ref": "g",
            "text": "The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading must count both."
          },
          {
            "ref": "h",
            "text": "My conclusion is therefore qualified. I do not oppose change, nor pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done."
          }
        ]
      }
    ],
    "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 16,
        "text": "Factories close."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 17,
        "end": 31,
        "text": "Offices empty."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 32,
        "end": 115,
        "text": "A manager posts the news at noon, and within an hour the parking lot is half empty."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 116,
        "end": 159,
        "text": "Ana reads the message and calls her mother."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 160,
        "end": 263,
        "text": "This is the everyday face of economic change, often treated as progress that inevitably lifts everyone."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 264,
        "end": 273,
        "text": "I do not."
      },
      {
        "id": "a7",
        "paragraph": "a",
        "start": 274,
        "end": 390,
        "text": "Work is more than income: it gives a person a role, a routine, and a reason to be somewhere at eight in the morning."
      },
      {
        "id": "a8",
        "paragraph": "a",
        "start": 391,
        "end": 452,
        "text": "Take away the job, and something less visible disappears too."
      },
      {
        "id": "a9",
        "paragraph": "a",
        "start": 453,
        "end": 488,
        "text": "That view drives the argument here."
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 56,
        "text": "For a century, steady jobs gave millions a firm footing."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 57,
        "end": 156,
        "text": "A single factory could support a whole town: the school, the church, the diner, the hardware store."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 157,
        "end": 202,
        "text": "Then automation and trade shifted the ground."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 203,
        "end": 289,
        "text": "Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 290,
        "end": 373,
        "text": "Some costs fell on workers and towns, which lost wages, population, and confidence."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 374,
        "end": 427,
        "text": "Both stories are true, and neither cancels the other."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 428,
        "end": 508,
        "text": "A fair argument must hold them together rather than choose the comfortable half."
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 48,
        "text": "My first reason is simple but easily overlooked."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 49,
        "end": 89,
        "text": "Work builds skill, pride, and belonging."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 90,
        "end": 209,
        "text": "A job teaches a person how to be useful, and usefulness is confirmed by other people who depend on the work being done."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 210,
        "end": 298,
        "text": "It also places that person among others, in a shared schedule and a shared set of names."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 299,
        "end": 343,
        "text": "When the job goes, those goods often go too."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 344,
        "end": 407,
        "text": "They do not appear in paychecks, and no statistic records them."
      },
      {
        "id": "c7",
        "paragraph": "c",
        "start": 408,
        "end": 495,
        "text": "Yet they shape a life, and this loss is real even when the bank balance looks the same."
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 25,
        "text": "Consider a concrete case."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 26,
        "end": 67,
        "text": "A plant closes in a town built around it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 68,
        "end": 94,
        "text": "The factory job paid well."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 95,
        "end": 204,
        "text": "It also organized the week, from the Monday shift to the Friday whistle, and gave neighbors a shared purpose."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 205,
        "end": 235,
        "text": "Some workers retrain and move."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 236,
        "end": 309,
        "text": "Others stay and search, driving an hour for interviews that lead nowhere."
      },
      {
        "id": "d7",
        "paragraph": "d",
        "start": 310,
        "end": 328,
        "text": "The skills remain."
      },
      {
        "id": "d8",
        "paragraph": "d",
        "start": 329,
        "end": 377,
        "text": "They simply have no setting in which to be used."
      },
      {
        "id": "d9",
        "paragraph": "d",
        "start": 378,
        "end": 447,
        "text": "A call center opens with lower pay and watched, timed, scripted work."
      },
      {
        "id": "d10",
        "paragraph": "d",
        "start": 448,
        "end": 469,
        "text": "That is not the same."
      },
      {
        "id": "d11",
        "paragraph": "d",
        "start": 470,
        "end": 541,
        "text": "Ana learns this when her mother says, “Your father was somebody there.”"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 44,
        "text": "An alternative view deserves a fair hearing."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 45,
        "end": 116,
        "text": "Economists say change creates new roles, and historically it often has."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 117,
        "end": 191,
        "text": "They point to cheaper goods for everyone, which help the poor most of all."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 192,
        "end": 286,
        "text": "They also note that workers can retrain, and many do, finding better-paid work in new sectors."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 287,
        "end": 387,
        "text": "This view has force: it explains why many gain and why blocking change can protect the wrong things."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 388,
        "end": 506,
        "text": "It does not explain why some places lose twice—first the work, then the young, who leave for cities and do not return."
      },
      {
        "id": "e7",
        "paragraph": "e",
        "start": 507,
        "end": 557,
        "text": "The claim is true in part but misses local weight."
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 32,
        "text": "Yet I must qualify my own claim."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 33,
        "end": 107,
        "text": "Not every loss deserves a rescue, and nostalgia is a poor guide to policy."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 108,
        "end": 220,
        "text": "Sometimes a job is bad—dangerous, dull, or demeaning—and its disappearance may be a release rather than a wound."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 221,
        "end": 252,
        "text": "In that case, closing may help."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 253,
        "end": 390,
        "text": "The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 391,
        "end": 437,
        "text": "The argument must ask that question carefully."
      },
      {
        "id": "f7",
        "paragraph": "f",
        "start": 438,
        "end": 531,
        "text": "Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The two views differ in implication."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 162,
        "text": "If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 163,
        "end": 226,
        "text": "If work is also identity, then a town can lose more than wages."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 227,
        "end": 347,
        "text": "It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 348,
        "end": 401,
        "text": "The economist counts the first and calls it complete."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 402,
        "end": 463,
        "text": "The worker lives the second and is told it cannot be counted."
      },
      {
        "id": "g7",
        "paragraph": "g",
        "start": 464,
        "end": 495,
        "text": "A good reading must count both."
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 37,
        "text": "My conclusion is therefore qualified."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 38,
        "end": 111,
        "text": "I do not oppose change, nor pretend that old jobs can be frozen in place."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 112,
        "end": 185,
        "text": "I oppose cost-blind change that records the gains and forgets the losses."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 186,
        "end": 273,
        "text": "Policy should protect income and dignity together, not one at the expense of the other."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 274,
        "end": 351,
        "text": "It should help people move, but also help places last through the transition."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 352,
        "end": 426,
        "text": "It should treat work as a material fact and a social one at the same time."
      },
      {
        "id": "h7",
        "paragraph": "h",
        "start": 427,
        "end": 445,
        "text": "Change is welcome."
      },
      {
        "id": "h8",
        "paragraph": "h",
        "start": 446,
        "end": 507,
        "text": "Its costs must be named, and named before the damage is done."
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
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "max_words": 4,
        "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
        "evidence_scope": "opening",
        "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
      },
      {
        "slot": "q-a-4",
        "family": "MATCHING_FEATURES",
        "competency": "R07",
        "difficulty": "C1",
        "group": "g-c",
        "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
        "evidence_scope": "whole_passage_search",
        "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-5",
        "family": "MATCHING_FEATURES",
        "competency": "R04",
        "difficulty": "C1",
        "group": "g-c",
        "reading_operation": "Derive a warranted implication from textual clues.",
        "evidence_scope": "contextual",
        "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-6",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R08",
        "difficulty": "B2",
        "group": "g-d",
        "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
        "evidence_scope": "contextual",
        "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-7",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R05",
        "difficulty": "B2",
        "group": "g-d",
        "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
        "evidence_scope": "contextual",
        "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-8",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "reading_operation": "Identify the main message or summarize the text as a whole.",
        "evidence_scope": "whole_passage",
        "requirement": "A coherent central message developed across the passage."
      },
      {
        "slot": "q-a-9",
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "A2",
        "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
        "evidence_scope": "target_and_antecedent",
        "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
        "requirement": "A referring expression with one defensible antecedent and three credible, difficulty-appropriate alternatives that passage evidence eliminates. Include a prior antecedent of at most four words and three genuine competing antecedents that the text rules out. Integrate the competing entities or concepts naturally in the discourse."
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
    "pronoun_coordinates": {
      "a4": [
        [
          148,
          151,
          "her"
        ]
      ],
      "a5": [
        [
          160,
          164,
          "This"
        ],
        [
          232,
          236,
          "that"
        ]
      ],
      "a7": [
        [
          300,
          302,
          "it"
        ]
      ],
      "a9": [
        [
          453,
          457,
          "That"
        ]
      ],
      "b4": [
        [
          244,
          247,
          "who"
        ]
      ],
      "b5": [
        [
          328,
          333,
          "which"
        ]
      ],
      "b7": [
        [
          454,
          458,
          "them"
        ]
      ],
      "c3": [
        [
          175,
          178,
          "who"
        ]
      ],
      "c4": [
        [
          210,
          212,
          "It"
        ],
        [
          225,
          229,
          "that"
        ]
      ],
      "c5": [
        [
          318,
          323,
          "those"
        ]
      ],
      "c6": [
        [
          344,
          348,
          "They"
        ],
        [
          402,
          406,
          "them"
        ]
      ],
      "c7": [
        [
          412,
          416,
          "they"
        ],
        [
          435,
          439,
          "this"
        ]
      ],
      "d2": [
        [
          64,
          66,
          "it"
        ]
      ],
      "d4": [
        [
          95,
          97,
          "It"
        ]
      ],
      "d6": [
        [
          291,
          295,
          "that"
        ]
      ],
      "d8": [
        [
          329,
          333,
          "They"
        ],
        [
          360,
          365,
          "which"
        ]
      ],
      "d10": [
        [
          448,
          452,
          "That"
        ]
      ],
      "d11": [
        [
          481,
          485,
          "this"
        ],
        [
          491,
          494,
          "her"
        ]
      ],
      "e2": [
        [
          103,
          105,
          "it"
        ]
      ],
      "e3": [
        [
          117,
          121,
          "They"
        ],
        [
          159,
          164,
          "which"
        ]
      ],
      "e4": [
        [
          192,
          196,
          "They"
        ],
        [
          207,
          211,
          "that"
        ]
      ],
      "e5": [
        [
          287,
          291,
          "This"
        ],
        [
          308,
          310,
          "it"
        ]
      ],
      "e6": [
        [
          388,
          390,
          "It"
        ],
        [
          467,
          470,
          "who"
        ]
      ],
      "f3": [
        [
          165,
          168,
          "its"
        ]
      ],
      "f4": [
        [
          224,
          228,
          "that"
        ]
      ],
      "f5": [
        [
          311,
          313,
          "It"
        ],
        [
          317,
          320,
          "who"
        ],
        [
          340,
          343,
          "who"
        ]
      ],
      "f6": [
        [
          413,
          417,
          "that"
        ]
      ],
      "f7": [
        [
          448,
          450,
          "it"
        ],
        [
          501,
          504,
          "who"
        ]
      ],
      "g4": [
        [
          227,
          229,
          "It"
        ],
        [
          239,
          242,
          "its"
        ],
        [
          274,
          284,
          "themselves"
        ],
        [
          298,
          302,
          "they"
        ]
      ],
      "g5": [
        [
          389,
          391,
          "it"
        ]
      ],
      "g6": [
        [
          442,
          444,
          "it"
        ]
      ],
      "h2": [
        [
          74,
          78,
          "that"
        ]
      ],
      "h3": [
        [
          139,
          143,
          "that"
        ]
      ],
      "h5": [
        [
          274,
          276,
          "It"
        ]
      ],
      "h6": [
        [
          352,
          354,
          "It"
        ]
      ],
      "h8": [
        [
          446,
          449,
          "Its"
        ]
      ]
    },
    "reference_repairs": [
      {
        "candidate": {
          "id": "rc-q-a-9-1",
          "slot": "q-a-9",
          "reference_type": "pronoun",
          "target": {
            "paragraph": "c",
            "text": "It",
            "sentence_id": "c4",
            "start": 210,
            "end": 212
          },
          "antecedent": {
            "paragraph": "c",
            "text": "A job",
            "sentence_id": "c3"
          },
          "context_sentence_ids": [
            "c2",
            "c3",
            "c4"
          ],
          "grammatical_explanation": "In c4, \"It also places that person among others...\" the subject pronoun is singular and non-human, and its predicate must describe what a job does in addition to \"teaches\" (c3). \"A job\" (c3) is the singular inanimate subject of the immediately preceding clause and supplies the parallel action (also places... alongside teaches...). No intervening plural or competing singular noun (skill, pride, belonging, usefulness, other people) fits a predicate about placing someone among others.",
          "distractors": [
            {
              "text": "skill",
              "initial_plausibility": "c2 lists \"skill, pride, and belonging\" as things work builds, so a reader may carry the nearest of those nouns forward as the referent of \"It.\"",
              "shared_features": "Both are singular and are associated with the same sentence about work; both can be seen as something a job “places” among people.",
              "elimination": "\"Skill\" is not a place, agent, or setting and cannot literally \"place that person among others\"; the coordinated list is plural material, and \"skill\" alone is never the subject of a placing action.",
              "evidence_sentence_ids": [
                "c2",
                "c3",
                "c4"
              ]
            },
            {
              "text": "usefulness",
              "initial_plausibility": "\"Usefulness\" is the immediately preceding noun in c3 and is confirmed by other people, so it is temporally closest and semantically tied to the workplace.",
              "shared_features": "Both are singular abstract/entity nouns in c3-c4 with a workplace role, and both can notionally involve other people.",
              "elimination": "\"Usefulness\" is confirmed by others and cannot \"place that person among others\"; the pronoun's predicate is about social placement, which is the specific action ascribed to the job, not to usefulness.",
              "evidence_sentence_ids": [
                "c3",
                "c4"
              ]
            },
            {
              "text": "the work",
              "initial_plausibility": "c3 ends with \"the work being done,\" a singular noun phrase that could be read as the antecedent of the following \"It.\"",
              "shared_features": "Both are singular noun phrases in adjacent clauses and both are job-related, so either could appear in a place-and-people sentence.",
              "elimination": "\"The work\" is the object inside a dependent clause describing what others depend on, not an entity that places the person into a schedule; only the job, as the subject of c3, performs the placing action.",
              "evidence_sentence_ids": [
                "c3",
                "c4"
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "B"
            ],
            "observed": "'skill' appears in c2 as part of a coordinated list ('skill, pride, and belonging'). It is not the entity that teaches usefulness (c3: 'A job teaches...') or that places a person among others in a shared schedule (c4). A skill cannot plausibly act as the agent of 'places'.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "B"
            ],
            "observed": "'skill' appears in c2 as part of a coordinated list ('skill, pride, and belonging'). It is not the entity that teaches usefulness (c3: 'A job teaches...') or that places a person among others in a shared schedule (c4). A skill cannot plausibly act as the agent of 'places'.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "B"
            ],
            "observed": "'skill' appears in c2 as part of a coordinated list ('skill, pride, and belonging'). It is not the entity that teaches usefulness (c3: 'A job teaches...') or that places a person among others in a shared schedule (c4). A skill cannot plausibly act as the agent of 'places'.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "D"
            ],
            "observed": "'the work being done' in c3 is the object of other people's dependence ('other people who depend on the work being done'). It is not an antecedent capable of placing a person among others; that role is assigned to 'A job' in c3 and continued in c4.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "D"
            ],
            "observed": "'the work being done' in c3 is the object of other people's dependence ('other people who depend on the work being done'). It is not an antecedent capable of placing a person among others; that role is assigned to 'A job' in c3 and continued in c4.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "D"
            ],
            "observed": "'the work being done' in c3 is the object of other people's dependence ('other people who depend on the work being done'). It is not an antecedent capable of placing a person among others; that role is assigned to 'A job' in c3 and continued in c4.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "C"
            ],
            "observed": "'usefulness' in c3 is a quality confirmed by other people. It cannot plausibly serve as the subject of 'places that person among others, in a shared schedule and a shared set of names'. The agent in the discourse is 'A job'.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "C"
            ],
            "observed": "'usefulness' in c3 is a quality confirmed by other people. It cannot plausibly serve as the subject of 'places that person among others, in a shared schedule and a shared set of names'. The agent in the discourse is 'A job'.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "C"
            ],
            "observed": "'usefulness' in c3 is a quality confirmed by other people. It cannot plausibly serve as the subject of 'places that person among others, in a shared schedule and a shared set of names'. The agent in the discourse is 'A job'.",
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
      },
      {
        "candidate": {
          "id": "rc-q-a-9-2",
          "slot": "q-a-9",
          "reference_type": "nominal",
          "target": {
            "paragraph": "d",
            "text": "The skills",
            "sentence_id": "d7",
            "start": 310,
            "end": 320
          },
          "antecedent": {
            "paragraph": "c",
            "text": "Work builds skill",
            "sentence_id": "c2"
          },
          "context_sentence_ids": [
            "c2",
            "c3",
            "d2",
            "d3",
            "d4",
            "d7",
            "d8"
          ],
          "grammatical_explanation": "\"The skills\" in d7 is a definite nominal with a missing plural antecedent: c2 says \"Work builds skill,\" and c3-c4 specify that a job teaches usefulness and places the worker in shared routines. Unlike \"the factory job,\" which is an active agent that pays and organizes, or \"the town,\" which is a place, skills are the worker-held capacities that can survive a plant closing and have \"no setting in which to be used\" (d8). The definite article signals an entity already introduced by the conceptual antecedent in c2.",
          "distractors": [
            {
              "text": "the factory job",
              "initial_plausibility": "d3-d4 describe the factory job as paying well and organizing the week, so a reader may treat the closing plant's job as the subject of d7.",
              "shared_features": "Both are definite noun phrases in the case narrative, and both are things that can be described as remaining after the plant closes.",
              "elimination": "d7 says the skills remain and d8 says they have no setting; a job cannot remain yet lack a setting in which to be used — only concrete capacities can be unused. The job has already ended and cannot be a retained capacity.",
              "evidence_sentence_ids": [
                "d2",
                "d3",
                "d4",
                "d7",
                "d8"
              ]
            },
            {
              "text": "some workers",
              "initial_plausibility": "d5 begins \"Some workers retrain and move,\" and multitudes stand in as the people associated with the surviving capacity.",
              "shared_features": "Both are plural noun phrases connected to the plant closing, and both are plausibly the subject of a sentence about what remains.",
              "elimination": "d6 contrasts \"Others\" who stay, and d7 shifts to what remains of the skill set, not which people remain: workers can drive an hour for interviews, but they are not \"used\" in a setting. The plural people referent does not fit the inanimate passive \"to be used.\"",
              "evidence_sentence_ids": [
                "d5",
                "d6",
                "d7",
                "d8"
              ]
            },
            {
              "text": "a call center",
              "initial_plausibility": "d9 introduces \"A call center\" with \"watched, timed, scripted work,\" which is itself a setting the following sentences discuss.",
              "shared_features": "Both are work-related nouns and d7/d8 speak of a setting for work, so the call center looks like a candidate target.",
              "elimination": "A call center is a place, not something that remains without a setting; d8's relative clause \"no setting in which to be used\" describes what the skills lack, not what the call center is. The call center opens later and supplies a different, lesser setting, not an unused capacity.",
              "evidence_sentence_ids": [
                "d7",
                "d8",
                "d9",
                "d10"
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "D"
            ],
            "observed": "'a call center' is introduced only in d9, after d7, and is an institution, not a skill. It cannot be the antecedent of 'The skills' and is not available at d7 in the discourse order.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "D"
            ],
            "observed": "'a call center' is introduced only in d9, after d7, and is an institution, not a skill. It cannot be the antecedent of 'The skills' and is not available at d7 in the discourse order.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "D"
            ],
            "observed": "'a call center' is introduced only in d9, after d7, and is an institution, not a skill. It cannot be the antecedent of 'The skills' and is not available at d7 in the discourse order.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "C"
            ],
            "observed": "'Some workers' in d5 is a group of people, not a skill, and d6 says others stay and search; 'skills' are attributes they possess, not 'some workers' themselves.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "C"
            ],
            "observed": "'Some workers' in d5 is a group of people, not a skill, and d6 says others stay and search; 'skills' are attributes they possess, not 'some workers' themselves.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "C"
            ],
            "observed": "'Some workers' in d5 is a group of people, not a skill, and d6 says others stay and search; 'skills' are attributes they possess, not 'some workers' themselves.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "B"
            ],
            "observed": "'the factory job' in d3-d4 is a job, not a skill. It can give skills, but cannot be the referent of 'The skills' that remain and need a setting to be used.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "B"
            ],
            "observed": "'the factory job' in d3-d4 is a job, not a skill. It can give skills, but cannot be the referent of 'The skills' that remain and need a setting to be used.",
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
            "entity": "q-a-9",
            "path": [
              "distractors",
              "B"
            ],
            "observed": "'the factory job' in d3-d4 is a job, not a skill. It can give skills, but cannot be the referent of 'The skills' that remain and need a setting to be used.",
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

### 2026-12-28 23:14:55 +0330 · question_feasibility · wire-body

[Event 47](events/000047-20261228-231455+0330-question_feasibility-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229034446-e80da25f-1848-46c4-ae7c-cdbce328c254\",\"object\":\"chat.completion\",\"created\":1798487094,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"passage_version\\\":\\\"7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23\\\",\\\"repairs\\\":[{\\\"id\\\":\\\"rc-q-a-9-1\\\",\\\"target\\\":null,\\\"antecedent\\\":null,\\\"context_sentence_ids\\\":null,\\\"distractors\\\":[{\\\"option_id\\\":\\\"B\\\",\\\"distractor\\\":{\\\"text\\\":\\\"pride\\\",\\\"initial_plausibility\\\":\\\"c2 lists “skill, pride, and belonging” as things work builds, so a reader may carry the nearest of those nouns forward as the referent of “It.”\\\",\\\"shared_features\\\":\\\"Both are singular, abstract nouns in c2–c4, and both are goods attributed to work in the same sentence about what a job provides.\\\",\\\"elimination\\\":\\\"“Pride” is a feeling, not an agent that can “place that person among others, in a shared schedule and a shared set of names” (c4); the subject of c3 (“A job”) performs the parallel action of teaching and placing, while pride is one of the things that action produces.\\\",\\\"evidence_sentence_ids\\\":[\\\"c2\\\",\\\"c3\\\",\\\"c4\\\"]}},{\\\"option_id\\\":\\\"C\\\",\\\"distractor\\\":{\\\"text\\\":\\\"a routine\\\",\\\"initial_plausibility\\\":\\\"a7 lists “a role, a routine, and a reason to be somewhere at eight in the morning” as what work gives, so “a routine” is a salient singular noun in the same work-and-dignity discussion.\\\",\\\"shared_features\\\":\\\"Both are singular noun phrases associated with work in the passage, and both can involve schedules and repeated arrangements.\\\",\\\"elimination\\\":\\\"“A routine” is an element of the job, not the entity that “places that person among others” in c4; the pronoun’s predicate describes social placement by the job itself, and a routine cannot perform it.\\\",\\\"evidence_sentence_ids\\\":[\\\"a7\\\",\\\"c3\\\",\\\"c4\\\"]}},{\\\"option_id\\\":\\\"D\\\",\\\"distractor\\\":{\\\"text\\\":\\\"a shared schedule\\\",\\\"initial_plausibility\\\":\\\"c4 mentions “a shared schedule” right after the pronoun’s clause, so a reader may take the nearest singular noun phrase as the referent of “It.”\\\",\\\"shared_features\\\":\\\"Both are singular noun phrases in c4 describing the workplace, and both are tied to the social side of a job.\\\",\\\"elimination\\\":\\\"“A shared schedule” is the setting or result of the placing action, inside a prepositional phrase (“in a shared schedule…”); it cannot be the subject that places the person. Only “A job” (c3) fills the agent role.\\\",\\\"evidence_sentence_ids\\\":[\\\"c3\\\",\\\"c4\\\"]}}]},{\\\"id\\\":\\\"rc-q-a-9-2\\\",\\\"target\\\":null,\\\"antecedent\\\":null,\\\"context_sentence_ids\\\":null,\\\"distractors\\\":[{\\\"option_id\\\":\\\"B\\\",\\\"distractor\\\":{\\\"text\\\":\\\"the plant\\\",\\\"initial_plausibility\\\":\\\"d2 says “A plant closes in a town built around it,” so the plant is the prominent singular entity in the case narrative and could be read as the subject of d7.\\\",\\\"shared_features\\\":\\\"Both are definite noun phrases tied to the local economy, and both are present in the paragraph’s account of what changes after a closing.\\\",\\\"elimination\\\":\\\"The plant is the thing that closes (d2) and cannot “remain” as a capacity that “has no setting in which to be used” (d7–d8); the closing is precisely what removes the skills’ setting.\\\",\\\"evidence_sentence_ids\\\":[\\\"d2\\\",\\\"d7\\\",\\\"d8\\\"]}},{\\\"option_id\\\":\\\"C\\\",\\\"distractor\\\":{\\\"text\\\":\\\"the town\\\",\\\"initial_plausibility\\\":\\\"d2 describes a “town built around it,” and the town is the other central singular entity in the case, so a reader may return to it when reading “The skills remain.”\\\",\\\"shared_features\\\":\\\"Both are definite noun phrases from the case narrative, and both are affected by the factory closing.\\\",\\\"elimination\\\":\\\"The town is a place, not a worker-held capacity; “The skills remain” refers to what workers still possess, while d8’s “no setting in which to be used” describes an absence of suitable work, not the town’s survival.\\\",\\\"evidence_sentence_ids\\\":[\\\"d2\\\",\\\"d7\\\",\\\"d8\\\"]}},{\\\"option_id\\\":\\\"D\\\",\\\"distractor\\\":{\\\"text\\\":\\\"the factory job\\\",\\\"initial_plausibility\\\":\\\"d3–d4 describe the factory job as paying well and organizing the week, making it the most salient singular job-related entity before d7.\\\",\\\"shared_features\\\":\\\"Both are definite noun phrases in the case narrative, and both are things discussed as affected by the closing.\\\",\\\"elimination\\\":\\\"The factory job has already ended in d2 and cannot be the same referent as the skills that “remain” and lack a setting; d7–d8 are about retained capacities, not the closed role.\\\",\\\"evidence_sentence_ids\\\":[\\\"d2\\\",\\\"d3\\\",\\\"d4\\\",\\\"d7\\\",\\\"d8\\\"]}}]}]}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":10927,\"completion_tokens\":1053,\"total_tokens\":11980,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.00227},\"service_tier\":\"default\"}"
}
```

### 2026-12-28 23:14:55 +0330 · question_feasibility · wire-response

[Event 48](events/000048-20261228-231455+0330-question_feasibility-wire-response.json)

```
{"passage_version":"7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23","repairs":[{"id":"rc-q-a-9-1","target":null,"antecedent":null,"context_sentence_ids":null,"distractors":[{"option_id":"B","distractor":{"text":"pride","initial_plausibility":"c2 lists “skill, pride, and belonging” as things work builds, so a reader may carry the nearest of those nouns forward as the referent of “It.”","shared_features":"Both are singular, abstract nouns in c2–c4, and both are goods attributed to work in the same sentence about what a job provides.","elimination":"“Pride” is a feeling, not an agent that can “place that person among others, in a shared schedule and a shared set of names” (c4); the subject of c3 (“A job”) performs the parallel action of teaching and placing, while pride is one of the things that action produces.","evidence_sentence_ids":["c2","c3","c4"]}},{"option_id":"C","distractor":{"text":"a routine","initial_plausibility":"a7 lists “a role, a routine, and a reason to be somewhere at eight in the morning” as what work gives, so “a routine” is a salient singular noun in the same work-and-dignity discussion.","shared_features":"Both are singular noun phrases associated with work in the passage, and both can involve schedules and repeated arrangements.","elimination":"“A routine” is an element of the job, not the entity that “places that person among others” in c4; the pronoun’s predicate describes social placement by the job itself, and a routine cannot perform it.","evidence_sentence_ids":["a7","c3","c4"]}},{"option_id":"D","distractor":{"text":"a shared schedule","initial_plausibility":"c4 mentions “a shared schedule” right after the pronoun’s clause, so a reader may take the nearest singular noun phrase as the referent of “It.”","shared_features":"Both are singular noun phrases in c4 describing the workplace, and both are tied to the social side of a job.","elimination":"“A shared schedule” is the setting or result of the placing action, inside a prepositional phrase (“in a shared schedule…”); it cannot be the subject that places the person. Only “A job” (c3) fills the agent role.","evidence_sentence_ids":["c3","c4"]}}]},{"id":"rc-q-a-9-2","target":null,"antecedent":null,"context_sentence_ids":null,"distractors":[{"option_id":"B","distractor":{"text":"the plant","initial_plausibility":"d2 says “A plant closes in a town built around it,” so the plant is the prominent singular entity in the case narrative and could be read as the subject of d7.","shared_features":"Both are definite noun phrases tied to the local economy, and both are present in the paragraph’s account of what changes after a closing.","elimination":"The plant is the thing that closes (d2) and cannot “remain” as a capacity that “has no setting in which to be used” (d7–d8); the closing is precisely what removes the skills’ setting.","evidence_sentence_ids":["d2","d7","d8"]}},{"option_id":"C","distractor":{"text":"the town","initial_plausibility":"d2 describes a “town built around it,” and the town is the other central singular entity in the case, so a reader may return to it when reading “The skills remain.”","shared_features":"Both are definite noun phrases from the case narrative, and both are affected by the factory closing.","elimination":"The town is a place, not a worker-held capacity; “The skills remain” refers to what workers still possess, while d8’s “no setting in which to be used” describes an absence of suitable work, not the town’s survival.","evidence_sentence_ids":["d2","d7","d8"]}},{"option_id":"D","distractor":{"text":"the factory job","initial_plausibility":"d3–d4 describe the factory job as paying well and organizing the week, making it the most salient singular job-related entity before d7.","shared_features":"Both are definite noun phrases in the case narrative, and both are things discussed as affected by the closing.","elimination":"The factory job has already ended in d2 and cannot be the same referent as the skills that “remain” and lack a setting; d7–d8 are about retained capacities, not the closed role.","evidence_sentence_ids":["d2","d3","d4","d7","d8"]}}]}]}
```

### 2026-12-28 23:14:55 +0330 · question_feasibility · decoded-response

[Event 50](events/000050-20261228-231455+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
  "repairs": [
    {
      "id": "rc-q-a-9-1",
      "target": null,
      "antecedent": null,
      "context_sentence_ids": null,
      "distractors": [
        {
          "option_id": "B",
          "distractor": {
            "text": "pride",
            "initial_plausibility": "c2 lists “skill, pride, and belonging” as things work builds, so a reader may carry the nearest of those nouns forward as the referent of “It.”",
            "shared_features": "Both are singular, abstract nouns in c2–c4, and both are goods attributed to work in the same sentence about what a job provides.",
            "elimination": "“Pride” is a feeling, not an agent that can “place that person among others, in a shared schedule and a shared set of names” (c4); the subject of c3 (“A job”) performs the parallel action of teaching and placing, while pride is one of the things that action produces.",
            "evidence_sentence_ids": [
              "c2",
              "c3",
              "c4"
            ]
          }
        },
        {
          "option_id": "C",
          "distractor": {
            "text": "a routine",
            "initial_plausibility": "a7 lists “a role, a routine, and a reason to be somewhere at eight in the morning” as what work gives, so “a routine” is a salient singular noun in the same work-and-dignity discussion.",
            "shared_features": "Both are singular noun phrases associated with work in the passage, and both can involve schedules and repeated arrangements.",
            "elimination": "“A routine” is an element of the job, not the entity that “places that person among others” in c4; the pronoun’s predicate describes social placement by the job itself, and a routine cannot perform it.",
            "evidence_sentence_ids": [
              "a7",
              "c3",
              "c4"
            ]
          }
        },
        {
          "option_id": "D",
          "distractor": {
            "text": "a shared schedule",
            "initial_plausibility": "c4 mentions “a shared schedule” right after the pronoun’s clause, so a reader may take the nearest singular noun phrase as the referent of “It.”",
            "shared_features": "Both are singular noun phrases in c4 describing the workplace, and both are tied to the social side of a job.",
            "elimination": "“A shared schedule” is the setting or result of the placing action, inside a prepositional phrase (“in a shared schedule…”); it cannot be the subject that places the person. Only “A job” (c3) fills the agent role.",
            "evidence_sentence_ids": [
              "c3",
              "c4"
            ]
          }
        }
      ]
    },
    {
      "id": "rc-q-a-9-2",
      "target": null,
      "antecedent": null,
      "context_sentence_ids": null,
      "distractors": [
        {
          "option_id": "B",
          "distractor": {
            "text": "the plant",
            "initial_plausibility": "d2 says “A plant closes in a town built around it,” so the plant is the prominent singular entity in the case narrative and could be read as the subject of d7.",
            "shared_features": "Both are definite noun phrases tied to the local economy, and both are present in the paragraph’s account of what changes after a closing.",
            "elimination": "The plant is the thing that closes (d2) and cannot “remain” as a capacity that “has no setting in which to be used” (d7–d8); the closing is precisely what removes the skills’ setting.",
            "evidence_sentence_ids": [
              "d2",
              "d7",
              "d8"
            ]
          }
        },
        {
          "option_id": "C",
          "distractor": {
            "text": "the town",
            "initial_plausibility": "d2 describes a “town built around it,” and the town is the other central singular entity in the case, so a reader may return to it when reading “The skills remain.”",
            "shared_features": "Both are definite noun phrases from the case narrative, and both are affected by the factory closing.",
            "elimination": "The town is a place, not a worker-held capacity; “The skills remain” refers to what workers still possess, while d8’s “no setting in which to be used” describes an absence of suitable work, not the town’s survival.",
            "evidence_sentence_ids": [
              "d2",
              "d7",
              "d8"
            ]
          }
        },
        {
          "option_id": "D",
          "distractor": {
            "text": "the factory job",
            "initial_plausibility": "d3–d4 describe the factory job as paying well and organizing the week, making it the most salient singular job-related entity before d7.",
            "shared_features": "Both are definite noun phrases in the case narrative, and both are things discussed as affected by the closing.",
            "elimination": "The factory job has already ended in d2 and cannot be the same referent as the skills that “remain” and lack a setting; d7–d8 are about retained capacities, not the closed role.",
            "evidence_sentence_ids": [
              "d2",
              "d3",
              "d4",
              "d7",
              "d8"
            ]
          }
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:14:55 +0330 · question_feasibility · validated-response

[Event 51](events/000051-20261228-231455+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
  "repairs": [
    {
      "id": "rc-q-a-9-1",
      "target": null,
      "antecedent": null,
      "context_sentence_ids": null,
      "distractors": [
        {
          "option_id": "B",
          "distractor": {
            "text": "pride",
            "initial_plausibility": "c2 lists “skill, pride, and belonging” as things work builds, so a reader may carry the nearest of those nouns forward as the referent of “It.”",
            "shared_features": "Both are singular, abstract nouns in c2–c4, and both are goods attributed to work in the same sentence about what a job provides.",
            "elimination": "“Pride” is a feeling, not an agent that can “place that person among others, in a shared schedule and a shared set of names” (c4); the subject of c3 (“A job”) performs the parallel action of teaching and placing, while pride is one of the things that action produces.",
            "evidence_sentence_ids": [
              "c2",
              "c3",
              "c4"
            ]
          }
        },
        {
          "option_id": "C",
          "distractor": {
            "text": "a routine",
            "initial_plausibility": "a7 lists “a role, a routine, and a reason to be somewhere at eight in the morning” as what work gives, so “a routine” is a salient singular noun in the same work-and-dignity discussion.",
            "shared_features": "Both are singular noun phrases associated with work in the passage, and both can involve schedules and repeated arrangements.",
            "elimination": "“A routine” is an element of the job, not the entity that “places that person among others” in c4; the pronoun’s predicate describes social placement by the job itself, and a routine cannot perform it.",
            "evidence_sentence_ids": [
              "a7",
              "c3",
              "c4"
            ]
          }
        },
        {
          "option_id": "D",
          "distractor": {
            "text": "a shared schedule",
            "initial_plausibility": "c4 mentions “a shared schedule” right after the pronoun’s clause, so a reader may take the nearest singular noun phrase as the referent of “It.”",
            "shared_features": "Both are singular noun phrases in c4 describing the workplace, and both are tied to the social side of a job.",
            "elimination": "“A shared schedule” is the setting or result of the placing action, inside a prepositional phrase (“in a shared schedule…”); it cannot be the subject that places the person. Only “A job” (c3) fills the agent role.",
            "evidence_sentence_ids": [
              "c3",
              "c4"
            ]
          }
        }
      ]
    },
    {
      "id": "rc-q-a-9-2",
      "target": null,
      "antecedent": null,
      "context_sentence_ids": null,
      "distractors": [
        {
          "option_id": "B",
          "distractor": {
            "text": "the plant",
            "initial_plausibility": "d2 says “A plant closes in a town built around it,” so the plant is the prominent singular entity in the case narrative and could be read as the subject of d7.",
            "shared_features": "Both are definite noun phrases tied to the local economy, and both are present in the paragraph’s account of what changes after a closing.",
            "elimination": "The plant is the thing that closes (d2) and cannot “remain” as a capacity that “has no setting in which to be used” (d7–d8); the closing is precisely what removes the skills’ setting.",
            "evidence_sentence_ids": [
              "d2",
              "d7",
              "d8"
            ]
          }
        },
        {
          "option_id": "C",
          "distractor": {
            "text": "the town",
            "initial_plausibility": "d2 describes a “town built around it,” and the town is the other central singular entity in the case, so a reader may return to it when reading “The skills remain.”",
            "shared_features": "Both are definite noun phrases from the case narrative, and both are affected by the factory closing.",
            "elimination": "The town is a place, not a worker-held capacity; “The skills remain” refers to what workers still possess, while d8’s “no setting in which to be used” describes an absence of suitable work, not the town’s survival.",
            "evidence_sentence_ids": [
              "d2",
              "d7",
              "d8"
            ]
          }
        },
        {
          "option_id": "D",
          "distractor": {
            "text": "the factory job",
            "initial_plausibility": "d3–d4 describe the factory job as paying well and organizing the week, making it the most salient singular job-related entity before d7.",
            "shared_features": "Both are definite noun phrases in the case narrative, and both are things discussed as affected by the closing.",
            "elimination": "The factory job has already ended in d2 and cannot be the same referent as the skills that “remain” and lack a setting; d7–d8 are about retained capacities, not the closed role.",
            "evidence_sentence_ids": [
              "d2",
              "d3",
              "d4",
              "d7",
              "d8"
            ]
          }
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:14:55 +0330 · reference_review · operation-started

[Event 53](events/000053-20261228-231455+0330-reference_review-operation-started.json)

```
{
  "module_id": "25ebc233-00c5-4783-bdda-073ad9ceb32d",
  "operation": "generate",
  "request": {
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "analytical_essay",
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
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-c"
          },
          {
            "slot": "q-a-5",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-c"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-8",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-9",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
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
            "family": "MATCHING_FEATURES",
            "questions": [
              "q-a-4",
              "q-a-5"
            ]
          },
          {
            "ref": "g-d",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-6",
              "q-a-7"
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
    "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 16,
        "text": "Factories close."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 17,
        "end": 31,
        "text": "Offices empty."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 32,
        "end": 115,
        "text": "A manager posts the news at noon, and within an hour the parking lot is half empty."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 116,
        "end": 159,
        "text": "Ana reads the message and calls her mother."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 160,
        "end": 263,
        "text": "This is the everyday face of economic change, often treated as progress that inevitably lifts everyone."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 264,
        "end": 273,
        "text": "I do not."
      },
      {
        "id": "a7",
        "paragraph": "a",
        "start": 274,
        "end": 390,
        "text": "Work is more than income: it gives a person a role, a routine, and a reason to be somewhere at eight in the morning."
      },
      {
        "id": "a8",
        "paragraph": "a",
        "start": 391,
        "end": 452,
        "text": "Take away the job, and something less visible disappears too."
      },
      {
        "id": "a9",
        "paragraph": "a",
        "start": 453,
        "end": 488,
        "text": "That view drives the argument here."
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 56,
        "text": "For a century, steady jobs gave millions a firm footing."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 57,
        "end": 156,
        "text": "A single factory could support a whole town: the school, the church, the diner, the hardware store."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 157,
        "end": 202,
        "text": "Then automation and trade shifted the ground."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 203,
        "end": 289,
        "text": "Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 290,
        "end": 373,
        "text": "Some costs fell on workers and towns, which lost wages, population, and confidence."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 374,
        "end": 427,
        "text": "Both stories are true, and neither cancels the other."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 428,
        "end": 508,
        "text": "A fair argument must hold them together rather than choose the comfortable half."
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 48,
        "text": "My first reason is simple but easily overlooked."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 49,
        "end": 89,
        "text": "Work builds skill, pride, and belonging."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 90,
        "end": 209,
        "text": "A job teaches a person how to be useful, and usefulness is confirmed by other people who depend on the work being done."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 210,
        "end": 298,
        "text": "It also places that person among others, in a shared schedule and a shared set of names."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 299,
        "end": 343,
        "text": "When the job goes, those goods often go too."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 344,
        "end": 407,
        "text": "They do not appear in paychecks, and no statistic records them."
      },
      {
        "id": "c7",
        "paragraph": "c",
        "start": 408,
        "end": 495,
        "text": "Yet they shape a life, and this loss is real even when the bank balance looks the same."
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 25,
        "text": "Consider a concrete case."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 26,
        "end": 67,
        "text": "A plant closes in a town built around it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 68,
        "end": 94,
        "text": "The factory job paid well."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 95,
        "end": 204,
        "text": "It also organized the week, from the Monday shift to the Friday whistle, and gave neighbors a shared purpose."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 205,
        "end": 235,
        "text": "Some workers retrain and move."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 236,
        "end": 309,
        "text": "Others stay and search, driving an hour for interviews that lead nowhere."
      },
      {
        "id": "d7",
        "paragraph": "d",
        "start": 310,
        "end": 328,
        "text": "The skills remain."
      },
      {
        "id": "d8",
        "paragraph": "d",
        "start": 329,
        "end": 377,
        "text": "They simply have no setting in which to be used."
      },
      {
        "id": "d9",
        "paragraph": "d",
        "start": 378,
        "end": 447,
        "text": "A call center opens with lower pay and watched, timed, scripted work."
      },
      {
        "id": "d10",
        "paragraph": "d",
        "start": 448,
        "end": 469,
        "text": "That is not the same."
      },
      {
        "id": "d11",
        "paragraph": "d",
        "start": 470,
        "end": 541,
        "text": "Ana learns this when her mother says, “Your father was somebody there.”"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 44,
        "text": "An alternative view deserves a fair hearing."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 45,
        "end": 116,
        "text": "Economists say change creates new roles, and historically it often has."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 117,
        "end": 191,
        "text": "They point to cheaper goods for everyone, which help the poor most of all."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 192,
        "end": 286,
        "text": "They also note that workers can retrain, and many do, finding better-paid work in new sectors."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 287,
        "end": 387,
        "text": "This view has force: it explains why many gain and why blocking change can protect the wrong things."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 388,
        "end": 506,
        "text": "It does not explain why some places lose twice—first the work, then the young, who leave for cities and do not return."
      },
      {
        "id": "e7",
        "paragraph": "e",
        "start": 507,
        "end": 557,
        "text": "The claim is true in part but misses local weight."
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 32,
        "text": "Yet I must qualify my own claim."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 33,
        "end": 107,
        "text": "Not every loss deserves a rescue, and nostalgia is a poor guide to policy."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 108,
        "end": 220,
        "text": "Sometimes a job is bad—dangerous, dull, or demeaning—and its disappearance may be a release rather than a wound."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 221,
        "end": 252,
        "text": "In that case, closing may help."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 253,
        "end": 390,
        "text": "The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 391,
        "end": 437,
        "text": "The argument must ask that question carefully."
      },
      {
        "id": "f7",
        "paragraph": "f",
        "start": 438,
        "end": 531,
        "text": "Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The two views differ in implication."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 162,
        "text": "If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 163,
        "end": 226,
        "text": "If work is also identity, then a town can lose more than wages."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 227,
        "end": 347,
        "text": "It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 348,
        "end": 401,
        "text": "The economist counts the first and calls it complete."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 402,
        "end": 463,
        "text": "The worker lives the second and is told it cannot be counted."
      },
      {
        "id": "g7",
        "paragraph": "g",
        "start": 464,
        "end": 495,
        "text": "A good reading must count both."
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 37,
        "text": "My conclusion is therefore qualified."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 38,
        "end": 111,
        "text": "I do not oppose change, nor pretend that old jobs can be frozen in place."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 112,
        "end": 185,
        "text": "I oppose cost-blind change that records the gains and forgets the losses."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 186,
        "end": 273,
        "text": "Policy should protect income and dignity together, not one at the expense of the other."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 274,
        "end": 351,
        "text": "It should help people move, but also help places last through the transition."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 352,
        "end": 426,
        "text": "It should treat work as a material fact and a social one at the same time."
      },
      {
        "id": "h7",
        "paragraph": "h",
        "start": 427,
        "end": 445,
        "text": "Change is welcome."
      },
      {
        "id": "h8",
        "paragraph": "h",
        "start": 446,
        "end": 507,
        "text": "Its costs must be named, and named before the damage is done."
      }
    ],
    "reference_candidates": [
      {
        "id": "rc-q-a-9-1",
        "slot": "q-a-9",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "c",
          "text": "It",
          "sentence_id": "c4",
          "start": 210,
          "end": 212
        },
        "difficulty": "A2",
        "distractor_expectation": "Simple, understandable alternatives with clear contextual elimination.",
        "options": [
          {
            "option_id": "A",
            "text": "A job"
          },
          {
            "option_id": "B",
            "text": "a routine"
          },
          {
            "option_id": "C",
            "text": "a shared schedule"
          },
          {
            "option_id": "D",
            "text": "pride"
          }
        ],
        "passage": {
          "title": "Work, Worth, and the Claims of Change",
          "paragraphs": [
            {
              "ref": "a",
              "text": "Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message and calls her mother. This is the everyday face of economic change, often treated as progress that inevitably lifts everyone. I do not. Work is more than income: it gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here."
            },
            {
              "ref": "b",
              "text": "For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half."
            },
            {
              "ref": "c",
              "text": "My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is confirmed by other people who depend on the work being done. <u>It</u> also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, and this loss is real even when the bank balance looks the same."
            },
            {
              "ref": "d",
              "text": "Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle, and gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. The skills remain. They simply have no setting in which to be used. A call center opens with lower pay and watched, timed, scripted work. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”"
            },
            {
              "ref": "e",
              "text": "An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force: it explains why many gain and why blocking change can protect the wrong things. It does not explain why some places lose twice—first the work, then the young, who leave for cities and do not return. The claim is true in part but misses local weight."
            },
            {
              "ref": "f",
              "text": "Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad—dangerous, dull, or demeaning—and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded."
            },
            {
              "ref": "g",
              "text": "The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading must count both."
            },
            {
              "ref": "h",
              "text": "My conclusion is therefore qualified. I do not oppose change, nor pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done."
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

### 2026-12-28 23:15:04 +0330 · reference_review · wire-body

[Event 54](events/000054-20261228-231504+0330-reference_review-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229034457-e335830b-1131-41f1-b685-88703df63e1e\",\"object\":\"chat.completion\",\"created\":1798487104,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"passage_version\\\":\\\"7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23\\\",\\\"verdicts\\\":[{\\\"id\\\":\\\"rc-q-a-9-1\\\",\\\"verdict\\\":\\\"unique\\\",\\\"resolved_antecedent\\\":{\\\"paragraph\\\":\\\"c\\\",\\\"text\\\":\\\"A job\\\",\\\"sentence_id\\\":\\\"c3\\\"},\\\"explanation\\\":\\\"The pronoun 'It' in c4 is the subject of 'also places', coordinating with the immediately preceding sentence's action description. In c3, 'A job teaches a person how to be useful' introduces a singular job as the agent; c4 continues that same job's effects: 'It also places that person among others'. The postverbal object 'that person' in c4 directly resumes 'a person' from c3, confirming that 'It' refers to 'A job' — the entity that plays the identifying role. Number (singular), clause role (agent subject), and discourse continuation ('also') all converge on one referent. 'Work' in c2 is a broader mass noun and not the local topic of the adjacent clause pair.\\\",\\\"distractors\\\":[{\\\"option_id\\\":\\\"A\\\",\\\"grammatically_compatible\\\":true,\\\"semantically_compatible\\\":true,\\\"contextually_plausible\\\":true,\\\"ruled_out\\\":false,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'A job' is singular and agentive; c3–c4 share the frame 'a job teaches/places a person'. This is the single defensible antecedent, so it is not ruled out. At A2, the immediate same-entity continuation makes this clearly identifiable.\\\",\\\"evidence_sentence_ids\\\":[\\\"c3\\\",\\\"c4\\\"]},{\\\"option_id\\\":\\\"B\\\",\\\"grammatically_compatible\\\":true,\\\"semantically_compatible\\\":false,\\\"contextually_plausible\\\":false,\\\"ruled_out\\\":true,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'A routine' appears in a1 as one thing work gives a person, but here it would place 'that person among others in a shared schedule' — a routine does not place people socially, and 'that person' would lack a matching antecedent. The action verb 'places' requires the agentive job, not an abstract by-product.\\\",\\\"evidence_sentence_ids\\\":[\\\"a1\\\",\\\"c3\\\",\\\"c4\\\"]},{\\\"option_id\\\":\\\"C\\\",\\\"grammatically_compatible\\\":false,\\\"semantically_compatible\\\":false,\\\"contextually_plausible\\\":false,\\\"ruled_out\\\":true,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'A shared schedule' is part of the prepositional phrase 'in a shared schedule and a shared set of names', i.e., the setting into which the person is placed, not the placing agent. As a plural-like coordinated phrase and an adjunct, it cannot serve as singular subject 'It' performing 'places'.\\\",\\\"evidence_sentence_ids\\\":[\\\"c4\\\"]},{\\\"option_id\\\":\\\"D\\\",\\\"grammatically_compatible\\\":false,\\\"semantically_compatible\\\":false,\\\"contextually_plausible\\\":false,\\\"ruled_out\\\":true,\\\"difficulty_appropriate\\\":true,\\\"explanation\\\":\\\"'Pride' is a singular abstract noun in c2, but it is not the local topic of c3–c4 and cannot itself 'place that person among others'. A quality built by work does not act as the agent of placement; the clause structure demands the job.\\\",\\\"evidence_sentence_ids\\\":[\\\"c2\\\",\\\"c3\\\",\\\"c4\\\"]}]}]}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":4603,\"completion_tokens\":731,\"total_tokens\":5334,\"prompt_tokens_details\":{\"cached_tokens\":2048,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.000852},\"service_tier\":\"default\"}"
}
```

### 2026-12-28 23:15:04 +0330 · reference_review · wire-response

[Event 55](events/000055-20261228-231504+0330-reference_review-wire-response.json)

```
{"passage_version":"7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23","verdicts":[{"id":"rc-q-a-9-1","verdict":"unique","resolved_antecedent":{"paragraph":"c","text":"A job","sentence_id":"c3"},"explanation":"The pronoun 'It' in c4 is the subject of 'also places', coordinating with the immediately preceding sentence's action description. In c3, 'A job teaches a person how to be useful' introduces a singular job as the agent; c4 continues that same job's effects: 'It also places that person among others'. The postverbal object 'that person' in c4 directly resumes 'a person' from c3, confirming that 'It' refers to 'A job' — the entity that plays the identifying role. Number (singular), clause role (agent subject), and discourse continuation ('also') all converge on one referent. 'Work' in c2 is a broader mass noun and not the local topic of the adjacent clause pair.","distractors":[{"option_id":"A","grammatically_compatible":true,"semantically_compatible":true,"contextually_plausible":true,"ruled_out":false,"difficulty_appropriate":true,"explanation":"'A job' is singular and agentive; c3–c4 share the frame 'a job teaches/places a person'. This is the single defensible antecedent, so it is not ruled out. At A2, the immediate same-entity continuation makes this clearly identifiable.","evidence_sentence_ids":["c3","c4"]},{"option_id":"B","grammatically_compatible":true,"semantically_compatible":false,"contextually_plausible":false,"ruled_out":true,"difficulty_appropriate":true,"explanation":"'A routine' appears in a1 as one thing work gives a person, but here it would place 'that person among others in a shared schedule' — a routine does not place people socially, and 'that person' would lack a matching antecedent. The action verb 'places' requires the agentive job, not an abstract by-product.","evidence_sentence_ids":["a1","c3","c4"]},{"option_id":"C","grammatically_compatible":false,"semantically_compatible":false,"contextually_plausible":false,"ruled_out":true,"difficulty_appropriate":true,"explanation":"'A shared schedule' is part of the prepositional phrase 'in a shared schedule and a shared set of names', i.e., the setting into which the person is placed, not the placing agent. As a plural-like coordinated phrase and an adjunct, it cannot serve as singular subject 'It' performing 'places'.","evidence_sentence_ids":["c4"]},{"option_id":"D","grammatically_compatible":false,"semantically_compatible":false,"contextually_plausible":false,"ruled_out":true,"difficulty_appropriate":true,"explanation":"'Pride' is a singular abstract noun in c2, but it is not the local topic of c3–c4 and cannot itself 'place that person among others'. A quality built by work does not act as the agent of placement; the clause structure demands the job.","evidence_sentence_ids":["c2","c3","c4"]}]}]}
```

### 2026-12-28 23:15:04 +0330 · reference_review · decoded-response

[Event 57](events/000057-20261228-231504+0330-reference_review-decoded-response.json)

```
{
  "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
  "verdicts": [
    {
      "id": "rc-q-a-9-1",
      "verdict": "unique",
      "resolved_antecedent": {
        "paragraph": "c",
        "text": "A job",
        "sentence_id": "c3"
      },
      "explanation": "The pronoun 'It' in c4 is the subject of 'also places', coordinating with the immediately preceding sentence's action description. In c3, 'A job teaches a person how to be useful' introduces a singular job as the agent; c4 continues that same job's effects: 'It also places that person among others'. The postverbal object 'that person' in c4 directly resumes 'a person' from c3, confirming that 'It' refers to 'A job' — the entity that plays the identifying role. Number (singular), clause role (agent subject), and discourse continuation ('also') all converge on one referent. 'Work' in c2 is a broader mass noun and not the local topic of the adjacent clause pair.",
      "distractors": [
        {
          "option_id": "A",
          "grammatically_compatible": true,
          "semantically_compatible": true,
          "contextually_plausible": true,
          "ruled_out": false,
          "difficulty_appropriate": true,
          "explanation": "'A job' is singular and agentive; c3–c4 share the frame 'a job teaches/places a person'. This is the single defensible antecedent, so it is not ruled out. At A2, the immediate same-entity continuation makes this clearly identifiable.",
          "evidence_sentence_ids": [
            "c3",
            "c4"
          ]
        },
        {
          "option_id": "B",
          "grammatically_compatible": true,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'A routine' appears in a1 as one thing work gives a person, but here it would place 'that person among others in a shared schedule' — a routine does not place people socially, and 'that person' would lack a matching antecedent. The action verb 'places' requires the agentive job, not an abstract by-product.",
          "evidence_sentence_ids": [
            "a1",
            "c3",
            "c4"
          ]
        },
        {
          "option_id": "C",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'A shared schedule' is part of the prepositional phrase 'in a shared schedule and a shared set of names', i.e., the setting into which the person is placed, not the placing agent. As a plural-like coordinated phrase and an adjunct, it cannot serve as singular subject 'It' performing 'places'.",
          "evidence_sentence_ids": [
            "c4"
          ]
        },
        {
          "option_id": "D",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'Pride' is a singular abstract noun in c2, but it is not the local topic of c3–c4 and cannot itself 'place that person among others'. A quality built by work does not act as the agent of placement; the clause structure demands the job.",
          "evidence_sentence_ids": [
            "c2",
            "c3",
            "c4"
          ]
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:15:04 +0330 · reference_review · validated-response

[Event 58](events/000058-20261228-231504+0330-reference_review-validated-response.json)

```
{
  "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
  "verdicts": [
    {
      "id": "rc-q-a-9-1",
      "verdict": "unique",
      "resolved_antecedent": {
        "paragraph": "c",
        "text": "A job",
        "sentence_id": "c3"
      },
      "explanation": "The pronoun 'It' in c4 is the subject of 'also places', coordinating with the immediately preceding sentence's action description. In c3, 'A job teaches a person how to be useful' introduces a singular job as the agent; c4 continues that same job's effects: 'It also places that person among others'. The postverbal object 'that person' in c4 directly resumes 'a person' from c3, confirming that 'It' refers to 'A job' — the entity that plays the identifying role. Number (singular), clause role (agent subject), and discourse continuation ('also') all converge on one referent. 'Work' in c2 is a broader mass noun and not the local topic of the adjacent clause pair.",
      "distractors": [
        {
          "option_id": "B",
          "grammatically_compatible": true,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'A routine' appears in a1 as one thing work gives a person, but here it would place 'that person among others in a shared schedule' — a routine does not place people socially, and 'that person' would lack a matching antecedent. The action verb 'places' requires the agentive job, not an abstract by-product.",
          "evidence_sentence_ids": [
            "a1",
            "c3",
            "c4"
          ]
        },
        {
          "option_id": "C",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'A shared schedule' is part of the prepositional phrase 'in a shared schedule and a shared set of names', i.e., the setting into which the person is placed, not the placing agent. As a plural-like coordinated phrase and an adjunct, it cannot serve as singular subject 'It' performing 'places'.",
          "evidence_sentence_ids": [
            "c4"
          ]
        },
        {
          "option_id": "D",
          "grammatically_compatible": false,
          "semantically_compatible": false,
          "contextually_plausible": false,
          "ruled_out": true,
          "difficulty_appropriate": true,
          "explanation": "'Pride' is a singular abstract noun in c2, but it is not the local topic of c3–c4 and cannot itself 'place that person among others'. A quality built by work does not act as the agent of placement; the clause structure demands the job.",
          "evidence_sentence_ids": [
            "c2",
            "c3",
            "c4"
          ]
        }
      ]
    }
  ]
}
```

### 2026-12-28 23:15:05 +0330 · questions · reference-repair-verdict

[Event 60](events/000060-20261228-231505+0330-questions-reference-repair-verdict.json)

```
{
  "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
  "approved": [],
  "rejected": {
    "rc-q-a-9-2": [
      "Defect(stage='question_feasibility', code='distractor_missing_from_passage', entity='q-a-9', path=('distractors', 'B'), observed=None, category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='question_feasibility', code='distractor_missing_from_passage', entity='q-a-9', path=('distractors', 'C'), observed=None, category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)"
    ],
    "rc-q-a-9-1": [
      "Defect(stage='reference_review', code='semantic_distractor_mismatch', entity='q-a-9', path=('distractors', 'C'), observed=\"'A routine' appears in a1 as one thing work gives a person, but here it would place 'that person among others in a shared schedule' — a routine does not place people socially, and 'that person' would lack a matching antecedent. The action verb 'places' requires the agentive job, not an abstract by-product.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='reference_review', code='implausible_distractor', entity='q-a-9', path=('distractors', 'C'), observed=\"'A routine' appears in a1 as one thing work gives a person, but here it would place 'that person among others in a shared schedule' — a routine does not place people socially, and 'that person' would lack a matching antecedent. The action verb 'places' requires the agentive job, not an abstract by-product.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='reference_review', code='grammatical_distractor_mismatch', entity='q-a-9', path=('distractors', 'D'), observed=\"'A shared schedule' is part of the prepositional phrase 'in a shared schedule and a shared set of names', i.e., the setting into which the person is placed, not the placing agent. As a plural-like coordinated phrase and an adjunct, it cannot serve as singular subject 'It' performing 'places'.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='reference_review', code='semantic_distractor_mismatch', entity='q-a-9', path=('distractors', 'D'), observed=\"'A shared schedule' is part of the prepositional phrase 'in a shared schedule and a shared set of names', i.e., the setting into which the person is placed, not the placing agent. As a plural-like coordinated phrase and an adjunct, it cannot serve as singular subject 'It' performing 'places'.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='reference_review', code='implausible_distractor', entity='q-a-9', path=('distractors', 'D'), observed=\"'A shared schedule' is part of the prepositional phrase 'in a shared schedule and a shared set of names', i.e., the setting into which the person is placed, not the placing agent. As a plural-like coordinated phrase and an adjunct, it cannot serve as singular subject 'It' performing 'places'.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='reference_review', code='grammatical_distractor_mismatch', entity='q-a-9', path=('distractors', 'B'), observed=\"'Pride' is a singular abstract noun in c2, but it is not the local topic of c3–c4 and cannot itself 'place that person among others'. A quality built by work does not act as the agent of placement; the clause structure demands the job.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='reference_review', code='semantic_distractor_mismatch', entity='q-a-9', path=('distractors', 'B'), observed=\"'Pride' is a singular abstract noun in c2, but it is not the local topic of c3–c4 and cannot itself 'place that person among others'. A quality built by work does not act as the agent of placement; the clause structure demands the job.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='reference_review', code='implausible_distractor', entity='q-a-9', path=('distractors', 'B'), observed=\"'Pride' is a singular abstract noun in c2, but it is not the local topic of c3–c4 and cannot itself 'place that person among others'. A quality built by work does not act as the agent of placement; the clause structure demands the job.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)"
    ]
  }
}
```

### 2026-12-28 23:15:05 +0330 · questions · preflight-verdict

[Event 61](events/000061-20261228-231505+0330-questions-preflight-verdict.json)

```
{
  "passage_version": "7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23",
  "slots": [
    {
      "slot": "q-a-1",
      "feasible": true,
      "evidence_sentence_ids": [
        "a6",
        "a7",
        "a8"
      ],
      "rationale": "The phrase \"happy\" is literal, but the C2 reading demands resolving \"progress that inevitably lifts everyone\" in a5 against a6 \"I do not.\" and the concrete \"role, a routine, and a reason to be somewhere at eight\" gloss in a7, plus the \"something less visible\" clue in a8. The intended sense of a phrase such as \"lifts\" (a5) or \"less visible\" (a8) is recoverable only by integrating the concession in a5 with the correction in a6/a7/a8. High lexical inference required, distinct from C1 vocabulary work.",
      "repair": null
    },
    {
      "slot": "q-a-2",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1",
        "a2"
      ],
      "rationale": "a1 \"Factories close.\" and a2 \"Offices empty.\" are two distinct, explicitly stated, opening facts, each expressible in two words (\"Factories close\"; \"Offices empty\"), cleanly distinguished by subject and verb. Both are within the four-word limit and can be answered by direct location.",
      "repair": null
    },
    {
      "slot": "q-a-3",
      "feasible": true,
      "evidence_sentence_ids": [
        "a3",
        "a4"
      ],
      "rationale": "a3 states that the manager posts the news at noon and within an hour the parking lot is half empty; a4 states that Ana reads the message and calls her mother. These are distinct, explicit facts with clear subjects (the manager; Ana) and concrete outcomes, each reducible to a contiguous extract of four words or fewer, e.g., \"posts the news at noon\" and \"calls her mother.\"",
      "repair": null
    },
    {
      "slot": "q-a-4",
      "feasible": true,
      "evidence_sentence_ids": [
        "a5",
        "a6",
        "b6",
        "b7",
        "e1",
        "e4",
        "e5",
        "e6",
        "e7",
        "g1",
        "g2",
        "g3",
        "h1",
        "h2",
        "h3",
        "h4"
      ],
      "rationale": "The essay constructs at least three distinguishable stances: the complacent view in a5 (change as inevitable universal progress), the author's own qualified position in a6/b7/e7/g3/h2-h4 (both income and identity count, costs must be named), and the economists' view in e1-e5 (change creates new roles, cheaper goods, retraining, blocking change protects the wrong things). Each is developed with textual evidence and mutually distinguishable, so a matching-features question can separate authorial intent from rival views.",
      "repair": null
    },
    {
      "slot": "q-a-5",
      "feasible": true,
      "evidence_sentence_ids": [
        "a7",
        "a8",
        "c3",
        "c4",
        "c5",
        "c6",
        "c7",
        "d7",
        "d8",
        "d9",
        "d10",
        "g3",
        "g4",
        "g5",
        "g6",
        "g7"
      ],
      "rationale": "Two sets of complementary clues jointly warrant the unstated conclusion that retraining cannot restore what the old job provided: c5-c7 note invisible goods and unrecovered losses when the job goes; d7-d10 show skills surviving without a setting, then contrast the call center; g3-g7 state that identity loss is real but uncounted. Together these imply a conclusion the passage never states in one sentence, and the people/categories (workers, economists, the author; income loss vs identity loss) are distinguishable.",
      "repair": null
    },
    {
      "slot": "q-a-6",
      "feasible": true,
      "evidence_sentence_ids": [
        "c1",
        "c2",
        "c3",
        "c4",
        "c5",
        "e2",
        "e3",
        "e4",
        "e5",
        "f3",
        "f4",
        "f5",
        "f6"
      ],
      "rationale": "The passage contains multiple identifiable claim-plus-reason/evidence structures: c1-c2 claim work builds skill, pride and belonging, with c3-c4 supplying evidence (usefulness confirmed by dependents; shared schedule and names); e2 claims new roles are created, with e3-e4 evidence (cheaper goods; retraining); f3-f4 claim some job losses are a release rather than a wound, with f5-f6 reframing the operative question. Each supports distinct, defensible sentence-ending completions.",
      "repair": null
    },
    {
      "slot": "q-a-7",
      "feasible": true,
      "evidence_sentence_ids": [
        "b3",
        "b4",
        "b5",
        "b6",
        "b7",
        "f1",
        "f2",
        "f3",
        "f5",
        "f6",
        "g1",
        "g2",
        "g3",
        "g7",
        "h1",
        "h2",
        "h3",
        "h8"
      ],
      "rationale": "The discourse moves through identifiable functions and relationships: b6-b7 hold both stories together; f1-f7 qualify the author's own claim and reframe the question; g1-g3 sharpen the contrast between income-only and identity views; h1-h8 conclude and qualify the thesis. Each relation (contrast, qualification, progression, conclusion) yields a distinct defensible completion, and the sequence is unambiguous from paragraph order.",
      "repair": null
    },
    {
      "slot": "q-a-8",
      "feasible": true,
      "evidence_sentence_ids": [
        "a5",
        "a6",
        "a7",
        "a8",
        "b6",
        "b7",
        "c5",
        "c6",
        "c7",
        "g3",
        "g4",
        "g7",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "h8"
      ],
      "rationale": "A coherent central message runs across the whole text: economic change produces real gains, but its costs include non-monetary and social losses, so a fair argument and policy must protect both income and dignity and name the costs. The opening a5-a8, the both-stories-true line b6-b7, the invisible-goods claim c5-c7, the identity reading g3-g4/g7, and the conclusion h1-h6/h8 all converge on this message, so a B1 main-message item is supported.",
      "repair": null
    },
    {
      "slot": "q-a-9",
      "feasible": true,
      "evidence_sentence_ids": [
        "d2",
        "d3",
        "d4",
        "d7",
        "d8",
        "c5",
        "c6",
        "c7"
      ],
      "rationale": "Several referring expressions have one defensible antecedent and credible alternatives. The nominal reference \"The skills\" in d7 is uniquely bound to the worker skills implied through d2-d4 and foregrounded in c2-c4; the pronoun \"It\" in c4 (offset 210) refers to \"A job\" in c3; and \"those goods\" in c5 refers to skill, pride and belonging in c2/c3. Each has at least three textually eliminable competitors (the plant/factory, the town, the call center, the schedule, wages). A2-level pronoun resolution is available with clear contextual elimination.",
      "repair": null
    },
    {
      "slot": "q-a-10",
      "feasible": true,
      "evidence_sentence_ids": [
        "a5",
        "a6",
        "b6",
        "b7",
        "d2",
        "d3",
        "d4",
        "d7",
        "d8",
        "d9",
        "e2",
        "e3",
        "e4",
        "e5",
        "e6",
        "e7",
        "g2",
        "g3",
        "g4",
        "g5",
        "g6",
        "g7",
        "h3",
        "h4",
        "h6",
        "h8"
      ],
      "rationale": "Integration is required across separated parts: a5-a6 (progress claim vs rejection), d2-d10 (the plant closes, skills survive without a setting, the call center differs), e2-e7 (economists' gains-and-retraining case and its admitted gap on places losing twice), g2-g7 (income-only versus identity readings), and h3-h8 (cost-blind change versus protecting income and dignity; naming costs before damage). Combining these lets a reader conclude that the retraining case and the identity case are not rivals but jointly true, and that the correct remedy is dual accounting, an interpretation no single paragraph states alone.",
      "repair": null
    }
  ],
  "approved": [],
  "rejected": {
    "rc-q-a-9-2": [
      "Defect(stage='question_feasibility', code='distractor_missing_from_passage', entity='q-a-9', path=('distractors', 'B'), observed=None, category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='question_feasibility', code='distractor_missing_from_passage', entity='q-a-9', path=('distractors', 'C'), observed=None, category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)"
    ],
    "rc-q-a-9-1": [
      "Defect(stage='reference_review', code='semantic_distractor_mismatch', entity='q-a-9', path=('distractors', 'C'), observed=\"'A routine' appears in a1 as one thing work gives a person, but here it would place 'that person among others in a shared schedule' — a routine does not place people socially, and 'that person' would lack a matching antecedent. The action verb 'places' requires the agentive job, not an abstract by-product.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='reference_review', code='implausible_distractor', entity='q-a-9', path=('distractors', 'C'), observed=\"'A routine' appears in a1 as one thing work gives a person, but here it would place 'that person among others in a shared schedule' — a routine does not place people socially, and 'that person' would lack a matching antecedent. The action verb 'places' requires the agentive job, not an abstract by-product.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='reference_review', code='grammatical_distractor_mismatch', entity='q-a-9', path=('distractors', 'D'), observed=\"'A shared schedule' is part of the prepositional phrase 'in a shared schedule and a shared set of names', i.e., the setting into which the person is placed, not the placing agent. As a plural-like coordinated phrase and an adjunct, it cannot serve as singular subject 'It' performing 'places'.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='reference_review', code='semantic_distractor_mismatch', entity='q-a-9', path=('distractors', 'D'), observed=\"'A shared schedule' is part of the prepositional phrase 'in a shared schedule and a shared set of names', i.e., the setting into which the person is placed, not the placing agent. As a plural-like coordinated phrase and an adjunct, it cannot serve as singular subject 'It' performing 'places'.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='reference_review', code='implausible_distractor', entity='q-a-9', path=('distractors', 'D'), observed=\"'A shared schedule' is part of the prepositional phrase 'in a shared schedule and a shared set of names', i.e., the setting into which the person is placed, not the placing agent. As a plural-like coordinated phrase and an adjunct, it cannot serve as singular subject 'It' performing 'places'.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='reference_review', code='grammatical_distractor_mismatch', entity='q-a-9', path=('distractors', 'B'), observed=\"'Pride' is a singular abstract noun in c2, but it is not the local topic of c3–c4 and cannot itself 'place that person among others'. A quality built by work does not act as the agent of placement; the clause structure demands the job.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='reference_review', code='semantic_distractor_mismatch', entity='q-a-9', path=('distractors', 'B'), observed=\"'Pride' is a singular abstract noun in c2, but it is not the local topic of c3–c4 and cannot itself 'place that person among others'. A quality built by work does not act as the agent of placement; the clause structure demands the job.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)",
      "Defect(stage='reference_review', code='implausible_distractor', entity='q-a-9', path=('distractors', 'B'), observed=\"'Pride' is a singular abstract noun in c2, but it is not the local topic of c3–c4 and cannot itself 'place that person among others'. A quality built by work does not act as the agent of placement; the clause structure demands the job.\", category=None, severity=None, expected_type=None, actual_type=None, missing_ids=(), expected_count=None, actual_count=None, invalid_reference=None, available_identifiers=(), expected=None)"
    ]
  }
}
```

## Rejection reasons

### 2026-12-28 23:13:35 +0330 · passage_length_check · validation-rejected

[Event 13](events/000013-20261228-231335+0330-passage_length_check-validation-rejected.json)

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
      "observed": "477",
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
  "retrying_stage": true,
  "recovery": "repair_component"
}
```

### 2026-12-28 23:13:45 +0330 · passage_length_check · validation-rejected

[Event 22](events/000022-20261228-231345+0330-passage_length_check-validation-rejected.json)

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
      "observed": {
        "paragraph_words": [
          117,
          91,
          101,
          99,
          104,
          98,
          96,
          100
        ],
        "passage_words": 806,
        "distance_to_range": 56,
        "improved": true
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
  "retrying_stage": true,
  "recovery": "repair_component"
}
```

### 2026-12-28 23:15:05 +0330 · question_feasibility · validation-rejected

[Event 62](events/000062-20261228-231505+0330-question_feasibility-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "question_feasibility",
      "code": "infeasible_question_slot",
      "entity": "q-a-9",
      "path": [
        "questions",
        "q-a-9"
      ],
      "observed": {
        "reason": "no_defensible_reference",
        "candidates": {
          "rc-q-a-9-2": [
            {
              "stage": "question_feasibility",
              "code": "distractor_missing_from_passage",
              "entity": "q-a-9",
              "path": [
                "distractors",
                "B"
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
            },
            {
              "stage": "question_feasibility",
              "code": "distractor_missing_from_passage",
              "entity": "q-a-9",
              "path": [
                "distractors",
                "C"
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
          ],
          "rc-q-a-9-1": [
            {
              "stage": "reference_review",
              "code": "semantic_distractor_mismatch",
              "entity": "q-a-9",
              "path": [
                "distractors",
                "C"
              ],
              "observed": "'A routine' appears in a1 as one thing work gives a person, but here it would place 'that person among others in a shared schedule' — a routine does not place people socially, and 'that person' would lack a matching antecedent. The action verb 'places' requires the agentive job, not an abstract by-product.",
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
              "recoverability": "refine_question"
            },
            {
              "stage": "reference_review",
              "code": "implausible_distractor",
              "entity": "q-a-9",
              "path": [
                "distractors",
                "C"
              ],
              "observed": "'A routine' appears in a1 as one thing work gives a person, but here it would place 'that person among others in a shared schedule' — a routine does not place people socially, and 'that person' would lack a matching antecedent. The action verb 'places' requires the agentive job, not an abstract by-product.",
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
              "recoverability": "refine_question"
            },
            {
              "stage": "reference_review",
              "code": "grammatical_distractor_mismatch",
              "entity": "q-a-9",
              "path": [
                "distractors",
                "D"
              ],
              "observed": "'A shared schedule' is part of the prepositional phrase 'in a shared schedule and a shared set of names', i.e., the setting into which the person is placed, not the placing agent. As a plural-like coordinated phrase and an adjunct, it cannot serve as singular subject 'It' performing 'places'.",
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
              "recoverability": "refine_question"
            },
            {
              "stage": "reference_review",
              "code": "semantic_distractor_mismatch",
              "entity": "q-a-9",
              "path": [
                "distractors",
                "D"
              ],
              "observed": "'A shared schedule' is part of the prepositional phrase 'in a shared schedule and a shared set of names', i.e., the setting into which the person is placed, not the placing agent. As a plural-like coordinated phrase and an adjunct, it cannot serve as singular subject 'It' performing 'places'.",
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
              "recoverability": "refine_question"
            },
            {
              "stage": "reference_review",
              "code": "implausible_distractor",
              "entity": "q-a-9",
              "path": [
                "distractors",
                "D"
              ],
              "observed": "'A shared schedule' is part of the prepositional phrase 'in a shared schedule and a shared set of names', i.e., the setting into which the person is placed, not the placing agent. As a plural-like coordinated phrase and an adjunct, it cannot serve as singular subject 'It' performing 'places'.",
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
              "recoverability": "refine_question"
            },
            {
              "stage": "reference_review",
              "code": "grammatical_distractor_mismatch",
              "entity": "q-a-9",
              "path": [
                "distractors",
                "B"
              ],
              "observed": "'Pride' is a singular abstract noun in c2, but it is not the local topic of c3–c4 and cannot itself 'place that person among others'. A quality built by work does not act as the agent of placement; the clause structure demands the job.",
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
              "recoverability": "refine_question"
            },
            {
              "stage": "reference_review",
              "code": "semantic_distractor_mismatch",
              "entity": "q-a-9",
              "path": [
                "distractors",
                "B"
              ],
              "observed": "'Pride' is a singular abstract noun in c2, but it is not the local topic of c3–c4 and cannot itself 'place that person among others'. A quality built by work does not act as the agent of placement; the clause structure demands the job.",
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
              "recoverability": "refine_question"
            },
            {
              "stage": "reference_review",
              "code": "implausible_distractor",
              "entity": "q-a-9",
              "path": [
                "distractors",
                "B"
              ],
              "observed": "'Pride' is a singular abstract noun in c2, but it is not the local topic of c3–c4 and cannot itself 'place that person among others'. A quality built by work does not act as the agent of placement; the clause structure demands the job.",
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
              "recoverability": "refine_question"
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

## Final result

```
{
  "status": "rejected",
  "completed": "2026-12-28 23:15:05 +0330",
  "last_completed_stage": "reference_review",
  "final_rejection_reason": "infeasible_question_slot",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 7,
  "reason": "infeasible_question_slot",
  "chain_operations": 7,
  "elapsed_ms": 103919,
  "usage": {
    "operations": 7,
    "requests_attempted": 7,
    "responses_received": 7,
    "validation_failures": 0,
    "input_tokens": {
      "sum": 35212,
      "observations": 7
    },
    "output_tokens": {
      "sum": 8993,
      "observations": 7
    },
    "total_tokens": {
      "sum": 44205,
      "observations": 7
    },
    "reported_total_tokens": {
      "sum": 44205,
      "observations": 7
    },
    "cached_input_tokens": {
      "sum": 2048,
      "observations": 7
    },
    "uncached_input_tokens": {
      "sum": 33164,
      "observations": 7
    },
    "cache_write_tokens": {
      "sum": 0,
      "observations": 7
    },
    "reasoning_tokens": {
      "sum": 0,
      "observations": 7
    },
    "non_reasoning_output_tokens": {
      "sum": 8993,
      "observations": 7
    },
    "estimated_cost": {
      "sum": 0.010677599999999999,
      "observations": 7
    }
  },
  "stages": {
    "passage_draft": "passed",
    "length_repair_draft": "passed",
    "passage_length_check": "passed",
    "question_feasibility_draft": "passed",
    "reference_review_draft": "passed",
    "question_feasibility": "failed"
  },
  "reported_cost": "Not available"
}
```
