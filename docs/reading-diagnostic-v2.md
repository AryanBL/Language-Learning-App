# Reading diagnostic v2

Reading V2 uses a private, independently reviewed module bank, deterministic scoring, and staged routing. Both standalone and combined diagnostics use the same reading attempt lifecycle. The refinement started from clean branch `reading-diagnostics-refinement` at `a116651`, with migration 008 and the original V2 routing already in place.

## Rollout and API

Run `python -m app.migrate` from `backend` before deploying this application version. Migration 008 introduced the module bank and delivery history. Forward-only migration 009 adds the immutable attempt configuration, guards compatible deliveries and submissions, and requires completed pinned reports to identify that configuration. Legacy reading, writing, and listening keep their five-response lifecycle. `READING_DIAGNOSTIC_V2_ENABLED` defaults to `false` and controls new starts.

Pre-009 V2 attempts have no reliable snapshot of the configuration at start. Their configuration stays null. Completed reports are served as stored, and unfinished attempts show `configuration_unavailable` and return HTTP 409 on assignment or submission. Learners can archive the standalone attempt or its combined diagnostic and start again. Exposure and submitted evidence stay in the database. Accepted bank modules from migration 008 can still be selected if their frozen review and generation or refinement provenance matches the requested configuration.

The attempt response has a nullable `reading` field. The reading field shows assignment state, progress, the current delivery's public module and the final provisional evidence. The legacy process and single-item submission endpoints remain in use for historical attempts.

| Method and path | Request and behavior |
| --- | --- |
| `POST /api/attempts/{id}/reading/stage` | `{"stage":1}` assigns from the bank and records delivery and exposure atomically. Repeating the request for the active stage returns the same delivery. An exhausted compatible bank returns 503. |
| `GET /api/attempts/{id}` | Reads the existing assignment or indicates that a stage is ready for assignment. |
| `POST /api/attempts/{id}/reading/stages/{stage}/submit` | Supplies the delivery ID and one response per scoring unit. Use `{"status":"answered","answer":"…"}` or `{"status":"learner_skipped"}`. An absent or technically missing unit returns 409 and leaves the stage open. An identical submitted payload can be replayed. |
| `POST /api/attempts/{id}/reading/archive` | An empty body archives an unfinished standalone reading attempt. Combined readings use the existing diagnostic archive endpoint. |

Learners can move between both passages and edit responses until they confirm the stage. Confirmation makes every unanswered unit an explicit skip. Drafts are browser-tab session storage, and the assignment and submitted stages are persisted in PostgreSQL. Reading is untimed. Item-level keys, evidence and reviewer notes stay private. A standalone report appears when reading completes. In a combined diagnostic its evidence appears on completion of the full diagnostic. An abandoned attempt still excludes the passages, modules and available duplicate clusters it exposed. A retake uses the same screening policy and fresh material. Retakes can start immediately after completion or archive.

Normal retirement prevents new delivery. Invalidation also blocks unfinished readings that used the material. Recovery voids the affected stage and any subsequent live stages transactionally, retains their exposure and submitted answers for audit, and assigns a replacement compatible with the original snapshot. A change to boundary evidence requires corroboration before a proficiency estimate can be published.

## Assessment version management

Each V2 start saves the reading rubric, skill version and asset hashes, competency taxonomy version and hash, the output contract version, routing and scoring versions, and all seven validated blueprint definitions and hashes. The manifest includes per-blueprint source digests for generation, review and refinement. Standalone and combined starts use the same snapshot builder. Replaying a start reuses the already pinned attempt.

On assignment and submission, the bank and database guard check the module language, skill version, blueprint version and hash, scoring policy, competency groups, and frozen generation or refinement and blind-review traces against the snapshot. The backend reads mandatory competency groups from the stored blueprint definition. Runtime registries select the retained routing and scoring code and the module and answer-key decoder. Each scored delivery records the two policy versions, and the database rejects a submission with missing or mismatched policy versions. A deployment can change the current settings and files while a pinned attempt continues with compatible bank content. If the required implementation or snapshot is unavailable, the attempt reports `configuration_unavailable` and returns HTTP 409 for new work. Restoring the matching implementation allows a pinned attempt to resume.

New reports store the rubric, skill, blueprint, competency, output-contract, routing, and scoring identifiers and the relevant public hashes. Completed reports are served from their stored evidence even when a runtime version is unavailable. The private snapshot and module provenance stay server-side.

When introducing a new runtime version, add a registry entry and retain existing implementations and compatible decoders for unfinished attempts. Add a new snapshot schema if its shape changes. Retain the source bundles and hashes used by earlier compatible banks. Each attempt saves the blueprint definitions and digests needed for delivery and scoring. Stocking new material uses the active skill release and its own compatibility pins.

## Stocking the bank and configuring text providers

Reading V2 stocks its private bank outside learner HTTP requests. Each generation, review and refinement operation resolves its own validated provider configuration. Every approved module passes draft validation, canonical assembly, canonical validation, independent review and the existing duplicate and compatibility checks. Learner attempts pin their educational configuration.

### Drafts, deterministic assembly, and review

