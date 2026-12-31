import pytest

from app.assessment.reading import bank, reviewer_benchmark, scope
from app.assessment.reading.assembly import PassageRefs, _evidence
from app.assessment.reading.contracts import Evidence
from app.assessment.reading.defects import DraftFailure
from app.assessment.reading.draft_contracts import TextEvidence
from app.assessment.reading.evidence import excerpt_locations, span_location
from app.assessment.reading.fixtures import blind_draft
from app.assessment.reading.sentences import sentence_index
from app.assessment.reading.text import ReadingError
from app.assessment.reading.validation import validate_evidence


@pytest.fixture
def passage_refs():
    paragraphs = {
        "a": {"id": "para-a", "text": "The ferry left. The market opened."},
        "b": {"id": "para-b", "text": "The train left."},
    }
    return PassageRefs(
        {"id": "passage-1"}, paragraphs,
        sentences=sentence_index({ref: p["text"] for ref, p in paragraphs.items()}),
    )


def test_aliases_keep_distinct_sentences_paragraphs_and_partial_overlaps(passage_refs):
    evidence = TextEvidence(
        anchors=[
            {"paragraph": "a", "text": "The ferry left."},
            {"paragraph": "a", "text": "ferry left. The market"},
            {"paragraph": "b", "text": "The train left."},
        ],
        sentence_ids=["a1", "a2", "b1"],
    )
    solved = Evidence.model_validate(_evidence(evidence, passage_refs, "test", "q-a-3"))
    assert [span_location(span) for span in solved.anchors] == [
        ("passage-1", "para-a", 0, 15),
        ("passage-1", "para-a", 4, 26),
        ("passage-1", "para-b", 0, 15),
        ("passage-1", "para-a", 16, 34),
    ]


@pytest.mark.parametrize("field", ["anchors", "sentence_ids"])
def test_repeated_declarations_collapse_to_one_grounded_location(passage_refs, field):
    quote = {"paragraph": "a", "text": "The ferry left."}
    raw = {"anchors": [quote], "sentence_ids": ["a1"]}
    raw[field] *= 2
    result = _evidence(TextEvidence.model_validate(raw), passage_refs, "test", "q-a-3")
    (span,) = Evidence.model_validate(result).anchors
    assert span_location(span) == ("passage-1", "para-a", 0, 15)
    assert span.text == quote["text"]


def test_case_differences_resolve_to_the_original_frozen_slice(passage_refs):
    result = _evidence(TextEvidence(anchors=[
        {"paragraph": "a", "text": "the FERRY LEFT."},
    ]), passage_refs, "test", "q-a-3")
    (span,) = Evidence.model_validate(result).anchors
    assert span_location(span) == ("passage-1", "para-a", 0, 15)
    assert span.text == "The ferry left."



def test_casefold_expansion_preserves_original_offsets():
    text = "Meet at the Straße office."
    passage = PassageRefs({"id": "p"}, {"a": {"id": "a", "text": text}})
    result = _evidence(TextEvidence(anchors=[
        {"paragraph": "a", "text": "STRASSE"},
    ]), passage, "test", "q-a-3")
    (span,) = Evidence.model_validate(result).anchors
    assert span.text == "Straße"
    assert text[span.start:span.end] == span.text


@pytest.mark.parametrize(("text", "excerpt"), [
    ("A greenhouse keeper watched.", "house keeper"),
    ("The port authority announced it.", "port author"),
    ("A greenhouse keeper, waiting.", "house keeper,"),
    ("They left a well-known place.", "known place"),
    ("They left a well‑known place.", "well"),
])
def test_excerpt_cannot_clip_a_larger_word(text, excerpt):
    assert excerpt_locations(text, excerpt) == []


@pytest.mark.parametrize("hyphen", ["-", "‐", "‑"])
def test_punctuated_hyphenated_excerpt_keeps_frozen_offsets(hyphen):
    quoted = f'“Straße{hyphen}side café,”'
    text = f"Read {quoted} in the register."
    assert excerpt_locations(text, quoted.upper()) == [(5, 5 + len(quoted))]


