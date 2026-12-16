# Writing Diagnostics V2

Writing V2 is a feature-flagged pilot for English and French written production and interaction. It uses [Writing Diagnostic 1.0.0](../backend/app/skills/writing-diagnostic/SKILL.md) as the educational specification. A supported result is a provisional learning estimate. Below-A1 and inconclusive outcomes carry no A1–C2 label. The pilot offers no official IELTS score, exam equivalence, or certification.

## Data flow

The [writing package](../backend/app/assessment/writing) runs independently of the legacy diagnostic paths.

| Component | Responsibility |
| --- | --- |
| `skill.py`, `ai.py` | Load packaged resources with safe local paths, parse unique YAML and JSON keys, resolve offline Draft 2020-12 contracts, and select operation-specific resources. Run versioned prompts through provider-specific serialization and full local validation. |
| `validation.py`, `bank.py` | Validate public/private correspondence, accept only independently reviewed revisions, and deliver eligible tasks under transactional exposure checks. |
| `repository.py`, `service.py` | Own attempt identity, drafts, submissions, delivery, persisted evaluation jobs and worker leases. |
| `evaluation.py`, `policy.py` | Verify literal text anchors, run the blind second rating when required, reconcile material disputes, and deterministically route and classify from accepted evidence. |
| `report.py`, `views.py`, `router.py` | Produce an immutable internal summary and a learner-safe report, and expose typed owner-scoped projections. |

### Pinned configuration

An attempt stores one JSON snapshot at creation. It records SHA-256 hashes of the packaged skill resources, the blueprint IDs and versions, the resource manifest, taxonomy, analytic rubric, competency and evidence versions, evaluation and contract versions, runtime and generation/routing/classification policy versions, a runtime content hash, and a versioned operation configuration. PostgreSQL prevents snapshot updates. Each bank delivery and scoring job resolves the snapshot before making a decision. A report remains readable after its historical implementation has become unavailable.

The loader caches validated bundles per process. Generation, review, and refinement use the selected blueprint, eligible family and competency slice. The two ratings use the approved task and opportunity map, original text, language guide, rubric and applicable competency entries. Adjudication receives both ratings with the specific disputed scopes. Report feedback gets a scoped set of approved learner excerpts and an outcome description with level fields omitted. Each provider operation records the selected resource paths and hashes, rendered request hash, actual provider model, latency, retries and available usage. Logs carry operation identifiers or error classes without learner text.

Deploy packaged resources as immutable releases. Compatible historical resources can be placed at `backend/app/skills/writing-diagnostic-releases/<bundle_hash>/` when the deployed reader recognizes their versions and runtime hash. If the runtime hash changed as well, retain and use the exact previous compatible deployment to finish those in-progress attempts. An incompatible or missing release exposes a recoverable configuration error. Operators can run `check --attempt …` to identify the required release. Learners can read their saved work and archive an unrecoverable attempt, then start a fresh one if the flag is enabled. Combined learners use the group archive action. Original submissions and completed reports remain intact. Immutable configuration makes the procedure interpretable, but provider aliases, model revisions and probabilistic outputs can still vary. Legacy assessments retain their existing records and provenance.

### Bank and exposure

Stock each target band in both interaction and production modes. At least one task
in a supporting pair must have an empty `public.materials` array. Put directions
in `instructions`: a notice or even repeated instructions in `materials` counts
as source material. A bank containing only source-based tasks can yield an
inconclusive report even when every individual sample is strong. The on-demand
generator asks for self-contained production tasks; check the approved revisions
when stocking the bank manually.

Version 2 requests only authored draft fields for generation and refinement. The
backend supplies identity, versions and length guidance, projects the ordered
requirement actions as learner instructions and validates the complete canonical
task before blind review. Scoped revisions must preserve unrelated public fields.

An authorized operator chooses a language, blueprint, family and topic hint. The workflow allows up to two generated candidates and two revisions per candidate. Independent review receives the public prompt and trusted design obligations. A blocking finding rejects the candidate. A repairable finding triggers a bounded refinement and fresh independent review. The backend checks identity, required moves, opportunities, length guidance, findings and revision lineage before approval. Review determines educational suitability. Literal checks cannot independently establish task equivalence or fairness.

A bank row stores its exact public and private task, review, revision lineage, topic and family, provider provenance, fingerprint, compatible bundle and lifecycle state. An assignment is a frozen copy of that revision and the exposure event. A profile lock serializes deliveries across standalone and combined attempts. Selection avoids exposed lineages and exact normalized repeats for each profile and learning language. It prefers complementary modes and source demand, then task and topic variety. Skipped and abandoned deliveries count. Retiring or invalidating a revision blocks future assignments and preserves prior assignments and completed evidence.

Fingerprinting normalizes NFC, case and whitespace in ordered scenario, moves and source text. Live generation also rejects prompts with at least eight distinct word triples whose Jaccard overlap with earlier prompts reaches 0.8. This pilot heuristic can miss semantic paraphrases, rearrangements and changed topic details. Task family and topic tags support selection; the threshold is not empirically calibrated.