The stocking CLI still generates one module at a time. Each passage and question has a backend-owned allocation slot. The draft supplies the passages, questions, distractors, answer choices, exact excerpts, and educational justifications. Python fills canonical IDs, metadata, word counts, offsets, fixed English and French TFNG labels, and required storage fields. References use short symbols scoped to their passage, question, or heading group. An excerpt must match exactly once in the named paragraph. A longer exact excerpt can resolve ambiguity.

```mermaid
flowchart LR
    subgraph Before
      A[Model writes canonical Candidate] --> B[Canonical validation]
      B --> C[Blind model writes canonical Review]
      C --> D[Review agreement and duplicate check]
      D --> E[Approved bank]
    end
    subgraph After
      F[Model writes slot-based draft] --> G[Python assembles Candidate]
      G --> H[Canonical validation]
      H --> I[Blind model reviews public projection]
      I --> J[Python assembles Review]
      J --> K[Review agreement and duplicate check]
      K --> L[Approved bank]
      H -. Scoped candidate defect .-> M[Refiner returns replacement draft]
      K -. Scoped review defect .-> M
      M --> G
    end
```

Draft answer branches distinguish option selections, matching headings, TFNG judgments, and arrays of extractive variants. A TFNG `NOT_GIVEN` response lists the searched paragraphs and explains the absence of both support and contradiction. Ordinary textual evidence carries exact excerpts without absence-search fields. Reference questions link the public expression and selected referent. The reviewer returns one independent extract for an extractive item or may report ambiguity, unanswerability, insufficient evidence, or reliance on outside knowledge. Python resolves reviewer evidence using public content before the existing canonical agreement checks run.

Malformed reviewer responses can receive one retry against the same public projection, within the module call cap. Structured defects carry a stage, stable code, safe field path and affected slot when available. Refinement receives the prior typed draft, the affected dependency scope, and relevant blind findings. The assembler enforces unchanged passage, question, answer and evidence data outside that scope, retains IDs for identical public objects and rewires affected dependencies. Mandatory fresh review and the existing duplicate and compatibility gates still apply.

Skill `1.1.0` is active. The runtime can load the exact archived `1.0.0` assets under their original logical paths. Existing pins, canonical contracts, blueprints, taxonomy, scores, and frozen reports retain their original versions. New material uses the new skill hashes. An older pinned attempt continues with eligible older inventory. If it runs out, archive the attempt and start a new one using the current pin.

Edit the root `.env` using [`.env.example`](../.env.example) as the reference. Set a shared provider and model. Generation, review and refinement can override either value and use the selected provider’s endpoint and credentials. See the [provider configuration and migration guide](llm-provider-configuration.md). Reading V2 scoring and adaptive routing run in the backend without model calls. Recreate the API and worker containers after editing settings.

### Bank operations

The worker checks compatible counts again before each generation because an operator or
the terminal harness may have filled the gap during an earlier request. Each cycle takes
a fresh configuration snapshot. After a provider outage the next cycle resumes from
the stored inventory. Kilo's `PROMOTION_MODEL_LIMIT_REACHED` response ends the batch
with `promotion_quota_exhausted` rather than spending retries on the anonymous quota.
Use `inventory --language fr` to check remaining gaps; `replenish --language fr --limit 6`
limits a cycle to six jobs, each with its own attempt and deadline limits.

Migration 010 adds shared provider cooldown state. The allocator checks family and competency pairs jointly across both passages. On strict Muse Ember and Kilo routes, refinements return only the scoped slots. Python merges these into the validated source draft before normal validation and independent review. Other adapters retain the complete replacement contract.

```sh
docker compose up -d --build api
docker compose exec -T api python -m app.assessment.reading inventory
docker compose exec -T api python -m app.assessment.reading metrics
# One bounded top-up for a waiting learner or low stock:
docker compose exec -T -e RUN_LIVE_AI_TESTS=1 api python -m app.assessment.reading replenish --language en --blueprint B2 --limit 1
# Optional ongoing generation, at most two jobs per cycle:
RUN_LIVE_AI_TESTS=1 docker compose --profile reading-bank up -d reading-worker
# Alternatively, only serve unmet English learner demand:
RUN_LIVE_AI_TESTS=1 READING_WORKER_LANGUAGE=en READING_WAITING_ONLY=1 docker compose --profile reading-bank up -d reading-worker
docker compose --profile reading-bank stop reading-worker
```

`waiting: true` means at least one active, current-configuration attempt needs a
stage for which the profile has no eligible module. These stages take priority
even above the shared target. `replenish --waiting-only` skips ordinary top-ups.
The worker checks demand every 30 seconds between jobs and checks shared targets
every 30 cycles, with a five-minute backoff after failed batches. The browser
retries assignment of the same stage every 15 seconds for up to five minutes,
then offers a manual retry. Reopening the attempt also works after replenishment.