def test_exact_case_does_not_hide_an_ambiguous_occurrence():
    text = "Take the North Road. Later, take the NORTH ROAD."
    passage = PassageRefs({"id": "p"}, {"a": {"id": "a", "text": text}},
                          sentences=sentence_index({"a": text}))
    anchor = {"paragraph": "a", "text": "North Road"}
    with pytest.raises(DraftFailure, match="excerpt_ambiguous"):
        _evidence(TextEvidence(anchors=[anchor]), passage, "test", "q-a-3")
    for locator in [{"sentence_id": "a2"}, {"context": "Later, take the NORTH ROAD"}]:
        result = _evidence(TextEvidence(anchors=[{**anchor, **locator}]), passage, "test", "q-a-3")
        (span,) = Evidence.model_validate(result).anchors
        assert span.start == text.index("NORTH ROAD")
        assert span.text == "NORTH ROAD"


@pytest.mark.parametrize(("citation", "occurrence"), [
    ({"sentence_id": "a2"}, 1),
    ({"sentence_id": "a2", "context": "ferry left after the market closed"}, 1),
    ({"context": "Before noon the ferry left"}, 0),
])
def test_repeated_excerpts_resolve_with_context(citation, occurrence):
    text = "Before noon the ferry left. The ferry left after the market closed."
    passage = PassageRefs({"id": "p"}, {"a": {"id": "a", "text": text}},
                          sentences=sentence_index({"a": text}))
    result = _evidence(TextEvidence(anchors=[
        {"paragraph": "a", "text": "ferry left", **citation},
    ]), passage, "test", "q-a-3")
    (span,) = Evidence.model_validate(result).anchors
    assert span.start == [text.index("ferry left"), text.rindex("ferry left")][occurrence]


def test_two_occurrences_cannot_be_chosen_without_context():
    text = "The market opened after the ferry left, and the pier closed after the ferry left."
    passage = PassageRefs({"id": "p"}, {"a": {"id": "a", "text": text}},
                          sentences=sentence_index({"a": text}))
    with pytest.raises(DraftFailure, match="excerpt_ambiguous") as error:
        _evidence(TextEvidence(anchors=[
            {"paragraph": "a", "sentence_id": "a1", "text": "ferry left"},
        ]), passage, "test", "q-a-3")
    assert len(error.value.defects[0].observed["locations"]) == 2
    assert "longer unique exact context" in error.value.defects[0].expected


@pytest.mark.parametrize(("citation", "sentence_ids"), [
    ({"sentence_id": "a1", "context": "The ferry left. The market opened."}, []),
    ({"sentence_id": "a2"}, ["a1", "a2"]),
])
def test_review_recovers_exact_excerpt_using_frozen_citations(citation, sentence_ids):
    text = "The ferry left. The market opened."
    passage = PassageRefs({"id": "p"}, {"a": {"id": "a", "text": text}},
                          sentences=sentence_index({"a": text}))
    evidence = TextEvidence(
        anchors=[{"paragraph": "a", "text": "The ferry left.", **citation}],
        sentence_ids=sentence_ids,
    )
    result = _evidence(evidence, passage, "test", "q-a-3", stage="review_response_evidence")
    assert result["anchors"][0]["text"] == "The ferry left."
    with pytest.raises(DraftFailure, match="excerpt_not_found"):
        _evidence(evidence, passage, "test", "q-a-3")


@pytest.mark.parametrize(("evidence", "code", "classification", "reason"), [
    ({"sentence_ids": ["a9"]}, "invalid_reference", "missing_sentence_identifier", None),
    ({"anchors": [{"paragraph": "c", "text": "The ferry left."}]},
     "invalid_reference", "missing_paragraph_identifier", None),
    ({"anchors": [{"paragraph": "a", "text": "The train left."}]},
     "paragraph_evidence_mismatch", "wrong_paragraph", None),
    ({"anchors": [{"paragraph": "a", "text": "The ferry arrived."}]},
     "excerpt_not_found", "text_mismatch", None),
])
def test_invalid_references_classified(passage_refs, evidence, code, classification, reason):
    with pytest.raises(DraftFailure, match=code) as error:
        _evidence(TextEvidence.model_validate(evidence), passage_refs, "test", "q-a-3")
    assert error.value.defects[0].observed["classification"] == classification
    assert error.value.defects[0].observed.get("reason") == reason


def test_sentence_ids_from_stale_paragraph_projection_are_rejected(passage_refs):
    passage_refs.paragraphs["a"]["text"] = "The ferry sank. The market opened."
    # A valid quotation still cannot hide an invalid sentence projection.
    citations = TextEvidence(
        anchors=[{"paragraph": "a", "text": "The ferry sank."}], sentence_ids=["a1"],
    )
    with pytest.raises(DraftFailure, match="invalid_span") as error:
        _evidence(citations, passage_refs, "test", "q-a-3")
    defect = error.value.defects[0]
    assert defect.path == ("evidence", "sentence_ids", 0)
    assert defect.observed["classification"] == "passage_version_mismatch"
    assert defect.observed["sentence_id"] == "a1"


