# Text model configuration

The backend uses OpenAI-compatible Chat Completions for text requests. Set a default provider and model in the root `.env`. Reading V2 can override them for generation, independent review, and refinement. Writing, listening text, and other text features use the shared default. Listening audio has separate settings.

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
AI_CUSTOM_PROVIDERS={"local":{"base_url":"http://inference:8000/v1","model":"new/local-model"},"qwen-workspace":{"base_url":"https://your-workspace.ap-southeast-1.maas.aliyuncs.com/compatible-mode/v1","adapter":"qwen","model":"qwen3.5-plus"}}
AI_DEFAULT_PROVIDER=local
AI_CREDENTIALS={"qwen-workspace":{"review":"<workspace-key>"}}
READING_REVIEW_PROVIDER=qwen-workspace
READING_REVIEW_CREDENTIAL_ALIAS=review
```

A blank stage provider inherits `AI_DEFAULT_PROVIDER`, which falls back to legacy `AI_PROVIDER`. A blank stage model uses the model for its selected provider. For the shared provider, the lookup is `AI_DEFAULT_MODEL` followed by its provider default. For another provider, the lookup is its `<PROVIDER>_MODEL` or the `model` in its named entry. Set the stage’s `MODEL` explicitly when that provider has no default. Generation model overrides apply only to generation.

### Reading V2 on Kilo Muse

With the anonymous Kilo endpoint above, pin the model for all three reading operations. This uses the Kilo adapter and keyed strict JSON schemas. Leave the stage `THINKING` settings blank.

```dotenv
READING_GENERATION_PROVIDER=custom
READING_GENERATION_MODEL=meta/muse-ember-1.1:free
READING_GENERATION_REASONING_EFFORT=low
READING_GENERATION_OUTPUT_MODE=strict_json_schema
READING_GENERATION_TEMPERATURE=0.25
READING_GENERATION_MAX_COMPLETION_TOKENS=12000
READING_REVIEW_PROVIDER=custom
READING_REVIEW_MODEL=meta/muse-ember-1.1:free
READING_REVIEW_REASONING_EFFORT=low
READING_REVIEW_OUTPUT_MODE=strict_json_schema
READING_REVIEW_TEMPERATURE=0.2
READING_REFINEMENT_PROVIDER=custom
READING_REFINEMENT_MODEL=meta/muse-ember-1.1:free
READING_REFINEMENT_REASONING_EFFORT=low
READING_REFINEMENT_OUTPUT_MODE=strict_json_schema
READING_REFINEMENT_TEMPERATURE=0.3
READING_CALL_TIMEOUT_SECONDS=360
READING_MAX_COMPLETION_TOKENS=50000
READING_KILO_FALLBACK=false
```

Recreate the API after changing `.env`. Run `docker compose exec -T api python -m app.assessment.reading validate` to confirm `custom`, the pinned model and `credential_present: false` for each operation. `READING_KILO_FALLBACK` is for OpenRouter as primary; it switches to anonymous Kilo Nemotron with reasoning disabled when OpenRouter is unavailable.

### Separate providers for generation, review, and refinement

Each reading operation can use a different provider and API key. The example below pins generation to Kilo Gateway, review to OpenRouter, and refinement to OpenCode Console. Put the real keys in `AI_CREDENTIALS` and `OPENROUTER_API_KEY`; do not commit them. The `READING_*_CREDENTIAL_ALIAS` variables select the stage credential from `AI_CREDENTIALS`.

```dotenv
AI_CUSTOM_PROVIDERS={"kilo":{"base_url":"https://api.kilo.ai/api/gateway","model":"nvidia/nemotron-3.5-super-vl:free","adapter":"custom","max_tokens_field":"max_tokens"},"opencode":{"base_url":"https://opencode.ai/inference/openai/v1","model":"deepseek-v4.1-flash","adapter":"custom","max_tokens_field":"max_tokens"}}
AI_CREDENTIALS={"kilo":{"generate":"<kilo-key>"},"opencode":{"refine":"<opencode-key>"}}
OPENROUTER_API_KEY=<openrouter-key>
READING_GENERATION_PROVIDER=kilo
READING_GENERATION_MODEL=nvidia/nemotron-3.5-super-vl:free
READING_GENERATION_CREDENTIAL_ALIAS=generate
READING_GENERATION_OUTPUT_MODE=strict_json_schema
READING_REVIEW_PROVIDER=openrouter
READING_REVIEW_MODEL=nvidia/nemotron-3.5-super-vl:free
READING_REVIEW_OUTPUT_MODE=strict_json_schema
READING_REFINEMENT_PROVIDER=opencode
READING_REFINEMENT_MODEL=deepseek-v4.1-flash
READING_REFINEMENT_CREDENTIAL_ALIAS=refine
READING_REFINEMENT_OUTPUT_MODE=prompt_json
```

All three stages use the provider’s public Chat Completions endpoint. OpenCode Console serves the OpenAI-compatible endpoint at `https://opencode.ai/inference/openai/v1`; free-tier OpenCode models require the OpenCode client, so direct API use selects a paid model ID such as `deepseek-v4.1-flash`. `prompt_json` is used for refinement to avoid assuming structured-output support for a model profile that is not registered in the backend; add a profile in `AI_MODEL_PROFILES` and use `strict_json_schema` when the selected model supports it.

## Configure a request

Use `READING_GENERATION_`, `READING_REVIEW_`, or `READING_REFINEMENT_` before each stage suffix.

