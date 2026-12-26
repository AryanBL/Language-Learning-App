# Reading assessment operations

Reading v2.6.0 is the single supported active generation version. A new
attempt pins blueprint 2.0.0, weighted routing and scoring policies, and
the v2.6.0 content contract. The bank stocks B2 and C1 blueprints. Each has
one passage and ten allocated questions spanning A1–C2. The learner sees both
passages in one timed stage.

The production allocator assigns compatible question families, competencies,
difficulty bands and reading operations before authoring. The pipeline
generates and validates the passage, applies bounded length repair as needed,
and persists the frozen prose. It then generates the allocated questions,
normalizes and validates the responses, resolves sentence evidence, and
projects a public-only packet for an independent reviewer. A blocking defect
can trigger scoped refinement and re-review. Acceptance also requires shared
duplicate checks and a successful bank write.

## Worker and provider configuration

Apply database migrations through the normal application migration process.
Keep the configured stage providers and models in the root environment. See
[text model configuration](../llm-provider-configuration.md) for stage-level
model, provider, credential, and output-mode settings.

`READING_TIMED_SKILL` is optional and accepts only `2.6.0` for generation.
Delete old values of that variable or set it to `2.6.0`. Remove retired
`READING_DIAGNOSTIC_V2_ENABLED`, `READING_DIAGNOSTIC_V3_ENABLED`,
`READING_SEGMENTED_GENERATION`, `READING_RELAXED_PILOT_VALIDATION`,
`READING_GENERATION_FALLBACK_MODEL` and `READING_KILO_FALLBACK` entries
when maintaining local configuration.

From `backend`, inspect settings with
`python -m app.assessment.reading validate` and read bank state with
`python -m app.assessment.reading worker-health`. The latter reads inventory,
route cooldowns and recent persisted activity. With provider usage explicitly
authorized, the Compose worker can be started using
`RUN_LIVE_AI_TESTS=1 docker compose --profile reading-bank up -d reading-worker`.
Keep `READING_WAITING_ONLY=1` for on-demand replenishment. The optional
`READING_STOCK_PER_BAND` and `READING_GENERATION_CONCURRENCY` settings control
inventory targets and parallel capacity.

Passage and question token ceilings are controlled separately. Independent
review, scoped re-review and refinement have their own settings. The module
deadline, operation and HTTP request caps bound the full lifecycle.
The persistent route circuit breaker enforces cooldowns for provider
failures, including payment-required responses. It keeps the configured route
and records actual usage and attempts. Recovery uses the remaining budget and
the original allocation, frozen passage and review context. Recovery preserves
a locally valid candidate after a reviewer execution or response-contract
failure. Unsupported historical pending rows become terminal on their next
eligible recovery claim, with the original skill, candidate and diagnostic
information retained.

## Diagnostic and offline replay

Use the repository Python environment from the repository root. Supply a
disposable PostgreSQL database over an explicit local Unix socket. The
diagnostic creates and removes its own schema.

```bash
RUN_LIVE_AI_TESTS=0 backend/.venv/bin/python scripts/reading_diagnostic.py \
  --replay .reading-diagnostics/example \
  --database 'host=/tmp/example-pg port=54837 dbname=postgres'
```

A replay reads `trace.json`, validates version and lifecycle context, restores
the recorded allocation and checks each outgoing request against its recorded
request. The saved response then goes through the production decoder,
normalization, validation and review. Restore matching provider route and
resource settings to rebuild the original request shape. A missing or
incompatible trace is reported as unreplayable. An unfinished trace may replay
up to its last complete exchange. Approval in this command applies to its
isolated bank.

When live evaluation is explicitly authorized, `--live --artifacts
.reading-diagnostics/<run>` records a new trace with the same production
pipeline. It requires `RUN_LIVE_AI_TESTS=1`. A separate eligible recovery run
can record from a saved pending trace with `--recover-from <run>`. Raw provider
payloads and frozen assessment material are private operational data. Keep
captures under the ignored `.reading-diagnostics/` location.

## Historical compatibility

Older generation versions are retired. Existing attempts use their stored
snapshots, banked modules, answer keys and scoring policies. Historical stock
is compatible with its original attempt configuration and excluded from
v2.6.0 inventory. Historical two-phase prefetch can reserve compatible existing
modules. A pinned attempt with no compatible stock can be archived through the
application so the learner can start a current attempt. Database migrations
and existing results remain available. Historical source, diagnostics and
recordings are documented in the [archive](../../archive/reading/README.md).
