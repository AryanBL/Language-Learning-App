# Reading v2.6.0 semantic validation hardening

The audit started at `090bac222db71839c1a51fbc338f0b37f977c3df` on
`reading-skill-revise`. The fixes use the existing semantic review stages,
blind solver, repair scopes, request budgets, and database provenance.

| Bug and root cause | Fix | Offline regression |
| --- | --- | --- |
| Multi-word excerpts could start or end inside a word. The boundary check depended on the entire excerpt being alphabetic. An exact-case occurrence could also conceal another case-insensitive occurrence. | Check both edges in the original passage, including word continuations through internal hyphens and apostrophes. Match punctuation literally and map case-folded matches back to original offsets. Apply sentence and context constraints before requiring one occurrence. | `test_excerpt_cannot_clip_a_larger_word`, `test_punctuated_hyphenated_excerpt_keeps_frozen_offsets`, and `test_exact_case_does_not_hide_an_ambiguous_occurrence` |
| The bank-wide semantic flag could reject a pair already cleared by its contextual review, or clear all unresolved pairs with a single negative. Passage admission and delivery could also obtain separate duplication verdicts for the same pair. | Use the contextual duplication verdict for both admission and delivery when the two modules contain one passage each. Resolve multi-passage archive matches by passage hash pair. A global positive requires explicit pair coverage. A global negative clears no pair. Persist disagreements and their resolution. An exact duplicate still rejects before semantic review. | `test_pair_verdict_has_authority_over_global_flag`, `test_similar_passages_require_explicit_duplicate_review`, and `test_partial_archive_batch_reuses_only_resolved_passage_verdicts` |
| One invalid or missing response could discard valid sibling verdicts. The bank could also gain new required comparisons while a candidate was under review. | Validate each uniquely identified row and checkpoint the usable verdicts. Recompute required comparisons under the acceptance lock, including the archive fingerprint of the global result. Keep incomplete comparisons unresolved across retries or budget exhaustion. | `test_partial_archive_batch_reuses_only_resolved_passage_verdicts` and `test_changed_shared_option_and_choice_retry_only_unresolved_answer` |
| The wording check used a broad case normalization and trusted cached verdicts without checking their evidence again. A blind disagreement on a changed keyed option could send repair toward changing the answer reference when the stem or option wording needed correction. | Compare final option wording and shared option-bank context with the approved opportunity. Treat case changes as potentially meaningful, check both sets of citations against the frozen passage, and revalidate cached verdicts. The blind solver receives the public projection and its answer must agree with the frozen key. Scoped repair can restore the approved meaning by correcting the question or its options. | `test_choice_wording_preserves_case_that_can_change_meaning`, `test_recorded_gapgpt_wording_requires_contextual_verdict`, `test_equivalent_verdict_cannot_override_the_final_blind_solve`, and `test_choice_answer_mismatch_repairs_the_original_opportunity` |
| Review results could wait until finalization to reach the database. Recovery could reuse an unbound blind review, and dispatch journaling could release part of a reservation while an operation was still in flight. | Persist validated batches and a blind checkpoint bound to the final passage, public candidate, and key. Reserve room for the first blind solve and retain the HTTP reservation when dispatch is uncertain. A completed call reconciles to actual attempts. After interruption, reuse verified results and dispatch only unresolved work. Persist final verdicts with the acceptance transaction. | `test_semantic_batch_charges_reservation_or_actual_dispatches`, `test_process_interruption_checkpoints_blind_review_before_passage_review`, and the existing provider admission and PostgreSQL recovery cases |

## Verification

The Reading suite uses offline provider doubles and a disposable loopback
PostgreSQL 16.8 instance. The historical GapGPT replay fixtures are preserved.

- All 464 Reading tests passed, including historical replay, evidence and semantics,
  opportunity recovery, and database lifecycle cases. Pytest reported the existing
  Starlette test-client deprecation warning.
- `ruff check .` passed. `mypy app` reported no issues in 105 source files.
- The Git whitespace check passed with the repository's existing CRLF line endings
  recognized.
