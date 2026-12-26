# Reading question-slot alignment investigation

Muse Ember returned four of eight allocated questions. Intellect 4 returned one of eight. Both response bodies passed the generic JSON Schema transmitted by the standalone test. The first rejection in that test was the question-slot set check. The current backend rejects both earlier, during typed draft validation. Neither run tested reading diagnostic v2.6.0 or reached independent review.

## A. Historical evidence

| Run | Saved artifact directory | Requested model and pinned route | Response model and upstream | HTTP and finish | Completion / reported reasoning tokens |
| --- | --- | --- | --- | --- | --- |
| 2 | [20261213T184541216926Z](artifacts/reading-curl-test/20261213T184541216926Z/report.md) | `meta/muse-ember-1.1:free`, `meta` | `meta/muse-ember-1.1:free`, `Meta` | 200, `stop` | 3,957 / 2,779 |
| 5 | [20261226T134304624683Z](artifacts/reading-curl-test/20261226T134304624683Z/report.md) | `prime-intellect/intellect-4:free`, `primeintellect/mxfp8` | `prime-intellect/intellect-4:free`, `PrimeIntellect` | 200, `stop` | 6,390 / 5,742 |

Each directory contains `01-generation.request.json`, `01-generation.response.json`, `01-generation.draft.json`, `results.json` and `report.md`. The requests contain the complete transmitted schema at `response_format.json_schema.schema`, the full prompt at `messages[0].content` and the allocation at `messages[1].content`. The saved drafts match the decoded `choices[0].message.content` in the corresponding raw envelopes. The Muse artifacts are tracked. The Intellect artifacts are local and untracked. Both failed before a review request. The raw preflight catalog, endpoint and account responses and the historical Git and script revision identifiers are unavailable. The run reports and current source establish the logged preflight results and test behavior. They cannot establish exact execution-day source provenance or server-side schema enforcement.

- Muse Ember request, raw response, decoded draft and event log. [Request](artifacts/reading-curl-test/20261213T184541216926Z/01-generation.request.json) · [Raw response](artifacts/reading-curl-test/20261213T184541216926Z/01-generation.response.json) · [Draft](artifacts/reading-curl-test/20261213T184541216926Z/01-generation.draft.json) · [Event log](artifacts/reading-curl-test/20261213T184541216926Z/results.json)
- Intellect 4 request, raw response, decoded draft and event log. [Request](artifacts/reading-curl-test/20261226T134304624683Z/01-generation.request.json) · [Raw response](artifacts/reading-curl-test/20261226T134304624683Z/01-generation.response.json) · [Draft](artifacts/reading-curl-test/20261226T134304624683Z/01-generation.draft.json) · [Event log](artifacts/reading-curl-test/20261226T134304624683Z/results.json)

The standalone script is tracked in the root. The baseline was `7242da65a80f4fdbffa836f7e5335d6630517450` on `reading-skill-revise`. At that revision the script blob is `67c3a00b72012147b624bfd1471b5a84f127a3fc`, last changed in `7008da34474a045c0c8923e4e75ed9412ac1779a`. Both saved requests exactly match that script's embedded generation messages and response format. The original validator and projection at that revision reproduce the recorded errors. The script describes a derivation from a supplied Postman collection. Its preflight, parsing, projection and review helpers are inline. The tracked `reading_schema_comparison.py` originally imported its request template for a separate three-schema experiment. The `reading-diagnostic/` harness and root backend and Muse experiment scripts target other workflows.

Both requests used English screening, skill **1.1.0**, blueprint **screening 1.0.0**, draft contract **1.0.0**, full generation, two independent passages and eight scorable items. The module-level CEFR target was null. Passage A was A2 and passage B was B1. The packet did not record an assessment policy, rubric, scoring or routing policy version. The current replay uses the legacy validation profile for the saved skill. The blueprint text compiled from the current pinned legacy definition appears verbatim in both saved system prompts. Neither historical request had a production assessment snapshot.

Both requests set `max_tokens=12000`, `temperature=0.25`, and `reasoning.effort=low`. They specified one upstream route, required parameter support, disabled fallbacks and capped prompt, completion and request prices at zero. The requested wire mode was `response_format.type=json_schema` with `json_schema.name=GenerationDraft` and `strict=true`. Neither request used JSON-object mode or prompt-injected schema. The prompt already required each slot exactly once and contained a structured user-message allocation. A fictional example also reused `q-b-2` for reference identification, while the actual allocation required matching headings. The examples were labeled fictional. The artifacts provide no causal evidence that the example affected either omission.

