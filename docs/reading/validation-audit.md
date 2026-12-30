# Reading v2.6.0 validation audit

The audit started at commit `4e92d56` on `reading-skill-revise`. It includes the reading response-envelope and scoped-repair changes that were already in the working tree. Verification uses local test doubles, archived GapGPT material and a local PostgreSQL instance.

## Validation decisions

| Area | Deterministic checks | Contextual checks |
| --- | --- | --- |
| Authored answer | Allocation, schema and option IDs, exact judgment and paragraph keys, extractive grounding and scope preservation | For changed choice or matching wording, a private comparison checks the intended answer against the actual keyed option in the whole passage. A separate blind solve confirms the final assessment. |
| Passage duplication | Exact normalized prose identity, then five-word shingle similarity as a comparison trigger | The reviewer distinguishes duplicate facts, narrative or argument from overlapping language. A required comparison with no conclusive verdict remains unresolved. |
| Module compatibility | Exact passage identity, active bank configuration and fingerprints binding pair verdicts to frozen modules | Whole-module comparison resolves flagged wording, vocabulary, answer and cluster overlap for pairing. A shared genre or a related topic can support independent assessments. |
| Evidence and references | Original paragraph offsets, known sentence IDs, canonical highlight/option/span alignment, and distinct locations for synthesis | The opportunity reviewer and blind solver must agree on the reference relationship and occurrence. The referent may follow the expression. |
| Learner scoring | Exact objective IDs, approved normalized extract variants and published word limits | The blind reviewer can independently verify additional contiguous short-answer extracts before keys freeze. A future open-ended scoring design is described in the runtime guide. |

## Remaining limits

- Shingles and pairing signals prioritize comparisons. A deeply rewritten duplicate or dependency without detectable overlap may escape those triggers when the modules were never nominated as counterparts.
- A comparison still depends on the reviewer's judgment. An ambiguous excerpt needs a narrower citation, and an unavailable required semantic verdict may delay bank admission or pairing until the bounded retry window is exhausted.
- Learner paraphrases outside the approved extract variants still score as incorrect. Selective semantic scoring would need opt-in rubrics, adjudication and calibration.

## Verification

The offline reading suites exercise the PostgreSQL lifecycle, evidence assembly, semantic contracts,
key freezing and learner scoring. The focused replay uses the recorded passage and authored
question with offline reviewer verdicts. Ruff and mypy cover the backend. Both GitHub Actions
jobs passed on the starting commit. [CI run 52741552455](https://github.com/AryanBL/Language-Learning-App/actions/runs/52741552455).

## Files

| File | Reason |
| --- | --- |
| `backend/app/assessment/reading/allocation.py` | Treats distinct passage metadata as a planning preference. |
| `backend/app/assessment/reading/assembly.py` | Resolves excerpts and reference citations against frozen paragraphs, deduplicates identical evidence and reports repairable location defects. |
| `backend/app/assessment/reading/attempt_log.py` | Displays both semantic stages with the review journal. |
| `backend/app/assessment/reading/bank.py` | Runs semantic checks through the existing review route and budgets, scopes repairs, resumes unresolved cases and freezes independently verified keys. Includes the existing slot-envelope recovery edits. |
| `backend/app/assessment/reading/bank_comparison.py` | Builds bank comparison requests and binds duplication and independence verdicts to their source material. |
| `backend/app/assessment/reading/compatibility.py` | Detects pair risk signals and uses persisted independence and duplication verdicts. |
| `backend/app/assessment/reading/draft_contracts.py` | Adds optional sentence and surrounding quotation fields to evidence excerpts. |
| `backend/app/assessment/reading/duplicates.py` | Separates exact passage identity from shingle overlap and records duplicate, distinct and unresolved findings. |
| `backend/app/assessment/reading/evidence.py` | Resolves exact and case-insensitive matches while preserving original offsets. |
| `backend/app/assessment/reading/fixtures.py` | Supplies offline semantic responses and explicit reference locations to fixture tests. |
| `backend/app/assessment/reading/prefetch.py` | Reads frozen pair verdicts at delivery selection and uses exact history exclusions. |
| `backend/app/assessment/reading/preflight.py` | Resolves approved reference spans, accepts forward referents and reserves exact pre-authoring agreement for structural keys. |
| `backend/app/assessment/reading/refinement.py` | Maps an answer-meaning defect to a scoped edit around the approved answer. |
| `backend/app/assessment/reading/semantic_review.py` | Defines private reviewer schemas, instructions and validation of answer verdicts. |
| `backend/app/assessment/reading/supply_plan.py` | Makes frozen pair verdicts available to inventory and prefers varied briefs. |
| `backend/app/assessment/reading/text.py` | Handles typographic punctuation and learner quotation wrappers when comparing frozen typed variants. |
| `backend/app/assessment/reading/validation.py` | Checks canonical spans, protects synthesis and leakage rules, and adds independently verified short-answer extracts. |
| `backend/app/skills/reading-diagnostic/references/runtime-loader-contract.md` | Describes the stage order, review contracts, eligibility and evidence rules. |
| `backend/app/skills/reading-diagnostic/versions/2.6.0/SKILL.md` | Specifies grounded, disambiguated citations. |
| `backend/app/skills/reading-diagnostic/versions/2.6.0/generate.md` | Explains approved answer meaning and excerpt locations to the author. |
| `backend/app/skills/reading-diagnostic/versions/2.6.0/refine.md` | Explains semantic answer repairs and the scope of shared banks and keys. |
| `backend/app/skills/reading-diagnostic/versions/2.6.0/review.md` | Explains excerpt context and independent confirmation of forward references. |
| `backend/tests/fixtures/reading_gapgpt_answer_wording.json` | Captures the frozen passage, authored item and approved answer from the December 30 GapGPT recording. |
| `backend/tests/test_reading_260_reliability.py` | Includes the existing offline coverage for question response-envelope recovery. |
| `backend/tests/test_reading_attempt_logging.py` | Keeps blind-review fixture assertions separate from semantic request packets. |
| `backend/tests/test_reading_campaign_remediation.py` | Replays case-only reference repair and rejects genuinely clipped evidence on a recorded passage. |
| `backend/tests/test_reading_evidence.py` | Covers deduplication, case and offset fidelity, context, ambiguity and conflicting locations. |
| `backend/tests/test_reading_opportunity_recovery.py` | Verifies that a negative semantic answer verdict repairs the affected question within its approved opportunity. |
| `backend/tests/test_reading_semantic_validation.py` | Covers answer verdicts, passage duplication, pairing and answer leakage, cataphora and typed scoring offline. |
| `docs/reading/README.md` | Documents the pipeline, scoring behavior and future selective semantic adjudication. |
| `docs/reading/validation-audit.md` | Records audit decisions, limits and file changes. |
