# B2 candidate `4d55bf00-3fbc-4c82-a999-931360c19920`

Module validation **rejected**.

Final rejection `schema_validation`.

- draft_schema: failed

## Passage verdicts

### `passage-a` — rejected

word_range: `600-750` · genre: `feature_article` · topic: `public services` · band: `B2`

Reasons:

- `module` · stage `draft_schema` · code `schema_validation` · observed `slot_plan` · path `passages.0.paragraphs` — Conform to the supplied contract and blueprint.

## passage attempt 5

Validation status **Failed · schema_validation**. Model `nvidia/nemotron-3.5-lightning:free` → `nvidia/nemotron-3.5-lightning:free`. Duration `7623 ms`.

Error `schema_validation`.

Failure stage `schema_validation`.

~~~
[
  [
    "passages",
    0,
    "paragraphs"
  ]
]
~~~

Normalizations `unpack_passages`.

Usage `{"prompt_tokens": 1169, "input_tokens": 1169, "completion_tokens": 122, "output_tokens": 122, "total_tokens": 1291, "cached_input_tokens": 0, "uncached_input_tokens": 1169, "reasoning_tokens": 0, "non_reasoning_output_tokens": 122, "cost": 0}`.

~~~
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "The Quiet Crisis of Municipal Maintenance",
      "paragraphs": [
        {
          "ref": "a",
          "text": "Posters on the town hall wall listed collection days in bold letters. Residents checked the schedule before evening walks, noting the Thursday pickup for recycling and the Monday yard-waste round. The council website updated the list every autumn, but street-level posters rarely changed. A single plastic bin sat at the curb, its label faded but legible.}, {"
        }
      ]
    }
  ]
}
~~~

## passage attempt 5 rejected

Stage `draft_schema`. Reason `schema_validation`. Code `schema_validation`.

- `module` · stage `draft_schema` · code `schema_validation` · observed `slot_plan` · path `passages.0.paragraphs` — Conform to the supplied contract and blueprint.

~~~
[
  {
    "stage": "draft_schema",
    "code": "schema_validation",
    "entity": null,
    "path": [
      "passages",
      0,
      "paragraphs"
    ],
    "observed": "slot_plan",
    "category": "contract",
    "severity": null,
    "expected": "Conform to the supplied contract and blueprint."
  }
]
~~~