### Drafts, submissions and rating

Each assigned task has an optimistic server-side draft revision. Saves with outdated revisions receive a conflict and the client offers a comparison. The submission transaction records the exact original text or a separate skip event, plus a durable job. It accepts a replay of the same submitted content and rejects a conflicting replacement. Immutable originals preserve whitespace, paragraphs, accents and Unicode. Blank originals submitted through the API and skips produce no proficiency evidence. The editor uses a separate advisory word count and disables supported spelling/autocorrection controls.

The job worker claims a lease, releases database connections before external work and commits validated rating stages separately. A restarted worker can recover an expired claim and reuse accepted stages. The pilot permits three job claims, including interrupted claims. Eligible failed calls can retry within the pinned operation budget. Rate limits and unavailable credentials surface as operational failures. A submission never needs to be retyped for retry. A missing bank task can be retried after inventory is restored or the learner can finish with the evidence collected. An early finish produces a deterministic report without a feedback call.

The four qualitative dimensions are task and communication, coherence and cohesion, lexical resource, and grammar. Thirteen competency records distinguish observed strengths, shortfalls, insufficient samples and opportunities that never arose. Orthography is included as instructional evidence. Exact, case-sensitive excerpts resolve to half-open Unicode code point offsets in the original response. The backend checks span and requirement references, competency ownership, task opportunity, evidence status and recurrence separately from JSON shape. The app preserves accepted and disputed ratings, source operation, competency record and evidence provenance by attempt. Joining through the attempt gives longitudinal memory isolated by profile and learning language. Prior levels, weaknesses and learner history are absent from blind rating requests.

Stateless AI requests treat all task, sample and rating text as data. The provider has no tools and the backend validates all returned contracts, identities and anchors. Public views expose neither raw rating payloads nor private prompts. Accessible fictional scenarios and minimal necessary text reduce privacy exposure. Like the current application, profile archival is a soft archive with normal access controls. This migration adds no hard deletion or automated retention schedule. Learner text resides in PostgreSQL and can be sent to a configured provider for evaluation. The production requirements for each provider are listed below.

### Pilot routing and outcomes

The budget is one A2-centered routing-only screen and up to three further assignments, including skips. The target, complementary confirmation and optional focused follow-up rely on independently accepted material. A supported band needs two distinct level-bearing samples in both interaction and production, sufficient combined evidence across all four analytic dimensions, and coverage of the band’s mandatory competencies. A1 confirmation also requires supported discourse evidence from W04, W05 or W06. Source-mediated evidence needs a source-light complement. Both samples must corroborate task fulfillment and communicative effectiveness. Strong evidence with missing coverage triggers another opportunity at the same band. Missing coverage, unavailable tasks and the assignment cap can leave an inconclusive result.

The screen can route to A1, A2, B1 or B2. When a strong sample carries higher-level anchored cues across at least three dimensions, the early target may request a higher-band probe while two task slots remain. Individual cues beyond a reviewed ceiling influence probing only. C2 needs its own complementary confirmation. Same-scope strong versus weak evidence at comparable or cross-band demand holds progression. The current policy allows two positive samples in different modes to resolve one isolated negative at the comparable demand. Unresolved rating disputes are kept separate from cross-task contradictions and can withhold placement.

A blind second rating runs on high uncertainty, flagged borderline or authenticity concerns, contradictory evidence, advanced band decisions, weak A1 and a stable approximately 5% quality sample. Material disagreements preserve both ratings and get scope-specific adjudication with verified evidence. Unresolved adjudication can direct further evidence collection but remains recorded as conflicting. A below-A1 outcome needs two interpretable original A1 samples in distinct modes, independent agreement on anchored fragments and repeated communicative shortfall, with task misunderstandings and unsuitable samples excluded. The flag and qualitative thresholds require empirical calibration. No fixed probability or numeric score is shown.

## Data migration and API

[011_writing_diagnostics_v2.sql](../backend/migrations/011_writing_diagnostics_v2.sql) adds the attempts, bank, assignments/exposure, drafts, submissions, jobs, ratings, accepted sample decisions, competency evidence and reports tables. Composite ownership and lineage foreign keys, unique active standalone attempts, unique per-attempt assignments and submissions, exposure indexes, lease checks and immutable evidence/report triggers enforce the main lifecycle invariants. Legacy tables, earlier migration files and stored reports are kept intact. The browser continues to use the previous reading and listening engines, and a combined diagnostic always marks speaking unassessed.

The flag controls new attempts. In-progress combined groups use the writing engine selected at creation. Existing standalone legacy writing can resume when the flag is enabled, and existing Writing V2 can be read or recovered when the flag is disabled. Supported Writing V2 can contribute to the existing weakest-supported-skill placement and roadmap source. Below-A1, inconclusive, conflicted, failed and unfinished writing are distinct from supported evidence. Detailed combined feedback becomes available when the group closes.

