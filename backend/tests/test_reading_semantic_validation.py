import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from app.assessment.reading import (
    adjudication,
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
from app.assessment.reading.duplicates import (
    NEAR_THRESHOLD,
    DuplicateRejection,
    SemanticResult,
    check_duplicates,
)
from app.assessment.reading.fixtures import blind_draft
from app.assessment.reading.sentences import FrozenPassageIndex
from app.assessment.reading.text import ReadingError
from app.assessment.reading.validation import validate_evidence


def test_sentence_completion_review_relaxes_surface_grammar():
    instructions = semantic_review.INSTRUCTIONS[semantic_review.ANSWERS]
    assert "must be grammatical as written" not in instructions
    assert "Do not reject an item solely for a grammar" in instructions


def _proposal(id_):
    return SimpleNamespace(
        id=id_, concept="Fixture concept", reasoning="Fixture reasoning",
        competency="R02", difficulty="B2",
    )


def _key(unit_id, answer):
    return SimpleNamespace(unit_id=unit_id, answer=answer, evidence=SimpleNamespace(anchors=[]))


@pytest.mark.parametrize(("key", "verdict", "appeal", "accepted"), [
    ("b", "equivalent", None, True),
    ("a", "not_equivalent", "backend_correct", False),
    ("b", "ambiguous", "ambiguous", False),
    ("b", "not_equivalent", "backend_false_positive", True),
    ("b", "not_equivalent", "invalid_evidence", False),
    ("b", "not_equivalent", "needs_repair", False),
])
def test_recorded_gapgpt_wording_requires_contextual_verdict(key, verdict, appeal, accepted):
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
            proposal=_proposal(opportunity), verdict=SimpleNamespace(
                answer=recording["approved_answer"],
                evidence_sentence_ids=recording["sentence_ids"],
            ),
        )],
    )
    assembly = SimpleNamespace(
        preparation=preparation, questions={slot: question},
        candidate=SimpleNamespace(private_answers=[_key(slot, key)]),
    )
    cache = {}
    provenance = {}
    calls = []

    def adjudicate(schema, packet):
        calls.append(packet)
        assert packet["_http_reserve"] == 1
        rejection, = packet["rejections"]
        assert rejection["content"]["prompt"] == recording["question"]["prompt"]
        assert rejection["rejection"]["code"] == "opportunity_answer_changed"
        assert rejection["rejection"]["observed"]["semantic_verdict"] == verdict
        return schema.model_validate({"verdicts": [{
            "id": rejection["id"],
            "verdict": "backend_false_positive" if appeal == "invalid_evidence" else appeal,
            "explanation": "Returns refers to what the garden produces in the cost comparison.",
            "evidence": [{
                "sentence_id": "stale" if appeal == "invalid_evidence" else "b2",
                "quote": "costs more to maintain than it returns",
            }],
        }]})

    reviewer = adjudication.Adjudicator(
        provenance, bank.load_blueprint_contexts("en", "B2", "2.6.0")["generate"]
        .blueprint.model_dump(), ask=adjudicate, room=lambda count: count <= 2,
    )

    def ask(schema, data):
        (comparison,) = data["comparisons"]
        assert comparison["keyed_option"] == options[key]
        assert comparison["approved_answer"] != comparison["keyed_option"]["text"]
        assert comparison["prompt"] == recording["question"]["prompt"]
        assert {s["id"] for s in data["passage"]} == index.sentences.keys()
        return schema.model_validate({"verdicts": [{
            "slot": slot, "verdict": verdict, "grounded": key == "b",
            "problem_field": None if verdict == "equivalent" else "keyed_option",
            "question_compatible": key == "b", "unique": verdict == "equivalent",
            "evidence_sentence_ids": ["b2"],
            "explanation": "The costs and returns describe financial benefit in paragraph b.",
        }]})

    if verdict == "equivalent":
        semantic_review.verify_answers(assembly, ask, cache)
        semantic_review.verify_answers(assembly, lambda *_: pytest.fail("unchanged item"), cache)
        cached, = cache.values()
        cached["evidence_sentence_ids"] = ["stale"]
        semantic_review.verify_answers(assembly, ask, cache)
        question.public["prompt"] += " Consider the full argument."
        with pytest.raises(DraftFailure, match="call_budget"):
            semantic_review.verify_answers(
                assembly, lambda *_: pytest.fail("blind solve budget was spent"),
                cache, room=lambda count: count <= 1, reserve=1,
            )
        preparation.pool[0].verdict.evidence_sentence_ids = ["stale"]
        with pytest.raises(DraftFailure, match="invalid_opportunity_evidence"):
            semantic_review.verify_answers(
                assembly, lambda *_: pytest.fail("stale opportunity cited"), cache,
            )
    elif accepted:
        semantic_review.verify_answers(assembly, ask, cache, adjudicator=reviewer, reserve=1)
        semantic_review.verify_answers(
            assembly, lambda *_: pytest.fail("The original rejection was already reviewed"),
            cache, adjudicator=reviewer, reserve=1,
        )
    else:
        with pytest.raises(DraftFailure, match="opportunity_answer_changed") as error:
            semantic_review.verify_answers(assembly, ask, cache, adjudicator=reviewer, reserve=1)
        assert [d.entity for d in error.value.defects] == [slot]
        assert error.value.defects[0].observed["semantic_verdict"] == verdict
    if appeal:
        assert len(calls) == 1
        entry, = provenance["adjudications"].values()
        assert entry["forced_approval"] == accepted
        assert entry["status"] == ("invalid_verdict" if appeal == "invalid_evidence" else appeal)
    assert assembly.candidate.private_answers[0].answer == key
    assert preparation.pool[0].verdict.answer == recording["approved_answer"]


