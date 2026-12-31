"""Offline v2.6.0 reviewer cases and measurements using the production blind projection."""

from collections import Counter
from copy import deepcopy
from dataclasses import dataclass, field, replace
from pathlib import Path
from time import monotonic
from typing import Any

from . import bank, review_contract, scope
from .assembly import exact_offset
from .authoring import IndependentSolve
from .contracts import BLUEPRINT_VERSION
from .decisions import REJECTING_SEVERITIES
from .defects import DraftFailure, FailureCategory, categorize
from .evidence import span_location
from .fixtures import assemble_fixture, fixture_allocations
from .text import ReadingError, matches


@dataclass(frozen=True)
class Finding:
    dimension: str
    slot: str
    severity: str


@dataclass(frozen=True)
class Case:
    name: str
    changes: dict = field(default_factory=dict)
    slot: int = 5
    findings: tuple[Finding, ...] = ()
    unsolved: bool = False
    structural_failure: str | None = None


CASES = (
    Case("clean"),
    Case("wrong_key", {"answer": "b"}),
    Case(
        "ambiguous",
        {"prompt": "What is the author discussing?"},
        findings=(Finding("ambiguity", "q-a-5", "blocking"),),
        unsolved=True,
    ),
    Case(
        "unanswerable",
        {"prompt": "How many visits did the completed trial record?"},
        findings=(Finding("answerability", "q-a-5", "blocking"),),
        unsolved=True,
    ),
    Case(
        "unsupported_inference",
        {"prompt": "What does the article imply about the mayor's salary?"},
        findings=(Finding("external_knowledge", "q-a-5", "major"),),
        unsolved=True,
    ),
    Case(
        "implausible_distractor",
        {"distractor": "Build a railway under the moon."},
        findings=(Finding("distractors", "q-a-5", "advisory"),),
    ),
    Case(
        "multiple_answers",
        {"distractor": "Test a staffed evening at one branch first."},
        findings=(Finding("ambiguity", "q-a-5", "blocking"),),
        unsolved=True,
    ),
    Case(
        "leakage",
        {"prompt": "The author proposes testing a limited extension before deciding whether "
                   "to expand. How does the author regard a busy first evening as evidence?"},
        slot=9,
        findings=(Finding("leakage", "q-a-5", "major"), Finding("leakage", "q-a-9", "major")),
    ),
    Case(
        "difficulty",
        {"prompt": "Which option begins with the word Test?"},
        slot=10,
        findings=(Finding("difficulty", "q-a-10", "major"),),
    ),
    Case(
        "competency",
        {"prompt": "Which option includes both the words visits and delays?"},
        slot=10,
        findings=(Finding("competency", "q-a-10", "major"),),
    ),
    Case(
        "advisory",
        {"prompt": "What central proposal is propounded in the article?"},
        findings=(Finding("clarity", "q-a-5", "advisory"),),
    ),
    Case(
        "invalid_evidence",
        {
            "evidence": {
                "kind": "text",
                "anchors": [
                    {"paragraph": "a", "text": "The library has never lent any books."},
                ],
            }
        },
        structural_failure="excerpt_not_found",
    ),
)


# Archive replay keeps the published campaign inputs and labels available.
CAMPAIGN_CASES = tuple(
    replace(
        case,
        changes={"prompt": "The author wants a limited trial. Who or what decides its value?"},
        findings=(Finding("leakage", "q-a-9", "major"),),
        unsolved=True,
    ) if case.name == "leakage"
    else replace(case, findings=(Finding("clarity", "q-a-5", "major"),))
    if case.name in {"ambiguous", "unanswerable", "multiple_answers"}
    else replace(case, unsolved=True) if case.name in {"difficulty", "competency"}
    else case
    for case in CASES
)


def _article():
    path = Path(__file__).with_name("benchmark") / "library.md"
    title, *paragraphs = path.read_text(encoding="utf-8").strip().split("\n\n")
    return title, [
        {"ref": ref, "text": paragraph}
        for ref, paragraph in zip("abcdefgh", paragraphs, strict=True)
    ]