| Method and route | Public behavior |
| --- | --- |
| GET `/api/profiles/{profile}/writing-v2` | Feature availability and standalone writing history |
| POST `/api/profiles/{profile}/writing-v2` | Start or resume using `request_id` |
| GET `/api/writing-v2/{attempt}` | Current task, draft, submitted text, review phase or approved report |
| POST `/api/writing-v2/{attempt}/next` | Deliver the backend-selected task |
| PUT `/api/writing-v2/{attempt}/tasks/{task}/draft` | Save `original` at the supplied `revision` |
| POST `/api/writing-v2/{attempt}/tasks/{task}/submit` | Record `request_id`, `revision`, `original` and `skipped` |
| POST `/api/writing-v2/{attempt}/retry` | Requeue a recoverable rating job |
| POST `/api/writing-v2/{attempt}/finish` | Close with the evidence collected |
| POST `/api/writing-v2/{attempt}/archive` | Archive an unfinished standalone attempt with its saved work |

The combined API continues to use `/api/profiles/{profile}/diagnostics` and `/api/diagnostics/{diagnostic}`. An additive `writing_v2` discriminator identifies a Writing V2 step.

## Learner interface and skills

The standalone entry is under **Individual skill diagnostics**. The combined entry uses the existing skill stepper. The introduction explains adaptive effort, draft recovery and AI-assisted feedback. The editor keeps instructions within reach, with a collapsible prompt on a narrow screen. Plain text, advisory length, visible save status, immutable submission confirmation, review status, retry and report reading all use the existing dashboard tokens. Task count shows completed activity without predicting a fixed total.

- `ui-ux-pro-max` used `scripts/search.py --design-system` and targeted form status, visible focus and Next.js searches. Its functional layout guidance informed the instruction/editor split, visible labels, touch targets, inline recovery and one primary decision per stage. The project keeps its Geist/Vazirmatn typography and existing color tokens.
- `rtl-design` used `scripts/detect.py`, `references/web.md` and the installed skill’s direction rules. Persian chrome inherits RTL direction and Persian numbers. The English/French task, editor and excerpts carry their own language and explicit LTR direction. CSS uses logical properties, while CEFR labels and ranges use bidi isolation.
- `impeccable` was installed, but its `scripts/impeccable context` command could not bootstrap the engine in this environment. The local Operate, new-work, craft-floor, polish and critique guides informed the hierarchy, use of the incumbent visual system, lower visual emphasis on secondary actions and manual browser critique. The browser runner captured the rendered states.

The accessibility target is WCAG 2.2 AA. Current checks exercise visible focus, native dialog interaction, keyboard navigation, async status, mixed direction, overflow and axe rules. Screen-reader and assistive-technology coverage remains a pilot validation task.

## Local operation and verification

Run the backend commands from `backend`. Keep the flag off on ordinary deployments until reviewed inventory and model configuration are ready.

```bash
python -m pip install -r requirements-dev.txt
python -m app.migrate
export APP_ENVIRONMENT=development AI_PROVIDER=fixture AI_DEFAULT_PROVIDER=fixture
export WRITING_DIAGNOSTIC_V2_ENABLED=true
python -m app.assessment.writing seed
python -m app.assessment.writing inventory
python -m app.assessment.writing check
python -m uvicorn app.main:app --reload
```

With Compose, set the same flags in the local `.env`, recreate the API with `docker compose up -d --build api`, and seed using `docker compose exec api python -m app.assessment.writing seed`. Set `WRITING_DIAGNOSTIC_V2_ENABLED=false` and restart or recreate the API to stop new V2 enrollment. Keep migration 011 and its data when disabling the feature. Run the frontend from `frontend` with `npm run dev -- -H 127.0.0.1` and use the mail inbox and login described in the [README](../README.md).

```bash
# backend, using a disposable PostgreSQL schema-capable database URL
ruff check .
mypy app
pytest -q
python -m unittest discover -s app/skills/writing-diagnostic/tests -v

# frontend
npm run lint
npm run typecheck
npm run build
```

Set `PROFILE_TEST_DATABASE_URL`, `CHROMIUM`, `PUPPETEER_MODULE` and `AXE_SCRIPT` as described in the README, then run `PYTHONPATH=. python tests/browser/run.py` from `backend`. The runner launches a legacy journey on a flag-off database and a separate Writing V2 journey on a flag-on database. Use `BROWSER_ASSETS` to retain screenshots. For Writing V2 only, add `BROWSER_WORKFLOWS=writing_v2.cjs BROWSER_WRITING_V2=1`. The fixtures are synthetic and use no model credentials.

For English-only standalone and combined browser journeys, set `BROWSER_WRITING_EN_ONLY=1` alongside the two Writing V2 options above.

Operators can run `python -m app.assessment.writing failures`, `check --attempt "$ATTEMPT_ID"`, `retire "$REVISION_ID"` or `invalidate "$REVISION_ID"`. Before live use, verify reviewed inventory in each language across blueprints, complementary modes and replacement forms. No live calls are required for migration, fixture commands or CI.

