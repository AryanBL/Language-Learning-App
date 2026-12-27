# Reading v2.6.0 provider compatibility

The [reconciliation](live-evaluation-reconciliation.md) distinguishes a local
thinking-policy rejection on Flint and OpenRouter Ultra from Lightning's HTTP
404 parameter-routing error. Kilo Auto returned one reasoning-only response
despite a disable request. These are configuration, routing and response
observations. They supply no educational score.

Reading uses the existing Chat Completions resolver, capability table, adapters,
route pacing and circuit breaker. The configured output mode or capability
default supplies the first request. Strict JSON Schema, JSON object and
prompt-constrained JSON all enter the same production decoder, duplicate-member
check, typed validation, allocation checks and approval flow. Function and
non-strict schema behavior for existing callers remains supported.

An explicit incompatible parameter response may trigger one alternative using
the same requested model, gateway and deadline. An explicit format rejection
allows JSON object when supported, otherwise prompt JSON when supported. An
explicit unsupported automatic reasoning-disable control may be omitted. An
explicit OpenRouter parameter-routing 404 permits a supported weaker mode and
omission of an automatically inferred disable field because the provider leaves
the offending parameter unidentified. The same alternative can omit an
explicitly rejected temperature sampler. The token ceiling, mandatory
reasoning policy, model, route settings and provider fallback policy stay in
force. Generic 404, billing, confirmed quota, authentication, rate limiting,
truncation and other unrelated failures cannot trigger negotiation. A second
compatibility failure ends negotiation. HTTP budget and later-stage reservations
can suppress the alternate request.

Explicit nonreasoning settings are mandatory. The capability resolver rejects
incompatible settings before dispatch. The known opaque Kilo Auto route is
incompatible with this policy. Evidence of reasoning on a response under a
mandatory disable also fails the operation. For optional automatic disabling,
the ledger records the sent and observed controls independently.

Both requests count against the HTTP budget. The route claim stays held and the
second request reuses route admission and spacing. Terminal incompatibilities
feed the existing configuration cooldown. HTTP 402, shared rate limits, quota
exhaustion and recovery still use their existing paths. A successful alternative
can clear the route failure state through the existing guarded success update.

The ledger records initiation before dispatch, response status when known,
outcome, requested model, actual model and upstream, wire format, reasoning
controls, requested token limit, observed usage and retry ordinal. Local
rejections, POSTs and preflight requests are separate measurements. Campaign
sums are built from each candidate's own records and retain missing usage
coverage. If a process crashes in the dispatch window, the persisted entry
records an initiated attempt with unknown outcome. It cannot prove receipt by
the remote service. Legacy operations without individual POST detail retain
their available aggregate counters and are identified in the summary.

Offline tests use an injected exchange or HTTPX MockTransport. Real provider
behavior for every alternate format and automatic route remains to be verified
in an authorized future evaluation.