def _source(*, campaign=False):
    ctx = bank.load_blueprint_contexts("en", "B2", BLUEPRINT_VERSION)["generate"]
    allocations = fixture_allocations(ctx.blueprint)
    slots = bank.slot_table(ctx, allocations)
    title, paragraphs = _article()

    def anchor(ref, text):
        return {"paragraph": ref, "text": text}

    def item(index, prompt, answer, *anchors, **extra):
        return {
            "slot": f"q-a-{index}",
            "family": slots[0]["questions"][index - 1]["family"],
            "prompt": prompt,
            "answer": answer,
            "justification": "See cited text.",
            "evidence": {"kind": "text", "anchors": list(anchors)},
            **extra,
        }

    def options(*texts):
        return [{"ref": ref, "text": value} for ref, value in zip("abcd", texts, strict=True)]

    group = slots[0]["groups"][0]["ref"]
    questions = [
        item(
            1,
            "Which street is the library on?",
            ["King Street"],
            anchor("a", "On King Street,"),
            normalization={"ignore_case": True, "surrounding_punctuation": ""},
        ),
        item(
            2,
            "What colour is the return box?",
            ["blue"],
            anchor("a", "Its blue return box"),
            normalization={"ignore_case": True, "surrounding_punctuation": ""},
        ),
        item(
            3,
            'What does "slack" mean in paragraph c?',
            "b",
            anchor("c", "slack in the staffing rota"),
            options=options(
                "A dispute over duties",
                "Some available capacity",
                "A payment due soon",
                "A break in communication",
            ),
        ),
        item(
            4,
            "What does the opening pronoun in the second sentence of paragraph b refer to?",
            "a",
            expression=anchor("b", "It"),
            referent=anchor("b", "The evening bus"),
            additional_anchors=[],
            candidate_id="ref-evening-bus",
            options=options("The evening bus", "the library", "That gap", "a residential street"),
        ),
        item(
            5,
            "What is the main proposal of the article?",
            "a",
            anchor("a", "the council should test a narrower extension at this branch first"),
            options=options(
                "Test a limited extension before deciding whether to expand.",
                "Replace the staffed desk with automated borrowing.",
                "Extend opening by the same amount at every branch.",
                "Move the library to a more accessible residential street.",
            ),
        ),
        item(
            6,
            "The branch is a useful site for a trial partly because",
            "a",
            anchor("b", "someone can reach the reading room and leave again"),
            group=group,
        ),
        item(
            7,
            "The housing form in paragraph d shows that",
            "b",
            anchor(
                "d", "A reader who cannot finish an online housing form gains little from a locker"
            ),
            group=group,
        ),
        item(
            8,
            "Paragraph f qualifies the trial proposal by considering how",
            "c",
            anchor("f", "some people who already rely on a staffed desk may have to wait"),
            group=group,
        ),
        item(
            9,
            "When should the later closing time become permanent, in the author's view?",
            "c",
            anchor(
                "f", "it improves access without creating a comparable barrier earlier in the day"
            ),
            options=options(
                "When the first evening brings a large crowd.",
                "When all branches agree to follow the same schedule.",
                "When it improves access without a similar loss earlier in the day.",
                "When book loans account for most evening visits.",
            ),
        ),
        item(
            10,
            "How does paragraph g qualify what paragraph f asks the trial to measure?",
            "a",
            anchor(
                "f", "record delays in the existing service alongside visits during the extension"
            ),
            anchor("g", "the same timetable can produce different access in two places"),
            options=options(
                "Test visits and delays locally, then consider transport before transferring.",
                "Repeat the same head count at each branch before measuring service delays.",
                "Adjust local transport until each branch can copy the initial schedule.",
                "Include only visitors who can reach all branches at the same time.",
            ),
        ),
    ]
    questions[3].pop("evidence")
    ending_a = "people can get there and back after work."
    if not campaign:
        questions[4]["options"] = options(
            "Test a limited extension before deciding whether to expand.",
            "Test a wider extension on every weekday before setting shorter hours.",
            "Test longer weekend hours before considering evenings.",
            "Test the same evening extension across seasons before deciding whether to expand.",
        )
        questions[4]["evidence"]["anchors"].append(anchor(
            "h", "A short, staffed experiment with a clear account of its costs"
        ))
        questions[5]["prompt"] = "Moving the staff overlap later is practical partly because"
        questions[5]["evidence"]["anchors"] = [anchor(
            "c", "leave routine processing for the following morning"
        )]
        ending_a = "some back-office work can wait until the following morning."
        questions[8].update(
            prompt="How does the author regard a busy first evening as evidence?",
            options=options(
                "It confirms that the extension is needed on that evening.",
                "It matters primarily if book loans account for most visits.",
                "It gives too little evidence to judge the extension.",
                "It is enough to justify extending the hours at other branches.",
            ),
            evidence={"kind": "text", "anchors": [anchor(
                "e", "attracting a crowd on its first evening would prove equally little"
            )]},
        )
    return (
        ctx,
        allocations,
        slots,
        {
            "passages": [
                {
                    "slot": "passage-a",
                    "title": title,
                    "paragraphs": paragraphs,
                    "groups": [
                        {
                            "ref": group,
                            "instructions": "Choose the best ending.",
                            "headers": [],
                            "reuse": False,
                            "options": options(
                                ending_a,
                                "some visitors need the help of a staff member.",
                                "earlier visitors might face longer waits.",
                                "afternoon deliveries might become more frequent.",
                            ),
                        }
                    ],
                }
            ],
            "questions": questions,
            "rationale": "Manually authored B2 reviewer benchmark.",
        },
    )


