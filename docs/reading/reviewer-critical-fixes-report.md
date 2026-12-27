# Reading v2.6.0 reviewer reliability fixes

Work started on `reading-skill-revise` at
`40204627f7b0c84e0cf26404af07374c64e3e1a3` with a clean working tree.
The active skill, assessment contracts, blueprint definitions and pinned skill
assets remain at v2.6.0. All verification used offline fixtures or saved
exchanges with `RUN_LIVE_AI_TESTS=0`.

## December 27 accounting

The campaign ledger contains 60 inference POSTs and 51 HTTP 200 responses.
Of 27 independent-review POSTs, 21 returned content, and all 21 decoded as
JSON with distinct object members. The other six were four Intellect HTTP
400s, one Particle HTTP 429 and one Ultra HTTP 404. The ledger, the case
traces, and the original adapter and typed-validation outcomes agree on
5 schema-valid and 16 schema-invalid responses. OpenRouter Super VL was
2/15, including one valid review of a deliberately defective benchmark and
the review involved in the approved B2 lifecycle. The benchmark fixture
`invalid_evidence` failed locally before any POST. It is outside reviewer
accuracy and schema-validity denominators.

The exact saved prompts, effective schemas and raw response bodies remain
in `artifacts/reading-live-v260/live-20261227/`. All returned reviews used
JSON-object mode with the effective schema appended to the system message.
The per-exchange offline audit in
`artifacts/reading-live-v260/reviewer-critical-offline-audit.json`
indexes the exact prompt/schema and response within each original trace and
records the ledger ID, requested route/model, actual model, original adapter
actions, exact typed error locations and types, corrected normalization
actions, and remaining validation outcomes. This audit references the original
records in place. The historical traces, archived verification results,
[provider inventory](free-provider-inventory.md), and
[benchmark documentation](reviewer-benchmark.md) were used without changing
historical artifacts.

| Metric | Historical baseline | Offline replay after fixes |
| --- | ---: | ---: |
| Returned review responses | 21 | 21 |
| Schema-valid review responses, including requested coverage | 5 | 19 |
| Schema-invalid review responses | 16 | 2 |
| Safely recovered responses at the schema boundary | 0 | 14 |
| Responses still missing required schema information | 1 | 1 |
| Responses with conflicting information | 0 | 0 |
| Historical disagreements that reached the educational decision | 3 | 2 |
| Incorrect approvals introduced | 0 | 0 |

OpenRouter Super VL passed the corrected structural boundary on 15/15 saved
responses. All three historical disagreement answers were preserved. One frozen B2
response now stops at reference evidence before answer comparison. The
other two still reached `review_disagreement`.
Among the 14 new schema passes, seven blocked at reference evidence in the
OpenRouter benchmark, one blocked at reference evidence in C1, two blocked
at invalid references in C1, and four reached independent answer disagreement
in the benchmarks. No historical schema failure yielded a newly approved
module. Schema recovery measures the same saved responses and does not
estimate live reliability.

## Rejection matrix

References in the first column are the campaign POST numbers. OpenRouter and
Kilo Super VL both requested and returned
`nvidia/nemotron-3.5-super-vl:free`. Lightning returned
`nvidia/nemotron-3.5-lightning:free` and Solar returned
`upstage/solar-mini-4-5-free`, both as requested.

**Expected structure** is one unit per requested slot, a root `quality`
object with eight required booleans, and a root `findings` array. The wire
uses keyed units and the canonical typed draft uses a list. A historical
`units: list_type` error means the old adapter left the object unconverted
before typed validation. The separate wire-schema check failed first in each
of these 16 responses.

