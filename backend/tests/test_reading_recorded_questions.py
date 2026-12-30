import json
from pathlib import Path
from uuid import uuid4

import pytest

from app.assessment.reading import bank, preflight, refinement, semantic_review
from app.assessment.reading.defects import DraftFailure
from app.assessment.reading.fixtures import blind_draft
from app.assessment.reading.sentences import FrozenPassageIndex
from app.assessment.reading.skill import Allocation
from app.assessment.reading.text import ReadingError
from app.assessment.reading.validation import judgment_proposition, validate_public


@pytest.fixture
def replay():
    return json.loads(
        (Path(__file__).parent / "fixtures" / "reading_gapgpt_20261230_question_replay.json")
        .read_text()
    )


def replay_assembly(case, *, previous=None, previous_draft=None):
    raw = case["draft"]
    plan = case["plan"]
    ctx = bank.load_blueprint_contexts("en", plan["band"], "2.6.0")["generate"]
    questions = plan["questions"]
    allocations = [Allocation(
        genre=plan["genre"], topic=plan["topic"],
        families=[q["family"] for q in questions],
        competencies=[q["competency"] for q in questions],
        difficulties=[q["difficulty"] for q in questions],
        opportunity_ids=[q["opportunity_id"] for q in questions],
        task_ids=[q.get("group") for q in questions],
    )]
    pool = tuple(preflight.ApprovedOpportunity.model_validate(a) for a in case["opportunities"])
    approved_ids = {a.proposal.id for a in pool}
    selected = tuple(
        (q["slot"], q["opportunity_id"], q["family"]) for q in questions
        if q["opportunity_id"] in approved_ids
    )
    index = FrozenPassageIndex.freeze(raw["passages"][0])
    preparation = preflight.Preparation(index, pool, selected)
    draft = bank.scoped.GenerationResponse.model_validate(raw)
    preparation.check_answers(draft)
    assembly = bank.assemble(
        draft, ctx, [plan], str(uuid4()), preparation=preparation, previous=previous,
        previous_draft=previous_draft,
        replaces=previous.candidate.candidate_id if previous else None,
        identifier_namespace=case["source_attempt"],
    )
    return draft, assembly, ctx, allocations


def verdict(row, result="equivalent", problem=None, *, ids=None):
    equivalent = result == "equivalent"
    return {
        "slot": row["slot"], "verdict": result, "problem_field": problem,
        "grounded": equivalent, "question_compatible": equivalent, "unique": equivalent,
        "evidence_sentence_ids": row["evidence_identifiers"] if ids is None else ids,
        "explanation": "Scripted independent verdict for the replayed item.",
    }


@pytest.mark.parametrize("repair_prompt", [False, True])
def test_recorded_b2_q10_requires_a_declarative_judgment(replay, repair_prompt):
    case = replay["B2"]
    raw = case["draft"]
    question = raw["questions"][9]
    assert question["slot"] == "q-a-10" and question["family"] == "YES_NO_NOT_GIVEN"
    if repair_prompt:
        question["prompt"] = case["failed_repair_prompt"]
    invalid = question["prompt"]
    assert not judgment_proposition(invalid.removesuffix("?"))
    before, initial, ctx, allocations = replay_assembly(case)
    with pytest.raises(DraftFailure, match="invalid_judgment_proposition") as failure:
        bank._validate_assembly(initial, ctx, allocations, {}, "generate")
    defect, = failure.value.defects
    assert defect.path == ("questions", "q-a-10", "prompt")
    assert defect.actual == invalid

    scope = {"q-a-10"}
    records = refinement.repair_feedback(
        [defect], raw, [case["plan"]], scope, initial, initial.preparation.index,
    )
    record, = records
    assert record["rejected_content"] == invalid
    assert record["editable_fields"] == [["prompt"]]
    corrected = question | {
        "prompt": "The passage claims that the library scheme was definitely the only cause.",
    }
    successor = bank._merge_patch({"questions": {"q-a-10": corrected}}, raw, scope)
    refinement.enforce_edit_scope(raw, successor, scope, records)
    after, candidate, _, _ = replay_assembly(
        case | {"draft": successor}, previous=initial, previous_draft=before,
    )
    bank.enforce_preservation(before, after, scope)
    bank._check_refinement(
        initial, candidate, scope, pinned_answers=refinement.pinned_answer_slots(records),
    )
    validate_public(candidate.candidate.public, ctx, allocations)
    with pytest.raises(DraftFailure, match="cross_question_leakage"):
        bank._validate_assembly(candidate, ctx, allocations, {}, "refine")
    assert initial.candidate.private_answers == candidate.candidate.private_answers
    assert before.questions[:9] == after.questions[:9]