The worker shares the API image and requires the database migrations to be applied. It counts non-fixture, accepted, current-snapshot inventory (five screening, three per band, per language by default). These are shared totals, not a guarantee of eligibility for a particular learner: previous exposure still excludes a module. Overlapping workers skip the cycle via a PostgreSQL session lock. A failed job never publishes a candidate. Metrics are grouped by language, blueprint and requested routes; missing cost is unknown, not zero. The terminal harness reports the request and content limits and checks the attempt pin before requesting new content. `--reuse-backend` skips Compose rebuilds while other operators are running.

```sh
docker compose up -d --build --force-recreate api
docker compose exec api python -m app.assessment.reading validate
```

From `backend`, the equivalent offline inspection commands are:

```sh
python -m app.assessment.reading providers
python -m app.assessment.reading capabilities qwen qwen3.5-plus
python -m app.assessment.reading validate
```

The validator prints effective generation, review and refinement settings and credential presence. It exits with status 2 when settings are invalid or a required credential is missing. Presence checks are local. Access, quotas, regional model availability and the provider's handling of the full request require a live call.

### Environment precedence and parameters

| Variables | Behavior |
| --- | --- |
| `AI_DEFAULT_PROVIDER`, `AI_PROVIDER` | `AI_DEFAULT_PROVIDER` selects the default text provider. A blank default inherits the legacy `AI_PROVIDER`, which defaults to `openai`. The fixture provider requires `APP_ENVIRONMENT=development` or `test`. |
| `AI_DEFAULT_MODEL`, `<PROVIDER>_MODEL` | The default provider uses `AI_DEFAULT_MODEL` then its own model default. A stage that selects a different provider uses that provider’s model default or its explicit stage model. |
| `<PROVIDER>_API_KEY`, `CUSTOM_BASE_URL`, `AI_CUSTOM_PROVIDERS` | Built-in providers use internal endpoints and require a key. Custom endpoints can use a key or run anonymously. Configure a custom endpoint for any regional or workspace URL. |
| `AI_CREDENTIALS`, `READING_<OP>_CREDENTIAL_ALIAS` | The optional JSON map has shape `{"qwen":{"review_account":"API_KEY_VALUE"}}`. Set the operation's alias to `review_account`. A named alias must exist for that provider. A blank alias uses its standard key. |
| `AI_MODEL_PROFILES` | Optional JSON map from `provider:model` to a registered model of that provider or to a custom preset. Use `{}` when unused. |
| `READING_<OP>_PROVIDER`, `READING_<OP>_MODEL` | Highest precedence for provider/model selection. Replace `<OP>` with `GENERATION`, `REVIEW` or `REFINEMENT`. |
| `READING_<OP>_TEMPERATURE`, `TOP_P`, `TOP_K`, `FREQUENCY_PENALTY`, `PRESENCE_PENALTY` | Use the full operation prefix for each suffix. A blank value leaves sampling to the selected model. Capability inspection reports bounds, including exclusive endpoints and restrictions in thinking mode. |
| `READING_<OP>_THINKING`, `REASONING_EFFORT`, `THINKING_BUDGET` | Optional boolean toggle, named effort and positive token budget. Blank fields leave defaults to the model. A fixed mode can omit the toggle and use its documented effort setting. Unsupported effort names, including DeepSeek compatibility names that remap effort, fail validation. A thinking budget must leave room for the visible answer within the completion limit. |
| `READING_<OP>_MAX_COMPLETION_TOKENS`, `TIMEOUT_SECONDS`, `DEADLINE_SECONDS` | Max tokens inherit `READING_MAX_COMPLETION_TOKENS` (9000). The request timeout inherits `READING_CALL_TIMEOUT_SECONDS` (30 s) and limits HTTP phases, with at most 5 s for connect. The overall request deadline inherits the operation's effective timeout and limits the entire exchange even if chunks keep arriving. Operation times support fractional seconds up to 1800. |
| `READING_<OP>_OUTPUT_MODE` | Blank inherits `AI_OUTPUT_MODE`. In `auto`, known capabilities select the first applicable mode and unknown models use `prompt_json`. Explicit modes are available to unknown models. Explicit values are `strict_json_schema`, `json_schema`, `json_object`, `function` and `prompt_json`. The fixture selects its local mode automatically. |
| `AI_REQUEST_PARAMETERS`, `READING_<OP>_REQUEST_PARAMETERS` | Optional JSON objects of additional wire parameters. Stage keys override global keys. |
| `READING_GENERATION_ATTEMPTS`, `READING_MAX_CALLS_PER_MODULE` | Three candidates and six content operations by default. Timeouts and connection failures count conservatively; an explicit rate limit does not use a content operation. A new draft or patch reserves room for blind review. |
| `READING_MAX_HTTP_ATTEMPTS`, `READING_MODULE_DEADLINE_SECONDS` | Separate hard attempt cap (defaults to the content cap if omitted, example 12) and wall-clock request budget (default 900 seconds, including waits). Blocked circuit attempts also count against the attempt cap. |
| `READING_FREE_SPACING_SECONDS`, `READING_KILO_FALLBACK` | Shared database pacing for Muse and Kilo strict routes (15 seconds by default). Two consecutive outages open a cooldown before a probe. Opt-in fallback switches the trace to the anonymous Kilo Nemotron Super VL free route on repeated OpenRouter outages. No primary credentials are forwarded. |
| `AI_PRICING`, `AI_LOG_USAGE`, `AI_LOG_COST`, `AI_LOG_REQUEST_METADATA` | Optional explicit flat prices, plus INFO log switches (all true by default). Private bank provenance retains available usage regardless of switches. Use `{}` when pricing overrides are unused. These INFO logs omit prompts, responses, key aliases and authorization data. See [private diagnostic traces](reading-diagnostic-v3.md#diagnosing-a-slow-stage) for opt-in request and response files. |
| `AUDIO_PROVIDER`, `OPENAI_AUDIO_API_KEY`, `OPENAI_AUDIO_MODEL`, `OPENAI_AUDIO_VOICE` | Audio has its own selector and optional key, with `OPENAI_API_KEY` as the legacy fallback. A blank audio selector preserves legacy fixture audio when `AI_PROVIDER=fixture`; otherwise it selects OpenAI Realtime. |
| `READING_DIAGNOSTIC_V2_ENABLED` | Defaults to `false`. This controls new learner attempts. The operator CLI can stock the bank before rollout. |

`strict_json_schema` sends the compatible strict subset of the reading contract. `json_schema` supplies the full JSON Schema to an endpoint that supports that mode. `json_object` sends the full schema in the system prompt and requests a JSON object. `function` forces one named submission function and reads its arguments as data without running a tool. `prompt_json` supplies the full schema and asks for a bare JSON object when the model/mode lacks a dedicated output constraint. The compiled skill stays at the start of the system message. Requests preserve stable prefixes for provider caching and carry only the context for the current operation.

The template leaves Reading V2 disabled and shows a free-model configuration. OpenRouter requires `OPENROUTER_API_KEY` even for Muse Ember 1.1 Free. The app sends one specific model ID per operation, and its OpenRouter adapter disables provider fallback. Free routes are subject to availability and rate limits. [OpenRouter Muse Ember 1.1 API](https://openrouter.ai/meta/muse-ember-1.1:free/api).

### Provider capability matrix

The table describes registered profiles. The CLI shows exact model IDs, limits and settings by model. The same provider may expose other model families or transports.

| Provider and example model | Context / completion cap in tokens | Auto output | Thinking and sampling | Cache and usage |
| --- | --- | --- | --- | --- |
| OpenAI `gpt-4.1-mini` | 1,047,576 / 32,768 | Strict schema | Temperature 0–2, top-p and both penalties | Automatic cache reads, token details |
| OpenAI `gpt-5-mini` | 400,000 / 128,000 | Strict schema | Fixed reasoning mode with `minimal/low/medium/high` | Automatic cache reads, reasoning counts |
| DeepSeek `deepseek-flash`, `deepseek-v4-pro` | 1,000,000 / 393,216 | JSON object | Thinking on by default, switchable, `low/high/max`. Temperature works with thinking off. Flash top-p works only with thinking on at 0.95–1. Pro top-p works only with thinking off. | Automatic cache read/miss, reasoning counts |
| Model Studio `qwen3.5-plus` | 1,000,000 / 65,536 profile cap | JSON object with thinking off. Prompt JSON with thinking on. | Toggle and thinking budget. Temperature [0,2), top-p, top-k 0–100, and penalties. | Cached inputs and detailed usage when reported |
| Z.ai `glm-5.3` | 1,000,000 / 131,072 | JSON object | Always thinking, `low/high/max`, temperature 0–1 and top-p 0.01–1 | Cache read and aggregate tokens |
| Moonshot `kimi-k3.1-pro` | 1,000,000 / provider-selected maximum | Strict schema | Always thinking, `low/high/max` | Implicit prefix caching and cache-write details |
| OpenRouter `openai/gpt-4.1-mini`, `openai/gpt-5-mini` | See the corresponding OpenAI profiles | Strict schema | Profile-specific OpenAI sampling settings or nested reasoning effort | Routed caching, reasoning and reported account cost when returned |
| OpenRouter `meta/muse-ember-1.1:free` | 1,048,576 / 524,288 | Strict schema | Temperature 0–2 and nested reasoning effort. Leave thinking and budget blank. | Routed caching, reasoning and reported cost when returned |
| Custom | Endpoint-specific | Prompt JSON with the default `chat` preset | Explicit sampling, reasoning and output options are sent to the endpoint | Aggregate tokens and compatible usage fields when returned |
| Fixture `synthetic-v1` | Local | Synthetic candidate and review | All three reading operations must use fixture mode together. | Zero HTTP requests. A fixture module is identified in provenance. |

Wire references for the matrix are the [OpenAI Chat Completions reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create), [OpenAI GPT-4.1 mini](https://developers.openai.com/api/docs/models/gpt-4.1-mini), [OpenAI GPT-5 mini](https://developers.openai.com/api/docs/models/gpt-5-mini), [DeepSeek reasoning controls](https://api-docs.deepseek.com/guides/thinking_mode/), and [DeepSeek models and limits](https://api-docs.deepseek.com/quick_start/pricing/).

Additional wire references are [Model Studio Chat Completions](https://www.alibabacloud.com/help/en/model-studio/qwen-api-via-openai-chat-completions), [Qwen structured output](https://www.alibabacloud.com/help/en/model-studio/qwen-structured-output), [Z.ai GLM-5.3](https://docs.z.ai/guides/llm/glm-5.3), [Z.ai Chat Completions](https://docs.z.ai/api-reference/llm/chat-completion), [Kimi Chat Completions](https://platform.kimi.ai/docs/api/chat), [Kimi structured output](https://platform.kimi.ai/docs/guide/response_format), [OpenRouter Chat Completions](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion), [OpenRouter usage](https://openrouter.ai/docs/cookbook/administration/usage-accounting), and [vLLM compatibility](https://docs.vllm.ai/en/v0.33.0/serving/online_serving/openai_compatible_server/).

### Example configurations

Apply one row at a time and clear any stage settings inherited from a previous experiment. The built-in Qwen adapter uses the shared Singapore endpoint. Configure a named custom endpoint with `adapter: "qwen"` if your workspace or region requires a dedicated URL. [Model Studio endpoint reference](https://www.alibabacloud.com/help/en/model-studio/regions)

| Experiment | Settings to paste, one assignment per line |
| --- | --- |
| OpenAI only | `AI_DEFAULT_PROVIDER=openai` <br> `AI_DEFAULT_MODEL=gpt-4.1-mini` |
| DeepSeek only | `AI_DEFAULT_PROVIDER=deepseek` <br> `AI_DEFAULT_MODEL=deepseek-flash` <br> `READING_GENERATION_THINKING=false` <br> `READING_REVIEW_THINKING=false` <br> `READING_REFINEMENT_THINKING=false` |
| Qwen only | `AI_DEFAULT_PROVIDER=qwen` <br> `AI_DEFAULT_MODEL=qwen3.5-plus` <br> `READING_GENERATION_THINKING=false` <br> `READING_REVIEW_THINKING=false` <br> `READING_REFINEMENT_THINKING=false` |
| DeepSeek generation + Qwen review | Use DeepSeek-only, then set `READING_REVIEW_PROVIDER=qwen` and `READING_REVIEW_MODEL=qwen3.5-plus`. |
| Qwen generation + DeepSeek review | Use Qwen-only, then set `READING_REVIEW_PROVIDER=deepseek` and `READING_REVIEW_MODEL=deepseek-flash`. |
| Independent refinement | Use OpenAI-only, then set `READING_REFINEMENT_MODEL=gpt-5-mini` <br> `READING_REFINEMENT_REASONING_EFFORT=low` <br> `READING_REFINEMENT_MAX_COMPLETION_TOKENS=16000` <br> `READING_REFINEMENT_TIMEOUT_SECONDS=120` <br> `READING_REFINEMENT_DEADLINE_SECONDS=150`. |
| OpenRouter | `AI_DEFAULT_PROVIDER=openrouter` <br> `AI_DEFAULT_MODEL=openai/gpt-4.1-mini` |
| Kilo Auto Free | `AI_DEFAULT_PROVIDER=custom` <br> `AI_DEFAULT_MODEL=kilo-auto/free` <br> `CUSTOM_BASE_URL=https://api.kilo.ai/api/gateway` <br> `CUSTOM_API_KEY=`. Use synthetic data. |
| Generic Chat Completions | `AI_DEFAULT_PROVIDER=custom` <br> `CUSTOM_BASE_URL=http://127.0.0.1:8001/v1` <br> `CUSTOM_MODEL=local-instruct`. Use the actual model ID and a network address reachable from the API container. For a compatible vLLM model, optionally set `AI_MODEL_PROFILES={"custom:local-instruct":"vllm"}`. |
| Offline fixtures | `APP_ENVIRONMENT=development` <br> `AI_DEFAULT_PROVIDER=fixture` <br> `AUDIO_PROVIDER=fixture` if testing listening too. Use a disposable database for synthetic bank content. |
| Z.ai | `AI_DEFAULT_PROVIDER=zai` <br> `AI_DEFAULT_MODEL=glm-5.3` <br> `READING_GENERATION_REASONING_EFFORT=low` <br> `READING_REVIEW_REASONING_EFFORT=low` <br> `READING_REFINEMENT_REASONING_EFFORT=low` |
| Moonshot | `AI_DEFAULT_PROVIDER=moonshot` <br> `AI_DEFAULT_MODEL=kimi-k3.1-pro` <br> `READING_GENERATION_REASONING_EFFORT=low` <br> `READING_REVIEW_REASONING_EFFORT=low` <br> `READING_REFINEMENT_REASONING_EFFORT=low` |

For a smoke test with explicit authorization and a dedicated database, migrate, validate, then generate one module. The same command uses any live configuration above.

```sh
python -m app.migrate
python -m app.assessment.reading validate
RUN_LIVE_AI_TESTS=1 python -m app.assessment.reading generate en screening
python -m app.assessment.reading trace TRACE_ID
```

In Compose, run the live invocation as `docker compose exec -e RUN_LIVE_AI_TESTS=1 api python -m app.assessment.reading generate en screening`. Omit the live opt-in for the fixture configuration. Generate enough independently reviewed modules for retakes and multiple visits to each band before enabling the delivery flag. Retirement is available through `python -m app.assessment.reading retire MODULE_ID`. Add `--invalidate` to replace material in unfinished attempts.

### Offline fixture verification and controlled free live probe

From `backend`, point `PROFILE_TEST_DATABASE_URL` at a disposable PostgreSQL database or a development database where the test user can create its own isolated schemas. Use eSpeak NG for the listening fixture tests.

```sh
python -m app.assessment.reading validate
python -m pytest -q tests/test_reading_drafts.py tests/test_reading_skill.py
python -m pytest -q tests/test_reading_v2.py tests/test_text_ai.py
ruff check .
mypy app
python -m pytest -q
BROWSER_READING_V2=1 PYTHONPATH=. python tests/browser/run.py
PYTHONPATH=. python tests/browser/run.py
```

After explicit authorization, run **one** controlled round from `backend` in the development environment. The probe creates its own schema, verifies the chosen OpenRouter endpoint, current zero prices, supported parameters and remaining quota, pins one route without fallback, and counts all inference POSTs against the lower of 12 or the remaining allowance. It stops upon a rate limit or a repeated defect. The default sequence is English screening, French screening, English A1, French B1, then English C2 if the prior samples were approved. Successful screening results exercise real assignment and the same-profile exposure restriction against a synthetic profile in the probe schema.

```sh
PYTHONPATH=. RUN_LIVE_AI_TESTS=1 python tests/reading_live_probe.py --authorized --route meta
```

For a single-language screening run, use one of the following **instead of** the full round. Treat separate invocations as separate budgets.

```sh
PYTHONPATH=. RUN_LIVE_AI_TESTS=1 python tests/reading_live_probe.py --authorized --route meta --screening en
PYTHONPATH=. RUN_LIVE_AI_TESTS=1 python tests/reading_live_probe.py --authorized --route meta --screening fr
```

| Probe operation | Reasoning effort | Temperature | Completion limit | HTTP timeout / overall deadline |
| --- | --- | --- | --- | --- |
| Generation | low | 0.25 | 12,000 | 120 s / 180 s |
| Review | medium | Provider default | 12,000 | 180 s / 240 s |
| Refinement | low | 0.30 | 12,000 | 120 s / 180 s |

All three overrides use Muse Ember 1.1 Free and strict JSON Schema. They apply only to the probe process. Provider availability, model quality, latency, and approval reliability require live evidence. [OpenRouter model metadata](https://openrouter.ai/api/v1/models) · [OpenRouter account limits](https://openrouter.ai/docs/api/reference/limits).

Set `RD_PROBE_SCHEMA` and `RD_TRACE_ID` to the values printed by the probe. Its result includes sanitized rejection records with stage, code, scope, token usage and latency. To re-read a trace with the same development database connection:

```sh
PGOPTIONS="-c search_path=${RD_PROBE_SCHEMA}" python -m app.assessment.reading trace "$RD_TRACE_ID"
```

To list rejected candidates in the probe schema with a shell-exported development `DATABASE_URL`:

```sh
PGOPTIONS="-c search_path=${RD_PROBE_SCHEMA}" psql "$DATABASE_URL" -X -c \
  "SELECT id, blueprint_id, provenance->>'trace_id' AS trace_id, provenance->'defects' AS defects FROM reading_modules WHERE status='rejected' ORDER BY generated_at;"
```

### Usage, trace inspection and limits

Each trace records canonical and draft versions, model identity, the transmitted reasoning settings, output mode, available finish and upstream information, request and operation latency, per-operation retries, and validation, review, duplicate and acceptance outcomes. Historical records retain the fields that were available at the time. `trace TRACE_ID` reads each candidate row and its operations. The latest row includes cumulative known token/cost totals and the number of observations contributing to each metric. A missing field is unknown. A reported zero remains zero. Legacy prompt, completion and total token counts are retained. The non-reasoning count subtracts reasoning from inclusive output tokens, and cache read and cache-write counts are subtracted before estimating uncached input.

OpenRouter account charges are stored separately from optional estimates. For example, the following records manually supplied flat test rates per million tokens:

```dotenv
AI_PRICING={"openai:gpt-4.1-mini":{"input":0.4,"output":1.6,"cached_input":0.1}}
```

Set rates for the actual account and pricing tier. The trace retains rates used for estimates. The estimator leaves out totals when the required cache breakdown is unavailable. Tiered, regional, time-of-day, and account discounts require the applicable rates or provider billing records.

A single adapter call issues at most one HTTP request. OpenRouter requires parameter-compatible routes and has upstream fallback disabled. The backend validates known completion/context limits without counting the exact compiled prompt with each provider's tokenizer. Providers still enforce total context, endpoint eligibility and schema/compiler limits. Ordinary tests use mocked responses and fixtures. Model Studio is the verified Qwen API family. QwenCloud-specific behavior, alternate text transports, server-sent-event streaming, explicit cache-write requests and undocumented Kimi/GLM controls are outside the current profiles.

The reading transport caps response bodies at 2 MiB. A provider can return an oversized response even when the configured token limit is valid. The trace records the corresponding error and any usage available from a successfully decoded response.

The duplicate scan uses normalized passage hashes and five-word shingle similarity against accepted and retired content in the same language. Similarity is a signal with an initial threshold of 0.72. Semantic comparison is injectable at the bank boundary. The operator CLI ships with its semantic status set to `unavailable`. Synthetic fixtures provide technical test data.

## Provisional policies and calibration

The routing and deterministic scoring policy versions are `reading-routing-2` and `reading-objective-1`. The active skill version is 1.1.0. Blueprint, taxonomy, canonical candidate/review and independent draft contract versions are 1.0.0. Objective scoring retains the existing answer-key and normalization rules. Classification also records how many units on each passage the learner answered.

- A full module supports its band with at least 6/8, at least 2/4 on each passage, and a correct response in each mandatory competency group. Strong performance requires at least 7/8 and 3/4 per passage. A strong score with a missing group is classified as `strong_unsupported`.
- Weak evidence requires at least three answered units on each passage and either at most 4/8 overall or at most 1/4 on one passage. Other unsupported outcomes are indeterminate. Explicit skips contribute no correct units. Missing technical responses leave the stage unscored and open. Screening can use raw scores to choose a starting band. A screening conflict requires at least three answers on the A2 passage.
- A same-band conflict requires both a supporting module and a weak module. A fresh Stage 4 module at that band can resolve the conflict by providing a second supporting result or a second weak result with passage scores within one point. Two weak results remove that band's support. An indeterminate or strong-but-unsupported result cannot decide the conflict. A lone supporting confirmation against prior weakness produces a tie.
- The policy also checks higher support against lower weakness, screening conflicts, severe passage disparity (4/4 alongside at most 1/4 on a weak module), and boundary changes after replacement. A screening conflict clears with effective B1 support or with weak B1 and lower-band support. A severe disparity requires a same-band decisive Stage 4 with scores within one point. A changed boundary requires Stage 4 to agree with earlier decisive evidence at the affected band. Each remaining contradiction prevents placement.
- Below A1 requires two distinct, fully answered, weak A1 modules with passage scores within one point on each. All other full modules must also be weak and no contradiction may remain. This is a conservative provisional reporting rule for the tested A1 threshold.

Apply the first matching row within the relevant stage.

| Completed stage | Evidence | Next decision |
| --- | --- | --- |
| 1 | A2 ≤1 and B1 ≤1 | Test A1 |
| 1 | A2 ≥3 and B1 ≤1 | Test A2 |
| 1 | A2 ≥2 and B1 ≥3 | Test B2 |
| 1 | Other screening result | Test B1 |
| 2 or 3 | Significant contradiction | Target the unresolved band. Prioritize a same-band conflict, then lower-band weakness against higher support, screening, passage disparity, and replacement. Band ties are resolved deterministically. |
| 2 or 3 | Strong with a missing competency group, or the current band has such evidence and no band is supported | Confirm at the same band. Prefer eligible modules with more units covering the missing groups. |
| 2 or 3 | Strong and supported, and the next higher band is untested | Test that higher band |
| 2 | Weak and a lower adjacent band exists | Test that lower band |
| 2 | All other outcomes | Confirm at the current band |
| 3 | Effective support or sufficient below-A1 evidence | Finish with a provisional result |
| 3 | Weak and no sufficient evidence | Test the lower adjacent band, or confirm A1 if already there |
| 3 | Other insufficient evidence | Confirm at the current band |
| 4 | Any completed evidence | Finish. Unresolved contradictions or insufficient evidence yield `inconclusive`. |

Every attempt submits three or four modules. If no compatible, unexposed module is available for the stored route, assignment returns a retryable HTTP 503. The route and completed evidence are retained while the bank is replenished. This includes unavailable confirmation material. Blueprint, language, and learner exposure requirements still apply to targeted confirmation.

The delivery records supply administrations, exposure count, selected distractors, skip/incorrect/correct rates, and passage and stage score distributions. Test fixture records and voided technical deliveries can be filtered. The app records delivery and submission timestamps for operations and does not add item-level timing. Public evidence uses raw counts and competency coverage, with no learner-facing probability estimates.

The screening thresholds and the 6/8 and 7/8 cutoffs are provisional application rules. The pilot has eight steps.

1. Ask qualified assessment experts to review the competencies, examples, passage demands, and blueprints.
2. Build large reviewed banks for each language and band with multiple independent modules.
3. Recruit representative learners with external proficiency evidence when practical and ethical, using an approved collection and consent process.
4. Collect performance and approved timing measurements.
5. Analyze item facility, distractor selections, passage/testlet effects, competency coverage, routing paths, floor and ceiling effects, and fairness. Analyze English and French separately.
6. Revise blueprint ranges, question-family mix, routing cutoffs and support thresholds using the pilot evidence.
7. Consider Rasch, IRT or testlet models only when sample size and specialist expertise warrant them.
8. Version every policy revision and preserve the versions attached to prior evidence.

Public claims require qualified assessment-expert approval of the competency mapping, passage lengths, family distributions, 24/32-unit design, screening, thresholds, below-A1 rule, contradiction resolution, and Stage 4 stopping. Product decisions awaiting approval include skipping, timing, feedback, retake interval, use for course placement, and fairness criteria. Claims beyond a provisional CEFR-informed reading estimate require further review and calibration.

## Implementation inventory

- Added `backend/app/assessment/reading/` with the loader, contracts, scoring, routing, provider pipeline, duplicate checks, transactional stage service and operator command.
- Added migrations `backend/migrations/008_reading_modules.sql` and `backend/migrations/009_reading_assessment_config.sql`.
- Extended assessment `diagnostics.py`, `provider.py`, `repository.py`, `router.py`, `service.py` and `views.py` to integrate the reading version with the existing lifecycle.
- Added reading settings in `backend/app/config.py`, `.env.example` and `compose.yaml`. Added PyYAML as a runtime dependency in `backend/requirements.txt`.
- Added `frontend/components/profiles/ReadingModule.tsx` and updated `Diagnostics.tsx`, `ThreeSkill.tsx`, `copy.ts` and dashboard `workspace.css`.
- Added `backend/tests/test_reading_v2.py`, reusable fixtures in `backend/tests/reading_fixtures.py`, and `backend/tests/browser/reading.cjs`. Updated the browser runner, CI, shared test settings and the existing migration assertion to cover the added revision.
- The refinement adds feasible routing-path enumeration, confirmation and evidence-floor regressions, bank eligibility and exhaustion checks, and populated migration and deployment recovery tests.

## Provider refactor inventory and writing-branch integration

- Added `backend/app/assessment/text_ai/` with model capabilities, configuration resolution, wire adapters, the HTTP transport and usage accounting. Updated `backend/app/assessment/provider.py` and `backend/app/assessment/audio.py` at their existing entry points.
- Updated `backend/app/assessment/reading/bank.py` and `backend/app/assessment/reading/__main__.py`. Moved reusable synthetic fixture data to `backend/app/assessment/reading/fixtures.py`.
- Updated the root `.env` and `.env.example`, `compose.yaml`, `backend/app/config.py`, `backend/app/main.py`, this guide and the README.
- Added `backend/tests/test_text_ai.py`. Updated the legacy HTTP mock, shared pytest fixture configuration, reading fixture helpers and browser runner.

The writing refinement branch edits the shared provider, settings, diagnostics lifecycle and Compose configuration. Its writing client accepts `completion(max_tokens=…)`, which the shared compatibility interface preserves. Its provider snapshot currently recognizes OpenAI and fixtures and its retry classifier expects `network` for HTTP connection failures. A future integration needs to reconcile those choices with shared provider identities and error codes.

The writing and reading branches both use migration prefix `008`. The loader rejects duplicate prefixes and checks the applied name and checksum sequence. Integration therefore needs a migration sequence and an upgrade plan for databases already deployed from either branch. Reading bank provenance uses existing JSON columns, so this provider refactor adds no migration of its own.

## Provider refactor verification

| Check | Result |
| --- | --- |
| `ruff check .`, `mypy app` | Passed. mypy checked 51 source files. |
| `pytest -q --tb=short` with PostgreSQL 16.8 and eSpeak NG | 314 passed, zero skipped. Starlette emitted one deprecation warning. |
| `npm ci`, lint, typecheck and production build | Passed in a temporary frontend directory using the lockfile. |
| Chromium browser tests with Reading V2 off and on | Both passed, including their axe accessibility checks. The legacy journey covered audible listening, roadmap and persisted practice. |
| Compose configuration | Passed. All 86 AI, provider, audio and Reading V2 settings from the template were forwarded to the API service only. |
| CLI generation and trace | The offline fixture accepted one screening module after two local operations and zero HTTP requests. |
| `git diff --check` | The provider change files passed. The full working tree passed with `core.whitespace=cr-at-eol` for pre-existing CRLF files. |

## Assessment baseline verification

The verification environment used disposable PostgreSQL 16.8, Python 3.12, local eSpeak NG for listening fixtures, and Node.js 22 with Chromium, Puppeteer and axe. The verification commands ran without an OpenAI API key.

| Command | Result |
| --- | --- |
| `python -m app.migrate` | All nine revisions applied to a fresh database. Reapplying was idempotent. Tests also upgraded populated legacy and V2 schemas. |
| `python -m pytest -q --tb=short` | 260 passed, zero skipped, one Starlette test-client deprecation warning. |
| `python -m ruff check .` and `python -m mypy app` | Both passed. mypy checked 44 source files. |
| `npm ci`, `npm run lint`, `npm run typecheck` and `npm run build` | Lockfile install, ESLint, TypeScript, and production build passed. |
| `BROWSER_READING_V2=1 PYTHONPATH=. python tests/browser/run.py` | Reading modules, keyboard headings, resume, network retry, inconclusive reporting after skipped full modules, and axe passed. |
| `BROWSER_READING_V2=0 PYTHONPATH=. python tests/browser/run.py` | Both legacy Chromium journeys passed, including their axe checks. |
| `git diff --check` | Passed. |

Provider verification used offline fixtures and mocked requests.