### Exact schema comparison

The two complete schema objects in the linked requests are identical. The SHA-256 of their UTF-8 Python `json.dumps(schema, sort_keys=True)` representation is `823e880c6fcb7787ee21b0ff0a90b1ad8285b0d35619e65231e6091f470bd8e0`. The system prompt content is also identical, with SHA-256 `c8841c868077abb3862861ab8d011a63128b7a532c2b00edb0a1871776b66b93`.

| Rule | Actual transmitted schema |
| --- | --- |
| Root | Object, requires `passages`, `questions`, `rationale`, and disallows extra properties. |
| Questions | Array whose items use an `anyOf` of multiple choice, true/false/not given, matching headings, extractive and reference branches. Each branch requires a string `slot` and a family from that branch. No fixed count, uniqueness, allocation IDs or per-slot family. |
| Passages | Array of `DraftPassage` objects. Requires a string `slot`, title, paragraphs and heading groups. No fixed count or allocated IDs. |
| References and paragraph structure | Paragraphs and heading-bank options carry string references. There are no reference patterns or paragraph, heading and option counts. |
| Passage association | A question has no passage field. Backend resolution must use the allocation to select the passage and check references against it. |
| Matching group | Each matching question requires a string `group`. No named group, item membership or same-passage constraint is enforced by the schema. |

The historical script embeds the schema and sends it directly. It does not go through the production adapter. The artifact establishes that the strict wire flag was requested and that local validation passed. Provider enforcement beyond the transmitted constraints is unobserved. The current production adapter selects keyed schemas for configured supported routes, including Muse Ember under the applicable output modes. Intellect 4 is absent from that explicit keyed OpenRouter model list. For keyed production paths, `_slot_schema` pins properties, required keys, identifiers and families and adds passage and group constraints where the draft supports them. `_strict_schema` preserves those structural constraints and can strip value-level keywords for provider compatibility. JSON-object and prompt-only modes rely on local validation for enforcement. [Production schema builder](backend/app/assessment/reading/bank.py) · [Provider adapter](backend/app/assessment/text_ai/adapters.py)

## B. Expected-versus-actual allocation

| Passage slot | Band | Genre | Topic | Purpose | Word range | Historical paragraph count assignment |
| --- | --- | --- | --- | --- | --- | --- |
| `passage-a` | A2 | practical guide | shared facilities | instructions | 80–120 | Unspecified |
| `passage-b` | B1 | short narrative | everyday changes | leisure | 130–175 | Unspecified |

The table shows passage ownership inferred from exact question slot IDs in the request. The historical response representation had no explicit question passage field. The packet had no difficulty label per question. Its intended operations came from the named competency, as listed below. Sentence completion on passage A allowed at most two words and short answer on passage B at most three. Passage B's matching item required a group scoped to its passage. The historical request did not assign a group identifier.

| Expected slot | Expected family | Expected passage | Competency and operation | Muse generated slot / family / passage | Intellect generated slot / family / passage | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `q-a-1` | `MULTIPLE_CHOICE` | `passage-a` | R01, identify gist | `q-a-1` / `MULTIPLE_CHOICE` / `passage-a` | `q-a-1` / `MULTIPLE_CHOICE` / `passage-a` | Both identities match |
| `q-a-2` | `TRUE_FALSE_NOT_GIVEN` | `passage-a` | R03, interpret vocabulary in context | `q-a-2` / `TRUE_FALSE_NOT_GIVEN` / `passage-a` | — | Missing in Intellect |
| `q-a-3` | `TRUE_FALSE_NOT_GIVEN` | `passage-a` | R06, resolve reference or cohesion | `q-a-3` / `TRUE_FALSE_NOT_GIVEN` / `passage-a` | — | Missing in Intellect |
| `q-a-4` | `SENTENCE_COMPLETION` | `passage-a` | R06, resolve reference or cohesion | `q-a-4` / `SENTENCE_COMPLETION` / `passage-a` | — | Missing in Intellect |
| `q-b-1` | `TRUE_FALSE_NOT_GIVEN` | `passage-b` | R03, interpret vocabulary in context | — | — | Missing in both |
| `q-b-2` | `MATCHING_HEADINGS` | `passage-b` | R03, interpret vocabulary in context | — | — | Matching item missing in both |
| `q-b-3` | `SHORT_ANSWER` | `passage-b` | R04, derive a warranted inference | — | — | Missing in both |
| `q-b-4` | `REFERENCE_IDENTIFICATION` | `passage-b` | R05, identify text organization | — | — | Missing in both |

