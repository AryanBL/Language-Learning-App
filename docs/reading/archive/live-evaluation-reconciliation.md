# December 26 Reading v2.6.0 evaluation reconciliation

The original [live evaluation report](live-evaluation-report.md) is preserved. This
reconciliation uses the seven ignored local `.reading-diagnostics/round1-*/trace.json`
recordings. Their allocations, candidate records, request packets and responses were
read together. SSE responses were reassembled before parsing. All seven traces
replayed offline on the recorded revision `14f3920` using reconstructed route settings,
the saved allocations and candidate IDs, a disposable PostgreSQL schema, and an
exchange that fails if it would otherwise reach a provider.

## What the archive establishes

| Measurement | Recorded Round 1 |
| --- | ---: |
| Candidate attempts | 11 |
| Logical operations started and completed | 22 |
| Inference POSTs initiated | 20 |
| HTTP responses received | 20 |
| HTTP 200 | 17 |
| HTTP 404 | 1 |
| HTTP 429 | 2 |
| Nonempty answer content | 16 |
| Answer content decoded as JSON | 14 |
| Typed passage drafts that passed the local shape check | 12 |
| Passages meeting the production word range | 0 |
| Candidates reaching educational validation or independent review | 0 |
| Approved candidates | 0 |
| Preflight GETs recorded in these artifacts | 0 recorded, campaign total unverified |

Of the 20 POSTs, 11 were passage requests and nine were length repairs.
Two more passage operations stopped during local configuration and sent no POST.
The 11 recorded candidates all ended as rejected. This archive contains only B2.

### Recorded route identities

| Trace | Requested provider and model | Returned model and upstream | Wire mode and reasoning |
| --- | --- | --- | --- |
| kilo-b2 | Kilo `kilo-auto/free` | `upstage/solar-mini-4-5-free`, Upstage | JSON object, `reasoning.effort=none` on wire, reasoning observed |
| kilo-supervl-b2 | Kilo `nvidia/nemotron-3.5-super-vl:free` | Same model ID, Nvidia | JSON object, `reasoning.effort=none`, reported reasoning 0 |
| or-flint-b2 | OpenRouter `recursive/flint-v1.1:free` | Unavailable | Local `unsupported_parameters(thinking)`, no wire mode |
| or-glm-b2 | OpenRouter `z-ai/glm-5.3:free` | Unavailable | JSON object, `reasoning.enabled=true`, effort `low`; execution unobserved |
| or-lightning-b2 | OpenRouter `nvidia/nemotron-3.5-lightning:free` | Unavailable | JSON object, `reasoning.effort=none`; execution unobserved |
| or-supervl-b2 | OpenRouter `nvidia/nemotron-3.5-super-vl:free` | Same model ID, Nvidia | JSON object, `reasoning.effort=none`, reported reasoning 0 |
| or-ultra-b2 | OpenRouter `nvidia/nemotron-3-ultra-550b-a55b:free` | Unavailable | Local `unsupported_parameters(thinking)`, no wire mode |

The local Kilo gateway base in the reconstruction is the one named in the report.
The response upstream names come from the captured envelopes. On the nonreasoning
wire requests the resolver's effort was unset and the adapter translated the
thinking-disable toggle to an effort of `none`. The two local failures expose
`thinking` as the rejected setting before a body was produced. They establish
neither provider-side rejection of an effort parameter nor provider availability.
Ultra on Kilo was separately reported as a preflight 404.

### Per-operation ledger

Candidate numbers start at one within each trace. Each allocation expected ten
scoring slots. Question output and groups are unavailable in every row.
Word/paragraph counts are for decoded prose, including prose from malformed typed
drafts where readable. Latency is the trace's request latency, in milliseconds.
A dash indicates missing or inapplicable telemetry. Repeated passage calls after
invalid JSON or rate limiting are retries. Each repair is a separate logical
operation. A new candidate number indicates a regenerated candidate.