| Case and POST | Actual representation | Expected representation | First original typed error | Root cause | Safely recoverable |
| --- | --- | --- | --- | --- | --- |
| OR benchmark clean, 17 | Metadata inside keyed units | Root metadata | `units: list_type` | B | Yes, move both values and unpack. Later `reference_target` |
| OR benchmark wrong key, 18 | Metadata inside keyed units | Root metadata | `units: list_type` | B | Yes, move both values and unpack. Later `review_disagreement` |
| OR benchmark ambiguous, 19 | Eight slot objects at root, two inside units, and sentence IDs beside evidence | All slots inside units and sentence IDs inside evidence | `units: list_type` | B | Yes, move the eight explicitly identified units and the explicit sentence refs. Later `reference_target` |
| OR benchmark unanswerable, 20 | Metadata inside keyed units | Root metadata | `units: list_type` | B | Yes, move both values and unpack. Later `reference_target` |
| OR benchmark unsupported inference, 21 | Metadata inside keyed units | Root metadata | `units: list_type` | B | Yes, move both values and unpack. Later `reference_target` |
| OR benchmark implausible distractor, 22 | Metadata inside keyed units | Root metadata | `units: list_type` | B | Yes, move both values and unpack. Later `reference_target` |
| OR benchmark multiple answers, 23 | Metadata inside keyed units | Root metadata | `units: list_type` | B | Yes, move both values and unpack. Later `reference_target` |
| OR benchmark difficulty, 25 | Metadata inside keyed units | Root metadata | `units: list_type` | B | Yes, move both values and unpack. Later `review_disagreement` |
| OR benchmark competency, 26 | Identical metadata at root and inside keyed units | Single copy of each root value | `units: list_type` | B | Yes, verify exact equality and unpack. Later `reference_target` |
| OR benchmark advisory, 27 | Metadata inside keyed units | Root metadata | `units: list_type` | B | Yes, move both values and unpack. Later `reference_target` |
| Full C1 OR Super VL, 33 | Metadata inside keyed units | Root metadata | `units: list_type` | B | Yes, move both values and unpack. Later `reference_target` |
| Full C1 OR Super VL, 34 | Metadata inside keyed units and matching public expression echoed in one unit | Root metadata and canonical unit fields | `units: list_type` | B | Yes, move both values and remove exact public echo. Later `invalid_reference` |
| Full C1 OR Super VL, 35 | Metadata inside keyed units | Root metadata | `units: list_type` | B | Yes, move both values and unpack. Later `invalid_reference` |
| Frozen B2 Kilo Super VL, 40 | All ten units in a three-slot scoped response | Exactly `q-a-4`, `q-a-5`, `q-a-6` | `units: list_type` | Scope violation | No. Seven returned units are unauthorized for this response and cannot be dropped. |
| Kilo Lightning benchmark, 57 | Ten plain answer strings | Typed units with independent evidence or explicit UNSOLVED reasons | `units: list_type` | E | No. Independent evidence and typed unit content are absent. |
| Kilo Solar benchmark, 58 | Metadata inside keyed units | Root metadata | `units: list_type` | B | Yes, move both values and unpack. Later `review_disagreement` |

At the response level, 14 were representation mismatches (B), one violated
scope, and one genuinely lacked mandatory unit information (E). No response
that passed the exact historical wire schema failed historical typed
validation (A). All 5 wire-compliant responses passed typed validation.
No conflicting identifiers, quality values or findings (F) were observed.
The six failures without returned content are execution failures outside this
matrix. Prompt ambiguity (C) and schema compatibility findings (D) below
describe the harness, not a proven per-response explanation for model output.

Counting defects independently, 13 responses had two misplaced or redundant
metadata fields (26 occurrences), one had eight misplaced units and one
misplaced sentence-ID field, one echoed a public expression, one returned seven
out-of-scope units, and one returned ten untyped strings without evidence.
The post-structure evidence failures and answer disagreements are recorded
separately from these representation defects. None of the missing root
findings was defaulted to an empty list. The array was either present at a
recognized location or required from the reviewer.

## Wire schema and canonical boundary