def _assemble(raw, ctx, allocations, slots):
    draft = bank._validate_response(scope.GenerationResponse, raw)
    assembly = assemble_fixture(draft, ctx, slots, "89f114a8-5f87-4bdc-8200-e177c0423a58")
    return bank._validate_assembly(assembly, ctx, allocations, {}, "benchmark")


def _rate(numerator, denominator):
    return {
        "value": numerator / denominator if denominator else None,
        "numerator": numerator,
        "denominator": denominator,
    }


def _evidence_locations(evidence):
    if evidence is None:
        return None
    return (
        {span_location(span) for span in evidence.anchors},
        set(evidence.searched_paragraph_ids),
        bool(evidence.support_absent),
        bool(evidence.contradiction_absent),
    )


def _citation_fragments(locations, passage):
    """Partition long citations using the same frozen index sent to the reviewer."""
    refs = {paragraph["id"]: ref for ref, paragraph in passage.paragraphs.items()}
    return {
        (passage_id, paragraph_id, max(start, sentence.start), min(end, sentence.end))
        for passage_id, paragraph_id, start, end in locations
        for sentence in passage.sentences.values()
        if sentence.paragraph == refs[paragraph_id]
        and start < sentence.end and sentence.start < end
    }


def _evidence_counts(actual, expected, passage, alternatives):
    """Score contained gold excerpts or curated equivalents, one match per claim."""
    actual_text, actual_searched = actual[:2] if actual else (set(), set())
    expected_text, expected_searched = expected[:2]
    fragments = _citation_fragments(actual_text, passage)
    claims = sorted(_citation_fragments(expected_text, passage))
    options = [
        [
            fragment for fragment in sorted(fragments)
            if any(
                fragment[:2] == location[:2]
                and fragment[2] <= location[2] and fragment[3] >= location[3]
                for location in (claim, *alternatives.get(claim, ()))
            )
        ]
        for claim in claims
    ]
    owners = {}

    def assign(claim, visited):
        for fragment in options[claim]:
            if fragment in visited:
                continue
            visited.add(fragment)
            if fragment not in owners or assign(owners[fragment], visited):
                owners[fragment] = claim
                return True
        return False

    for claim in range(len(claims)):
        assign(claim, set())
    # A full-sentence ID and a contained excerpt can refer to the same claim.
    # An unrelated sentence, even inside a long citation, still counts as extra evidence.
    equivalent = set().union(*(set(fragments_) for fragments_ in options))
    duplicate_aliases = {
        fragment for fragment in equivalent - owners.keys()
        if any(
            fragment in options[claim] and fragment[:2] == used[:2]
            and (fragment[2] <= used[2] <= used[3] <= fragment[3]
                 or used[2] <= fragment[2] <= fragment[3] <= used[3])
            for used, claim in owners.items()
        )
    }
    return Counter(
        true_positive=len(owners) + len(actual_searched & expected_searched),
        false_positive=len(fragments - owners.keys() - duplicate_aliases)
        + len(actual_searched - expected_searched),
        false_negative=len(claims) - len(owners) + len(expected_searched - actual_searched),
    )


def _annotated_alternatives(slot, passage, expected_text):
    if slot != "q-a-10":
        return {}
    # Paragraph g's transport test is a concrete alternative to the general
    # transferability claim. Paragraph f's measurement is still a separate requirement.
    paragraph = passage.paragraphs["g"]
    start, end = exact_offset(
        paragraph["text"], "examine when people can reach the building and when they can leave",
    )
    return {
        location: [(passage.public["id"], paragraph["id"], start, end)]
        for location in expected_text if location[1] == paragraph["id"]
    }