@pytest.mark.parametrize(("result", "field"), [
    ("equivalent", None),
    ("partially_equivalent", "completion"),
    ("not_equivalent", "stem"),
    ("unsupported", "completion"),
    ("ambiguous", "keyed_option"),
])
def test_recorded_c1_endings_are_reviewed_with_their_stems(replay, result, field):
    case = replay["C1"]
    raw = case["draft"]
    if result in {"partially_equivalent", "not_equivalent", "unsupported"}:
        second = raw["questions"][1]
        assert second["slot"] == "q-a-2"
        if result == "not_equivalent":
            second["prompt"] = second["prompt"].replace("take over", "leave untouched")
        else:
            group = raw["passages"][0]["groups"][0]
            key = next(option for option in group["options"] if option["ref"] == second["answer"])
            key["text"] = (
                "the value of distinctly human skills rises."
                if result == "partially_equivalent" else
                "universal basic income is immediately introduced."
            )

    draft, assembly, ctx, allocations = replay_assembly(case)
    bank._validate_assembly(assembly, ctx, allocations, {}, "generate")
    original_keys = assembly.candidate.private_answers
    seen = []

    def ask(schema, packet):
        q2, q3 = packet["comparisons"]
        seen.extend([q2, q3])
        assert {s["id"] for s in packet["passage"]} == assembly.preparation.index.sentences.keys()
        assert q2["slot"] == "q-a-2" and q3["slot"] == "q-a-3"
        for row in (q2, q3):
            assert row["family"] == "MATCHING_SENTENCE_ENDINGS"
            assert len(row["options"]) == 4 and row["group_context"]["reuse_headings"] is False
            assert row["keyed_answer"] == row["keyed_option"]["id"]
            assert row["keyed_option"]["text"] != row["approved_answer"]
            assert row["completed_sentences"] == [
                row["prompt"].replace("___", row["keyed_option"]["text"]),
            ]
            assert row["authored_evidence"] and row["evidence_identifiers"]
        assert q2["completed_sentences"][0].startswith("The case for optimism")
        assert q3["completed_sentences"][0].startswith(
            "The pessimists argue that the flexibility praised by employers often shifts risk"
        )
        return schema.model_validate({"verdicts": [verdict(q2, result, field), verdict(q3)]})

    if result == "equivalent":
        semantic_review.verify_answers(assembly, ask, {})
        projection = bank._review_projection(assembly, ctx.skill_version)
        assert not {"approved_answer", "keyed_answer", "comparisons"} & projection.keys()
        response = blind_draft(draft, public=projection)
        index = assembly.preparation.index
        for unit in response["units"]:
            if "synthesis" in unit:
                paragraphs = dict.fromkeys(
                    index.sentences[ref].paragraph for ref in unit["evidence"]["sentence_ids"]
                )
                unit["synthesis"]["contributions"] = [
                    {"paragraph": ref, "contribution": f"Scripted contribution from {ref}."}
                    for ref in paragraphs
                ]
        review_draft = bank._validate_review_response(response, {"public": projection}, [])
        review = bank._assemble_review(review_draft, assembly, ctx.skill_version, {})
        bank._validate_independent_review(assembly, review, ctx, allocations, [], {})
        q2_id = assembly.questions["q-a-2"].public["id"]
        q3_id = assembly.questions["q-a-3"].public["id"]
        wrong = next(unit.answer for unit in review.units if unit.unit_id == q3_id)
        review.units = [
            unit.model_copy(update={"answer": wrong}) if unit.unit_id == q2_id else unit
            for unit in review.units
        ]
        with pytest.raises(ReadingError, match="review_disagreement"):
            bank._validate_independent_review(assembly, review, ctx, allocations, [], {})
    else:
        with pytest.raises(DraftFailure, match="opportunity_answer_changed") as failure:
            semantic_review.verify_answers(assembly, ask, {})
        defect, = failure.value.defects
        assert defect.entity == "q-a-2" and defect.observed["problem_field"] == field
        records = refinement.repair_feedback(
            [defect], raw, [case["plan"]], {"q-a-2"}, assembly, assembly.preparation.index,
        )
        record, = records
        assert record["observed"]["completed_sentences"] == seen[0]["completed_sentences"]
        assert record["editable_fields"] == [["prompt"]]
        changed = dict(raw) | {"questions": [
            q | {"answer": "bg2"} if q["slot"] == "q-a-2" else q for q in raw["questions"]
        ]}
        with pytest.raises(DraftFailure, match="refinement_scope"):
            refinement.enforce_edit_scope(raw, changed, {"q-a-2"}, records)
    assert assembly.candidate.private_answers == original_keys


@pytest.mark.parametrize("defect", [None, "spliced", "over_limit", "unknown_sentence"])
def test_extractive_completion_validates_only_copied_words_against_the_limit(replay, defect):
    case = replay["C1"]
    opportunity = case["extractive_opportunity"]
    case["opportunities"] = [opportunity]
    question = case["draft"]["questions"][0]
    assert question["family"] == "SENTENCE_COMPLETION"
    question["answer"] = ["the right to bargain collectively"]
    if defect == "spliced":
        question["answer"] = ["the right to collectively"]
    elif defect == "over_limit":
        question["answer"] = [
            "classified as an independent contractor loses sick pay, pension contributions "
            "and the right to bargain collectively",
        ]
    elif defect == "unknown_sentence":
        question["evidence"]["sentence_ids"] = ["stale"]

    if defect:
        code = "invalid_reference" if defect == "unknown_sentence" else "invalid_extractive_span"
        with pytest.raises(DraftFailure, match=code):
            replay_assembly(case)
        return

    _, assembly, ctx, allocations = replay_assembly(case)
    bank._validate_assembly(assembly, ctx, allocations, {}, "generate")

    def ask(schema, packet):
        row, = packet["comparisons"]
        assert row["extractive"] and row["response_context"]["max_words"] == 12
        assert row["approved_answer"] != row["keyed_answer"][0]
        assert row["completed_sentences"] == [
            "According to the passage, a driver classified as an independent contractor loses "
            "sick pay, pension contributions and the right to bargain collectively.",
        ]
        return schema.model_validate({"verdicts": [verdict(row)]})

    semantic_review.verify_answers(assembly, ask, {})


def test_recorded_matching_group_still_requires_distinct_options(replay):
    case = replay["C1"]
    options = case["draft"]["passages"][0]["groups"][0]["options"]
    options[1]["text"] = options[0]["text"]
    _, assembly, ctx, allocations = replay_assembly(case)
    with pytest.raises(DraftFailure, match="duplicate_option"):
        bank._validate_assembly(assembly, ctx, allocations, {}, "generate")
