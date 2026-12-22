> For new adaptive sessions see [Reading 2.2.0](reading-diagnostic-v3.md#adaptive-reading-220). This document covers retained snapshot 2.

# Reading skill 2.1.0: evaluation and compatibility

This experimental skill shares the V3 scoring units, timing, blueprint 2.0.0,
output contract 2.0.0 and snapshot 2. Its skill version and operation hashes
separate its inventory from 2.0.0. Existing attempts retain their snapshots.
The API and worker default to 2.0.0.

The generation request includes the selected levels and item families. Paragraph
counts can vary within the blueprint, and total word limits remain mandatory.
For strict generation and repair with `nvidia/nemotron-3.5-super-vl:free`,
the schema uses the blueprint's maximum paragraph count and constrains
paragraph length because unconstrained live drafts repeatedly fell short.
Choice and matching banks are ordered using opaque option IDs derived from the
candidate UUID. Paragraph labels and judgment codes retain their natural order.
The review projection and learner presentation use the same ordering. Scoring
continues to use the frozen option ID or explicitly normalized passage extracts.

Tables can contain two to four pipe-separated cells per row, with the single
scored gap in the last cell. The header count must match every row. Summaries
display related gaps inline. Each blank has its own existing unit ID, save state,
flag and score. Headings and sentence endings use each option at most once.

## Live checks

Run from `backend/` with `PROFILE_TEST_DATABASE_URL` pointing to an isolated
PostgreSQL test database. Use free Kilo or OpenRouter routes. The runner checks
the configured endpoints and zero input/output prices before generation.
For OpenRouter, set `OPENROUTER_API_KEY` in the ignored root `.env` and set
`READING_GENERATION_PROVIDER=openrouter` and `READING_REFINEMENT_PROVIDER=openrouter`
for the evaluation process. Keep production
workers off the same free quota during evaluation. The evaluation uses a unique
schema and drops it on exit. Each output directory must be new and private:
it contains full assessment material, model responses and keys.

```sh
PYTHONPATH=. READING_TIMED_SKILL=2.0.0 python tests/reading_evaluation.py \
  screening A1 A2 B1 B2 C1 C2 --budget 14 --output logs/baseline-en
PYTHONPATH=. READING_TIMED_SKILL=2.1.0 python tests/reading_evaluation.py \
  screening A1 A2 B1 B2 C1 C2 --budget 14 --output logs/candidate-en
```

Budget is per invocation. Allocate within the remaining daily quota. Each
successful generation needs at least two requests. Retries and repairs also
consume the budget. The runner ends a batch after a rate-limited workflow and
returns nonzero on incomplete coverage. Use
`--samples 2` for independent repetitions. Resume missing bands in another
directory when quota permits.

`results.jsonl` summarizes workflow outcomes. Join to `reading/calls.jsonl` on
trace ID. Count HTTP responses, transport failures, generation and refinement
drafts, validation failures, review disagreements and bank acceptance separately.
Use reported usage only. Compare like model settings and band mixes. Inspect
first drafts as well as accepted versions to identify repairs that simplify
the skill being measured.

## Release checks

Blindly compare paired passages and solve the public tasks before looking at
the keys. Score coherence, naturalness, level fit, evidence, paraphrasing,
distractors and independence from 1 (unusable) through 3 (needs revision) to
5 (strong). Record concrete evidence for any defect. Reject unsupported,
ambiguous or incorrectly keyed items regardless of average score. Cover every
family in both languages and record provider failures separately. Pilot with
learners before interpreting scores as calibrated CEFR levels.

For rollout, first deploy the supporting UI and backend, then stock an isolated
2.1.0 worker and verify compatible inventory in each language. Keep 2.0.0
inventory available for in-progress attempts. Set `READING_TIMED_SKILL=2.1.0`
on the API for new starts only after evaluation and inventory checks pass.
Reverting this setting affects new attempts; never rewrite existing keys.

Reference material: [IELTS sample tasks](https://ielts.org/cdn/Sample-tests/ielts-academic-reading-sample-tasks-2023.pdf),
[Academic Reading format](https://ielts.org/take-a-test/test-types/ielts-academic-test/ielts-academic-format-reading/),
and [CEFR self-assessment grid](https://europass.europa.eu/en/common-european-framework-reference-language-skills).