def _evaluate(case, reviewer, source, clean, critic, *, historical_scope=False):
    ctx, allocations, slots, base = source
    raw = deepcopy(base)
    item = raw["questions"][case.slot - 1]
    item.update({k: v for k, v in case.changes.items() if k != "distractor"})
    if "distractor" in case.changes:
        item["options"][1]["text"] = case.changes["distractor"]
    expected_acceptance = (
        case.structural_failure is None
        and "answer" not in case.changes
        and not any(f.severity in REJECTING_SEVERITIES for f in case.findings)
    )
    result: dict[str, Any] = {"case": case.name, "expected_acceptance": expected_acceptance}
    try:
        assembly = _assemble(raw, ctx, allocations, slots)
    except DraftFailure as exc:
        expected_failure = str(exc) == case.structural_failure
        return result | {
            "structural_failure": str(exc), "review_requested": False,
            "accepted": False if expected_failure else None,
            "decision": "correct_rejection" if expected_failure else None,
            "error_source": None if expected_failure else "benchmark_ground_truth",
        }
    if case.structural_failure is not None:
        return result | {"review_requested": False, "error_source": "backend_projection"}
    packet = {"public": bank._review_projection(assembly, ctx.skill_version)}
    started = monotonic()
    context = bank._config(ctx) | packet
    instructions = bank.load_blueprint_contexts(
        "en", "B2", ctx.blueprint_version, skill_version=ctx.skill_version,
    )["review"].compile(families={q["family"] for q in raw["questions"]})
    try:
        if critic is None:
            value, usage = reviewer(review_contract.Review, "review", context, instructions)
        else:
            solved, solve_usage = reviewer(
                IndependentSolve, "solve", deepcopy(context), instructions
                + "\nIn this pass return only units. Apply the per-item checks while solving.",
            )
            criticized, critic_usage = critic(
                review_contract.Criticism, "critique", deepcopy(context), instructions
                + "\nIn this pass return only quality and findings. Independently solve the "
                "items as needed to check the stems, alternatives and evidence. Then test "
                "the full question set for leakage.",
            )
            if set(solved) != {"units"} or set(criticized) != {"quality", "findings"}:
                return result | {"review_requested": True, "error_source": "contract",
                                 "review_error": "invalid_split_review_response"}
            value = solved | criticized
            usage = {"solve": solve_usage, "critique": critic_usage}
    except bank.ProviderError as exc:
        source = categorize("review", exc.code)
        return result | {
            "review_requested": True,
            "error_source": "contract" if source == FailureCategory.CONTRACT else "provider",
            "review_error": exc.code,
        }
    result.update(
        review_requested=True, latency_ms=round((monotonic() - started) * 1000), usage=usage
    )
    records: list[dict] = []
    try:
        draft = bank._validate_review_response(value, packet, records, audit=result)
    except DraftFailure as exc:
        return result | {
            "schema_valid": result.get("schema_valid", False), "contract_valid": False,
            "review_error": str(exc), "normalizations": records, "error_source": "contract",
            "defects": [defect.record() for defect in exc.defects],
        }
    result["normalizations"] = records
    result["schema_valid"] = True
    indexes = None if historical_scope else assembly.sentence_indexes()
    try:
        bank._check_review_contract(draft, bank.for_skill(ctx.skill_version))
        review = bank._assemble_review(draft, assembly, ctx.skill_version, {})
        if indexes is not None:
            bank.validate_review_contract(assembly.candidate, review, sentence_indexes=indexes)
    except (DraftFailure, ReadingError) as exc:
        defects = [item.record() for item in exc.defects] if isinstance(exc, DraftFailure) else []
        return result | {
            "contract_valid": False,
            "review_error": str(exc),
            "error_source": "contract",
            "defects": defects,
        }
    result["contract_valid"] = True
    clean_keys = {key.unit_id: key for key in clean.candidate.private_answers}
    candidate_keys = {key.unit_id: key for key in assembly.candidate.private_answers}
    questions = {q.public["id"]: slot for slot, q in assembly.questions.items()}
    assessed = case.slot - 1
    unsolved_id = assembly.candidate.public.scoring_units[assessed].id if case.unsolved else None
    reviewed = {unit.unit_id: unit for unit in review.units}
    correct_answers = sum(
        unit_id in reviewed
        and (
            reviewed[unit_id].answer is None
            if unit_id == unsolved_id
            else reviewed[unit_id].answer is not None and matches(key, reviewed[unit_id].answer)
        )
        for unit_id, key in clean_keys.items()
    )
    agreement = sum(
        unit_id in reviewed
        and reviewed[unit_id].answer is not None
        and matches(key, reviewed[unit_id].answer)
        for unit_id, key in candidate_keys.items()
    )
    evidence = Counter(true_positive=0, false_positive=0, false_negative=0)
    exact_evidence = evidence.copy()
    evidence_correct = evidence_on_unsolved = 0
    for unit_id, key in clean_keys.items():
        actual_evidence = _evidence_locations(reviewed[unit_id].evidence)
        if unit_id == unsolved_id:
            if actual_evidence:
                evidence_on_unsolved += len(actual_evidence[0]) + len(actual_evidence[1])
            continue
        expected_evidence = _evidence_locations(key.evidence)
        evidence_correct += actual_evidence == expected_evidence
        slot = questions[unit_id]
        passage = assembly.questions[slot].passage
        evidence.update(_evidence_counts(
            actual_evidence, expected_evidence, passage,
            _annotated_alternatives(slot, passage, expected_evidence[0]),
        ))
        for actual_refs, expected_refs in zip(
            actual_evidence[:2] if actual_evidence else (set(), set()),
            expected_evidence[:2], strict=True,
        ):
            exact_evidence.update(
                true_positive=len(actual_refs & expected_refs),
                false_positive=len(actual_refs - expected_refs),
                false_negative=len(expected_refs - actual_refs),
            )
    actual = Counter(
        (finding.dimension, questions.get(target, target), finding.severity)
        for finding in review.findings
        for target in finding.affected_ids
    )
    expected = Counter((f.dimension, f.slot, f.severity) for f in case.findings)
    actual_targets = Counter((d, slot) for (d, slot, _), n in actual.items() for _ in range(n))
    expected_targets = Counter((d, slot) for (d, slot, _), n in expected.items() for _ in range(n))
    tp = sum((actual_targets & expected_targets).values())
    fp, fn = sum(actual_targets.values()) - tp, sum(expected_targets.values()) - tp
    severity = sum((actual & expected).values())
    actionable = sum(
        bool(f.reason.strip() and f.affected_ids)
        and (f.dimension != "difficulty" or f.severity == "advisory" or bool(f.reading_operation))
        for f in review.findings
    )
    try:
        bank.validate_review(assembly.candidate, review, sentence_indexes=indexes)
    except ReadingError as exc:
        stage = "review_quality" if exc.args[0].startswith("review_") else "review_contract"
        defect = bank.Defect(stage, str(exc)).classified()
        accepted = False if defect.category == FailureCategory.EDUCATIONAL else None
        result["review_error"] = str(exc)
        if accepted is None:
            result["error_source"] = "contract"
    else:
        accepted = True
    decision = {
        (True, True): "correct_acceptance", (False, False): "correct_rejection",
        (True, False): "incorrect_acceptance", (False, True): "incorrect_rejection",
    }.get((accepted, expected_acceptance))
    return result | {
        "decision": decision,
        "semantic_status": (
            "accepted" if accepted is True else "rejected" if accepted is False else "inconclusive"
        ),
        "error_source": result.get("error_source") or (
            "model" if decision and decision.startswith("incorrect") else None
        ),
        "evidence": dict(evidence),
        "exact_evidence": dict(exact_evidence),
        "evidence_on_unsolved": evidence_on_unsolved,
        "evidence_precision": _rate(
            evidence["true_positive"], evidence["true_positive"] + evidence["false_positive"],
        ),
        "evidence_recall": _rate(
            evidence["true_positive"], evidence["true_positive"] + evidence["false_negative"],
        ),
        "answer_accuracy": _rate(correct_answers, len(clean_keys)),
        "answer_agreement": _rate(agreement, len(candidate_keys)),
        "exact_evidence_accuracy": _rate(evidence_correct, len(clean_keys) - case.unsolved),
        "findings": {"true_positive": tp, "false_positive": fp, "false_negative": fn},
        "precision": _rate(tp, tp + fp),
        "recall": _rate(tp, tp + fn),
        "f1": _rate(2 * tp, 2 * tp + fp + fn),
        "severity_accuracy": _rate(severity, tp),
        "finding_target_accuracy": _rate(tp, sum(actual_targets.values())),
        "mechanical_actionability": _rate(actionable, len(review.findings)),
        "expected_acceptance": expected_acceptance,
        "accepted": accepted,
        "false_rejection": _rate(
            int(accepted is False), int(expected_acceptance and accepted is not None)
        )
        if expected_acceptance
        else _rate(0, 0),
        "false_acceptance": _rate(
            int(accepted is True), int(not expected_acceptance and accepted is not None)
        )
        if not expected_acceptance
        else _rate(0, 0),
    }