`draft_contracts_v3.Review` owns the reviewer draft. Its required fields are
`units`, `quality`, and `findings`. A solved unit has the allocated
`question`, the assigned `family`, and the family's independent answer and
evidence. Choice, heading, reference, vocabulary and matching families use
option or paragraph refs. Short answers and sentence, note, table, summary
and flowchart completions use an extract. TRUE/FALSE/NOT_GIVEN and
YES/NO/NOT_GIVEN use a typed `judgment`. Text evidence uses independent
paragraph/text anchors, stable sentence IDs, or both. NOT_GIVEN uses a
complete paragraph search with separate reasons for absence of support and
contradiction. UNSOLVED requires a reason (ambiguity, unanswerability,
insufficient evidence, or external knowledge).

`ReviewQuality` requires `cefr_plausible`, `competency_fit`,
`distractors_plausible`, `free_of_cross_item_leakage`,
`fair_and_accessible`, `topic_and_genre_fit`,
`writing_burden_appropriate` and `passages_independent`. Each finding has
a dimension, an affected list, a reason and severity (critical, major or minor).
Blocking difficulty findings retain the scope, difficulty estimates, operation
and evidence checks. Findings are mandatory even when explicitly empty.
`assembly.assemble_review` resolves the draft to `contracts.Review`,
and `validation.validate_review` evaluates independent evidence, answer
agreement and educational findings before the existing approval path.

The audit identified five implementation inconsistencies.

1. The original wire schema keyed units and required each item to echo the
   key as `question`. The prose listed `units`, `quality` and `findings`
   without explicitly identifying the last two as root siblings of `units`.
2. Both plain-JSON modes inherited strict mode's requirement to populate
   optional finding details and both text citation arrays. That over-specified
   the prompt schema relative to the typed contract and its citation alternatives.
3. Scoped schemas restricted finding targets to the solve subset despite
   instructions to report unresolved global defects.
4. The prior transport unpacked complete keyed objects, including an exact
   echoed prompt. A metadata key, extra slot or invalid value prevented all
   unpacking. The benchmark relied on that conversion and skipped the shape
   repair used by production and recovery.
5. The modern shape repair could synthesize reference citations from the public
   passage and selected option, replacing evidence the reviewer supplied or
   filling in evidence they omitted.

`bank.ConfiguredContent.complete`, `_slot_schema` and
`text_ai.transport.complete` now emit the same allocation-specific keyed
shape in strict JSON Schema, JSON Schema, JSON-object, prompt JSON and
function modes. The selected mode controls how the schema is transmitted and
whether optional fields must be emitted for strict transport. Each key supplies
the slot identity. Scoped keys are exactly the solve scope, while finding targets
can refer to the full public module. The runtime guidance requires all three root
fields and every quality flag, explains the family and judgment forms, and
requires explicit empty findings only when the evaluation identifies none.
The pinned instructions and their source hashes stay intact for saved
candidates and pending review recovery.

After transport decodes response JSON and rejects duplicate object members,
`bank._validate_review_response` is shared by generation, scoped review,
retry, recovery, benchmark and diagnostics. It recognizes complete lists,
keyed units with absent or consistent embedded IDs, a sole `review` wrapper,
the recorded misplaced metadata and explicit split keyed units, supported
finding aliases, exact public echoes, and equivalent citation shapes. It
binds exact public option text to a unique ref and can reorder complete
units by explicit identity. Conflicting metadata and aliases, conflicting
or duplicate identifiers, unexpected slots and malformed unit objects remain
blocking. Provenance records the field, transformation, known slot and typed
validation result without copying full payloads.

The v2.6.0 path no longer fills in missing reference citations from passage
text or accesses a generator answer during evidence assembly. It only
resolves the evidence actually selected by the reviewer. Historical evidence
fallback remains confined to historical contracts. Independent answer
disagreement, evidence checks, educational findings, duplicate detection,
scoped refinement and shared approval retain their existing decisions.

## Full context, retry and replay

