# Reading stage configuration

Set the provider and model explicitly for each Reading bank operation.

| Operation | Provider setting | Model setting |
| --- | --- | --- |
| Passage, passage repair, suitability, discovery and questions | `READING_GENERATION_PROVIDER` | `READING_GENERATION_MODEL` |
| Independent opportunity qualification and final blind review | `READING_REVIEW_PROVIDER` | `READING_REVIEW_MODEL` |
| Scoped question refinement | `READING_REFINEMENT_PROVIDER` | `READING_REFINEMENT_MODEL` |

`READING_PASSAGE_MODEL`, `READING_PASSAGE_REPAIR_MODEL` and `READING_QUESTIONS_MODEL` are optional overrides of the explicit generation route. Suitability and discovery use the questions model override when set. Their individual completion ceilings are selected by `READING_SUITABILITY_MAX_COMPLETION_TOKENS` and `READING_OPPORTUNITY_DISCOVERY_MAX_COMPLETION_TOKENS`. Qualification uses `READING_OPPORTUNITY_REVIEW_MAX_COMPLETION_TOKENS`. All stages enforce the current Reading contracts. Provider selection never inherits a shared text route. Reading learner feedback uses its separate `READING_REPORT_PROVIDER` and `READING_REPORT_MODEL` settings.

Use `python -m app.assessment.reading validate` from the backend to validate configuration locally. The command displays credential presence and effective provider and model. Keep credentials in the existing environment or credential aliases. Attempt logs record safe route metadata and qualitative provider errors.

The offline fixture route uses provider `fixture` and model `synthetic-v1` for all three bank operations. Clear stage output-mode and model-specific sampling or reasoning options when using this fixture route. Mocked transport tests cover provider wire modes. These results establish parsing and pipeline behavior.

## Active stage budgets

The default completion allowances are 3,500 tokens for passage authoring or paragraph repair, 16,000 for suitability, 12,000 for discovery, 14,000 for opportunity review, 8,000 for question authoring, and 12,000 for final blind review. Provider-specific settings still apply. The schema defines maximum record counts and text lengths. Prompts ask for concise content within those limits. A provider interruption or truncated JSON can leave no parseable records to recover, so the worker uses its bounded response retry.

Each of the six stages has an independent setting for up to three attempts including the initial
call. The settings are `READING_PASSAGE_ATTEMPTS`, `READING_SUITABILITY_ATTEMPTS`,
`READING_OPPORTUNITY_DISCOVERY_ATTEMPTS`, `READING_OPPORTUNITY_REVIEW_ATTEMPTS`,
`READING_QUESTION_ATTEMPTS` and `READING_INDEPENDENT_REVIEW_ATTEMPTS`. The worker charges transport,
response correction and semantic requests against their stage's remaining attempts and the existing
module operation, HTTP and time limits. It can skip advisory suitability to reserve the four
downstream operations.