The non-prose fields in the saved responses show the following.

```text
Muse Ember questions
q-a-1 MULTIPLE_CHOICE
q-a-2 TRUE_FALSE_NOT_GIVEN
q-a-3 TRUE_FALSE_NOT_GIVEN
q-a-4 SENTENCE_COMPLETION
passage-b paragraph refs [a, b, c, d], heading group g1

Intellect 4 questions
q-a-1 MULTIPLE_CHOICE
passage-b paragraph refs [B1, B2, B3], heading group headings-b
headings-b option refs [H1, H2, H3, H4, H5, H6, H7]
q-a-1 justification ""
```

- **Muse Ember.** Missing `q-b-1`, `q-b-2`, `q-b-3`, `q-b-4`. Both passages are present, in order, with 3 and 4 paragraphs and 88 and 167 words. The unused heading bank `g1` does not supply the missing matching unit. Draft repair changes `questions[3].normalization.surrounding_punctuation` from `"none"` to `""`. No slot or family changes.
- **Intellect 4.** Missing `q-a-2`, `q-a-3`, `q-a-4`, `q-b-1`, `q-b-2`, `q-b-3`, `q-b-4`. Both passages are present, in order, with 3 paragraphs each and 99 and 123 words. Its passage B references and heading option references violate the lowercase reference pattern. The sole question also has empty justification. Passage B's backend-counted length falls below the historical 130-word bound. Draft repair makes no changes. The first schema failure prevented length and educational validation from running.
- **Both runs.** Every returned question has an embedded ID, its expected family and its expected relative order. No unexpected or duplicate slots, keyed versus embedded conflicts, ID inference, or direct passage or group reassignments were observed. No matching question exists to associate with either returned bank. The replay did not establish the educational quality of the surviving questions.

## C. Root-cause analysis

The models omitted allocated questions. This is a structural response defect. The transmitted schema allowed arbitrary array sizes and slot strings, so strict shape conformance could coexist with those omissions. The normal finish reason does not establish a truncation cause. The reported reasoning usage alone cannot explain the missing content.

