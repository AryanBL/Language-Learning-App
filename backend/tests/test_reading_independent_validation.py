from copy import deepcopy

import pytest

from app.assessment.reading import bank, reviewer_benchmark
from app.assessment.reading.defects import DraftFailure
from app.assessment.reading.fixtures import blind_draft
from app.assessment.reading.text import ReadingError


@pytest.fixture
def assessment():
    ctx, allocations, slots, source = reviewer_benchmark._source()
    assembly = reviewer_benchmark._assemble(source, ctx, allocations, slots)
    review = blind_draft(bank.scoped.GenerationResponse.model_validate(source))
    return assembly, review


def canonical(assembly, response):
    public = bank._review_projection(assembly, "2.6.0")
    draft = bank._validate_review_response(response, {"public": public}, [])
    return bank._assemble_review(draft, assembly, "2.6.0", {})


def test_private_key_evidence_and_explanation_do_not_change_the_review_packet():
    ctx, allocations, slots, source = reviewer_benchmark._source()
    assembly = reviewer_benchmark._assemble(source, ctx, allocations, slots)
    independent = blind_draft(bank.scoped.GenerationResponse.model_validate(source))
    poisoned = deepcopy(source)
    question = poisoned["questions"][4]
    question["answer"] = "b"
    question["justification"] = "An unpublished author explanation."
    question["evidence"]["anchors"].reverse()
    amended = reviewer_benchmark._assemble(poisoned, ctx, allocations, slots)
    assert assembly.candidate.private_answers != amended.candidate.private_answers
    before = bank._review_projection(assembly, ctx.skill_version)
    after = bank._review_projection(amended, ctx.skill_version)
    assert before == after
    assert len(after["questions"]) == 10
    assert all({"id", "slot", "competency", "difficulty"} <= row.keys()
               for row in after["questions"])
    assert after["passages"][0]["id"] == assembly.candidate.public.passages[0].id
    with pytest.raises(ReadingError, match="review_disagreement"):
        bank.validate_review(amended.candidate, canonical(amended, independent))


@pytest.mark.parametrize("damage", ["omitted", "duplicated", "unknown"])
def test_each_option_requires_its_own_valid_evaluation(assessment, damage):
    assembly, response = assessment
    options = response["units"][4]["option_evaluations"]
    if damage == "omitted":
        options.pop()
    else:
        options[-1]["option"] = options[0]["option"] if damage == "duplicated" else "imaginary"
    with pytest.raises(DraftFailure, match="review_option_coverage"):
        canonical(assembly, response)


@pytest.mark.parametrize(("support", "defensible", "ambiguous", "error"), [
    ("not_mentioned", False, False, None),
    ("supported", False, False, None),
    ("supported", True, False, "review_distractor"),
    ("supported", False, True, "review_distractor"),
])
def test_partly_true_options_are_judged_against_the_stem(
    assessment, support, defensible, ambiguous, error,
):
    assembly, response = assessment
    alternative = response["units"][4]["option_evaluations"][1]
    alternative.update(
        support=support, partially_correct=True, defensible=defensible, ambiguous=ambiguous,
        explanation="This option shares an element of the proposed hours.",
    )
    review = canonical(assembly, response)
    if error:
        with pytest.raises(ReadingError, match=error) as caught:
            bank.validate_review(assembly.candidate, review)
        defect = bank._review_defects(review, assembly, caught.value).defects[0]
        assert defect.path == ("questions", "q-a-5", "options", "b")
    else:
        bank.validate_review(assembly.candidate, review)


def test_agreement_and_high_confidence_cannot_approve_an_unsupported_selection(assessment):
    assembly, response = assessment
    unit = response["units"][4]
    unit["confidence"] = "high"
    unit["option_evaluations"][0].update(support="not_mentioned", defensible=False)
    review = canonical(assembly, response)
    with pytest.raises(ReadingError, match="review_unanswerable"):
        bank.validate_review(assembly.candidate, review)


def test_reviewer_quality_metadata_is_reconciled_without_rejecting_the_item(assessment):
    assembly, response = assessment
    response["findings"].append({
        "dimension": "cefr", "severity": "major", "affected": ["q-a-5"],
        "reason": "The wording is slightly easier than the assigned band.",
        "distractor_check": {"ruled_out": True},
    })
    option = response["units"][4]["option_evaluations"][1]
    option["distractor_check"]["plausible"] = False
    option["distractor_check"].pop("difficulty_appropriate")
    review = canonical(assembly, response)
    warnings = []
    bank.validate_review(assembly.candidate, review, warnings=warnings)
    assert review.quality.cefr_plausible is False
    assert review.findings[0].severity == "advisory"
    assert {"review_cefr", "review_distractor_quality"} <= set(warnings)


def test_invalid_optional_extract_does_not_invalidate_the_independent_answer(assessment):
    assembly, response = assessment
    response["units"][0]["equivalent_answers"] = ["a phrase absent from the source"]
    review = canonical(assembly, response)
    assert review.units[0].equivalent_answers == []
    bank.validate_review(assembly.candidate, review)


@pytest.mark.parametrize("single_citation", [True, False])
def test_synthesis_requires_combination_even_with_two_valid_citations(assessment, single_citation):
    assembly, response = assessment
    unit = response["units"][-1]
    unit["synthesis"].update(
        requires_combination=False,
        contributions=[{"paragraph": "f", "contribution": "Paragraph f supplies the answer."}],
        explanation="The second paragraph adds background and is unnecessary for the answer.",
    )
    if single_citation:
        unit["evidence"]["anchors"].pop()
    with pytest.raises(ReadingError, match="review_synthesis"):
        bank.validate_review(assembly.candidate, canonical(assembly, response))


@pytest.mark.parametrize(("dimension", "quality", "details"), [
    ("competency", "competency_fit", {}),
    ("difficulty", None, {
        "scope": "question", "intended_difficulty": "C2", "estimated_difficulty": "B1",
        "reading_operation": "A literal lookup supplies the complete answer.",
    }),
    ("reference", None, {}),
    ("evidence", None, {}),
    ("inference", None, {}),
])
def test_educational_findings_block_an_otherwise_mechanically_valid_review(
    assessment, dimension, quality, details,
):
    assembly, response = assessment
    slot = "q-a-4" if dimension == "reference" else "q-a-10"
    response["findings"].append({
        "dimension": dimension, "severity": "major", "affected": [slot],
        "reason": "The intended reading operation cannot be established from the cited context.",
        **details,
    })
    if quality:
        response["quality"][quality] = False
    review = canonical(assembly, response)
    with pytest.raises(ReadingError, match="review_" + dimension):
        bank.validate_review(assembly.candidate, review)