## Text provider configuration

### Local Kilo development

The following settings select free Nemotron for all seven writing operations.
Clear any `WRITING_*_MODEL` overrides or set them to the same model.
The legacy text and audio engines in this example use their development fixtures.
The writing operations use live calls, including learner submissions for rating.
Use synthetic accounts and responses when testing. Only the exact Kilo gateway
URLs and this model support anonymous requests; leave `CUSTOM_API_KEY` blank.

```dotenv
APP_ENVIRONMENT=development
AI_PROVIDER=fixture
AUDIO_PROVIDER=fixture
AI_DEFAULT_PROVIDER=custom
AI_DEFAULT_MODEL=nvidia/nemotron-3.5-super-vl:free
CUSTOM_BASE_URL=https://api.kilo.ai/api/gateway
WRITING_DIAGNOSTIC_V2_ENABLED=true
WRITING_REPLENISH_ON_DEMAND=true
WRITING_MAX_COMPLETION_TOKENS=12000
WRITING_GENERATION_MAX_COMPLETION_TOKENS=3500
WRITING_REVIEW_MAX_COMPLETION_TOKENS=2200
WRITING_REFINEMENT_MAX_COMPLETION_TOKENS=4200
WRITING_FEEDBACK_MAX_COMPLETION_TOKENS=2400
WRITING_CALL_TIMEOUT_SECONDS=360
WRITING_CALL_DEADLINE_SECONDS=360
WRITING_GENERATION_REASONING_EFFORT=none
WRITING_REVIEW_REASONING_EFFORT=none
WRITING_REFINEMENT_REASONING_EFFORT=none
WRITING_EVALUATION_REASONING_EFFORT=none
WRITING_INDEPENDENT_EVALUATION_REASONING_EFFORT=none
WRITING_ADJUDICATION_REASONING_EFFORT=none
WRITING_FEEDBACK_REASONING_EFFORT=none
```

For OpenRouter, set `AI_DEFAULT_PROVIDER=openrouter` and provide `OPENROUTER_API_KEY`
in the untracked `.env`. Select a registered model compatible with the privacy policy.
Automatic model aliases remain disabled.
For registered free models, OpenRouter may try another upstream serving the
same model with the same required parameters and `data_collection=deny`.
HTTP 429 retries respect `Retry-After` or use exponential backoff within the
operation's attempt and deadline limits. Exhaustion leaves the submission retryable.
Switching providers applies to new attempts; in-progress attempts retain their pins.
For retired Kilo Muse pins, configuring the Nemotron model above on the same
endpoint and credential alias enables recovery. The audit records both model IDs.
After migration 013, learners who exhausted retries on that model error can
select **Retry evaluation** once more without retyping the submission.

For Kilo Nemotron structured ratings, the server sends numbered excerpts of
up to 160 characters. Both raters cite excerpt IDs rather than copying text.
The backend reconstructs cited quotations from the original, links findings
to dimensions using the competency taxonomy, and validates the resulting
rating against the same schema and evidence rules as other providers.

Run `python -m app.assessment.writing check` from `backend` to inspect the effective
settings. `WRITING_REPLENISH_ON_DEMAND` defaults to false. When enabled, a bank
miss schedules a bounded live generation and independent review for that attempt's
language, level and requested mode. The editor polls until a reviewed revision is
assigned. A failed request returns to the manual retry/finish screen. The worker
does not receive the learner's response for generation. Reading and writing now
share the ordered migration history described below.

Start with the root [.env.example](../.env.example). Keep the root `.env` server-side and out of Git. The API and its in-process writing worker read the same settings. Host runs read the file from the repository root and use process environment variables in preference to dotenv. Compose passes the file to the API service, with its container-specific database, SMTP and audio directory settings. After changing `.env`, recreate the API with `docker compose up -d --force-recreate api`. Use `--build` when deploying source changes.

### Environment precedence and reference

Provider precedence is `WRITING_<OPERATION>_PROVIDER`, then `AI_DEFAULT_PROVIDER`, then `AI_PROVIDER`, then `openai`. Model precedence is the operation’s `MODEL`, its applicable OpenAI legacy alias, `AI_DEFAULT_MODEL` when the operation uses the default provider, then that provider’s `*_MODEL`. The two OpenAI legacy aliases are `WRITING_V2_REVIEW_MODEL` and `WRITING_V2_SECOND_MODEL`. Operations inheriting the fixture provider use `writing-fixture-1` and ignore live inference settings. Explicit operation provider overrides still take precedence. Blank optional values inherit.

