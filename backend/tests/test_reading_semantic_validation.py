import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from app.assessment.reading import (
    bank,
    bank_comparison,
    compatibility,
    policy_v6,
    preflight,
    reviewer_benchmark,
    semantic_review,
)
from app.assessment.reading.contracts import MultipleChoice, PublicModule
from app.assessment.reading.defects import DraftFailure
from app.assessment.reading.duplicates import NEAR_THRESHOLD, DuplicateRejection, check_duplicates
from app.assessment.reading.fixtures import blind_draft
from app.assessment.reading.sentences import FrozenPassageIndex
from app.assessment.reading.text import ReadingError
from app.assessment.reading.validation import validate_evidence


@pytest.mark.parametrize(("key", "verdict"), [
    ("b", "equivalent"), ("a", "not_equivalent"), ("b", "ambiguous"),
])
def test_recorded_gapgpt_wording_requires_contextual_verdict(key, verdict):
    recording = json.loads(
        (Path(__file__).parent / "fixtures" / "reading_gapgpt_answer_wording.json").read_text()
    )
    index = FrozenPassageIndex.freeze(recording["passage"])
    slot = recording["question"]["slot"]
    opportunity = recording["opportunity_id"]
    options = {
        row["ref"]: {"id": row["ref"], "text": row["text"]}
        for row in recording["question"]["options"]
    }
    question = SimpleNamespace(
        public={"id": slot, "prompt": recording["question"]["prompt"],
                "response": {"options": list(options.values())}},
        options=options, passage=SimpleNamespace(paragraphs={}),
    )
    preparation = SimpleNamespace(
        index=index, selected=[(slot, opportunity, "VOCABULARY_IN_CONTEXT")],
        pool=[SimpleNamespace(
            proposal=SimpleNamespace(id=opportunity), verdict=SimpleNamespace(
                answer=recording["approved_answer"],
                evidence_sentence_ids=recording["sentence_ids"],
            ),
        )],
    )
    assembly = SimpleNamespace(
        preparation=preparation, questions={slot: question},
        candidate=SimpleNamespace(private_answers=[SimpleNamespace(unit_id=slot, answer=key)]),
    )
    cache = {}

    def ask(schema, data):
        (comparison,) = data["comparisons"]
        assert comparison["keyed_option"] == options[key]
        assert comparison["approved_answer"] != comparison["keyed_option"]["text"]
        assert comparison["prompt"] == recording["question"]["prompt"]
        assert {s["id"] for s in data["passage"]} == index.sentences.keys()
        return schema.model_validate({"verdicts": [{
            "slot": slot, "verdict": verdict, "grounded": key == "b",
            "question_compatible": key == "b", "unique": verdict == "equivalent",
            "evidence_sentence_ids": ["b2"],
            "explanation": "The costs and returns describe financial benefit in paragraph b.",
        }]})

    if verdict == "equivalent":
        semantic_review.verify_answers(assembly, ask, cache)
        semantic_review.verify_answers(assembly, lambda *_: pytest.fail("unchanged item"), cache)
    else:
        with pytest.raises(DraftFailure, match="opportunity_answer_changed") as error:
            semantic_review.verify_answers(assembly, ask, cache)
        assert [d.entity for d in error.value.defects] == [slot]
        assert error.value.defects[0].observed["semantic_verdict"] == verdict
    assert assembly.candidate.private_answers[0].answer == key
    assert preparation.pool[0].verdict.answer == recording["approved_answer"]


def _module(text, band, identity):
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    module = reviewer_benchmark._assemble(raw, ctx, allocations, slots).candidate.public
    passage = module.passages[0].model_copy(update={
        "id": f"p-{identity}", "title": f"Passage {identity}",
        "paragraphs": [module.passages[0].paragraphs[0].model_copy(update={"text": text})],
    })
    return module.model_copy(update={
        "blueprint_id": band, "passages": [passage], "scoring_units": [], "groups": [],
    })


BOILERPLATE = (
    "At the spring meeting the committee described how grants reach the smallest towns. "
    "Local officers publish the notes after each session and invite responses from residents. "
    "The committee follows the same procedure every month and publishes each proposal online. "
    "The public register lists the applicants in alphabetical order with "
    "dates and committee names. "
    "A separate panel reviews late submissions and answers questions about the published schedule. "
    "At the end of the session the council thanks observers for their time "
    "and publishes the minutes. "
)