def test_same_sentence_can_support_different_questions_through_final_validation():
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    evidence = raw["questions"][8]["evidence"]
    sentence = sentence_index({p["ref"]: p["text"] for p in raw["passages"][0]["paragraphs"]})["f4"]
    quote = {"paragraph": sentence.paragraph, "text": sentence.text}
    evidence.update(anchors=[quote], sentence_ids=[sentence.id])
    raw["questions"][9]["evidence"]["anchors"].append(quote)
    result = reviewer_benchmark._assemble(raw, ctx, allocations, slots)

    first, second = result.candidate.private_answers[8:]
    (span,) = first.evidence.anchors
    shared = second.evidence.anchors[-1]
    assert first.unit_id != second.unit_id
    assert span.id != shared.id
    assert span_location(span) == span_location(shared)
    assert span.text == sentence.text


def test_final_validation_tolerates_duplicate_locations_and_checks_passage_ownership():
    ctx, allocations, slots, raw = reviewer_benchmark._source(campaign=True)
    candidate = reviewer_benchmark._assemble(raw, ctx, allocations, slots).candidate
    passage = candidate.public.passages[0]
    unit = candidate.public.scoring_units[8]
    key = candidate.private_answers[8]
    (span,) = key.evidence.anchors
    duplicate = span.model_copy(update={"id": "another-span"})
    validate_evidence(
        key.evidence.model_copy(update={"anchors": [span, duplicate]}),
        key.answer, unit, passage,
    )

    # Same paragraph ID and character range, but a different passage version.
    other_passage = passage.model_copy(update={"id": "other-passage"})
    other_span = span.model_copy(update={"passage_id": other_passage.id})
    other_unit = unit.model_copy(update={"passage_id": other_passage.id})
    assert span_location(span)[1:] == span_location(other_span)[1:]
    assert span_location(span) != span_location(other_span)
    validate_evidence(
        key.evidence.model_copy(update={"anchors": [other_span]}),
        key.answer, other_unit, other_passage,
    )
    with pytest.raises(ReadingError, match="invalid_span") as error:
        validate_evidence(
            key.evidence.model_copy(update={"anchors": [span, other_span]}),
            key.answer, unit, passage,
        )
    assert error.value.observed["classification"] == "passage_id_mismatch"


def test_final_validation_reports_both_questions_for_a_conflicting_span_id():
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    assembly = reviewer_benchmark._assemble(raw, ctx, allocations, slots)
    candidate = assembly.candidate
    first, second = candidate.private_answers[8:]
    reused_id = first.evidence.anchors[0].id
    second.evidence.anchors[0] = second.evidence.anchors[0].model_copy(update={"id": reused_id})

    with pytest.raises(DraftFailure, match="conflicting_span") as error:
        bank._validate_assembly(assembly, ctx, allocations, {}, "test")
    record = error.value.defects[0].record()
    assert record["entity"] == "q-a-10"
    assert record["observed"]["rule"] == "one_location_per_span_id"
    assert record["observed"]["classification"] == "conflicting_span_id"
    a, b = record["observed"]["conflicts"]
    assert [a["question_id"], b["question_id"]] == [first.unit_id, second.unit_id]
    assert a["span"]["id"] == b["span"]["id"] == reused_id
    assert a["span"]["sentence_ids"] != b["span"]["sentence_ids"]


def test_recovery_rejects_paragraphs_from_a_different_frozen_version():
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    assembly = reviewer_benchmark._assemble(raw, ctx, allocations, slots)
    refs = assembly.passages["passage-a"]
    paragraphs = list(refs.paragraphs.items())
    ref, first = paragraphs[0]
    paragraphs[0] = (ref, first | {"text": "A different frozen source."})
    frozen = {"passages": [{
        "slot": "passage-a", "public": refs.public, "paragraphs": paragraphs,
    }]}

    with pytest.raises(DraftFailure, match="invalid_span") as error:
        bank._restore_assembly(assembly.candidate, frozen)
    assert error.value.defects[0].observed["classification"] == "passage_version_mismatch"


