# Reading v2.6.0 post-fix live campaign — Kilo Super VL summary

**Campaign:** Reading v2.6.0 controlled live evaluation, December 2026
**Branch:** `reading-skill-revise`, commit `cd01e4c`
**Global budget:** 60 inference POSTs (zero-cost providers only)
**POSTs used:** 20 / 60 (12 reviewer benchmark + 8 B2 lifecycle)
**POSTs remaining:** 40 / 60 (campaign concluded early; remaining budget unused)
**Providers:** Kilo free-pool only (OpenRouter `:free` rate-limited at 429)
**Database:** Isolated disposable PostgreSQL (`reading-test-pg2`, Unix socket)
**Environment:** `RUN_LIVE_AI_TESTS=1` during live runs; restored to `0` after
**Credentials:** `key.txt` untouched, untracked, gitignored; no credential values in reports

## Provider compatibility

### OpenRouter `nvidia/nemotron-3.5-super-vl:free`
Direct HTTP test returned `429 Too Many Requests` — the free tier's shared
daily quota was exhausted. No inference POSTs were dispatched to OpenRouter in
this campaign. The model is capable (verified via direct HTTP with a different
key earlier in the day) but unavailable for live campaign use due to quota
limits.

### Kilo `nvidia/nemotron-3.5-super-vl:free`
All 20 POSTs returned HTTP 200. The model:
- Produces schema-valid JSON in `strict_json_schema` wire mode (reviewer benchmark)
- Produces schema-valid passage drafts (B2 lifecycle)
- Cannot reliably hit the 600–750 word passage length target (B2 lifecycle failure)
- Cannot reliably produce contract-valid review output (3 contract failures in benchmark)
- Has poor finding quality (0 TP in most cases, 7 false positives in leakage case)

## Campaign results

### Reviewer benchmark (all 11 cases, Kilo Super VL, strict_json_schema)

| Category | Count |
|----------|-------|
| Schema-valid responses | 10 / 10 adjudicated cases |
| Contract-valid responses | 7 / 10 |
| Correct accept/reject decisions | 6 / 10 |
| Incorrect rejections | 1 (clean module) |
| Incorrect acceptances | 1 (ambiguous module) |
| Contract failures | 3 (wrong_key, unsupported_inference, implausible_distractor) |
| Structural failures (zero POST) | 1 (invalid_evidence, expected) |
| True positive findings | 1 (competency case only) |
| Cases with precision 0.0 | 4 of 5 measurable |
| Cases with recall 0.0 | 4 of 5 measurable |

### B2 lifecycle (Kilo Super VL, json_object)

| Stage | Result |
|-------|--------|
| Passage draft | passed |
| Passage length check | failed (`passage_length`) |
| Question generation | not reached |
| Review | not reached |
| Approval | not reached |

## Key conclusions

1. **No reliable free independent reviewer was identified.** Kilo Super VL
   improved schema validity over OpenRouter Super VL from the prior campaign
   (10/11 vs 2/12 schema-valid) but introduced contract failures and poor
   finding quality. Two incorrect decisions (clean rejected, ambiguous accepted)
   demonstrate that neither free provider is safe for unattended shared approval.

2. **Passage generation is the bottleneck for Kilo Super VL.** Schema-valid
   drafts are produced, but the 600–750 word length constraint is not reliably
   met, blocking the lifecycle before review is reached.

3. **Contract validation catches real problems.** 3 of 11 benchmark cases
   produced schema-valid but contract-invalid output that would have blocked a
   live module. The local validation boundary is functioning as designed.

4. **The 60-POST cap was not exhausted.** 20 POSTs were used; 40 remain. The
   campaign was scoped to the reviewer benchmark and one B2 lifecycle attempt
   because OpenRouter quota exhaustion and Kilo's passage length failure
   limited what could be productively tested within the remaining budget.

## Safeguard compliance

- Zero-cost inference only: confirmed — Kilo free-pool, USD 0 reported cost
- No paid fallback, no credits, no `key.txt` exposure/modification/commit
- Max 60 POSTs: 20 used, 40 remaining, no overage
- Isolated disposable PostgreSQL: used and torn down
- `RUN_LIVE_AI_TESTS=1` during live runs, `0` after
- v2.6.0 implementation preserved — no weakening of safeguards, no legacy paths
- Reports are sanitized — no credentials, no keys, no authorization patterns
- Commit sanitized reports only; no push

## Artifacts

Campaign ledger and per-case outputs are stored under
`artifacts/reading-live-v260/reviewer-post-fix-campaign-20261227/` (gitignored).
Reports in this directory:
- `reviewer-benchmark-kilo-supervl-20261227.md` — full case-by-case results
- `live-evaluation-kilo-supervl-20261227.md` — B2 lifecycle results
- This file — campaign summary and provider compatibility