@pytest.mark.parametrize("verdict", ["distinct", "duplicate", "unresolved", None])
def test_similar_passages_require_explicit_duplicate_review(verdict):
    current = _module(BOILERPLATE + "Fishing was banned.", "B2", "one")
    # Identical administrative vocabulary and framing can contain different outcomes.
    old_text = "No fishing is allowed." if verdict == "duplicate" else "Fishing was subsidized."
    prior = _module(BOILERPLATE + old_text, "C1", "two")
    with pytest.raises(DuplicateRejection, match="duplicate_review_unresolved") as first:
        check_duplicates(current, [prior], None)
    comparison, = first.value.record()["comparisons"]
    assert comparison["similarity"] >= NEAR_THRESHOLD
    pair = tuple(comparison["hashes"])
    if verdict == "distinct":
        result = check_duplicates(current, [prior], None, verdicts={pair: verdict})
        assert result.comparisons[0]["verdict"] == "distinct"
    else:
        reason = "semantic_duplicate" if verdict == "duplicate" else "duplicate_review_unresolved"
        with pytest.raises(DuplicateRejection, match=reason):
            check_duplicates(current, [prior], None, verdicts={pair: verdict} if verdict else {})
    with pytest.raises(DuplicateRejection, match="exact_duplicate"):
        check_duplicates(current, [current], None, verdicts={pair: "distinct"})


@pytest.mark.parametrize("independence", ["independent", "dependent", "unresolved"])
def test_bank_reviews_overlap_in_context_before_delivery(independence):
    old = _module(BOILERPLATE + "Fishing is permitted only after dusk.", "C1", "two")
    current = _module(BOILERPLATE + "Fishing was banned in several parks.", "B2", "one")
    clue = MultipleChoice.model_validate({
        "id": "clue", "passage_id": current.passages[0].id, "target_band": "B2",
        "difficulty": "B2", "competency": "R02", "family": "MULTIPLE_CHOICE",
        "prompt": "The permit window begins after dusk. Why did the board reopen the park?",
        "response": {"options": [{"id": "a", "text": "They received new funding."}]},
    })
    current = current.model_copy(update={"scoring_units": [clue]})
    candidate = SimpleNamespace(public=current, private_answers=[
        SimpleNamespace(unit_id="clue", answer="a"),
    ])
    counterpart = {
        "public_module": old.model_dump(),
        "frozen_keys": [{"unit_id": "extract", "answer": ["after dusk"]}],
    }
    provenance = {}

    def execute(query, params):
        return SimpleNamespace(fetchall=lambda: [counterpart])

    def ask(schema, data):
        pair = next(row for row in data["comparisons"] if row["check_independence"])
        assert pair["signals"]["extractive_overlap"] == ["after dusk"]
        assert pair["left"]["public_module"]["scoring_units"][0]["prompt"] == clue.prompt
        return schema.model_validate({"verdicts": [{
            "comparison": row["comparison"], "duplication": "distinct",
            "independence": independence if row["check_independence"] else "not_requested",
            "explanation": "Compare the specific regulations and the questions asked.",
        } for row in data["comparisons"]]})

    bank_comparison.review_bank(
        SimpleNamespace(execute=execute), candidate, counterpart, provenance, ask, lambda _: True,
    )
    row = bank_comparison.bank_row(candidate)
    assert not compatibility.compatible_pair(row, counterpart)
    row["duplicate_checks"] = {"pair_reviews": provenance["pair_reviews"]}
    assert compatibility.compatible_pair(row, counterpart) == (independence == "independent")
    duplicate = check_duplicates(
        PublicModule.model_validate(row["public_module"]), [old], None,
        verdicts=bank_comparison.duplicate_verdicts(provenance),
    )
    assert duplicate.comparisons[0]["verdict"] == "distinct"


def test_related_metadata_and_shared_cluster_are_not_duplicate_proof():
    old = _module("The garden register tracks loaned seeds by species.", "C1", "two")
    current = _module("Library volunteers catalogued unusual seeds for a drawing workshop.", "B2",
                      "one")
    one = {"public_module": current.model_dump(), "frozen_keys": []}
    two = {"public_module": old.model_dump(), "frozen_keys": []}
    a, b = [row["public_module"]["passages"][0] for row in (one, two)]
    assert (a["genre"], a["topic"]) == (b["genre"], b["topic"])
    assert compatibility.compatible_pair(one, two)
    one["semantic_clusters"] = two["semantic_clusters"] = ["library"]
    source, target = map(compatibility.pair_identity, (one, two))
    one["duplicate_checks"] = {"pair_reviews": {
        target: {"source": source, "independence": "independent", "duplication": "distinct"},
    }}
    assert compatibility.compatible_pair(one, two)