| Trace | Candidate | Operation | HTTP | Limit | Input / completion / reasoning | Finish | Words / paragraphs | ms | First failing stage |
| --- | ---: | --- | ---: | ---: | --- | --- | --- | ---: | --- |
| kilo-b2 | 1 | passage | 200 | 6000 | 911 / 6000 / 6001 | length | — | 11610 | Reasoning-only truncated |
| kilo-supervl-b2 | 1 | passage | 200 | 3000 | 871 / 490 / 0 | stop | 314 / 8 | 21648 | Length |
| kilo-supervl-b2 | 1 | repair 1 | 200 | 3000 | 1443 / 485 / 0 | stop | 311 / 8 | 5955 | Length |
| kilo-supervl-b2 | 1 | repair 2 | 200 | 3000 | 1440 / 486 / 0 | stop | 311 / 8 | 10024 | Length |
| kilo-supervl-b2 | 2 | passage | 200 | 3000 | 938 / 458 / 0 | stop | 280 / 9 | 11762 | Length |
| kilo-supervl-b2 | 2 | repair 1 | 200 | 3000 | 1473 / 449 / 0 | stop | 280 / 9 | 7063 | Length |
| kilo-supervl-b2 | 2 | repair 2 | 200 | 3000 | 1473 / 449 / 0 | stop | 280 / 9 | 6166 | Length |
| kilo-supervl-b2 | 3 | passage | 200 | 3000 | 938 / 552 / 0 | stop | 345 / 9 | 17757 | Length |
| kilo-supervl-b2 | 3 | repair 1 | 200 | 3000 | 1567 / 583 / 0 | stop | 373 / 9 | 8742 | Typed draft, extra field on passage |
| or-flint-b2 | 1 | passage | — | — | — | — | — | — | Local thinking policy |
| or-glm-b2 | 1 | passage | 429 | 6000 | — | — | — | 1414 | Upstream throttle |
| or-glm-b2 | 1 | passage retry | 429 | 6000 | — | — | — | 922 | Upstream throttle |
| or-lightning-b2 | 1 | passage | 404 | 3000 | — | — | — | 2103 | Provider routing parameter mismatch |
| or-supervl-b2 | 1 | passage | 200 | 6000 | 872 / 524 / 0 | stop | — | 3817 | JSON decoding |
| or-supervl-b2 | 1 | passage retry | 200 | 6000 | 872 / 450 / 0 | stop | — | 3430 | JSON decoding |
| or-supervl-b2 | 2 | passage | 200 | 6000 | 925 / 434 / 0 | stop | 267 / 8 | 3450 | Length |
| or-supervl-b2 | 2 | repair 1 | 200 | 6000 | 1441 / 517 / 0 | stop | 335 / 9 | 4186 | Length |
| or-supervl-b2 | 2 | repair 2 | 200 | 6000 | 1527 / 534 / 0 | stop | 351 / 9 | 3443 | Length |
| or-supervl-b2 | 3 | passage | 200 | 6000 | 939 / 340 / 0 | stop | 183 / 8 | 3436 | Length |
| or-supervl-b2 | 3 | repair 1 | 200 | 6000 | 1362 / 410 / 0 | stop | 227 / 9 | 3423 | Typed draft, incompatible passage container |
| or-supervl-b2 | 3 | repair 2 | 200 | 6000 | 1377 / 339 / 0 | stop | 183 / 8 | 3424 | Length |
| or-ultra-b2 | 1 | passage | — | — | — | — | — | — | Local thinking policy |

### Discrepancies and missing evidence

- The report's `~34` cannot be reconciled as an exact campaign total. It counts
  the same 8-request OpenRouter Super VL token totals twice, and lists one Ultra
  POST in the efficiency table where the Ultra trace has zero. The surviving
  Round 1 records establish exactly 20. The report describes three more QGEN
  POSTs and other route checks. The remaining records needed to verify their
  dispatch counts, status, token usage and the campaign total are unavailable.
- Captured usage sums are 20,369 input, 13,500 completion and 33,869 reported total
  tokens across 17 responses. OpenRouter Super VL contributes 9,315 / 3,548 at
  the 6,000 limit. Kilo Super VL contributes 10,143 / 3,952 at the 3,000 limit.
  The alleged second OpenRouter budget and 8,672 cached-input observation are
  unverified. Missing usage on errors stays unavailable.
- The single captured Kilo Auto request used 6,000, not 3,000, as its limit and
  returned no answer text. Its provider reported 6,001 reasoning tokens against
  6,000 completion tokens. A reasoning share and inferred content-token count
  are undefined for that observation. Other budgets or any other actual model
  behind the alias remain unverified.
- Both GLM 429 envelopes identify upstream throttling. Its placement among
  preflight-blocked and untested models obscured the two inference POSTs.
  Educational quality was untested. Lightning returned a parameter-routing
  error but the provider did not identify one offending parameter. No evidence
  distinguishes JSON-object mode from the disable field or their combination.
- The inventory says twelve combinations, five available and seven blocked.
  The two main tables actually enumerate five and five. Three later credential
  entries include two reported 404s of uncertain HTTP method and one route
  requiring an account ID. The OpenRouter Ultra operation is distinct from the
  Kilo Ultra inventory row. No single inventory total or preflight request total
  follows from these records. The reported Muse, Kilo GLM, Kilo Ultra, OpenCode,
  NVIDIA direct, Gemini, and Cloudflare observations are unverified by raw
  records. A 404 without a raw body cannot distinguish a bad endpoint from a
  bad model ID or routing incompatibility.
- The manual 606-word passage and QGEN responses do not appear in the surviving
  campaign artifacts. The report lists ten OpenRouter slot labels and ten
  required slots. For Kilo it claims ten questions and twelve objects including
  one group. Ten questions plus one group explains eleven objects, leaving
  one unidentified. A matching group is separate from a scoring question. The
  actual group count, slot coverage, unexpected objects, item families, keys,
  evidence and both QGEN acceptance claims remain unverified from raw responses.
- The historical Docker container `reading-test-pg` was observed in
  `Exited (0)` state during the local audit. It was still present. The exact
  cleanup sequence and historical schema drops are unverified.
