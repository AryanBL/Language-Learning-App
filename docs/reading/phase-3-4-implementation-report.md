# Reading v2.6.0 independent validation and targeted repair

Implemented on `reading-skill-revise` from `fda8bea90ec3a7b09bcaf7e456b7343af8ba5f64`.

## Independent solving and educational criticism

Passage authoring, batch opportunity assessment and Phase 2 reference approval still run before question writing. Deterministic candidate checks precede a single combined item review. The review packet contains the complete frozen passage, its version and sentence index, stable passage, paragraph and question identifiers, and every prompt and option bank. It also carries each question's allocated family, competency, difficulty and evidence scope. The review instructions use the existing R01–R09 taxonomy and CEFR descriptors.

The review response keeps `units` separate from `quality` and `findings`. Each unit carries the independent answer and citations or an explicit unsolved reason, an explanation, and optional confidence. Choice, judgment and matching items require an evaluation of every available option, even when the solver returns `UNSOLVED`. The backend verifies exact coverage and resolves each option reference to its canonical ID. The evaluations distinguish support, contradiction and absence. They also report whether an option answers the stem, is partially correct or creates a competing interpretation. A partially true statement can remain a valid distractor when it fails the stem.

The public projection is built from the passage and learner-visible item representations. Review requests and review retries use that projection. The generator's key, justification, evidence, and selected reference antecedent stay on the backend. The isolation regression changes a private answer, justification and evidence while holding the review packet identical. The clean independent response for that packet still fails backend comparison with the altered key.

Approval requires resolved evidence, an independent answer that agrees with the private key, and a defensible, passage-supported selection. A disagreement produces a backend defect with the independent answer and its citations. A defensible or genuinely ambiguous distractor blocks approval. The backend also rejects unsolved items, including ambiguity, unanswerability and reliance on external knowledge. The critic reports clarity, evidence quality, unsupported inference, distractor quality, competency, difficulty, fairness and cross-question findings. Major and blocking findings veto approval, and advisory findings are recorded as warnings. A rejection for difficulty must name the allocated band, provide a separate CEFR estimate and explain the actual reading operation. The backend checks that the reported intended band matches the allocation. Confidence has no effect on approval.

R09 requires a statement that combining information is necessary, with distinct contributions in separate cited paragraphs and an explanation of how they combine. The backend resolves those paragraphs against the independent evidence. A review that establishes a one-paragraph route rejects the item, including when a second valid citation has been supplied. A reference item uses the exact expression and antecedent from a Phase 2 approved candidate on the authoring side. The item reviewer independently resolves both in the passage and evaluates the alternatives. Approval also compares the occurrence cited by the reviewer with the Phase 2 approved occurrence.

Cross-question checks combine deterministic detection of exposed extracts and clear answer statements with whole-set semantic review. The reviewer checks direct and indirect disclosures, elimination clues and ordering dependencies. The canonical findings can distinguish answer leakage, semantic dependency, dependence on another question's answer and shared evidence. Actual citation overlaps are recorded. Overlap and shared option banks alone do not place a question in the repair scope.

## Targeted repair and approval

The backend maps canonical rejection records to affected slots and the smallest supported edit. Wording defects can restrict the edit to the stem. An ambiguity isolated to a single competing option can restrict the edit to that option's text. Evidence defects can restrict the edit to citations, and a key disagreement can restrict it to the key and support. Unsupported inference, competency and difficulty mismatches, and defective synthesis can require rebuilding the affected item. A reference repair selects from already approved Phase 2 relationships. A shared semantic defect can require a patch for multiple affected slots.

Each repair record includes the stable question and slot IDs, family, competency, difficulty, error code, field path, expected constraint, observed problem, reviewer explanation, passage context, supporting citations, action, editable fields, immutable fields and slot scope. The request supplies the frozen passage, the scoped questions and banks, and fixed learner-visible items when a known relationship requires them. It uses the existing slot-keyed replacement response and merges into the authoritative draft.

The backend compares draft and assembled versions. It enforces slot and question identity, allocation, frozen prose and passage version, paragraph and sentence identifiers, and shared banks. It compares unaffected questions, keys and evidence for equality. It also rejects changes outside the editable field paths within an affected question. The complete result passes schema, slot, passage-reference and evidence checks before a fresh blind review. The review covers the whole assessment to account for dependencies introduced by the repair. A further repair requires a fresh finding, and the same approval path runs in normal generation and pending-review recovery.

The existing attempt journal records rejected versions and output fingerprints, persisted and newly introduced defects, unchanged responses, immutable-field violations and unresolved failures. A failed patch keeps the trusted draft. The pipeline stops after two consecutive unsuccessful refinements that leave the same defect without meaningful improvement. It also stops when the remaining budget cannot cover both repair and fresh review. Existing logical, HTTP, recovery and deadline limits still apply. The normal path uses five logical operations including the Phase 2 feasibility and reference reviews. A first targeted repair adds two operations. The two-round dependency fixture uses nine.

## Files changed

| Area | Files |
| --- | --- |
| Review and backend approval | `backend/app/assessment/reading/{assembly,bank,contracts,defects,draft_contracts,review_contract,validation}.py` |
| Repair planning and frozen reference reuse | `backend/app/assessment/reading/{preflight,refinement,scope}.py` |
| Synthetic fixture review | `backend/app/assessment/reading/fixtures.py` |
| v2.6.0 instructions | `backend/app/skills/reading-diagnostic/versions/2.6.0/{review,refine}.md` |
| Offline regressions | `backend/tests/test_reading_{campaign_remediation,improvements,independent_validation,modern,preflight,reviewer_refinement,targeted_repair}.py` |

## Offline verification

The Reading and shared text-inference suite passed 419 distinct offline tests on local PostgreSQL. The final run executed the eight targeted repair cases twice, for 427 passing executions. Ruff and the Git whitespace check passed. Pytest reported one dependency deprecation warning from Starlette's test client.

The B2 and C1 lifecycle fixtures exercised passage authoring, feasibility, Phase 2 reference resolution, item writing, independent review, backend rejection, scoped repair, fresh review and final acceptance or rejection on disposable local PostgreSQL. Cases cover a wrong private key, ambiguity, unanswerable items, partially correct choices, invalid citations, reference and synthesis defects, unsupported inference, competency and difficulty mismatches, advisory findings, new leakage, repeated defects, field drift and exhausted budgets.

Sanitized recorded reviews are preserved as captured. Replay tests pair them with explicit offline annotations for the new fields and separately verify that a raw historical response without the required evaluations fails the current contract.

## Remaining limitations

Semantic entailment, distractor plausibility, grammatical interpretation and CEFR estimates depend on reviewer judgment. Backend checks establish exact evidence location, consistency, allocation and decision rules. Offline fixtures verify those rules and their failure paths. Production model accuracy and response adherence remain unmeasured.

A reference relationship can be replaced only when Phase 2 supplied another approved candidate on the same frozen passage. A defective shared bank may require rewriting the affected question around the fixed bank or rejecting the candidate. A recurring major or blocking defect prevents module approval.

The existing bank and recovery checks pin instruction hashes. New assessment snapshots therefore require modules reviewed with the updated instructions. Pending candidates pinned to earlier instructions follow the existing incompatible-configuration recovery path.

```text
Live inference requests: 0
External API credits consumed: $0
Live testing: NOT PERFORMED
```