def test_changed_shared_option_and_choice_retry_only_unresolved_answer():
    index = FrozenPassageIndex.freeze({
        "slot": "p-a", "title": "Library schedule",
        "paragraphs": [{"ref": "a", "text": "Volunteers processed returns late on Monday."}],
    })
    options = [{"id": "x", "text": "Returns processed later"}, {"id": "y", "text": "New rules"}]
    group = {"id": "g-a", "options": options, "instructions": "Select the best heading."}
    questions = {
        "q-1": SimpleNamespace(
            public={"id": "unit-1", "prompt": "What happened?", "response": {"options": options}},
            passage=SimpleNamespace(paragraphs={}),
        ),
        "q-2": SimpleNamespace(
            public={"id": "unit-2", "prompt": "Choose a heading.", "response": {"group_id": "g-a"}},
            passage=SimpleNamespace(paragraphs={}, groups={"a": group}),
        ),
    }
    pool = [
        SimpleNamespace(
            proposal=_proposal(ref),
            verdict=SimpleNamespace(answer="Later returns", evidence_sentence_ids=["a1"]),
        ) for ref in ("o-1", "o-2")
    ]
    assembly = SimpleNamespace(
        questions=questions,
        preparation=SimpleNamespace(
            index=index, pool=pool,
            selected=[("q-1", "o-1", "MULTIPLE_CHOICE"), ("q-2", "o-2", "MATCHING_HEADINGS")],
        ),
        candidate=SimpleNamespace(
            private_answers=[
                _key(unit, "x") for unit in ("unit-1", "unit-2")
            ],
        ),
    )
    cache = {}
    sent = []

    def ask(schema, data):
        sent.append(data["comparisons"])
        return bank._validate_response(schema, {"verdicts": [{
            "slot": row["slot"], "verdict": "equivalent", "grounded": True,
            "question_compatible": True, "unique": True, "problem_field": None,
            "evidence_sentence_ids": ["stale" if len(sent) == 1 and row["slot"] == "q-2" else "a1"],
            "explanation": "Both wordings express the same change to the returns schedule.",
        } for row in sent[-1]]})

    semantic_review.verify_answers(assembly, ask, cache)
    assert len(cache) == 2
    assert [[row["slot"] for row in packet] for packet in sent] == [["q-1", "q-2"], ["q-2"]]
    assert sent[1][0]["group_context"]["instructions"] == group["instructions"]