def test_cataphora_resolves_the_same_frozen_spans_in_author_and_blind_review():
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    paragraph = raw["passages"][0]["paragraphs"][1]
    paragraph["text"] = paragraph["text"].replace(
        "The evening bus stops beside the library. It makes a second trip forty minutes later.",
        "Before it makes a second trip forty minutes later, "
        "the evening bus stops beside the library.",
    )
    question = raw["questions"][3]
    question["expression"] = {"paragraph": "b", "sentence_id": "b1", "text": "it"}
    question["referent"] = {"paragraph": "b", "sentence_id": "b1", "text": "the evening bus"}
    question["options"][0]["text"] = "the evening bus"
    assembly = reviewer_benchmark._assemble(raw, ctx, allocations, slots)
    candidate = assembly.candidate
    unit = candidate.public.scoring_units[3]
    key = candidate.private_answers[3]
    target = next(span for span in key.evidence.anchors if span.id == key.answer)
    assert unit.response.expression.end < target.start
    projection = bank._review_projection(assembly, ctx.skill_version)
    response = blind_draft(bank.scoped.GenerationResponse.model_validate(raw), public=projection)
    response["units"][3]["evidence"] = {"kind": "text", "sentence_ids": ["b1"]}
    parsed = bank._validate_review_response(response, {"public": projection}, [])
    review = bank._assemble_review(parsed, assembly, ctx.skill_version, {})
    bank.validate_review(candidate, review, sentence_indexes=assembly.sentence_indexes())

    wrong = key.evidence.model_copy(update={
        "anchors": [unit.response.expression, target.model_copy(update={
            "text": unit.response.expression.text,
            "start": unit.response.expression.start, "end": unit.response.expression.end,
        })],
    })
    with pytest.raises(ReadingError, match="reference_target"):
        validate_evidence(wrong, key.answer, unit, candidate.public.passages[0])
    idx = assembly.preparation.index
    assert preflight.resolve_span(
        idx, preflight.SpanSelection(sentence_id="b2", text=target.text),
    ) is None


def test_independent_short_answer_variant_and_deterministic_scoring():
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    paragraph = raw["passages"][0]["paragraphs"][0]
    citation = "On King Street (also recorded as King St)"
    paragraph["text"] = paragraph["text"].replace("On King Street", citation, 1)
    raw["questions"][0]["evidence"]["anchors"][0]["text"] = "On King Street"
    assembly = reviewer_benchmark._assemble(raw, ctx, allocations, slots)
    projection = bank._review_projection(assembly, ctx.skill_version)
    response = blind_draft(bank.scoped.GenerationResponse.model_validate(raw), public=projection)
    response["units"][0]["evidence"]["anchors"][0]["text"] = citation
    response["units"][0]["answer"] = "King St"
    response["units"][0]["equivalent_answers"] = ["King Street"]
    parsed = bank._validate_review_response(response, {"public": projection}, [])
    review = bank._assemble_review(parsed, assembly, ctx.skill_version, {})
    result = bank._validate_independent_review(assembly, review, ctx, allocations, [], {})
    keys = {key.unit_id: key for key in result.candidate.private_answers}
    question = result.candidate.public.scoring_units[0].id
    assert keys[question].answer == ["King Street", "King St"]
    responses = {unit: {"status": "learner_skipped"} for unit in keys}
    for answer, correct in (
        ("King St", True), ("“  KING\u00a0STREET  ”", True), ("King Road", False),
        ("the street named King", False), ("King Street, London", False),
    ):
        responses[question] = {"status": "answered", "answer": answer}
        scores = policy_v6.score(result.candidate.public, keys, responses)
        assert scores[question] == ("answered_correctly" if correct else "answered_incorrectly")
    response["units"][0]["answer"] = "the street named King"
    parsed = bank._validate_review_response(response, {"public": projection}, [])
    with pytest.raises(DraftFailure, match="extract_not_in_passage"):
        bank._assemble_review(parsed, assembly, ctx.skill_version, {})
