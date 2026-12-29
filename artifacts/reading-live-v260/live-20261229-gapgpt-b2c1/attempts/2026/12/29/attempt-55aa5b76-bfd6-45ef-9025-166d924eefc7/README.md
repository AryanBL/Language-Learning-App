# Reading attempt

## Attempt overview

Created 2026-12-29 13:28:08 +0330 (Asia/Tehran). Noted status: rejected.

```
{
  "logging_schema_version": 1,
  "attempt_id": "55aa5b76-bfd6-45ef-9025-166d924eefc7",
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

### 2026-12-29 13:28:08 +0330 · configuration · stage-routes

[Event 2](events/000002-20261229-132808+0330-configuration-stage-routes.json)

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

### 2026-12-29 13:28:08 +0330 · configuration · assessment-contract

[Event 3](events/000003-20261229-132808+0330-configuration-assessment-contract.json)

```
{
  "module_id": "89db8b93-d65b-4d18-a706-46c7198c837a",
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
      "genre": "literary_sketch",
      "topic": "public communication",
      "purpose": "leisure",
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
    "deadline_at": "2026-12-29T10:13:08.970303+00:00"
  }
}
```

## Passage generation

### 2026-12-29 13:28:09 +0330 · passage · operation-started

[Event 5](events/000005-20261229-132809+0330-passage-operation-started.json)

```
{
  "module_id": "89db8b93-d65b-4d18-a706-46c7198c837a",
  "operation": "generate",
  "request": {
    "_candidate_id": "89db8b93-d65b-4d18-a706-46c7198c837a",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "literary_sketch",
        "topic": "public communication",
        "purpose": "leisure",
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

### 2026-12-29 13:28:18 +0330 · passage · wire-body

[Event 6](events/000006-20261229-132818+0330-passage-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229175813-86fc6493-a517-48df-ad01-c705dbc191ab\",\"object\":\"chat.completion\",\"created\":1798538298,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"passages\\\":{\\\"passage-a\\\":{\\\"slot\\\":\\\"passage-a\\\",\\\"title\\\":\\\"The Message and the Megaphone\\\",\\\"paragraphs\\\":[{\\\"ref\\\":\\\"a\\\",\\\"text\\\":\\\"The town council met on Tuesday. It voted to remove the old notice board from the square. The board had stood there for forty years. It held a simple wooden frame and a sheet of glass.\\\"},{\\\"ref\\\":\\\"b\\\",\\\"text\\\":\\\"Before the internet, such boards carried school timetables and market days. People stopped to read them on the way to work. The information was public because the place was public. You did not need an account to see it.\\\"},{\\\"ref\\\":\\\"c\\\",\\\"text\\\":\\\"Today, official messages often travel through platforms owned by private companies. The council posts a road closure on a social media page. Residents who follow the page learn about it. Residents who do not may drive into the works.\\\"},{\\\"ref\\\":\\\"d\\\",\\\"text\\\":\\\"Consider the case of the missing bus route. Last spring, the transport office announced a change online. It used a clear graphic and a short caption. Regular passengers saw the post and adjusted. An elderly man without a smartphone arrived at the old stop and waited an hour.\\\"},{\\\"ref\\\":\\\"e\\\",\\\"text\\\":\\\"Some officials argue that this is simply a matter of personal choice. They say anyone can create an account, and the service is free. Critics reply that free access is not the same as equal reach. A platform can deliver a message efficiently to the already connected while missing the disconnected entirely.\\\"},{\\\"ref\\\":\\\"f\\\",\\\"text\\\":\\\"The complication is that no single channel reaches everyone. A printed leaflet costs money and labor. A radio spot covers drivers but not the deaf. A website serves the literate and the online. Each option excludes someone, and the choice of channel is therefore a choice of whom to exclude.\\\"},{\\\"ref\\\":\\\"g\\\",\\\"text\\\":\\\"This does not mean that digital tools are harmful. It means that a public message is only as public as its weakest channel. The council's notice board was slow, local, and limited. It was also unavoidable for anyone who walked through the square.\\\"},{\\\"ref\\\":\\\"h\\\",\\\"text\\\":\\\"The real question is not whether to modernize but how to combine old and new reach. A notice in a shop window and a post on a screen can carry the same words. They do not carry the same people. Public communication succeeds when it treats access as a duty, not a feature.\\\"}]}}}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":2202,\"completion_tokens\":492,\"total_tokens\":2694,\"prompt_tokens_details\":{\"cached_tokens\":2176,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.000332},\"service_tier\":\"default\"}"
}
```

### 2026-12-29 13:28:18 +0330 · passage · wire-response

[Event 7](events/000007-20261229-132818+0330-passage-wire-response.json)

```
{"passages":{"passage-a":{"slot":"passage-a","title":"The Message and the Megaphone","paragraphs":[{"ref":"a","text":"The town council met on Tuesday. It voted to remove the old notice board from the square. The board had stood there for forty years. It held a simple wooden frame and a sheet of glass."},{"ref":"b","text":"Before the internet, such boards carried school timetables and market days. People stopped to read them on the way to work. The information was public because the place was public. You did not need an account to see it."},{"ref":"c","text":"Today, official messages often travel through platforms owned by private companies. The council posts a road closure on a social media page. Residents who follow the page learn about it. Residents who do not may drive into the works."},{"ref":"d","text":"Consider the case of the missing bus route. Last spring, the transport office announced a change online. It used a clear graphic and a short caption. Regular passengers saw the post and adjusted. An elderly man without a smartphone arrived at the old stop and waited an hour."},{"ref":"e","text":"Some officials argue that this is simply a matter of personal choice. They say anyone can create an account, and the service is free. Critics reply that free access is not the same as equal reach. A platform can deliver a message efficiently to the already connected while missing the disconnected entirely."},{"ref":"f","text":"The complication is that no single channel reaches everyone. A printed leaflet costs money and labor. A radio spot covers drivers but not the deaf. A website serves the literate and the online. Each option excludes someone, and the choice of channel is therefore a choice of whom to exclude."},{"ref":"g","text":"This does not mean that digital tools are harmful. It means that a public message is only as public as its weakest channel. The council's notice board was slow, local, and limited. It was also unavoidable for anyone who walked through the square."},{"ref":"h","text":"The real question is not whether to modernize but how to combine old and new reach. A notice in a shop window and a post on a screen can carry the same words. They do not carry the same people. Public communication succeeds when it treats access as a duty, not a feature."}]}}}
```

### 2026-12-29 13:28:18 +0330 · passage · decoded-response

[Event 9](events/000009-20261229-132818+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "The Message and the Megaphone",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The town council met on Tuesday. It voted to remove the old notice board from the square. The board had stood there for forty years. It held a simple wooden frame and a sheet of glass."
        },
        {
          "ref": "b",
          "text": "Before the internet, such boards carried school timetables and market days. People stopped to read them on the way to work. The information was public because the place was public. You did not need an account to see it."
        },
        {
          "ref": "c",
          "text": "Today, official messages often travel through platforms owned by private companies. The council posts a road closure on a social media page. Residents who follow the page learn about it. Residents who do not may drive into the works."
        },
        {
          "ref": "d",
          "text": "Consider the case of the missing bus route. Last spring, the transport office announced a change online. It used a clear graphic and a short caption. Regular passengers saw the post and adjusted. An elderly man without a smartphone arrived at the old stop and waited an hour."
        },
        {
          "ref": "e",
          "text": "Some officials argue that this is simply a matter of personal choice. They say anyone can create an account, and the service is free. Critics reply that free access is not the same as equal reach. A platform can deliver a message efficiently to the already connected while missing the disconnected entirely."
        },
        {
          "ref": "f",
          "text": "The complication is that no single channel reaches everyone. A printed leaflet costs money and labor. A radio spot covers drivers but not the deaf. A website serves the literate and the online. Each option excludes someone, and the choice of channel is therefore a choice of whom to exclude."
        },
        {
          "ref": "g",
          "text": "This does not mean that digital tools are harmful. It means that a public message is only as public as its weakest channel. The council's notice board was slow, local, and limited. It was also unavoidable for anyone who walked through the square."
        },
        {
          "ref": "h",
          "text": "The real question is not whether to modernize but how to combine old and new reach. A notice in a shop window and a post on a screen can carry the same words. They do not carry the same people. Public communication succeeds when it treats access as a duty, not a feature."
        }
      ]
    }
  ]
}
```

### 2026-12-29 13:28:18 +0330 · passage · validated-response

[Event 10](events/000010-20261229-132818+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "The Message and the Megaphone",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The town council met on Tuesday. It voted to remove the old notice board from the square. The board had stood there for forty years. It held a simple wooden frame and a sheet of glass."
        },
        {
          "ref": "b",
          "text": "Before the internet, such boards carried school timetables and market days. People stopped to read them on the way to work. The information was public because the place was public. You did not need an account to see it."
        },
        {
          "ref": "c",
          "text": "Today, official messages often travel through platforms owned by private companies. The council posts a road closure on a social media page. Residents who follow the page learn about it. Residents who do not may drive into the works."
        },
        {
          "ref": "d",
          "text": "Consider the case of the missing bus route. Last spring, the transport office announced a change online. It used a clear graphic and a short caption. Regular passengers saw the post and adjusted. An elderly man without a smartphone arrived at the old stop and waited an hour."
        },
        {
          "ref": "e",
          "text": "Some officials argue that this is simply a matter of personal choice. They say anyone can create an account, and the service is free. Critics reply that free access is not the same as equal reach. A platform can deliver a message efficiently to the already connected while missing the disconnected entirely."
        },
        {
          "ref": "f",
          "text": "The complication is that no single channel reaches everyone. A printed leaflet costs money and labor. A radio spot covers drivers but not the deaf. A website serves the literate and the online. Each option excludes someone, and the choice of channel is therefore a choice of whom to exclude."
        },
        {
          "ref": "g",
          "text": "This does not mean that digital tools are harmful. It means that a public message is only as public as its weakest channel. The council's notice board was slow, local, and limited. It was also unavoidable for anyone who walked through the square."
        },
        {
          "ref": "h",
          "text": "The real question is not whether to modernize but how to combine old and new reach. A notice in a shop window and a post on a screen can carry the same words. They do not carry the same people. Public communication succeeds when it treats access as a duty, not a feature."
        }
      ]
    }
  ]
}
```

### 2026-12-29 13:28:18 +0330 · passage · passage-validation

[Event 12](events/000012-20261229-132818+0330-passage-passage-validation.json)

```
{
  "paragraph_words": [
    36,
    39,
    39,
    48,
    52,
    50,
    43,
    53
  ],
  "passage_words": 360,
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

### 2026-12-29 13:28:42 +0330 · passage · passage-validation

[Event 21](events/000021-20261229-132842+0330-passage-passage-validation.json)

```
{
  "paragraph_words": [
    137,
    142,
    135,
    130,
    138,
    136,
    121,
    133
  ],
  "passage_words": 1072,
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

### 2026-12-29 13:28:18 +0330 · length_repair · operation-started

[Event 14](events/000014-20261229-132818+0330-length_repair-operation-started.json)

```
{
  "module_id": "89db8b93-d65b-4d18-a706-46c7198c837a",
  "operation": "generate",
  "request": {
    "_candidate_id": "89db8b93-d65b-4d18-a706-46c7198c837a",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "literary_sketch",
        "topic": "public communication",
        "purpose": "leisure",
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
    "segment": "length_repair",
    "_http_reserve": 4,
    "previous_passages": [
      {
        "slot": "passage-a",
        "title": "The Message and the Megaphone",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The town council met on Tuesday. It voted to remove the old notice board from the square. The board had stood there for forty years. It held a simple wooden frame and a sheet of glass."
          },
          {
            "ref": "b",
            "text": "Before the internet, such boards carried school timetables and market days. People stopped to read them on the way to work. The information was public because the place was public. You did not need an account to see it."
          },
          {
            "ref": "c",
            "text": "Today, official messages often travel through platforms owned by private companies. The council posts a road closure on a social media page. Residents who follow the page learn about it. Residents who do not may drive into the works."
          },
          {
            "ref": "d",
            "text": "Consider the case of the missing bus route. Last spring, the transport office announced a change online. It used a clear graphic and a short caption. Regular passengers saw the post and adjusted. An elderly man without a smartphone arrived at the old stop and waited an hour."
          },
          {
            "ref": "e",
            "text": "Some officials argue that this is simply a matter of personal choice. They say anyone can create an account, and the service is free. Critics reply that free access is not the same as equal reach. A platform can deliver a message efficiently to the already connected while missing the disconnected entirely."
          },
          {
            "ref": "f",
            "text": "The complication is that no single channel reaches everyone. A printed leaflet costs money and labor. A radio spot covers drivers but not the deaf. A website serves the literate and the online. Each option excludes someone, and the choice of channel is therefore a choice of whom to exclude."
          },
          {
            "ref": "g",
            "text": "This does not mean that digital tools are harmful. It means that a public message is only as public as its weakest channel. The council's notice board was slow, local, and limited. It was also unavoidable for anyone who walked through the square."
          },
          {
            "ref": "h",
            "text": "The real question is not whether to modernize but how to combine old and new reach. A notice in a shop window and a post on a screen can carry the same words. They do not carry the same people. Public communication succeeds when it treats access as a duty, not a feature."
          }
        ]
      }
    ],
    "passage_repair": {
      "original_words": 360,
      "target_words": 675,
      "target_change": 315,
      "minimum_change": 240,
      "unchanged_words": 0,
      "paragraphs": [
        {
          "ref": "a",
          "objective": "Introduce the subject through a specific situation",
          "original_words": 36,
          "change": 49,
          "target_words": 85
        },
        {
          "ref": "b",
          "objective": "Explain the relevant background",
          "original_words": 39,
          "change": 46,
          "target_words": 85
        },
        {
          "ref": "c",
          "objective": "Explain how the central process works",
          "original_words": 39,
          "change": 46,
          "target_words": 85
        },
        {
          "ref": "d",
          "objective": "Make that explanation concrete with an example",
          "original_words": 48,
          "change": 36,
          "target_words": 84
        },
        {
          "ref": "e",
          "objective": "Compare another case or perspective",
          "original_words": 52,
          "change": 32,
          "target_words": 84
        },
        {
          "ref": "f",
          "objective": "Explain a constraint, exception or complication",
          "original_words": 50,
          "change": 34,
          "target_words": 84
        },
        {
          "ref": "g",
          "objective": "Connect earlier details to an implication",
          "original_words": 43,
          "change": 41,
          "target_words": 84
        },
        {
          "ref": "h",
          "objective": "Explain the wider significance using the details already developed",
          "original_words": 53,
          "change": 31,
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
        "observed": "360",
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

### 2026-12-29 13:28:42 +0330 · length_repair · wire-body

[Event 15](events/000015-20261229-132842+0330-length_repair-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229175825-df5075bc-f2d5-4cea-b46c-217e1bef0c97\",\"object\":\"chat.completion\",\"created\":1798538322,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"replacements\\\":[{\\\"ref\\\":\\\"a\\\",\\\"text\\\":\\\"The town council met on Tuesday. It voted to remove the old notice board from the square. The board had stood there for forty years. It held a simple wooden frame and a sheet of glass. The meeting itself was short, and the decision attracted little attention. A few residents noticed the empty frame the following morning, but most walked past without looking up. The board had never been beautiful, and no one had campaigned to save it. Yet its removal marked the end of an arrangement that had quietly shaped how local news reached people. For four decades, anyone standing in the square could see what the council wanted them to know. There was no login, no algorithm, and no subscription. The message was simply there, in the open air, available to whoever happened to pass.\\\"},{\\\"ref\\\":\\\"b\\\",\\\"text\\\":\\\"Before the internet, such boards carried school timetables and market days. People stopped to read them on the way to work. The information was public because the place was public. You did not need an account to see it. A farmer checking the date of the livestock auction and a teenager scanning for cancelled classes drew on the same sheet of paper. The medium was slow, but it was shared. Because the board stood in a common thoroughfare, reading it required nothing more than attention. That simple condition, that seeing and knowing were the same act, is what later arrangements would complicate. The old board did not compete for attention; it waited to be consulted. This is an important difference, since a message that waits can be found by anyone who walks by, while a message that arrives must first be invited.\\\"},{\\\"ref\\\":\\\"c\\\",\\\"text\\\":\\\"Today, official messages often travel through platforms owned by private companies. The council posts a road closure on a social media page. Residents who follow the page learn about it. Residents who do not may drive into the works. The mechanics are straightforward and, to many administrators, convenient: a single post reaches thousands at once, costs nothing, and can be edited within seconds. But the conditions attached to that convenience are rarely stated. To receive the message, a resident must have an account, a device, a connection, and the habit of checking the page regularly. Each condition is ordinary on its own. Together they form a filter that the council did not design and cannot inspect. The platform decides who is likely to see the post, and the council learns only how many people clicked.\\\"},{\\\"ref\\\":\\\"d\\\",\\\"text\\\":\\\"Consider the case of the missing bus route. Last spring, the transport office announced a change online. It used a clear graphic and a short caption. Regular passengers saw the post and adjusted. An elderly man without a smartphone arrived at the old stop and waited an hour. He was not careless or uninformed in any general sense; he simply stood outside the channel through which the information travelled. A neighbour eventually explained the change, but by then the hour was gone. The office had done everything a modern communicator is taught to do. It had chosen an attractive format and timed the release well. What it had not done was ask who could not receive the message, and the answer to that question was visible at the old stop.\\\"},{\\\"ref\\\":\\\"e\\\",\\\"text\\\":\\\"Some officials argue that this is simply a matter of personal choice. They say anyone can create an account, and the service is free. Critics reply that free access is not the same as equal reach. A platform can deliver a message efficiently to the already connected while missing the disconnected entirely. The official position treats adoption as a decision made by an individual, and for many people it is. For others, the decision has already been made by cost, disability, language, or age, long before the council posts anything. The disagreement, then, is not about whether the service is free. It is about whether a channel that requires voluntary adoption can carry a message that is meant to be unavoidable. Framed that way, the two sides are answering different questions, which is why the argument rarely resolves.\\\"},{\\\"ref\\\":\\\"f\\\",\\\"text\\\":\\\"The complication is that no single channel reaches everyone. A printed leaflet costs money and labor. A radio spot covers drivers but not the deaf. A website serves the literate and the online. Each option excludes someone, and the choice of channel is therefore a choice of whom to exclude. This is not a temporary failure that better technology will repair. It is a structural feature of communication itself, since every medium has conditions attached to it. The practical question shifts accordingly, from finding a perfect channel to combining imperfect ones so that the excluded groups do not overlap too neatly. A council that posts online and also prints a notice and also tells the shopkeepers is not being nostalgic. It is spreading the risk of exclusion across several channels rather than accepting it in one.\\\"},{\\\"ref\\\":\\\"g\\\",\\\"text\\\":\\\"This does not mean that digital tools are harmful. It means that a public message is only as public as its weakest channel. The council's notice board was slow, local, and limited. It was also unavoidable for anyone who walked through the square. Its weakness and its strength came from the same source: it occupied a physical place that people already used. The modern post is faster, wider, and searchable, but it occupies no shared place at all. It lives inside accounts, and accounts are private rooms. The lesson is not that one era was better. It is that reach and accessibility are different measures, and a system can score well on the first while failing the second without anyone noticing.\\\"},{\\\"ref\\\":\\\"h\\\",\\\"text\\\":\\\"The real question is not whether to modernize but how to combine old and new reach. A notice in a shop window and a post on a screen can carry the same words. They do not carry the same people. Public communication succeeds when it treats access as a duty, not a feature. This means asking, before every announcement, who will not receive it, and then adding a channel for them even when the extra step seems redundant. The phrase seems redundant is the warning sign, because redundancy is precisely what protects the unreachable. The digital post is not wrong, and the printed notice is not obsolete. What matters is whether the two are treated as alternatives or as layers, and that decision tells us what the council believes its public actually is.\\\"}]}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":2146,\"completion_tokens\":1284,\"total_tokens\":3430,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.001092},\"service_tier\":\"default\"}"
}
```

### 2026-12-29 13:28:42 +0330 · length_repair · wire-response

[Event 16](events/000016-20261229-132842+0330-length_repair-wire-response.json)

```
{"replacements":[{"ref":"a","text":"The town council met on Tuesday. It voted to remove the old notice board from the square. The board had stood there for forty years. It held a simple wooden frame and a sheet of glass. The meeting itself was short, and the decision attracted little attention. A few residents noticed the empty frame the following morning, but most walked past without looking up. The board had never been beautiful, and no one had campaigned to save it. Yet its removal marked the end of an arrangement that had quietly shaped how local news reached people. For four decades, anyone standing in the square could see what the council wanted them to know. There was no login, no algorithm, and no subscription. The message was simply there, in the open air, available to whoever happened to pass."},{"ref":"b","text":"Before the internet, such boards carried school timetables and market days. People stopped to read them on the way to work. The information was public because the place was public. You did not need an account to see it. A farmer checking the date of the livestock auction and a teenager scanning for cancelled classes drew on the same sheet of paper. The medium was slow, but it was shared. Because the board stood in a common thoroughfare, reading it required nothing more than attention. That simple condition, that seeing and knowing were the same act, is what later arrangements would complicate. The old board did not compete for attention; it waited to be consulted. This is an important difference, since a message that waits can be found by anyone who walks by, while a message that arrives must first be invited."},{"ref":"c","text":"Today, official messages often travel through platforms owned by private companies. The council posts a road closure on a social media page. Residents who follow the page learn about it. Residents who do not may drive into the works. The mechanics are straightforward and, to many administrators, convenient: a single post reaches thousands at once, costs nothing, and can be edited within seconds. But the conditions attached to that convenience are rarely stated. To receive the message, a resident must have an account, a device, a connection, and the habit of checking the page regularly. Each condition is ordinary on its own. Together they form a filter that the council did not design and cannot inspect. The platform decides who is likely to see the post, and the council learns only how many people clicked."},{"ref":"d","text":"Consider the case of the missing bus route. Last spring, the transport office announced a change online. It used a clear graphic and a short caption. Regular passengers saw the post and adjusted. An elderly man without a smartphone arrived at the old stop and waited an hour. He was not careless or uninformed in any general sense; he simply stood outside the channel through which the information travelled. A neighbour eventually explained the change, but by then the hour was gone. The office had done everything a modern communicator is taught to do. It had chosen an attractive format and timed the release well. What it had not done was ask who could not receive the message, and the answer to that question was visible at the old stop."},{"ref":"e","text":"Some officials argue that this is simply a matter of personal choice. They say anyone can create an account, and the service is free. Critics reply that free access is not the same as equal reach. A platform can deliver a message efficiently to the already connected while missing the disconnected entirely. The official position treats adoption as a decision made by an individual, and for many people it is. For others, the decision has already been made by cost, disability, language, or age, long before the council posts anything. The disagreement, then, is not about whether the service is free. It is about whether a channel that requires voluntary adoption can carry a message that is meant to be unavoidable. Framed that way, the two sides are answering different questions, which is why the argument rarely resolves."},{"ref":"f","text":"The complication is that no single channel reaches everyone. A printed leaflet costs money and labor. A radio spot covers drivers but not the deaf. A website serves the literate and the online. Each option excludes someone, and the choice of channel is therefore a choice of whom to exclude. This is not a temporary failure that better technology will repair. It is a structural feature of communication itself, since every medium has conditions attached to it. The practical question shifts accordingly, from finding a perfect channel to combining imperfect ones so that the excluded groups do not overlap too neatly. A council that posts online and also prints a notice and also tells the shopkeepers is not being nostalgic. It is spreading the risk of exclusion across several channels rather than accepting it in one."},{"ref":"g","text":"This does not mean that digital tools are harmful. It means that a public message is only as public as its weakest channel. The council's notice board was slow, local, and limited. It was also unavoidable for anyone who walked through the square. Its weakness and its strength came from the same source: it occupied a physical place that people already used. The modern post is faster, wider, and searchable, but it occupies no shared place at all. It lives inside accounts, and accounts are private rooms. The lesson is not that one era was better. It is that reach and accessibility are different measures, and a system can score well on the first while failing the second without anyone noticing."},{"ref":"h","text":"The real question is not whether to modernize but how to combine old and new reach. A notice in a shop window and a post on a screen can carry the same words. They do not carry the same people. Public communication succeeds when it treats access as a duty, not a feature. This means asking, before every announcement, who will not receive it, and then adding a channel for them even when the extra step seems redundant. The phrase seems redundant is the warning sign, because redundancy is precisely what protects the unreachable. The digital post is not wrong, and the printed notice is not obsolete. What matters is whether the two are treated as alternatives or as layers, and that decision tells us what the council believes its public actually is."}]}
```

### 2026-12-29 13:28:42 +0330 · length_repair · decoded-response

[Event 18](events/000018-20261229-132842+0330-length_repair-decoded-response.json)

```
{
  "replacements": [
    {
      "ref": "a",
      "text": "The town council met on Tuesday. It voted to remove the old notice board from the square. The board had stood there for forty years. It held a simple wooden frame and a sheet of glass. The meeting itself was short, and the decision attracted little attention. A few residents noticed the empty frame the following morning, but most walked past without looking up. The board had never been beautiful, and no one had campaigned to save it. Yet its removal marked the end of an arrangement that had quietly shaped how local news reached people. For four decades, anyone standing in the square could see what the council wanted them to know. There was no login, no algorithm, and no subscription. The message was simply there, in the open air, available to whoever happened to pass."
    },
    {
      "ref": "b",
      "text": "Before the internet, such boards carried school timetables and market days. People stopped to read them on the way to work. The information was public because the place was public. You did not need an account to see it. A farmer checking the date of the livestock auction and a teenager scanning for cancelled classes drew on the same sheet of paper. The medium was slow, but it was shared. Because the board stood in a common thoroughfare, reading it required nothing more than attention. That simple condition, that seeing and knowing were the same act, is what later arrangements would complicate. The old board did not compete for attention; it waited to be consulted. This is an important difference, since a message that waits can be found by anyone who walks by, while a message that arrives must first be invited."
    },
    {
      "ref": "c",
      "text": "Today, official messages often travel through platforms owned by private companies. The council posts a road closure on a social media page. Residents who follow the page learn about it. Residents who do not may drive into the works. The mechanics are straightforward and, to many administrators, convenient: a single post reaches thousands at once, costs nothing, and can be edited within seconds. But the conditions attached to that convenience are rarely stated. To receive the message, a resident must have an account, a device, a connection, and the habit of checking the page regularly. Each condition is ordinary on its own. Together they form a filter that the council did not design and cannot inspect. The platform decides who is likely to see the post, and the council learns only how many people clicked."
    },
    {
      "ref": "d",
      "text": "Consider the case of the missing bus route. Last spring, the transport office announced a change online. It used a clear graphic and a short caption. Regular passengers saw the post and adjusted. An elderly man without a smartphone arrived at the old stop and waited an hour. He was not careless or uninformed in any general sense; he simply stood outside the channel through which the information travelled. A neighbour eventually explained the change, but by then the hour was gone. The office had done everything a modern communicator is taught to do. It had chosen an attractive format and timed the release well. What it had not done was ask who could not receive the message, and the answer to that question was visible at the old stop."
    },
    {
      "ref": "e",
      "text": "Some officials argue that this is simply a matter of personal choice. They say anyone can create an account, and the service is free. Critics reply that free access is not the same as equal reach. A platform can deliver a message efficiently to the already connected while missing the disconnected entirely. The official position treats adoption as a decision made by an individual, and for many people it is. For others, the decision has already been made by cost, disability, language, or age, long before the council posts anything. The disagreement, then, is not about whether the service is free. It is about whether a channel that requires voluntary adoption can carry a message that is meant to be unavoidable. Framed that way, the two sides are answering different questions, which is why the argument rarely resolves."
    },
    {
      "ref": "f",
      "text": "The complication is that no single channel reaches everyone. A printed leaflet costs money and labor. A radio spot covers drivers but not the deaf. A website serves the literate and the online. Each option excludes someone, and the choice of channel is therefore a choice of whom to exclude. This is not a temporary failure that better technology will repair. It is a structural feature of communication itself, since every medium has conditions attached to it. The practical question shifts accordingly, from finding a perfect channel to combining imperfect ones so that the excluded groups do not overlap too neatly. A council that posts online and also prints a notice and also tells the shopkeepers is not being nostalgic. It is spreading the risk of exclusion across several channels rather than accepting it in one."
    },
    {
      "ref": "g",
      "text": "This does not mean that digital tools are harmful. It means that a public message is only as public as its weakest channel. The council's notice board was slow, local, and limited. It was also unavoidable for anyone who walked through the square. Its weakness and its strength came from the same source: it occupied a physical place that people already used. The modern post is faster, wider, and searchable, but it occupies no shared place at all. It lives inside accounts, and accounts are private rooms. The lesson is not that one era was better. It is that reach and accessibility are different measures, and a system can score well on the first while failing the second without anyone noticing."
    },
    {
      "ref": "h",
      "text": "The real question is not whether to modernize but how to combine old and new reach. A notice in a shop window and a post on a screen can carry the same words. They do not carry the same people. Public communication succeeds when it treats access as a duty, not a feature. This means asking, before every announcement, who will not receive it, and then adding a channel for them even when the extra step seems redundant. The phrase seems redundant is the warning sign, because redundancy is precisely what protects the unreachable. The digital post is not wrong, and the printed notice is not obsolete. What matters is whether the two are treated as alternatives or as layers, and that decision tells us what the council believes its public actually is."
    }
  ]
}
```

### 2026-12-29 13:28:42 +0330 · length_repair · validated-response

[Event 19](events/000019-20261229-132842+0330-length_repair-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "The Message and the Megaphone",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The town council met on Tuesday. It voted to remove the old notice board from the square. The board had stood there for forty years. It held a simple wooden frame and a sheet of glass. The meeting itself was short, and the decision attracted little attention. A few residents noticed the empty frame the following morning, but most walked past without looking up. The board had never been beautiful, and no one had campaigned to save it. Yet its removal marked the end of an arrangement that had quietly shaped how local news reached people. For four decades, anyone standing in the square could see what the council wanted them to know. There was no login, no algorithm, and no subscription. The message was simply there, in the open air, available to whoever happened to pass."
        },
        {
          "ref": "b",
          "text": "Before the internet, such boards carried school timetables and market days. People stopped to read them on the way to work. The information was public because the place was public. You did not need an account to see it. A farmer checking the date of the livestock auction and a teenager scanning for cancelled classes drew on the same sheet of paper. The medium was slow, but it was shared. Because the board stood in a common thoroughfare, reading it required nothing more than attention. That simple condition, that seeing and knowing were the same act, is what later arrangements would complicate. The old board did not compete for attention; it waited to be consulted. This is an important difference, since a message that waits can be found by anyone who walks by, while a message that arrives must first be invited."
        },
        {
          "ref": "c",
          "text": "Today, official messages often travel through platforms owned by private companies. The council posts a road closure on a social media page. Residents who follow the page learn about it. Residents who do not may drive into the works. The mechanics are straightforward and, to many administrators, convenient: a single post reaches thousands at once, costs nothing, and can be edited within seconds. But the conditions attached to that convenience are rarely stated. To receive the message, a resident must have an account, a device, a connection, and the habit of checking the page regularly. Each condition is ordinary on its own. Together they form a filter that the council did not design and cannot inspect. The platform decides who is likely to see the post, and the council learns only how many people clicked."
        },
        {
          "ref": "d",
          "text": "Consider the case of the missing bus route. Last spring, the transport office announced a change online. It used a clear graphic and a short caption. Regular passengers saw the post and adjusted. An elderly man without a smartphone arrived at the old stop and waited an hour. He was not careless or uninformed in any general sense; he simply stood outside the channel through which the information travelled. A neighbour eventually explained the change, but by then the hour was gone. The office had done everything a modern communicator is taught to do. It had chosen an attractive format and timed the release well. What it had not done was ask who could not receive the message, and the answer to that question was visible at the old stop."
        },
        {
          "ref": "e",
          "text": "Some officials argue that this is simply a matter of personal choice. They say anyone can create an account, and the service is free. Critics reply that free access is not the same as equal reach. A platform can deliver a message efficiently to the already connected while missing the disconnected entirely. The official position treats adoption as a decision made by an individual, and for many people it is. For others, the decision has already been made by cost, disability, language, or age, long before the council posts anything. The disagreement, then, is not about whether the service is free. It is about whether a channel that requires voluntary adoption can carry a message that is meant to be unavoidable. Framed that way, the two sides are answering different questions, which is why the argument rarely resolves."
        },
        {
          "ref": "f",
          "text": "The complication is that no single channel reaches everyone. A printed leaflet costs money and labor. A radio spot covers drivers but not the deaf. A website serves the literate and the online. Each option excludes someone, and the choice of channel is therefore a choice of whom to exclude. This is not a temporary failure that better technology will repair. It is a structural feature of communication itself, since every medium has conditions attached to it. The practical question shifts accordingly, from finding a perfect channel to combining imperfect ones so that the excluded groups do not overlap too neatly. A council that posts online and also prints a notice and also tells the shopkeepers is not being nostalgic. It is spreading the risk of exclusion across several channels rather than accepting it in one."
        },
        {
          "ref": "g",
          "text": "This does not mean that digital tools are harmful. It means that a public message is only as public as its weakest channel. The council's notice board was slow, local, and limited. It was also unavoidable for anyone who walked through the square. Its weakness and its strength came from the same source: it occupied a physical place that people already used. The modern post is faster, wider, and searchable, but it occupies no shared place at all. It lives inside accounts, and accounts are private rooms. The lesson is not that one era was better. It is that reach and accessibility are different measures, and a system can score well on the first while failing the second without anyone noticing."
        },
        {
          "ref": "h",
          "text": "The real question is not whether to modernize but how to combine old and new reach. A notice in a shop window and a post on a screen can carry the same words. They do not carry the same people. Public communication succeeds when it treats access as a duty, not a feature. This means asking, before every announcement, who will not receive it, and then adding a channel for them even when the extra step seems redundant. The phrase seems redundant is the warning sign, because redundancy is precisely what protects the unreachable. The digital post is not wrong, and the printed notice is not obsolete. What matters is whether the two are treated as alternatives or as layers, and that decision tells us what the council believes its public actually is."
        }
      ]
    }
  ]
}
```

### 2026-12-29 13:28:42 +0330 · length_repair · operation-started

[Event 23](events/000023-20261229-132842+0330-length_repair-operation-started.json)

```
{
  "module_id": "89db8b93-d65b-4d18-a706-46c7198c837a",
  "operation": "generate",
  "request": {
    "_candidate_id": "89db8b93-d65b-4d18-a706-46c7198c837a",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "literary_sketch",
        "topic": "public communication",
        "purpose": "leisure",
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
    "segment": "length_repair",
    "_http_reserve": 4,
    "previous_passages": [
      {
        "slot": "passage-a",
        "title": "The Message and the Megaphone",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The town council met on Tuesday. It voted to remove the old notice board from the square. The board had stood there for forty years. It held a simple wooden frame and a sheet of glass."
          },
          {
            "ref": "b",
            "text": "Before the internet, such boards carried school timetables and market days. People stopped to read them on the way to work. The information was public because the place was public. You did not need an account to see it."
          },
          {
            "ref": "c",
            "text": "Today, official messages often travel through platforms owned by private companies. The council posts a road closure on a social media page. Residents who follow the page learn about it. Residents who do not may drive into the works."
          },
          {
            "ref": "d",
            "text": "Consider the case of the missing bus route. Last spring, the transport office announced a change online. It used a clear graphic and a short caption. Regular passengers saw the post and adjusted. An elderly man without a smartphone arrived at the old stop and waited an hour."
          },
          {
            "ref": "e",
            "text": "Some officials argue that this is simply a matter of personal choice. They say anyone can create an account, and the service is free. Critics reply that free access is not the same as equal reach. A platform can deliver a message efficiently to the already connected while missing the disconnected entirely."
          },
          {
            "ref": "f",
            "text": "The complication is that no single channel reaches everyone. A printed leaflet costs money and labor. A radio spot covers drivers but not the deaf. A website serves the literate and the online. Each option excludes someone, and the choice of channel is therefore a choice of whom to exclude."
          },
          {
            "ref": "g",
            "text": "This does not mean that digital tools are harmful. It means that a public message is only as public as its weakest channel. The council's notice board was slow, local, and limited. It was also unavoidable for anyone who walked through the square."
          },
          {
            "ref": "h",
            "text": "The real question is not whether to modernize but how to combine old and new reach. A notice in a shop window and a post on a screen can carry the same words. They do not carry the same people. Public communication succeeds when it treats access as a duty, not a feature."
          }
        ]
      }
    ],
    "passage_repair": {
      "original_words": 360,
      "target_words": 675,
      "target_change": 315,
      "minimum_change": 240,
      "unchanged_words": 0,
      "paragraphs": [
        {
          "ref": "a",
          "objective": "Introduce the subject through a specific situation",
          "original_words": 36,
          "change": 49,
          "target_words": 85
        },
        {
          "ref": "b",
          "objective": "Explain the relevant background",
          "original_words": 39,
          "change": 46,
          "target_words": 85
        },
        {
          "ref": "c",
          "objective": "Explain how the central process works",
          "original_words": 39,
          "change": 46,
          "target_words": 85
        },
        {
          "ref": "d",
          "objective": "Make that explanation concrete with an example",
          "original_words": 48,
          "change": 36,
          "target_words": 84
        },
        {
          "ref": "e",
          "objective": "Compare another case or perspective",
          "original_words": 52,
          "change": 32,
          "target_words": 84
        },
        {
          "ref": "f",
          "objective": "Explain a constraint, exception or complication",
          "original_words": 50,
          "change": 34,
          "target_words": 84
        },
        {
          "ref": "g",
          "objective": "Connect earlier details to an implication",
          "original_words": 43,
          "change": 41,
          "target_words": 84
        },
        {
          "ref": "h",
          "objective": "Explain the wider significance using the details already developed",
          "original_words": 53,
          "change": 31,
          "target_words": 84
        }
      ],
      "last_attempt": {
        "paragraph_words": [
          137,
          142,
          135,
          130,
          138,
          136,
          121,
          133
        ],
        "passage_words": 1072,
        "distance_to_range": 322,
        "improved": false
      }
    },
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
            137,
            142,
            135,
            130,
            138,
            136,
            121,
            133
          ],
          "passage_words": 1072,
          "distance_to_range": 322,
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
    ]
  }
}
```

### 2026-12-29 13:28:52 +0330 · length_repair · wire-body

[Event 24](events/000024-20261229-132852+0330-length_repair-wire-body.json)

```
{
  "status": 200,
  "complete": true,
  "body": "{\"id\":\"chatcmpl-20261229175849-cb3e1fc9-1a78-436f-ba5a-0c18a3ccee22\",\"object\":\"chat.completion\",\"created\":1798538333,\"model\":\"deepseek-v4.1-flash\",\"choices\":[{\"index\":0,\"message\":{\"role\":\"assistant\",\"content\":\"{\\\"replacements\\\":[{\\\"ref\\\":\\\"a\\\",\\\"text\\\":\\\"The town council met on Tuesday evening. It voted to remove the old notice board from the market square. The board had stood there for forty years, its posts sunk into the same paving stones where traders once set up stalls. It held a simple wooden frame and a single sheet of glass, behind which volunteers pinned typed notices. A small brass handle let readers lift the cover, and a lock kept the contents safe. The council's stated reason was maintenance cost and the age of the timber. Yet the decision also reflected a wider shift, since most official messages now reach residents through digital channels. The square itself had changed too: fewer people walked through it daily, and those who did often looked at phones rather than boards. For older residents, however, the board remained a familiar landmark, a fixed point in a changing streetscape. Its removal therefore carried a symbolic weight beyond the practical question of repair.\\\"}]}\"},\"finish_reason\":\"stop\",\"logprobs\":null}],\"usage\":{\"prompt_tokens\":2228,\"completion_tokens\":193,\"total_tokens\":2421,\"prompt_tokens_details\":{\"cached_tokens\":0,\"cache_write_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0,\"image_tokens\":0},\"completion_tokens_details\":{\"reasoning_tokens\":0,\"accepted_prediction_tokens\":0,\"rejected_prediction_tokens\":0,\"audio_tokens\":0,\"text_tokens\":0},\"cost\":0.00045},\"service_tier\":\"default\"}"
}
```

### 2026-12-29 13:28:52 +0330 · length_repair · wire-response

[Event 25](events/000025-20261229-132852+0330-length_repair-wire-response.json)

```
{"replacements":[{"ref":"a","text":"The town council met on Tuesday evening. It voted to remove the old notice board from the market square. The board had stood there for forty years, its posts sunk into the same paving stones where traders once set up stalls. It held a simple wooden frame and a single sheet of glass, behind which volunteers pinned typed notices. A small brass handle let readers lift the cover, and a lock kept the contents safe. The council's stated reason was maintenance cost and the age of the timber. Yet the decision also reflected a wider shift, since most official messages now reach residents through digital channels. The square itself had changed too: fewer people walked through it daily, and those who did often looked at phones rather than boards. For older residents, however, the board remained a familiar landmark, a fixed point in a changing streetscape. Its removal therefore carried a symbolic weight beyond the practical question of repair."}]}
```

### 2026-12-29 13:28:52 +0330 · length_repair · decoded-response

[Event 27](events/000027-20261229-132852+0330-length_repair-decoded-response.json)

```
{
  "replacements": [
    {
      "ref": "a",
      "text": "The town council met on Tuesday evening. It voted to remove the old notice board from the market square. The board had stood there for forty years, its posts sunk into the same paving stones where traders once set up stalls. It held a simple wooden frame and a single sheet of glass, behind which volunteers pinned typed notices. A small brass handle let readers lift the cover, and a lock kept the contents safe. The council's stated reason was maintenance cost and the age of the timber. Yet the decision also reflected a wider shift, since most official messages now reach residents through digital channels. The square itself had changed too: fewer people walked through it daily, and those who did often looked at phones rather than boards. For older residents, however, the board remained a familiar landmark, a fixed point in a changing streetscape. Its removal therefore carried a symbolic weight beyond the practical question of repair."
    }
  ]
}
```

## Rejection reasons

### 2026-12-29 13:28:18 +0330 · passage_length_check · validation-rejected

[Event 13](events/000013-20261229-132818+0330-passage_length_check-validation-rejected.json)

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
      "observed": "360",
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

### 2026-12-29 13:28:42 +0330 · passage_length_check · validation-rejected

[Event 22](events/000022-20261229-132842+0330-passage_length_check-validation-rejected.json)

```
{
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
          137,
          142,
          135,
          130,
          138,
          136,
          121,
          133
        ],
        "passage_words": 1072,
        "distance_to_range": 322,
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
  "retrying_stage": true,
  "recovery": "repair_component"
}
```

### 2026-12-29 13:28:52 +0330 · draft_schema · validation-rejected

[Event 29](events/000029-20261229-132852+0330-draft_schema-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "draft_schema",
      "code": "schema_validation",
      "entity": "module",
      "path": [
        "replacements"
      ],
      "observed": "repair_scope",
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
  "retrying_stage": false,
  "recovery": "normalize_or_retry_contract"
}
```

## Final result

```
{
  "status": "rejected",
  "completed": "2026-12-29 13:28:52 +0330",
  "last_completed_stage": "length_repair",
  "final_rejection_reason": "schema_validation",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 3,
  "reason": "schema_validation",
  "chain_operations": 3,
  "elapsed_ms": 44310,
  "usage": {
    "operations": 3,
    "requests_attempted": 3,
    "responses_received": 3,
    "validation_failures": 1,
    "input_tokens": {
      "sum": 6576,
      "observations": 3
    },
    "output_tokens": {
      "sum": 1969,
      "observations": 3
    },
    "total_tokens": {
      "sum": 8545,
      "observations": 3
    },
    "reported_total_tokens": {
      "sum": 8545,
      "observations": 3
    },
    "cached_input_tokens": {
      "sum": 2176,
      "observations": 3
    },
    "uncached_input_tokens": {
      "sum": 4400,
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
      "sum": 1969,
      "observations": 3
    },
    "estimated_cost": {
      "sum": 0.0021678,
      "observations": 3
    }
  },
  "stages": {
    "passage_draft": "passed",
    "length_repair_draft": "passed",
    "draft_schema": "failed"
  },
  "reported_cost": "Not available"
}
```
