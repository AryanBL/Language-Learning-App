# Reading diagnostic configuration

Reading uses one primary provider/model pair and, when independent review is enabled, one reviewer pair.

| Operation | Provider setting | Model setting |
| --- | --- | --- |
| Passage, repair, suitability, discovery, questions, refinement and feedback | `READING_PROVIDER` | `READING_MODEL` |
| Independent opportunity qualification and final blind review | `READING_REVIEW_PROVIDER` | `READING_REVIEW_MODEL` |

Set `READING_INDEPENDENT_REVIEW_ENABLED=false` to skip the reviewer route. The reviewer provider and model are then not required and are ignored during validation. Each stage still has its own completion ceiling: `READING_PASSAGE_MAX_COMPLETION_TOKENS`, `READING_SUITABILITY_MAX_COMPLETION_TOKENS`, `READING_OPPORTUNITY_DISCOVERY_MAX_COMPLETION_TOKENS`, `READING_OPPORTUNITY_REVIEW_MAX_COMPLETION_TOKENS`, `READING_QUESTIONS_MAX_COMPLETION_TOKENS` and `READING_REVIEW_MAX_COMPLETION_TOKENS`. All stages enforce the current Reading contracts.

Each provider entry carries its own credential in `AI_CUSTOM_PROVIDERS` (or uses the built-in provider key). A separate named provider entry, such as `gapgpt-review`, can give the reviewer its own key. Per-operation `READING_*_CREDENTIAL_ALIAS` entries remain supported for existing deployments but are not needed for the standard one-pair-per-section setup.

Use `python -m app.assessment.reading validate` from the backend to validate configuration locally. The command displays credential presence and effective provider and model. Attempt logs record safe route metadata and qualitative provider errors.

The offline fixture route uses provider `fixture` and model `synthetic-v1` for both pairs. Clear stage output-mode and model-specific sampling or reasoning options when using this fixture route. Mocked transport tests cover provider wire modes. These results establish parsing and pipeline behavior.

## Active stage budgets

The default completion allowances are 3,500 tokens for passage authoring or paragraph repair, 16,000 for suitability, 12,000 for discovery, 14,000 for opportunity review, 8,000 for question authoring, and 24,000 for final blind review. Provider-specific settings still apply. The schema defines maximum record counts and text lengths. Prompts ask for concise content within those limits. A provider interruption or truncated JSON can leave no parseable records to recover, so the worker uses its bounded response retry.

Each of the six stages has an independent setting for up to three attempts including the initial
call. The settings are `READING_PASSAGE_ATTEMPTS`, `READING_SUITABILITY_ATTEMPTS`,
`READING_OPPORTUNITY_DISCOVERY_ATTEMPTS`, `READING_OPPORTUNITY_REVIEW_ATTEMPTS`,
`READING_QUESTION_ATTEMPTS` and `READING_INDEPENDENT_REVIEW_ATTEMPTS`. The worker charges transport,
response correction and semantic requests against their stage's remaining attempts and the existing
module operation, HTTP and time limits. It can skip advisory suitability to reserve the four
downstream operations.