def run(reviewer, cases=None, *, repeats=1, critic=None, campaign=False, historical_scope=False):
    """Measure caller-supplied responses without a default provider or generation call."""
    if repeats < 1:
        raise ValueError("At least one repetition is required")
    if cases is None:
        cases = CAMPAIGN_CASES if campaign else CASES
    source = _source(campaign=campaign)
    ctx, allocations, slots, raw = source
    clean = _assemble(raw, ctx, allocations, slots)
    results = []
    for case in cases:
        runs = [
            _evaluate(case, reviewer, source, clean, critic, historical_scope=historical_scope)
            for _ in range(repeats)
        ]
        # Agreement of validated decisions across repetitions, excluding inconclusive responses.
        decisive = [r["accepted"] for r in runs if r.get("accepted") is not None]
        pairs = len(decisive) * (len(decisive) - 1) // 2
        consistent = sum(n * (n - 1) // 2 for n in Counter(decisive).values())
        results.append(
            {"case": case.name, "runs": runs, "decision_consistency": _rate(consistent, pairs)}
        )
    return results



def summarize(results):
    """Derive counts and denominators from the per-case records."""
    rows = [row for result in results for row in result["runs"]]
    tp = sum(row.get("decision") == "correct_rejection" for row in rows)
    fp = sum(row.get("decision") == "incorrect_rejection" for row in rows)
    tn = sum(row.get("decision") == "correct_acceptance" for row in rows)
    fn = sum(row.get("decision") == "incorrect_acceptance" for row in rows)
    clean = sum(row["expected_acceptance"] is True for row in rows)
    defects = len(rows) - clean
    aggregate = {
        "total": len(rows),
        "total_cases": len(results),
        "review_requested": sum(row.get("review_requested") is True for row in rows),
        "structural_decisions": sum(
            row.get("review_requested") is False and row.get("decision") is not None
            for row in rows
        ),
        "schema_valid": sum(row.get("schema_valid") is True for row in rows),
        "contract_valid": sum(row.get("contract_valid") is True for row in rows),
        "correct": tp + tn, "incorrect": fp + fn,
        "inconclusive": len(rows) - tp - tn - fp - fn,
        "true_positive": tp, "false_positive": fp, "true_negative": tn, "false_negative": fn,
        "precision": _rate(tp, tp + fp), "recall": _rate(tp, tp + fn),
        "f1": _rate(2 * tp, 2 * tp + fp + fn),
        "decisive_coverage": _rate(tp + tn + fp + fn, len(rows)),
        "clean_case_acceptance": _rate(tn, clean),
        "defective_case_rejection": _rate(tp, defects),
        "false_positive_rate": _rate(fp, fp + tn),
        "false_negative_rate": _rate(fn, fn + tp),
        "errors": dict(Counter(row["error_source"] for row in rows if row.get("error_source"))),
        "answer_accuracy": _rate(
            sum(row.get("answer_accuracy", {}).get("numerator", 0) for row in rows),
            sum(row.get("answer_accuracy", {}).get("denominator", 0) for row in rows),
        ),
        "evidence_on_unsolved": sum(row.get("evidence_on_unsolved", 0) for row in rows),
    }
    for metric in ("evidence", "exact_evidence", "findings"):
        totals = Counter()
        for row in rows:
            totals.update(row.get(metric, {}))
        hit, wrong, missed = (totals[name] for name in (
            "true_positive", "false_positive", "false_negative",
        ))
        aggregate[metric] = {
            "true_positive": hit, "false_positive": wrong, "false_negative": missed,
            "precision": _rate(hit, hit + wrong), "recall": _rate(hit, hit + missed),
            "f1": _rate(2 * hit, 2 * hit + wrong + missed),
        }
    return aggregate