def test_answer_review_asks_again_only_for_the_dropped_slots():
    index = FrozenPassageIndex.freeze({
        "slot": "p-a", "title": "Library schedule",
        "paragraphs": [{"ref": "a", "text": "Volunteers processed returns late on Monday."}],
    })
    questions = {
        slot: SimpleNamespace(
            public={"id": f"unit-{slot}", "prompt": "What happened?", "response": {}},
            passage=SimpleNamespace(paragraphs={}),
        ) for slot in ("q-a-2", "q-a-4", "q-a-7")
    }
    assembly = SimpleNamespace(
        questions=questions,
        preparation=SimpleNamespace(
            index=index,
            pool=[
                SimpleNamespace(
                    proposal=_proposal(f"o-{n}"),
                    verdict=SimpleNamespace(answer="processed returns late",
                                           evidence_sentence_ids=["a1"]),
                ) for n in (1, 2, 3)
            ],
            selected=[
                ("q-a-2", "o-1", "SHORT_ANSWER"),
                ("q-a-4", "o-2", "SHORT_ANSWER"),
                ("q-a-7", "o-3", "SHORT_ANSWER"),
            ],
        ),
        candidate=SimpleNamespace(private_answers=[
            _key(f"unit-{slot}", "processed returns late") for slot in questions
        ]),
    )
    sent = []

    def ask(schema, data):
        sent.append(data["requested_slots"])
        assert sent[-1] == [row["slot"] for row in data["comparisons"]]
        asked = sent[-1]
        return bank._validate_response(schema, {"verdicts": [{
            "slot": slot, "verdict": "equivalent", "grounded": True,
            "question_compatible": True, "unique": True, "problem_field": None,
            "evidence_sentence_ids": ["a1"],
            "explanation": "The extract repeats the change to the returns schedule.",
        } for slot in asked if slot != "q-a-7" or len(sent) > 2]})

    cache = {}
    saved = {}
    with pytest.raises(DraftFailure, match="semantic_review_contract") as failure:
        semantic_review.verify_answers(assembly, ask, cache, checkpoint=lambda: saved.update(cache))
    assert failure.value.defects[0].observed == {"unanswered_slots": ["q-a-7"]}
    assert sent == [["q-a-2", "q-a-4", "q-a-7"], ["q-a-7"]]
    assert len(saved) == 2
    semantic_review.verify_answers(assembly, ask, saved)
    assert sent[-1] == ["q-a-7"] and len(sent) == 3
    assert len(saved) == 3


def test_answer_review_fails_after_the_retry_is_exhausted():
    index = FrozenPassageIndex.freeze({
        "slot": "p-a", "title": "Library schedule",
        "paragraphs": [{"ref": "a", "text": "Volunteers processed returns late on Monday."}],
    })
    assembly = SimpleNamespace(
        questions={"q-1": SimpleNamespace(
            public={"id": "unit-1", "prompt": "What happened?", "response": {}},
            passage=SimpleNamespace(paragraphs={}),
        )},
        preparation=SimpleNamespace(
            index=index,
            pool=[SimpleNamespace(
                proposal=_proposal("o-1"),
                verdict=SimpleNamespace(answer="processed returns late",
                                       evidence_sentence_ids=["a1"]),
            )],
            selected=[("q-1", "o-1", "SHORT_ANSWER")],
        ),
        candidate=SimpleNamespace(private_answers=[
            _key("unit-1", "processed returns late"),
        ]),
    )
    calls = []

    def ask(schema, _):
        calls.append(1)
        return bank._validate_response(schema, {"verdicts": []})

    with pytest.raises(DraftFailure, match="semantic_review_contract"):
        semantic_review.verify_answers(assembly, ask, {})
    assert len(calls) == semantic_review.ANSWER_REVIEW_ATTEMPTS


def test_choice_wording_preserves_case_that_can_change_meaning():
    assert semantic_review.choice_wording("US.") != semantic_review.choice_wording("us")
    assert semantic_review.choice_wording(" Return the form. ") == "Return the form"


@pytest.mark.parametrize(("call", "expected"), [
    ({"outcome": "interrupted", "inference_attempts": [{}]}, 2),
    ({"outcome": "interrupted", "inference_attempts": [{}, {}, {}]}, 3),
    ({"outcome": "returned", "http_attempts": 2, "inference_attempts": [{}, {}]}, 2),
    ({"outcome": "route_blocked", "request_attempted": False}, 0),
])
def test_semantic_batch_charges_reservation_or_actual_dispatches(call, expected):
    assert bank._request_charge(call, 2) == expected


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