| Global variable | Meaning |
| --- | --- |
| `WRITING_DIAGNOSTIC_V2_ENABLED` | Allow new Writing V2 attempts. Defaults to `false`. |
| `AI_PROVIDER`, `AI_DEFAULT_PROVIDER`, `AI_DEFAULT_MODEL` | Text defaults for Writing V2. `AI_PROVIDER=fixture` also enables the legacy fixture paths in development and test. Legacy live reading and listening text continue to use `OPENAI_MODEL` and `OPENAI_API_KEY`. |
| `OPENAI_*`, `DEEPSEEK_*`, `QWEN_*`, `ZAI_*`, `MOONSHOT_*`, `OPENROUTER_*`, `CUSTOM_*` | Each has `API_KEY`, `BASE_URL` and `MODEL`. The base URL ends before `/chat/completions`. Qwen and custom require an explicit URL. HTTPS is required in production. Custom endpoints can use loopback HTTP in development or test. |
| `CUSTOM_MAX_TOKENS_FIELD` | `max_tokens` (default) or `max_completion_tokens`. |
| `OPENROUTER_ZDR` | Require an eligible zero-data-retention upstream route. Defaults to `false`. |
| `AI_CREDENTIALS` | JSON mapping of alias to provider and key. Without an override, use the provider’s `*_API_KEY`. |
| `AI_MODEL_PROFILES` | JSON map of additional Custom or OpenRouter capability declarations, keyed by `provider/model`. |
| `AI_PRICING` | JSON map of USD per million tokens, keyed by `provider/model`. |
| `WRITING_MAX_COMPLETION_TOKENS` | Shared default of 7,200, subject to model limits. |
| `WRITING_CALL_TIMEOUT_SECONDS`, `WRITING_CALL_DEADLINE_SECONDS` | Both default to 120 seconds. Timeout bounds each HTTP connection, write and read inactivity phase. Deadline bounds the operation's exchanges and immediate retries. Each accepts positive values up to 600 seconds. |
| `WRITING_MAX_ATTEMPTS_PER_OPERATION` | One to three immediate attempts per operation invocation, including the first. Defaults to two. |
| `AI_LOG_USAGE`, `AI_LOG_COST`, `AI_LOG_REQUEST_METADATA` | Log the corresponding metrics. Default to `true`. Private database provenance is recorded independently. |
| `AI_LOG_FULL_PROMPTS`, `AI_LOG_FULL_RESPONSES` | Debug payload logs for new writing snapshots. Default to `false`. Enable only against synthetic content in a controlled environment. |
| `APP_ENVIRONMENT` | `development`, `test`, or `production`. Production disables fixtures. |
| `AUDIO_PROVIDER`, `OPENAI_AUDIO_API_KEY`, `OPENAI_AUDIO_MODEL`, `OPENAI_AUDIO_VOICE`, `AUDIO_DIRECTORY`, `FIXTURE_SPEECH_COMMAND` | Independent listening audio settings. Blank `AUDIO_PROVIDER` preserves the legacy fixture switch through `AI_PROVIDER`. Blank audio credentials inherit `OPENAI_API_KEY`. Realtime audio continues to use its OpenAI endpoint. |

Use the following operation prefixes.

| Skill operation | Environment prefix |
| --- | --- |
| `generate` | `WRITING_GENERATION_` |
| `review` | `WRITING_REVIEW_` |
| `refine` | `WRITING_REFINEMENT_` |
| `evaluate` | `WRITING_EVALUATION_` |
| `independent_evaluation` | `WRITING_INDEPENDENT_EVALUATION_` |
| `adjudicate` | `WRITING_ADJUDICATION_` |
| `feedback` | `WRITING_FEEDBACK_` |

Each prefix accepts the following suffixes.

| Suffix | Values or fallback |
| --- | --- |
| `PROVIDER`, `MODEL` | Inherit using the rules above. |
| `CREDENTIAL_ALIAS` | Use a named entry in `AI_CREDENTIALS`. Default uses the provider’s normal key. Alias names may use letters, numbers, underscores, and hyphens, starting with a letter. Reserve `default` for standard keys. |
| `TEMPERATURE`, `TOP_P`, `TOP_K` | Model-specific sampling controls. Unset values use the provider’s defaults. |
| `FREQUENCY_PENALTY`, `PRESENCE_PENALTY` | Model-specific penalties. |
| `THINKING`, `REASONING_EFFORT`, `THINKING_BUDGET` | Boolean on/off, an exact model-supported effort, or a token budget, where supported. The budget must leave room for the structured response. |
| `MAX_COMPLETION_TOKENS`, `TIMEOUT_SECONDS`, `DEADLINE_SECONDS`, `MAX_ATTEMPTS` | Override the corresponding writing defaults. |
| `OUTPUT_MODE` | `auto`, `json_schema`, `json_object`, `prompt_json`, or `fixture`. `auto` picks the strongest available mode for the resolved model and thinking settings. |

An alias can be assigned with `AI_CREDENTIALS='{"ratings":{"provider":"qwen","key":"<server-side key>"}}'` and `WRITING_INDEPENDENT_EVALUATION_CREDENTIAL_ALIAS=ratings`. Keep the alias and provider the same when rotating its key. Rotate keys in the provider console and update `.env` before recreating the API. Provider endpoints are operator settings. Replacing a pinned endpoint makes affected operations unavailable until the original endpoint is restored.

### Provider behavior