def test_review_projection_resolves_unique_roles_from_whole_sentences():
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    assembly = reviewer_benchmark._assemble(raw, ctx, allocations, slots)
    projection = bank._review_projection(assembly, ctx.skill_version)
    assert projection["passages"][0]["sentences"][1]["text"].startswith(
        "[b1] The evening bus stops beside the library. [b2] It makes a second trip"
    )
    response = blind_draft(scope.GenerationResponse.model_validate(raw))
    response["units"][3]["evidence"] = {
        "kind": "text",
        "anchors": [{"paragraph": "b", "text": "The evening bus stops beside the library."}],
        "sentence_ids": ["b1", "b2"],
    }
    draft = bank._validate_review_response(response, {"public": projection}, [])
    review = bank._assemble_review(draft, assembly, ctx.skill_version, {})
    key = assembly.candidate.private_answers[3]
    assert review.units[3].evidence == key.evidence


def test_review_rejects_an_expression_projected_from_another_passage_version():
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    assembly = reviewer_benchmark._assemble(raw, ctx, allocations, slots)
    response = blind_draft(scope.GenerationResponse.model_validate(raw))
    response["units"][3]["evidence"] = {"kind": "text", "sentence_ids": ["b1", "b2"]}
    packet = {"public": bank._review_projection(assembly, ctx.skill_version)}
    draft = bank._validate_review_response(response, packet, [])
    expression = assembly.questions["q-a-4"].public["response"]["expression"]
    expression["passage_id"] = "stale-passage"

    with pytest.raises(DraftFailure, match="invalid_span") as error:
        bank._assemble_review(draft, assembly, ctx.skill_version, {})
    assert error.value.defects[0].observed["classification"] == "passage_id_mismatch"


@pytest.mark.parametrize("text", ["The evening bu", "beside the library the evening bus"])
def test_reference_distractor_accepts_imperfect_passage_wording(text):
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    raw["questions"][3]["options"][1]["text"] = text
    assembly = reviewer_benchmark._assemble(raw, ctx, allocations, slots)
    option = next(
        row for row in assembly.questions["q-a-4"].options.values() if row["text"] == text
    )
    assert option["text"] == text


def test_reference_distractor_accepts_overlapping_alternatives():
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    raw["questions"][3]["options"][1]["text"] = "The evening"
    assembly = reviewer_benchmark._assemble(raw, ctx, allocations, slots)
    texts = [row["text"] for row in assembly.questions["q-a-4"].options.values()]
    assert len(texts) == 4 and "The evening" in texts


def test_reference_requires_the_canonical_antecedent_in_the_option_set():
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    raw["questions"][3]["options"][0]["text"] = "It"
    with pytest.raises(DraftFailure, match="opportunity_answer_changed") as error:
        reviewer_benchmark._assemble(raw, ctx, allocations, slots)
    defect = error.value.defects[0]
    assert defect.entity == "q-a-4"
    assert "It" in defect.observed


def test_extractive_variants_keep_source_text_and_require_blind_confirmation():
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    paragraph = raw["passages"][0]["paragraphs"][0]
    citation = "On King Street (also recorded as King St)"
    paragraph["text"] = paragraph["text"].replace("On King Street", citation, 1)
    item = raw["questions"][0]
    item["evidence"]["anchors"][0]["text"] = citation
    item["answer"] = ["king  street", "KING ST"]
    assembly = reviewer_benchmark._assemble(raw, ctx, allocations, slots)
    key = assembly.candidate.private_answers[0]
    assert key.answer == ["King Street", "King St"]
    draft = scope.GenerationResponse.model_validate(raw)
    reviewer = blind_draft(draft)
    packet = {"public": bank._review_projection(assembly, ctx.skill_version)}
    review = bank._assemble_review(
        bank._validate_review_response(reviewer, packet, []), assembly, ctx.skill_version, {},
    )
    bank.validate_review(assembly.candidate, review)
    reviewer["units"][0].pop("equivalent_answers")
    review = bank._assemble_review(
        bank._validate_review_response(reviewer, packet, []), assembly, ctx.skill_version, {},
    )
    with pytest.raises(ReadingError, match="review_extract_variants"):
        bank.validate_review(assembly.candidate, review)


def test_extractive_resolver_normalizes_equivalent_punctuation_without_splicing():
    from app.assessment.reading.text import resolve_extract

    source = "The council’s mid‑week test ran on two evenings."
    assert resolve_extract([source], "COUNCIL'S  MID-WEEK") == "council’s mid‑week"
    assert resolve_extract([source], "mid-week two evenings") is None
