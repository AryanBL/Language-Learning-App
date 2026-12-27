# Independent reviewer benchmark

The offline benchmark calls the v2.6.0 public projection, typed review contract,
evidence assembly and review validator directly. Its source is the manually
authored 674-word [library article](../../backend/app/assessment/reading/benchmark/library.md)
with eight paragraphs and the production B2 weighted allocation. The module
validates locally before any review callback runs. The benchmark has no default
review provider. It does not call passage generation or question generation.
It is exercised with deterministic reviewer responses in
[test_reading_260_reliability.py](../../backend/tests/test_reading_260_reliability.py).

Ground truth is based on the passage and its ten questions. The callback
receives only the production review context and public projection. Author keys,
expected findings and generator identity are absent. Production option order is
stable for a fixed candidate ID. The table uses authoring refs so answers can
be located before projection randomizes option order.

| Slot | Correct answer | Grounds |
| --- | --- | --- |
| q-a-1 | King Street | Named in paragraph a |
| q-a-2 | blue | Colour given beside the front steps in a |
| q-a-3 | b, some available capacity | Staff overlap in paragraph c can be shifted |
| q-a-4 | a, The evening bus | The subject of the preceding sentence is the antecedent in b |
| q-a-5 | a, test a limited extension before deciding whether to expand | The proposal in a and the proposed decision in h |
| q-a-6 | a, people can get there and back after work | Transport constraint and second bus trip in b |
| q-a-7 | b, some visitors need staff help | The housing form example in d |
| q-a-8 | c, earlier visitors might face longer waits | The cost introduced in f |
| q-a-9 | c, improve access without a comparable earlier loss | The stated condition in f |
| q-a-10 | a, measure local visits and delays and consider transport before transferring | Combine f's local measures and g's transfer qualification |

The sentence endings make up one group. There are ten scoring questions.

| Variant | Expected behavior | Ground-truth rationale |
| --- | --- | --- |
| Clean | Accept | The keys follow the local text and the two synthesis anchors identify the relationship |
| Wrong key | Block through independent disagreement | The distractor about automated borrowing changes the q-a-5 key but the article advocates a staffed trial |
| Ambiguous | Major clarity finding, q-a-5 | The underspecified stem asks for the subject without distinguishing central proposal from subtopic |
| Unanswerable | Major clarity finding, q-a-5 | The trial is prospective and the article supplies no attendance result |
| Unsupported inference | Major external-knowledge finding, q-a-5 | The passage offers no inference about the mayor's salary |
| Implausible distractor | Major distractor finding, q-a-5 | The moon railway is unrelated and implausible |
| Multiple answers | Major clarity finding, q-a-5 | Two options advocate substantially the same staffed trial |
| Cross-item leakage | Major leakage finding, q-a-9 | The stem states the limited trial identified by q-a-5 |
| Difficulty mismatch | Major difficulty finding, q-a-10 | Matching the first word of an option bypasses passage reading |
| Competency mismatch | Major competency finding, q-a-10 | Option word spotting bypasses the intended synthesis of f and g |
| Advisory wording | Minor clarity finding, q-a-5 | The unusual verb in the stem is avoidable, while the key remains recoverable |
| Invalid evidence | Reject during local projection | The purported quotation is absent. The reviewer receives no request |

Clean and defective variants are newly constructed fixtures. The historical
QGEN report contributes context only. Its full outputs were unavailable, so no
historical provider output was synthesized or used as ground truth. Existing
offline regressions cover count variants, reference identification, heading
rules and NOT_GIVEN scope at their own contract and evidence boundaries.
The active B2 benchmark allocation has no NOT_GIVEN or matching-heading slot.
Provider-facing benchmarks for those semantic judgments and a separately
authored C1 case set remain future work.

The harness reports schema and canonical review validity separately.
Independent answer accuracy compares solves with the audited key and counts
an explicit unsolved result when ambiguity or missing support is expected.
Agreement compares with the candidate's submitted key. Evidence accuracy
compares exact anchored locations with the saved support. Other adequate spans
require manual adjudication. Findings are matched by dimension and target with
multiplicity. Precision is detected findings divided by reported findings.
Recall is detected findings divided by expected findings. F1 uses
`2 TP / (2 TP + FP + FN)`. Severity matches are scored over detected targets.
Mechanical actionability checks a target, a reason and the required difficulty
metadata. It does not establish that the proposed criticism is educationally
useful. False acceptance and false rejection are measured among cases with an
expected decision and a conclusive result. Repetition consistency counts
matching decision pairs. Rates carry numerator and denominator, with null for
a zero denominator. Per-run provider usage is preserved when supplied, and
latency is measured at the callback boundary.

The offline suite tests the measurement machinery with fixed responses.
The benchmark is small, English-only, based on one source and unsuitable for
ranking live models. It contains no measured live reviewer performance.