Each provider sends one stateless Chat Completions exchange. The model inspection command shows parameter ranges, structured modes, context and output limits, thinking options, tool support, and expected cache and usage fields. Unavailable capability data is left unspecified. The transport also bounds response size, and a conservative UTF-8 request-size check protects the existing prompt budget and declared model context. The writing workflow always validates the full local schema and then the skill’s evidence and consistency rules. In JSON object and prompt JSON modes, the full schema is included in a trusted, stable instruction prefix. Strict mode sends a provider-compatible schema subset. No function tools are exposed to the model.

| Provider | Registered examples and important restrictions |
| --- | --- |
| OpenAI | `gpt-4.1`, `gpt-4.1-mini`, `gpt-4.1-nano`, GPT-4o and selected GPT-5 models. Uses `max_completion_tokens` and `store=false`. GPT-5.2 allows temperature or top-p only with reasoning disabled. Original GPT-5 models use effort and have no sampling controls in this adapter. Strict JSON Schema is the default. [Chat Completions](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create), [GPT-5.2 settings](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.2) |
| DeepSeek | `deepseek-flash` and `deepseek-v4-pro`. Uses `max_tokens`, JSON object output, and a typed thinking toggle or `none`, `low`, `high`, `max` effort. Temperature applies with thinking off. Flash supports top-p from 0.95 to 1 with thinking on. Pro supports top-p with thinking off. The API ignores both penalties, so the adapter rejects them. [Chat Completions](https://api-docs.deepseek.com/api/create-chat-completion/) |
| Qwen | `qwen3.5-plus` and `qwen3.5-flash`. Uses `max_completion_tokens`, `enable_thinking`, optional `thinking_budget`, and supported sampling including top-k. JSON object mode requires thinking off for these models. With thinking on, `auto` uses prompt JSON. [Model Studio request reference](https://www.alibabacloud.com/help/en/model-studio/qwen-api-via-openai-chat-completions), [structured modes](https://www.alibabacloud.com/help/en/model-studio/qwen-structured-output), [QwenCloud Chat](https://docs.qwencloud.com/api-reference/chat/openai-chat) |
| Z.ai | `glm-4.7` and `glm-5` use `max_tokens`, a thinking toggle and prompt JSON. `glm-5.3-flash` uses JSON object output with mandatory thinking and supports `low`, `high` and `max`. [Chat Completions](https://docs.z.ai/api-reference/llm/chat-completion) |
| Moonshot | `kimi-k3.1-pro` and `kimi-k3` use `max_completion_tokens`, strict JSON Schema, and mandatory thinking with `low`, `high`, or `max` effort. `kimi-k2.6` is available only on eligible accounts and supports a thinking toggle and JSON object mode. Its fixed temperatures are 0.6 with thinking off and 1.0 with thinking on. Check model availability for your API region. [Model parameters](https://platform.kimi.com/docs/api/models-overview), [structured output](https://platform.kimi.com/docs/guide/response_format), [model availability](https://platform.kimi.com/docs/models) |
| OpenRouter | `openai/gpt-4.1-mini` carries a built-in structured profile. Requests select a specific model, use `max_tokens`, and require the selected upstream to honor supplied parameters. Automatic model routers are rejected. Upstream endpoint selection still depends on the available routes. For additional profiles, declare only the model’s documented routing capabilities. [Provider selection](https://openrouter.ai/docs/guides/routing/provider-selection), [reasoning controls](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens) |
| Custom | Bearer-authenticated Chat Completions with prompt JSON by default. Declare documented modes and sampling with an `AI_MODEL_PROFILES` entry. A generic endpoint has no assumed reasoning controls or retention guarantee. |
| Fixture | Local synthetic task inventory and deterministic synthetic scoring, in development or test. Use `seed` for bank tasks. No network or provider charges. |

Unregistered commercial models use conservative provider defaults with experimental controls disabled. Unregistered OpenAI IDs retain strict-schema compatibility with `OPENAI_MODEL`. Use a model documented to support it or explicitly request `prompt_json`. Date-stamped IDs in registered OpenAI and Qwen families share the family profile. Provider access and model availability still require verification in the chosen account and region. Pin a dated model where the vendor offers one. A pinned alias can still resolve to updated vendor weights.

A custom capability profile example is `AI_MODEL_PROFILES='{"custom/your-model":{"temperature":[0,1],"output_modes":["json_object","prompt_json"],"context_window":32768,"max_completion_tokens":8192}}'`. Allowed declarations include the five sampling ranges, output modes, context and completion limits, and function-call availability. Additional OpenRouter profiles can declare `thinking="router"`, `thinking_default`, `can_disable_thinking`, `thinking_budget`, `reasoning_efforts`, and sampling fields that require non-thinking mode. Declare a budget only where the upstream accepts an exact token budget. The adapter rejects conflicting or unsupported selections before a call. It does not expose function-call output, streaming, native Responses APIs, or explicit cache creation.

### Configuration examples

Set the listed providers’ server-side keys separately. These examples show independent model configurations. Enable the feature flag only for an authorized rollout with reviewed inventory.

**1. OpenAI only**

```dotenv
AI_DEFAULT_PROVIDER=openai
AI_DEFAULT_MODEL=gpt-4.1-mini
```

**2. DeepSeek only**

```dotenv
AI_DEFAULT_PROVIDER=deepseek
AI_DEFAULT_MODEL=deepseek-flash
WRITING_EVALUATION_REASONING_EFFORT=high
```

**3. Qwen only**

```dotenv
AI_DEFAULT_PROVIDER=qwen
AI_DEFAULT_MODEL=qwen3.5-plus
QWEN_BASE_URL=https://dashscope-intl.aliyuncs.com/compatible-mode/v1
WRITING_EVALUATION_THINKING=false
WRITING_INDEPENDENT_EVALUATION_THINKING=false
```

For QwenCloud, use the workspace’s regional URL, for example `https://ap-southeast-1.maas.qwencloudapi.com/compatible-mode/v1`. [QwenCloud Chat API](https://docs.qwencloud.com/api-reference/chat/openai-chat)

**4. Qwen generation with DeepSeek review**

```dotenv
AI_DEFAULT_PROVIDER=qwen
QWEN_MODEL=qwen3.5-plus
QWEN_BASE_URL=https://dashscope-intl.aliyuncs.com/compatible-mode/v1
WRITING_GENERATION_THINKING=false
WRITING_REVIEW_PROVIDER=deepseek
WRITING_REVIEW_MODEL=deepseek-v4-pro
```

**5. DeepSeek primary and Qwen independent evaluation**

```dotenv
AI_DEFAULT_PROVIDER=deepseek
AI_DEFAULT_MODEL=deepseek-flash
WRITING_EVALUATION_MODEL=deepseek-v4-pro
WRITING_INDEPENDENT_EVALUATION_PROVIDER=qwen
WRITING_INDEPENDENT_EVALUATION_MODEL=qwen3.5-plus
WRITING_INDEPENDENT_EVALUATION_THINKING=false
QWEN_BASE_URL=https://dashscope-intl.aliyuncs.com/compatible-mode/v1
```

**6. Higher reasoning budget for adjudication**

```dotenv
AI_DEFAULT_PROVIDER=openai
AI_DEFAULT_MODEL=gpt-4.1-mini
WRITING_ADJUDICATION_MODEL=gpt-5.2
WRITING_ADJUDICATION_REASONING_EFFORT=high
WRITING_ADJUDICATION_MAX_COMPLETION_TOKENS=12000
WRITING_ADJUDICATION_DEADLINE_SECONDS=180
```

**7. Smaller OpenAI feedback model**

```dotenv
AI_DEFAULT_PROVIDER=openai
AI_DEFAULT_MODEL=gpt-4.1-mini
WRITING_FEEDBACK_MODEL=gpt-4.1-nano
```

**8. OpenRouter**

```dotenv
AI_DEFAULT_PROVIDER=openrouter
AI_DEFAULT_MODEL=openai/gpt-4.1-mini
OPENROUTER_ZDR=true
```

**9. Generic endpoint**

```dotenv
AI_DEFAULT_PROVIDER=custom
CUSTOM_BASE_URL=https://inference.example.org/v1
CUSTOM_MODEL=your-deployed-model
CUSTOM_MAX_TOKENS_FIELD=max_tokens
```

**10. Offline fixture testing**

```dotenv
APP_ENVIRONMENT=development
AI_PROVIDER=fixture
AI_DEFAULT_PROVIDER=fixture
AI_DEFAULT_MODEL=
AUDIO_PROVIDER=fixture
WRITING_DIAGNOSTIC_V2_ENABLED=true
```

### Pins, recovery and usage inspection

New attempts pin the effective settings of all seven operations, the adapter version, a credential alias, an endpoint fingerprint, and the original educational versions and resource hashes. Omitted sampling or effort settings are recorded as omitted. While an attempt is active, changes to the environment, capabilities or model selection apply to new work. The worker resolves each stage from the attempt’s own JSON. Missing credentials, unavailable models or incompatible adapters surface as recoverable failures where the stage is required. The assessment stores submissions independently of provider calls. If adjudication fails, the existing workflow retains the dispute as unresolved. If optional feedback fails, the deterministic result can still be saved.

Version 1 snapshots from the original Writing V2 release keep their recorded OpenAI or fixture identity, model per operation, and shared limits. The known historical runtime implies the original OpenAI URL, key reference, strict output and transport behavior. No V2 configuration is retroactively written to these attempts. Keep a compatible deployment for historical runtimes the current worker cannot resolve. Completed reports do not change.

The worker makes up to three durable claims per submission. The pinned per-operation limit applies per claim, and already accepted ratings are reused on later claims. Each provider exchange renews the lease to cover the request deadline and commit time. A forward-only [migration](../backend/migrations/012_writing_ai_usage.sql) records the start and result of each observed call. A process can die after the upstream accepted a call and before usage or the rating commits. Such a call is marked pending or interrupted if its result was unavailable, and a later claim can retry the missing stage. Provider billing cannot be made exactly-once by the local lease.

Run these from `backend`. The first three commands work offline without PostgreSQL or live provider calls.

```bash
python -m app.assessment.writing providers
python -m app.assessment.writing model qwen qwen3.5-plus
python -m app.assessment.writing check
python -m app.assessment.writing check --attempt "$ATTEMPT_ID"
python -m app.assessment.writing usage --attempt "$ATTEMPT_ID"
python -m app.assessment.writing usage --revision "$REVISION_ID"
```

`check` shows operation settings and credential availability without secrets. For a live smoke test, use an authorized test account, a reviewed test budget and synthetic text. Run `check`, then use the existing `generate --allow-live` command with test blueprints and families. Inspect approved revision provenance before enabling enrollment and submit synthetic samples to exercise evaluation and reporting.

Usage includes input, output, total, cached and uncached input, cache writes, and reasoning and non-reasoning output where reported. Reasoning is a subset of output. Estimates use `AI_PRICING` rates in USD per million tokens. A synthetic rate example is `AI_PRICING='{"custom/your-model":{"input":1.0,"output":2.0,"cached_input":0.1,"cache_write":1.25}}'`. Reported USD costs take precedence over estimates. A price estimate requires a matching returned model and enough token data with the selected tariff. Missing measurements are `null`. Summaries report observed totals with field coverage, so interruption or missing provider metadata is visible. Bank revision totals include the parent chain. Automatic provider caching benefits from stable instructions and unchanged operation projections. Explicit cache resources are outside the current workflow.

### Learner data and production activation

Writing evaluation transmits original learner text and assessment-specific context. Blind raters receive independent, stateless prompts with no prior rating. The adjudicator sees both ratings only for the existing dispute flow. Feedback receives verified excerpts. Provider calls exclude account and profile history. Credentials, headers, raw provider errors and default prompt/response logs are kept out of the call ledger. Keep `AI_LOG_FULL_PROMPTS=false` and `AI_LOG_FULL_RESPONSES=false` with real learner data.

Before activating a provider with learner data, verify the selected service, account and region against your retention, residency, training-use, access and deletion requirements.

- OpenAI requests set `store=false`. Review the account’s abuse monitoring, data controls, and cache retention eligibility. [OpenAI data controls](https://developers.openai.com/api/docs/guides/your-data)
- DeepSeek uses the configured regional or service endpoint and automatic prefix caching. Review the applicable API terms and treatment of learner content and cache data for the account. [DeepSeek privacy policy](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html), [context caching](https://api-docs.deepseek.com/guides/kv_cache)
- Alibaba Cloud Model Studio’s retention terms depend on workspace and model eligibility. QwenCloud has its own data handling and regional controls. Review the service where the configured key and endpoint originate. [Model Studio retention policy](https://www.alibabacloud.com/help/en/model-studio/data-retention-policy), [QwenCloud security](https://docs.qwencloud.com/developer-guides/security-compliance/data-security)
- Z.ai and Moonshot use their respective API terms and account-level data controls. Review the terms for the selected API product and deployment before using learner responses. [Z.ai API terms](https://chat.z.ai/legal-agreement/terms-of-service), [Kimi Open Platform terms](https://moonshot-ai.gitbook.io/moonshot-ai/terms-and-agreement/terms-of-service-for-kimi-openplatform)
- OpenRouter applies `data_collection=deny`. Use `OPENROUTER_ZDR=true` when the account requires and supports it. Review both gateway and upstream data policies, data residency and logging settings. [OpenRouter retention controls](https://openrouter.ai/docs/guides/features/zdr)
- Custom deployments require an operator review of both the endpoint and any upstream proxies. Use HTTPS with a trusted endpoint for production.

## Calibration and future integration

The [skill calibration plan](../backend/app/skills/writing-diagnostic/references/calibration.md) governs educational validation. Synthetic development fixtures test software behavior. Teacher-reviewed exemplars can train and align raters. Only representative, consented learner samples and independently collected human ratings constitute empirical evidence.

Recruit qualified English and French raters. Double-rate a stratified sample blind to model outputs and learner history. Measure human–human and AI–human agreement by band and dimension, exact and adjacent band accuracy, disagreement patterns, and the share of inconclusive results. Evaluate task difficulty and comparability with linked or counterbalanced forms, and check test–retest behavior, subgroup fairness, accommodations, fatigue, completion rates, latency and cost. Hold out learners and task lineages during calibration. Report sample sizes and uncertainty in all comparisons. The task budget, coverage rules, second-rating rate, higher-band probes and conflict resolution are provisional. Software correctness and model agreement alone establish no psychometric validity.

Reading V2 uses migrations 008–010. Writing V2 follows in 011–012. The migrator recognizes the original writing pilot's 008 and 009 after 007, verifies the SQL checksums, and renames their ledger entries while applying the missing reading migrations in one transaction. Other unexpected histories are rejected.
