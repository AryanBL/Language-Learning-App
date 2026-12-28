# Reading v2.6.0 feasibility-aware passage planning

Implemented on `reading-skill-revise`, starting from `b0e273b`. The previous implementation baseline used for comparison was `9c58fc8`. Phase 1 is in `daf7d3b`.

## Phase 1 failure diagnosis and fixes

| Case | Offline finding | Resolution |
| --- | --- | --- |
| Weighted learner delivery (`perfect`, `timeout`, `combined`) | All three failed at `9c58fc8` while generating the C1 bank entry, before a learner could receive the pair. Both synthetic modules produced the same canonical reference prompt, “In paragraph B, what does ‘It’ refer to?” The pair validator correctly rejected the repeated prompt. | The C1 fixture uses separate prose and a plural reference. The three delivery regressions assert accepted pair compatibility and continue through the existing learner and scoring paths. |
| C1 623-word candidate | Requests 50–52 produced 247, 532 and 623 words. The frozen version matched request 53 and the ten allocated IDs were present. The response added an eleventh row named `q-a-6-ref`. Its reference candidate was also assigned to that invented slot. | The feasibility wire schema and prompt now bind the exact ten keys and restrict candidate associations to allocated reference slots. Missing, duplicate, unexpected and conflicting IDs fail validation. The saved malformed response remains a regression case. |
| B2 458-word repair | Requests 37–38 produced 403 and 458 words. Both responses ended with `stop`, using 584 and 618 completion tokens. The response parser retained all eight replacements, and assembling them reproduced 458 words with the same counter used at validation. | The original provider returned 55 additional words when it needed at least 197. The intervening `110c57e` fix already made the net change and paragraph targets explicit. The new recorded regression verifies the calibration and rejection of the 458-word result. The hard range is 600–750 words. |

For C1, projecting the ten legitimate rows onto the recorded passage satisfies the deterministic evidence-scope checks, including the opening, distributed gist and cross-paragraph synthesis constraints. The recorded reference proposal still fails. Its target text `their shared certainty` differs in case from the exact text at `d2`, and correcting the capitalization leaves a noun phrase labeled as a pronoun. The independent reference review was never reached. This replay establishes a response-contract failure and a separate invalid reference proposal. The original trace does not establish whether the same passage supports a different valid reference. Request 54's 553-word draft belongs to the next candidate. [Corrected campaign ledger](free-provider-live-20261228-corrected/ledger.json) · [Prior remediation](post-campaign-remediation-report.md)

## Phase 2 passage planning and validation

- Passage generation receives the opportunity blueprint with the CEFR band, 675-word target, paragraph progression and an entry for each slot from the canonical weighted allocation. Every entry carries the slot ID, family, competency, difficulty, reading operation, evidence scope and required opportunity. The backend supplies genre, topic, purpose and the hard word and paragraph ranges. The passage response contains prose only.
- The blueprint distinguishes explicit details from supported inferences, a central message from supporting claims, grammatical coreference from lexical similarity, and authorial stance (R07) from argument structure (R08). It also describes complementary evidence for R09 across paragraphs and applies family-specific constraints such as extractive word limits.
- The backend checks the assembled prose and builds its frozen sentence index before one batch feasibility request. The evaluator considers the whole passage and judges all slots for information, evidence scope, reading demand, family fit, difficulty and answerability. It also checks the passage's level, genre and coherence. The backend requires exact passage version and slot coverage, valid and unique sentence IDs, opening scope for A1, and multiple paragraphs for gist and synthesis.
- The existing independent reference review still resolves proposed relationships against the full passage before question writing. Deterministic reference checks require exact mentions, compatible reference types, antecedent order, context coverage and defensible option text. The later blind item reviewer and bank approval use their existing gates and receive no generator keys.

## Recovery and evidence versions

A missing opportunity with a valid paragraph and revision objective can trigger one scoped repair round. The existing paragraph patch contract applies whole replacements for the requested refs and preserves the remaining prose, title and paragraph order. The pipeline rechecks the full assembled length, paragraph structure, repetition and language, then reevaluates coherence and every opportunity against the revised index. An independently rejected grammatical relationship can also trigger a scoped clarification when the review identified its target in the text.

If a slot is unsuitable for the passage and the blueprint permits an alternative, the allocator can replace the affected task block using its existing family choices. It preserves slot order and count, competency coverage, the difficulty distribution, genre and topic, then revalidates the allocation. The attempt journal and persisted provenance record the original and replacement slot rows. The new allocation must pass the same batch feasibility checks. The production B2 and C1 blueprints currently pin every family to its task block. The test-only alternative exercises the recovery path through shared approval. An unrecoverable candidate stops before writing questions and follows the existing bounded candidate retry policy.

Passage and paragraph identities remain stable within the candidate. A rewritten paragraph gets new sentence identifiers and offsets under a new passage content fingerprint. Untouched paragraphs retain their sentence IDs and offsets. Stale versions and retired sentence references fail validation. Allocation-only recovery retains the passage version because its text and index are identical.

The healthy path uses five mocked operations per module, including the existing independent reference review and blind item review. A scoped opportunity patch uses an existing passage repair attempt and a new batch assessment within the existing feasibility attempt allowance. The integration fixtures exercise seven operations for passage repair, eight when an initial independent reference review triggers repair, and six for allocation-only recovery. All recovery is subject to the existing module, HTTP and deadline budgets.

## Files changed

- [Generation pipeline](../../backend/app/assessment/reading/bank.py), [feasibility contract](../../backend/app/assessment/reading/preflight.py) and [shared passage validation](../../backend/app/assessment/reading/validation.py).
- [Weighted allocation](../../backend/app/assessment/reading/allocation.py), [frozen sentence index](../../backend/app/assessment/reading/sentences.py) and [synthetic module fixtures](../../backend/app/assessment/reading/fixtures.py).
- [Weighted delivery tests](../../backend/tests/test_reading_weighted.py), [preflight tests](../../backend/tests/test_reading_preflight.py), [campaign regressions](../../backend/tests/test_reading_campaign_remediation.py) and [opportunity lifecycle tests](../../backend/tests/test_reading_opportunities.py).
- [Recorded B2 passage and patch](../../backend/tests/fixtures/reading_corrected_b2_passage_replay.json) and [recorded C1 passage and feasibility response](../../backend/tests/fixtures/reading_corrected_c1_passage_replay.json).

## Offline verification

- Previous baseline on disposable PostgreSQL produced the three expected weighted delivery failures. A direct replay found the identical reference prompt in the two otherwise distinct fixture modules.
- The Reading and related text-AI suite passed **436 tests** on local PostgreSQL. A focused rerun of the opportunity lifecycles and campaign replays passed **30 tests**. Ruff and the Git whitespace check passed. Pytest reported one dependency deprecation warning from Starlette's test client.
- The offline fixture blocks external sockets and DNS. Integration tests use only disposable local PostgreSQL schemas and mocked or recorded inference responses.

## Remaining limitations

Semantic judgments about coherence, difficulty and entailment depend on the configured model. Structural checks establish the identity and scope of supporting evidence. The offline replays and mocked lifecycles establish gating, recovery and approval behavior. They cannot measure how often a provider will write a feasible passage or adhere to the new response shape. A second recovery round requires a new candidate under the existing retry policy.

```text
Live inference requests: 0
External API credits consumed: $0
Live testing: NOT PERFORMED
```
