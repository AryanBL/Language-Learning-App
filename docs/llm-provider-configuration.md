# Text model configuration

The backend uses OpenAI-compatible Chat Completions for text requests. Reading and Writing V3 use explicit diagnostic routes. The shared defaults remain available to writing practice, listening text and other text features. Listening audio has separate settings.

## Choose a provider

For a built-in provider, set `AI_DEFAULT_PROVIDER` to `openai`, `openrouter`, `deepseek`, `qwen`, `zai`, or `moonshot`. Set `AI_DEFAULT_MODEL` and the matching `<PROVIDER>_API_KEY`. The backend supplies the endpoint. Qwen uses the shared Singapore endpoint. For a regional or workspace-specific endpoint, configure a named provider and select the Qwen adapter. [Alibaba Cloud Model Studio endpoints](https://www.alibabacloud.com/help/en/model-studio/regions)

For one custom endpoint, select `custom`. Use a base URL or the full `/chat/completions` URL. Leave the key blank for anonymous access.

```dotenv
AI_DEFAULT_PROVIDER=custom
AI_DEFAULT_MODEL=kilo-auto/free
CUSTOM_BASE_URL=https://api.kilo.ai/api/gateway
CUSTOM_API_KEY=
CUSTOM_MAX_TOKENS_FIELD=max_tokens
```

With a local server, use its URL and served model ID. From Compose, use an address reachable from the API container. Use the Kilo Auto Free example with synthetic data. Kilo documents that upstream free routes may retain submitted content. [Kilo Gateway models and data handling](https://kilo.ai/docs/gateway/models-and-providers)

To configure multiple endpoints, give each one a name in `AI_CUSTOM_PROVIDERS`. Each entry accepts `base_url`, an optional default `model`, an optional `api_key`, and an optional `max_tokens_field` of `max_tokens` or `max_completion_tokens`. The generic adapter is the default. Set `adapter` to a built-in provider name when the endpoint uses that provider’s wire conventions.

```dotenv
AI_CUSTOM_PROVIDERS={"local":{"base_url":"http://inference:8000/v1","model":"new/local-model"},"qwen-workspace":{"base_url":"https://your-workspace.ap-southeast-1.maas.aliyuncs.com/compatible-mode/v1","adapter":"qwen","model":"qwen3.5-plus","api_key":"<workspace-key>"}}
AI_DEFAULT_PROVIDER=local
READING_REVIEW_PROVIDER=qwen-workspace
READING_REVIEW_MODEL=qwen3.5-plus
```

## Diagnostic routes

Each diagnostic section has one primary provider/model pair. Its independent reviewer has a separate pair that is required only while independent review is enabled. Give the reviewer its own named provider entry when it needs a different key.

```dotenv
READING_PROVIDER=main
READING_MODEL=your-reading-model
READING_INDEPENDENT_REVIEW_ENABLED=true
READING_REVIEW_PROVIDER=reviewer
READING_REVIEW_MODEL=your-reading-reviewer

WRITING_DIAGNOSTIC_V3_ENABLED=false
WRITING_PROVIDER=main
WRITING_MODEL=your-writing-model
WRITING_INDEPENDENT_REVIEW_ENABLED=true
WRITING_REVIEW_PROVIDER=reviewer
WRITING_REVIEW_MODEL=your-writing-reviewer
```

The Reading reviewer handles the independent blind review. Generation, required semantic checks, refinement and the report use the primary pair. Writing uses the primary pair for generation, task admission, validity, assessment, repairs, adjudication and report generation. Its reviewer independently checks task admission, language, sufficiency, relevance, linguistic judgments and narrative feedback. Disabling independent review skips the reviewer route and leaves mandatory checks and repairs active, so the reviewer pair may be omitted.

Put each provider's key on its `AI_CUSTOM_PROVIDERS` entry, or use the built-in provider's `<PROVIDER>_API_KEY` or `CUSTOM_API_KEY` setting. Stage-specific token limits, timeouts, sampling, output modes and request parameters remain available. Legacy per-operation credential aliases in `AI_CREDENTIALS` remain supported for existing deployments but are not needed for new configuration.

## Configure a request

Use `READING_GENERATION_`, `READING_REVIEW_`, or `READING_REFINEMENT_` before each stage suffix.

| Suffix | Behavior |
| --- | --- |
| `TEMPERATURE`, `TOP_P`, `TOP_K`, `FREQUENCY_PENALTY`, `PRESENCE_PENALTY` | Sends the configured sampling values. Blank values are omitted. |
| `THINKING`, `REASONING_EFFORT`, `THINKING_BUDGET` | Sends a boolean, a provider-specific effort name, or a positive token budget using the selected adapter’s conventions. Blank values are omitted. |
| `MAX_COMPLETION_TOKENS` | Defaults to `READING_MAX_COMPLETION_TOKENS` for review and refinement. Segmented generation uses `READING_PASSAGE_MAX_COMPLETION_TOKENS` and `READING_QUESTIONS_MAX_COMPLETION_TOKENS`. |
| `TIMEOUT_SECONDS`, `DEADLINE_SECONDS` | Timeout defaults to `READING_CALL_TIMEOUT_SECONDS`. The deadline defaults to the effective timeout and bounds the full request. |
| `OUTPUT_MODE` | Inherits `AI_OUTPUT_MODE` if blank. Set `auto`, `strict_json_schema`, `json_schema`, `json_object`, `function`, or `prompt_json`. |
| `REQUEST_PARAMETERS` | Optional JSON object of extra provider fields. Stage keys override keys in `AI_REQUEST_PARAMETERS`. JSON null and blank strings omit the field. |

Unknown models use `prompt_json` in auto mode. Explicit formats are available to unknown models, and any limitation is reported by the provider. Known presets can select stronger formats and check documented limits. `AI_MODEL_PROFILES` optionally maps a provider and model to a preset. For example, `{"custom:local-model":"json_schema"}` enables JSON Schema in auto mode for that model.

Use extra JSON for provider options such as a seed. Core fields such as the model, messages, streaming, and output format are controlled by the request configuration. Duplicate fields supplied by both a stage option and extra JSON are rejected. The generic adapter sends typed thinking options as `thinking`, `reasoning_effort`, and `thinking_budget`. Extra JSON can express other provider-specific wire shapes. Leave the typed setting blank if the JSON is meant to supply that same option.

## Migrate an existing .env

1. Remove `OPENAI_BASE_URL`, `OPENROUTER_BASE_URL`, `DEEPSEEK_BASE_URL`, `QWEN_BASE_URL`, `ZAI_BASE_URL`, and `MOONSHOT_BASE_URL`. Keep your API keys and provider model defaults.
2. If a removed variable pointed to a regional, workspace, or alternate host, move that URL to `CUSTOM_BASE_URL` or to a named entry in `AI_CUSTOM_PROVIDERS`. Move the endpoint’s key to `CUSTOM_API_KEY` or the matching named provider entry’s `api_key`. Point the affected diagnostic route or shared default to the new provider name. Set the entry’s `adapter` when you need the original provider’s wire conventions.
3. Set one primary provider/model pair for each diagnostic section and a reviewer pair only when its independent review is enabled. Replace old Reading generation, refinement, report and passage-model identity keys. Set `READING_INDEPENDENT_REVIEW_ENABLED` to the inverse of the old `READING_BYPASS_BLIND_REVIEW` setting.
4. Recreate the API container after editing `.env`. For a host-run backend, restart the process. From `backend`, inspect settings without sending a provider request.

```sh
python -m app.assessment.reading providers
python -m app.assessment.reading capabilities custom kilo-auto/free
python -m app.assessment.reading validate
```

## Implementation report

The shared resolver separates model defaults, endpoints, credentials, adapter selection, and optional capability presets. Registered providers retain their request conventions. Unknown IDs can use the same transport and response validation as known ones. Reading validates generated objects and applies its refinement and approval gates. Its independent blind review uses the optional reviewer route. Usage and cost are recorded when reported, with requested and reported model IDs captured separately.

Tests mock provider connections, including route selection, output modes, and parameter rejection. Offline validation checks configuration. Provider access, quota, parameter support, and model quality still depend on the endpoint. APIs using a different protocol require a dedicated adapter.

See the [reading operations guide](reading/README.md) for v2.6.0 budgets, recovery and replay.

Writing V3 is available only in development and test deployments when `WRITING_DIAGNOSTIC_V3_ENABLED=true`. Complete the calibration requirements before enabling learner-facing production use. Configure the private timeline directory with `WRITING_V3_ATTEMPT_LOG_DIRECTORY`. Compose mounts this directory on the API container. PostgreSQL retains the event ledger and checkpointed evidence. Restricted audit payloads expire 30 days after attempt closure.