In the original script, `Runner.parse_completion` checked the HTTP result, finish reason and JSON decoding, then ran `Draft202012Validator` locally on the decoded response against the **exact transmitted schema**, before normalization. It did not use a Pydantic draft model. `generation_projection` indexed passages and questions by embedded slot, rejecting duplicates in `index`. The passage set matched in both runs. The first failing condition was the unordered question-set equality at original script line 112, with the exact message `Incorrect question slots`. Family, evidence, word-count and review checks were downstream. [Original tracked script at 7242da6](https://github.com/AryanBL/Language-Learning-App/blob/7242da65a80f4fdbffa836f7e5335d6630517450/reading_v2_curl_test.py#L109-L113)

The historical harness also used a hard-coded allocation that current production would not select. The current family-to-competency table disallows seven of its eight assignments, all except `q-a-1`. Production's legacy allocator generates compatible pairings, and `validate_public` checks them when given the allocation. That harness defect predates these incomplete responses and would be a separate downstream blocker if a complete draft used the same plan. The saved plan remains the authority for replaying the historical slot failures. Fresh legacy diagnostics use the production allocator. [Allocator and compatibility table](backend/app/assessment/reading/skill.py) · [Canonical validation](backend/app/assessment/reading/validation.py)

The current backend first decodes the provider response, normalizes supported shapes, repairs recognized authoring artifacts and validates the typed draft. Only a typed draft proceeds to allocation coverage, reference resolution and canonical projection, including evidence binding. The candidate then goes through deterministic answer normalization and assessment validation, including evidence grounding. Independent review receives the public projection after those gates. Both historical runs block at typed validation. The differences in failure stage come from using different local validators. Neither original slot rejection was a positional comparison or a keyed/list conversion error.

## D. Offline replay

| Model | Original test result | Production replay before fix | Production replay after fix | Remaining defect |
| --- | --- | --- | --- | --- |
| Muse Ember | Transmitted schema passed. Projection raised `Incorrect question slots`. | `draft_schema / schema_validation`, `questions`, `too_short`. | Same. Raw and normalized slot inventories name all four missing slots. | Incomplete output. |
| Intellect 4 | Transmitted schema passed. Projection raised `Incorrect question slots`. | `draft_schema / schema_validation`, first at `passages[1].paragraphs[0].ref`, `string_pattern_mismatch`. | Same. Raw and normalized slot inventories name all seven missing slots. | Invalid refs, empty justification and incomplete output. |

| Stage | Muse Ember | Intellect 4 | Rule and details |
| --- | --- | --- | --- |
| Provider envelope and assistant JSON decoding | Passed | Passed | Production Chat Completions parser used the saved HTTP status and unmodified raw envelope. |
| Transmitted generic schema check | Passed | Passed | Saved wire schema validated the decoded draft. |
| Shape normalization and draft repair | Passed | Passed | Both used lists. No identifier binding or reordering. Muse punctuation metadata normalized. Intellect unchanged. |
| Typed draft schema | Blocked | Blocked | `bank._validate_response` wraps `GenerationDraft.model_validate` errors as `schema_validation`. Muse's first detail is “List should have at least 8 items after validation, not 4.” Intellect's first detail is “String should match pattern '^[a-z][a-z0-9-]{0,31}$'.” Its invalid question justification also prevents a separate validated-list length diagnostic. |
| Allocation validation | Not executed | Not executed | Slot inventories were computed from the decoded and normalized values for diagnostics. |
| Canonical projection, candidate assembly and evidence binding | Not executed | Not executed | Requires a typed, allocation-valid draft. |
| Deterministic answer normalization, assessment validation and evidence grounding | Not executed | Not executed | Requires a projected candidate. |
| Independent educational review and final bank approval | Not executed | Not executed | Neither historical run has a reviewer response. |

Pre-fix replay used the saved allocation reconstructed with the versioned blueprint, the original harness validator and projection, and production `_response`, applicable slot unpacking, `_repair_draft`, and `_validate_response`. Post-fix replay used the same artifact inputs and versioned blueprint through the CLI below. It writes results to a separate directory and never starts a worker. For a full generation replay, exit status **0** means local generation and a supplied, matching independent review passed, **1** means blocked, and **2** means local generation passed and awaits independent review. Bank approval is outside the diagnostic. A partial segmented capture requires the corresponding frozen passage and segment lifecycle, which this full-generation CLI does not replay.

```bash
export RUN_LIVE_AI_TESTS=0
backend/.venv/bin/python reading_v2_curl_test.py --replay \
  artifacts/reading-curl-test/20261213T184541216926Z --output-dir "$(mktemp -d)/muse-replay"
backend/.venv/bin/python reading_v2_curl_test.py --replay \
  artifacts/reading-curl-test/20261226T134304624683Z --output-dir "$(mktemp -d)/intellect-replay"
```

## E. Implemented fixes

| File and entry point | Change and regression coverage | Remaining limitation |
| --- | --- | --- |
| `reading_v2_curl_test.py`, fresh diagnostic configuration and requests | Uses the production legacy screening allocator, prompt compiler and slot-specific schema builder. Reports skill, blueprint, draft, policy/profile, wire and generation modes, checkout revision and script hash. Tests exercise the fresh request with mocked transport and verify that it isolates the reviewer from private answers. | The direct two-POST mode intentionally exercises legacy 1.1.0 screening. |
| `reading_schema_comparison.py`, `make_bodies` | Reads the tracked archived request to preserve the original baseline and its array-based variants after the main harness moved to production schema generation. The original Muse envelope reproduces the generic-schema pass and both count-constrained failures in offline comparison. | This is a separate schema experiment. |
| `reading_v2_curl_test.py`, `Runner.replay`, `generation` and `review` | Uses the production parser, draft repair, typed validation, allocation check, assembly and review path. Reports wire-schema results separately from authoritative local checks, with missing/extra/duplicate identifiers, conflicts, observed order and normalization paths. Blocks absent artifacts and external schema references. Both archived failures and synthetic accepted representations are covered. | Replays approval prerequisites through independent review when its saved public input matches. Database approval, refinement and recovery require the worker lifecycle. |
| `bank.py`, `_unpack_slots`, `_normalize_generate_shape` and `_repair_draft` | Canonicalizes usable keyed responses and records embedded slot bindings. Conflicting IDs continue to fail. A malformed keyed value now leaves the collection invalid instead of being silently dropped. Tests exercise reordered arrays, keyed and list equivalence, missing embedded IDs, idempotency, conflicts and malformed extra properties. | Unkeyed questions require their own identifiers. |
| `assembly.py`, `check_draft_allocation` | Shares the slot and family check with replay. Missing slots and wrong family or allocated matching group carry actionable diagnostics. The allocation determines passage ownership and canonical order. Tests cover correct counts with wrong slots, duplicate IDs, wrong families, mismatched passage fields and wrong group bindings. | Semantic fit and defensible answers still require evidence checks and independent review. |
| `text_ai/transport.py`, `_decode` and `_response` | Rejects duplicate member names in reading response content before a later key could replace an earlier slot. Tested with duplicate members in the saved assistant JSON string. | Malformed JSON remains a decoding failure. |
| `reading_v2_curl_test.py`, preflight and HTTP reporting | Separates DNS, availability, billing, rate limit, missing capability evidence, explicit capability mismatch, response execution and assessment failures. Counts each attempted preflight GET separately from generation and review POSTs. Mocked healthy flow uses 6 GETs and 2 POSTs. | Advertised reasoning support establishes advertised configuration only. |

The sanitized regression fixture retains the actual slot IDs, counts, order, families, passage and heading refs, empty justification and Muse punctuation value. It replaces prose and extractive answer text and omits the original provider reasoning and unused metadata. It tests the original structural failures without redistributing the raw responses. [Sanitized fixture](backend/tests/fixtures/reading_curl_slot_failures.json) · [Offline regression tests](backend/tests/test_reading_curl_replay.py)

### Reasoning preflight and request accounting

The original policy required advertised `reasoning`, `temperature`, `max_tokens` and `structured_outputs`, plus an explicit match for the requested reasoning effort in catalog metadata. It also checked free pricing, completion ceiling and quota. It requested **low** effort for generation and **medium** for review. This is a verified-advertisement policy with reasoning enabled where reported. It does not require verified non-reasoning behavior. Missing effort metadata blocks under the test policy. An explicit advertised parameter or effort mismatch gets a different classification. HTTP acceptance alone cannot verify effective reasoning behavior. Observed reasoning despite a disable request and reasoning-only output exhaustion are distinct production transport signals. Neither was established for the archived preflight failures. The historical Liquid and Nemotron runs were blocked before generation, and their retained evidence cannot distinguish omitted metadata from an explicit list excluding the requested effort.

The original successful preflight followed three GETs for the catalog, model endpoints and account quota. Runs #2 and #5 each logged a successful initial preflight and one generation POST. Under the matching script flow this means three GETs, one generation POST, zero review POSTs and one unused POST per run. Historical reports did not count each GET separately, so a failed preflight report cannot establish an exact number of completed requests. The two-POST budget limits inference only and leaves preflight GETs outside that budget. There are no retries. A complete diagnostic can execute six GETs, one generation POST and one review POST. The diagnostic measures first-pass behavior. It cannot establish recovery, refinement, acceptance after retries, persistent provider reliability or inventory replenishment.

| Other historical runs | Classification | Generation assessed |
| --- | --- | --- |
| #1 Muse Ember | DNS resolution, cURL exit 6 | No generation POST |
| #3 Muse Ember, #4 Gemma | Provider or route availability | No generation POST |
| #6 Liquid, #8 Nemotron | Requested reasoning effort unverified under test policy | No generation POST |
| #7 Particle, #9 GLM | Rate limited, HTTP 429 on generation | No generated draft |

## F. Offline verification

Ran with `RUN_LIVE_AI_TESTS=0`. The disposable PostgreSQL 18.7 server used the local Unix socket below with no TCP listener and was shut down after verification. The test fixture isolated each database case in its own schema. Existing provider tests used mocked transports. The replay tests additionally blocked socket connections and cURL dispatch. No external provider, embedding or preflight requests were made. There were no model, provider or `.env` changes.

```bash
cd backend
export RUN_LIVE_AI_TESTS=0
export PROFILE_TEST_DATABASE_URL='postgresql:///postgres?host=/tmp/reading-offline-postgres/socket&port=56427'
.venv/bin/python -m pytest -q \
  tests/test_reading_improvements.py tests/test_reading_v3.py tests/test_reading_v2.py \
  tests/test_reading_drafts.py tests/test_reading_phases.py tests/test_reading_weighted.py \
  tests/test_reading_reliability.py tests/test_reading_skill.py tests/test_diagnostics.py \
  tests/test_text_ai.py tests/test_reading_curl_replay.py --tb=short
cd ..
RUN_LIVE_AI_TESTS=0 backend/.venv/bin/python -m pytest -q backend/tests/test_reading_curl_replay.py --tb=short
RUN_LIVE_AI_TESTS=0 backend/.venv/bin/python reading_schema_comparison.py \
  --offline-fixture artifacts/reading-curl-test/20261213T184541216926Z/01-generation.response.json \
  --output-dir "$(mktemp -d)/schema-comparison"
```

| Test run | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: |
| Reading, provider and replay suites on disposable PostgreSQL | 608 | 0 | 0 |
| Replay regression suite on its own | 26 | 0 | 0 |

Each raw historical replay exited 1 for the failure documented above and recorded zero HTTP attempts. The optional schema comparison also exited 1, with variant A schema-valid and count-constrained variants B and C rejected, all from the same saved Muse envelope.

```bash
backend/.venv/bin/ruff check --config backend/pyproject.toml \
  reading_v2_curl_test.py backend/tests/test_reading_curl_replay.py \
  backend/app/assessment/reading/bank.py backend/app/assessment/text_ai/transport.py \
  --output-format concise
(cd backend && .venv/bin/ruff check . --output-format concise)
(cd backend && .venv/bin/mypy app)
backend/.venv/bin/ruff check --config backend/pyproject.toml --output-format json reading_schema_comparison.py
backend/.venv/bin/python -m compileall -q \
  backend/app backend/tests/test_reading_curl_replay.py reading_v2_curl_test.py reading_schema_comparison.py
git diff --check
```

Targeted Ruff, compilation and the whitespace check passed. Repository-wide backend Ruff reported the same 18 findings as the baseline, including two existing checks in `assembly.py`. The legacy schema-comparison helper went from 37 to 34 existing Ruff findings under the backend config. Mypy reported the baseline's same 19 errors across seven files. Ruff and Mypy comparisons used the baseline source exported with `git archive HEAD backend`, with moved line numbers ignored for Mypy. Pytest emitted an existing Starlette/AnyIO deprecation warning. The remaining coverage limits are saved independent review, live route behavior and live acceptance.

## Explicit answers

1. **Muse Ember** returned only passage A's four questions. The generic schema allowed a four-element array. The original projection failed the expected question-set equality.
2. **Intellect 4** returned only `q-a-1`. The generic schema allowed a one-element array and unrestricted reference strings. The original projection failed question-set equality. Production first rejected `B1` as a paragraph reference.
3. **Expected in each run** `q-a-1`, `q-a-2`, `q-a-3`, `q-a-4`, `q-b-1`, `q-b-2`, `q-b-3`, `q-b-4`.
4. **Generated** Muse returned `q-a-1`, `q-a-2`, `q-a-3`, `q-a-4`. Intellect returned `q-a-1`.
5. **Yes, genuinely missing.** Four and seven questions were absent. Every returned identifier and family matched the saved plan. Intellect also had malformed passage and heading references.
6. **Generic.** The root and each item had a typed shape. Allocation coverage and identity were absent.
7. **No production adapter ran.** The historical request already contained a flattened generic schema. It lacked the count and reference restrictions found in the backend draft contract. The artifacts do not record how the embedded schema was originally generated.
8. **No.** The historical standalone test used legacy 1.1.0 screening and hard-coded assignments. The v2.6.0 contract and allocator were outside that run.
9. **No.** The historical test used local Draft 2020-12 validation and independent projection/review helpers. The updated diagnostic shares production validation and projection.
10. **No.** Both fail production draft validation on the original input. Neither can recover missing authoring content deterministically.
11. **Safe normalization** includes canonical ordering by explicit ID, binding an absent embedded ID from an authoritative key, equivalent keyed/list layouts and the existing benign punctuation metadata rule.
12. **Blocking** defects include missing, extra, duplicate or conflicting slots, wrong family, wrong passage or group, ambiguous identity and unsupported or educationally invalid questions.
13. **Intentional test policy.** It requires advertised effort support. Unverified means the available metadata was insufficient and says nothing about model quality or whether the setting can be disabled.
14. **No.** Educational safeguards, including modern length, difficulty, grounding and blind review rules, were preserved.
15. **No.** Models, providers and the user's `.env` were unchanged.
16. **No.** No external LLM requests, provider probes or live tests were made.
17. **Still unverified** provider acceptance of the updated wire schema, availability of actual routes, effective reasoning control, live output quality and acceptance across the worker lifecycle.
18. **No.** The observed failures establish incomplete responses under a legacy harness with a generic wire schema. They do not establish that changing models would improve the intended v2.6.0 production workflow.