Captured requests verified complete paragraphs with stable refs, sentence
annotations where supported, and the relevant question text, option banks and
assessment metadata. Initial question generation uses the full frozen passage.
Modern scoped question refinement now sends the full passage and sentence
annotations even for a local question edit. Independent review, scoped review,
review retry and pending recovery retain every paragraph and the complete current
question set. Only the scoped output is restricted. Serialized review packets and
feedback contained no generator keys, selected evidence, justifications, or
benchmark ground truth.

Retry feedback uses bounded field paths, expected and actual types, missing
slot IDs and counts, identity conflicts, and invalid evidence refs when the
ref has a safe identifier shape. It provides public context for independent
reassessment. Review and HTTP budgets, deadlines, and pending or terminal
decisions are unchanged. Identical structural retry feedback stops the
current retry loop early. Benchmark runs report schema validity, contract
validity, correct and incorrect decisions, answer accuracy and exact-evidence
accuracy independently.

- **Previously approved B2** (`full-b2-or-supervl`) reached isolated shared
  approval again. Frozen paragraphs and scoring units exactly matched the
  recording, two scoped refinements reproduced, and duplicate checks ran.
- **Rejected B2** (`full-b2-kilo-supervl`) stayed blocked. It retained the
  independent disagreement and the final authoring-schema failure.
- **Pending C1** (`full-c1-or-supervl`) stayed pending with the same passage
  and scoring units. All three reviews passed the corrected structural boundary
  and then failed evidence validation.
- **Frozen pending B2** (`frozen-b2-kilo-supervl`) diverged before recorded
  exchange 4. Corrected evidence validation requested another review
  (`reference_target`) where the trace contains an authoring refinement.
  Replay stopped at that boundary. The saved scoped response was separately
  replayed and rejected for out-of-scope units. No missing counterfactual
  review was invented.

The diagnostic's exact current-revision record/replay test remains strict.
For historical lifecycle comparison a local harness paired saved returns only
when operation, route, public input and solve scope matched, permitting the
documented prompt, schema and retry feedback changes and complete refinement
context. Route matching and request comparison remained in effect for the
available exchanges. The historical comparison and lifecycle harnesses
both exited 0.

## Verification and remaining work

| Check | Result | Exit |
| --- | --- | ---: |
| Focused reviewer contract and serialized lifecycle tests | 83 passed, 0 failed, 0 skipped | 0 |
| Reading and provider regression suite (`test_reading*.py`, `test_text_ai.py`, `test_writing_text_ai.py`) | 666 passed, 0 failed, 0 skipped in 309.23 s | 0 |
| Ruff (`ruff check . ../scripts` from `backend/`) | All checks passed | 0 |
| Type checking (`mypy app` from `backend/`) | 104 source files checked | 0 |
| Compilation (`python -m compileall -q app tests ../scripts`) | Passed | 0 |
| Git whitespace checks (`git diff --check` and staged equivalent) | Passed | 0 |

During development, new capture assertions initially assumed eight paragraphs
in a nine-paragraph test fixture and included a test-only identifier in the
review packet check. Both were corrected. The final regression run emitted
one Starlette TestClient deprecation warning.

Database verification used isolated schemas on a disposable PostgreSQL 16
container from a local image, with container networking disabled and an
explicit Unix socket. The broader suite and final historical replay also
blocked IP socket creation and external DNS in the verification processes.
No production worker was started. External inference, provider preflight,
live-review requests, and paid requests were all zero.

The safe structural improvements leave independent evidence and answer
quality as the active bottlenecks. Provider errors, free-route reliability and
model accuracy need fresh authorized evidence. No additional reviewer
contract fix was identified as a prerequisite to the next authorized
campaign. Split-stage review, provider or reasoning-policy changes,
multi-stage passage work, model switching, and broader repair orchestration
remain deferred.

The recordings and original replay artifacts are intact. The implementation,
regression tests and this report are committed locally with no push.
The final Git checks cover the worktree, staged whitespace and local history.