@pytest.mark.parametrize(("global_flag", "pair_verdict", "reason"), [
    (True, "distinct", None),
    (False, "duplicate", "semantic_duplicate"),
    (False, "unresolved", "duplicate_review_unresolved"),
])
def test_pair_verdict_has_authority_over_global_flag(global_flag, pair_verdict, reason):
    current = _module(BOILERPLATE + "Fishing was banned.", "B2", "one")
    prior = _module(BOILERPLATE + "Fishing was subsidized.", "C1", "two")
    candidate = SimpleNamespace(public=current, private_answers=[])
    counterpart = {"public_module": prior.model_dump(), "frozen_keys": []}
    db = SimpleNamespace(execute=lambda *_: SimpleNamespace(fetchall=lambda: [counterpart]))
    semantic = SimpleNamespace(compare=lambda *_: SemanticResult(("a",), global_flag))
    provenance = {}

    def ask(schema, data):
        row, = data["comparisons"]
        assert row["check_independence"] and row["check_duplication"]
        return schema.model_validate({"verdicts": [{
            "comparison": row["comparison"], "duplication": pair_verdict,
            "independence": "independent", "explanation": "Compared the final paragraphs.",
        }]})

    bank_comparison.review_bank(
        db, candidate, counterpart, provenance, ask, lambda _: True, semantic=semantic,
    )
    kwargs = bank_comparison.approval_comparisons(
        candidate, counterpart, [counterpart], provenance, semantic,
    )
    if reason:
        with pytest.raises(DuplicateRejection, match=reason) as error:
            check_duplicates(current, [prior], None, **kwargs)
        checks = error.value.checks
    else:
        checks = check_duplicates(current, [prior], None, **kwargs)
    if pair_verdict != "unresolved":
        assert checks.disagreements[0]["pair"] == pair_verdict
    assert checks.comparisons[0]["verdict"] == pair_verdict
    row = bank_comparison.bank_row(candidate)
    row["duplicate_checks"] = {"pair_reviews": provenance["pair_reviews"]}
    assert compatibility.compatible_pair(row, counterpart) == (pair_verdict == "distinct")


def test_partial_archive_batch_reuses_only_resolved_passage_verdicts():
    current = _module(BOILERPLATE + "Fishing was banned.", "B2", "one")
    old = [_module(BOILERPLATE + f"{subject} was subsidized.", "B2", str(i))
           for i, subject in enumerate(["Transport", "Insulation", "Heating", "Boating"])]
    archive = old[0].model_copy(update={"passages": [row.passages[0] for row in old[:2]]})
    candidate = SimpleNamespace(public=current, private_answers=[])
    archived = [{"public_module": row.model_dump(), "frozen_keys": []} for row in (archive, old[2])]
    db = SimpleNamespace(execute=lambda *_: SimpleNamespace(fetchall=lambda: archived))
    semantic = SimpleNamespace(compare=lambda *_: SemanticResult((), False))
    provenance = {}
    sent = []

    def ask(schema, data):
        sent.append(data["comparisons"])
        verdicts = [{
            "comparison": row["comparison"], "duplication": "distinct",
            "independence": "not_requested", "explanation": "The subsidy covers another topic.",
        } for row in sent[-1]]
        if len(sent) == 1:
            verdicts[1]["duplication"] = "invalid"
            verdicts.pop()
        return bank._validate_response(schema, {"verdicts": verdicts})

    def check():
        return check_duplicates(
            current, [PublicModule.model_validate(row["public_module"]) for row in archived],
            None, **bank_comparison.approval_comparisons(
                candidate, None, archived, provenance, semantic,
            ),
        )

    bank_comparison.review_bank(
        db, candidate, None, provenance, ask, lambda _: True, semantic=semantic,
    )
    with pytest.raises(DuplicateRejection, match="duplicate_review_unresolved") as error:
        check()
    assert [row["verdict"] for row in error.value.checks.comparisons] == [
        "distinct", "unresolved", "unresolved",
    ]
    bank_comparison.review_bank(
        db, candidate, None, provenance, ask, lambda _: True, semantic=semantic,
    )
    assert len(sent[1]) == 2
    assert all(row["verdict"] == "distinct" for row in check().comparisons)
    archived.append({"public_module": old[3].model_dump(), "frozen_keys": []})
    with pytest.raises(DuplicateRejection, match="duplicate_review_unresolved") as error:
        check()
    assert error.value.checks.global_review == {"status": "stale"}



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