| Suffix | Behavior |
| --- | --- |
| `TEMPERATURE`, `TOP_P`, `TOP_K`, `FREQUENCY_PENALTY`, `PRESENCE_PENALTY` | Sends the configured sampling values. Blank values are omitted. |
| `THINKING`, `REASONING_EFFORT`, `THINKING_BUDGET` | Sends a boolean, a provider-specific effort name, or a positive token budget using the selected adapter’s conventions. Blank values are omitted. |
| `MAX_COMPLETION_TOKENS` | Defaults to `READING_MAX_COMPLETION_TOKENS`. |
| `TIMEOUT_SECONDS`, `DEADLINE_SECONDS` | Timeout defaults to `READING_CALL_TIMEOUT_SECONDS`. The deadline defaults to the effective timeout and bounds the full request. |
| `OUTPUT_MODE` | Inherits `AI_OUTPUT_MODE` if blank. Set `auto`, `strict_json_schema`, `json_schema`, `json_object`, `function`, or `prompt_json`. |
| `REQUEST_PARAMETERS` | Optional JSON object of extra provider fields. Stage keys override keys in `AI_REQUEST_PARAMETERS`. JSON null and blank strings omit the field. |

Unknown models use `prompt_json` in auto mode. Explicit formats are available to unknown models, and any limitation is reported by the provider. Known presets can select stronger formats and check documented limits. `AI_MODEL_PROFILES` optionally maps a provider and model to a preset. For example, `{"custom:local-model":"json_schema"}` enables JSON Schema in auto mode for that model.

Use extra JSON for provider options such as a seed. Core fields such as the model, messages, streaming, and output format are controlled by the request configuration. Duplicate fields supplied by both a stage option and extra JSON are rejected. The generic adapter sends typed thinking options as `thinking`, `reasoning_effort`, and `thinking_budget`. Extra JSON can express other provider-specific wire shapes. Leave the typed setting blank if the JSON is meant to supply that same option.

## Migrate an existing .env

1. Remove `OPENAI_BASE_URL`, `OPENROUTER_BASE_URL`, `DEEPSEEK_BASE_URL`, `QWEN_BASE_URL`, `ZAI_BASE_URL`, and `MOONSHOT_BASE_URL`. Keep your API keys and provider model defaults.
2. If a removed variable pointed to a regional, workspace, or alternate host, move that URL to `CUSTOM_BASE_URL` or to a named entry in `AI_CUSTOM_PROVIDERS`. Move the endpoint’s key to `CUSTOM_API_KEY`, the named entry, or a named stage credential. Point the affected stage or shared default to the new provider name. Set the entry’s `adapter` when you need the original provider’s wire conventions.
3. If refinement previously relied on the generation model, set `READING_REFINEMENT_MODEL` explicitly or move the model to the shared default. If an unregistered model previously relied on strict schema output, set the output mode explicitly.
4. Recreate the API container after editing `.env`. For a host-run backend, restart the process. From `backend`, inspect settings without sending a provider request.

```sh
python -m app.assessment.reading providers
python -m app.assessment.reading capabilities custom kilo-auto/free
python -m app.assessment.reading validate
```

## Implementation report

The shared resolver separates model defaults, endpoints, credentials, adapter selection, and optional capability presets. Registered providers retain their request conventions. Unknown IDs can use the same transport and response validation as known ones. Reading still validates generated objects, requires independent review, and applies the same refinement and approval gates. Usage and cost are recorded when reported, with requested and reported model IDs captured separately.

Tests mock the provider connection, including anonymous Kilo requests, per-stage overrides, all output modes, and parameter rejection without retry or fallback. Offline validation checks configuration. Provider access, quota, parameter support, and model quality still depend on the endpoint. APIs using a different protocol require a dedicated adapter.

### Reading 2.3.0 with a paid compatible endpoint

Use `phase-metrics` for the provider model and operation before tuning output
caps and timeouts. Compare p50 and p95 for successful calls, inspect transport
failures separately, and include all four operations when sizing the module
deadline. The scoped re-review has its own cap and timeout settings. Output
caps should accommodate observed successful completion lengths with headroom.

Use a paid endpoint using the generic custom adapter:

- Keep `READING_TIMED_SKILL=2.3.0`.
- Set `READING_GENERATION_OUTPUT_MODE=json_object`,
  `READING_REVIEW_OUTPUT_MODE=json_object`, and
  `READING_REFINEMENT_OUTPUT_MODE=json_object` when the route supports JSON
  Object mode. The schema is still supplied in the system prompt; `json_object`
  only prevents malformed JSON syntax.
- Set `READING_GENERATION_REASONING_EFFORT=none`,
  `READING_REVIEW_REASONING_EFFORT=none`, and
  `READING_REFINEMENT_REASONING_EFFORT=none` to stop billable reasoning tokens
  from making each call take 40-120 seconds. On `gpt-6-luna`, `THINKING=false`
  was accepted but did not disable reasoning; `REASONING_EFFORT=none` did.
- Set `READING_CUSTOM_SPACING_SECONDS=0` to remove local spacing and
  `READING_CUSTOM_RETRY_BASE_SECONDS=2` to start exponential retries at about
  two seconds. Provider Retry-After headers continue to apply. The generic
  custom adapter controls these overrides; Kilo and built-in adapters keep
  their existing defaults.
- Keep quality-rejection retries responsive with
  `READING_REJECTION_BACKOFF_SECONDS=2` and size the worker deadlines below
  `READING_DIAGNOSTIC_WAIT_SECONDS` so a stuck provider fails visibly instead
  of silently consuming the whole wait budget.

The [GapGPT model list](https://aigap.app/platform-v2/pricing) lists
`gpt-6-luna`. An isolated run received HTTP 404 when requesting `gpt-luna-6`.
On the GapGPT route, both `response_format: {"type":"json_object"}` and
`reasoning_effort: "none"` were verified to be accepted and to eliminate
reasoning tokens.
