from copy import deepcopy

import pytest

from app.assessment.reading import bank, preflight
from app.assessment.reading.draft_contracts import DraftReference
from app.assessment.reading.sentences import FrozenPassageIndex


@pytest.fixture
def frozen():
    return {
        "slot": "passage-a",
        "title": "Emergency power",
        "paragraphs": [
            {
                "ref": "a",
                "text": "The concrete wall shelters the backup generator. "
                "It starts automatically when the grid fails.",
            },
            {
                "ref": "b",
                "text": "The control panel records the delay. The cooling fan turns slowly. "
                "It rained throughout the test.",
            },
            {
                "ref": "c",
                "text": "This reserve unit can run all night. The resulting reliability "
                "matters to clinics that cannot shut down during a blackout.",
            },
        ],
    }


@pytest.fixture
def indexed_passage(frozen):
    return FrozenPassageIndex.freeze(frozen)


def locate(index, paragraph, sentence_id, text):
    sentence = index.sentences.get(sentence_id)
    offset = sentence.text.find(text) if sentence else -1
    start = sentence.start + offset if offset >= 0 else -1
    return {"paragraph": paragraph, "sentence_id": sentence_id, "text": text,
            "start": start, "end": start + len(text)}


def distractor(text, evidence="b1"):
    return {
        "text": text,
        "initial_plausibility": "This entity figures in the same scene.",
        "shared_features": "It agrees in number and is inanimate.",
        "elimination": "The evidence gives it a different role.",
        "evidence_sentence_ids": [evidence],
    }


@pytest.fixture
def proposal(indexed_passage):
    return {
        "id": "ref-1",
        "slot": "q-a-1",
        "reference_type": "pronoun",
        "target": locate(indexed_passage, "a", "a2", "It"),
        "antecedent": {"paragraph": "a", "sentence_id": "a1", "text": "the backup generator"},
        "context_sentence_ids": ["a1", "a2", "b1", "b2"],
        "grammatical_explanation": "The generator alone can start to supply power.",
        "distractors": [
            distractor(text)
            for text in ("The concrete wall", "The control panel", "The cooling fan")
        ],
    }


def verdict(candidate, *, decision="unique", resolved=None, plausible=True, ruled_out=True):
    return preflight.ReferenceVerdict(
        id=candidate.id,
        verdict=decision,
        resolved_antecedent=(resolved or candidate.antecedent) if decision == "unique" else None,
        explanation="Only the generating unit can supply power when the grid fails.",
        distractors=[
            preflight.DistractorVerdict(
                option_id=option_id,
                grammatically_compatible=True,
                semantically_compatible=True,
                contextually_plausible=plausible,
                ruled_out=ruled_out,
                difficulty_appropriate=True,
                explanation="The passage gives this entity a different role.",
                evidence_sentence_ids=[candidate.target.sentence_id],
            )
            for option_id, text in preflight.review_options(candidate).items()
            if text != candidate.antecedent.text
        ],
    )


def opportunity(index, candidate, difficulty="C1"):
    def coords(mention):
        start, end = preflight.mention_location(index, mention)
        sentence = index.sentences[mention.sentence_id]
        return preflight.SpanSelection(
            sentence_id=sentence.id, start=start - sentence.start, end=end - sentence.start,
        )

    options = []
    for distractor in candidate.distractors:
        sentence = next(s for s in index.sentences.values() if distractor.text in s.text)
        options.append(preflight.DistractorPlan(
            text=None, span=coords(preflight.Mention(
                paragraph=sentence.paragraph, sentence_id=sentence.id, text=distractor.text,
            )),
            strategy="incorrect_reference", plausible_misreading=distractor.initial_plausibility,
            elimination=distractor.elimination,
            evidence_sentence_ids=distractor.evidence_sentence_ids,
        ))
    return preflight.Opportunity(
        id=candidate.id, families=["REFERENCE_IDENTIFICATION"], competency="R06",
        difficulty=difficulty, concept_key=candidate.id, concept="Discourse reference resolution",
        reasoning=candidate.grammatical_explanation, probe="What does the expression refer to?",
        context_sentence_ids=list(dict.fromkeys([
            *candidate.context_sentence_ids, *(o.span.sentence_id for o in options)
        ])),
        evidence_sentence_ids=list(dict.fromkeys([
            candidate.target.sentence_id, candidate.antecedent.sentence_id,
        ])),
        context="cross_paragraph", answer=candidate.antecedent.text, answer_span=None,
        distractors=options, task_id=None, feasibility="Passage-supported candidate.",
        ambiguity="Requires an independent decision.",
        reference=preflight.ReferencePlan(
            kind=candidate.reference_type, target=coords(candidate.target),
            antecedent=coords(candidate.antecedent),
        ),
    )


def opportunity_verdict(index, proposal, candidate, row):
    options = preflight.candidate_options(proposal, index)
    by_text = {text: item for item in row.distractors
               if (text := preflight.review_options(candidate)[item.option_id])}
    resolved = row.resolved_antecedent
    key = next((id_ for id_, text in options.items() if resolved and text == resolved.text), None)
    return preflight.OpportunityVerdict(
        id=proposal.id, eligible_families=proposal.families, answer=key,
        evidence_sentence_ids=proposal.evidence_sentence_ids,
        alternatives=["another plausible antecedent"] if row.verdict == "ambiguous" else [],
        supported=row.verdict not in {"unsupported", "insufficient_context"},
        reasoning_necessary=True, competency_met=True, estimated_difficulty=proposal.difficulty,
        quality="strong", explanation=row.explanation,
        options=[
            preflight.OpportunityOptionEvaluation(
                option_id=id_,
                plausible=text not in by_text or by_text[text].contextually_plausible,
                ruled_out=text in by_text and by_text[text].ruled_out, defensible=id_ == key,
                difficulty_appropriate=(
                    text not in by_text or by_text[text].difficulty_appropriate
                ),
                grammatical=text not in by_text or by_text[text].grammatically_compatible,
                semantic=text not in by_text or by_text[text].semantically_compatible,
                reason=by_text[text].explanation if text in by_text else "Resolved independently.",
                evidence_sentence_ids=(by_text[text].evidence_sentence_ids if text in by_text
                                       else proposal.evidence_sentence_ids),
            ) for id_, text in options.items()
        ],
    )


def approve(index, candidates, *verdicts, difficulty="C1"):
    proposals = {row.id: opportunity(index, row, difficulty) for row in candidates}
    verdicts = [
        opportunity_verdict(index, proposals[candidate.id], candidate, row)
        for candidate, row in zip(candidates, verdicts, strict=True)
    ]
    approved, rejected = preflight.approve_opportunities(
        preflight.OpportunityReviewResponse(
            passage_version=index.version, verdicts=verdicts, conflicts=[], passage_repairs=[],
        ),
        index, proposals,
    )
    # Keep the caller's fixture slots while exercising the current qualification gate.
    refs = []
    for item in approved:
        candidate = next(row for row in candidates if row.id == item.proposal.id)
        preparation = preflight.Preparation(
            index, (item,), ((candidate.slot, candidate.id, "REFERENCE_IDENTIFICATION"),),
        )
        refs.extend(
            ref.model_copy(update={"candidate": candidate}) for ref in preparation.references
        )
    return tuple(refs), rejected


def rejection_codes(rejected):
    return {key: {row.code for row in defects} for key, defects in rejected.items()}


@pytest.mark.parametrize("kind", ["pronoun", "nominal"])
def test_clear_references_qualify(indexed_passage, proposal, kind):
    if kind == "nominal":
        proposal.update(
            reference_type="nominal",
            target=locate(indexed_passage, "c", "c1", "This reserve unit"),
            context_sentence_ids=["a1", "a2", "b1", "b2", "c1"],
        )
    candidate = preflight.ReferenceCandidate.model_validate(proposal)
    assert preflight.reference_issue(candidate, indexed_passage) is None
    approved, rejected = approve(indexed_passage, [candidate], verdict(candidate))
    assert not rejected
    assert approved[0].candidate == candidate
    assert f"“{candidate.target.text}” refer to?" in preflight.reference_prompt(
        indexed_passage,
        candidate,
    )


@pytest.mark.parametrize(
    "change,reason",
    [
        (
            {
                "target": {
                    "paragraph": "a",
                    "sentence_id": "a2",
                    "text": "She",
                    "start": 50,
                    "end": 53,
                }
            },
            "invalid_target_location",
        ),
        (
            {
                "target": {
                    "paragraph": "a",
                    "sentence_id": "a2",
                    "text": "autom",
                    "start": 72,
                    "end": 77,
                }
            },
            "invalid_target_location",
        ),
        (
            {
                "target": {
                    "paragraph": "a",
                    "sentence_id": "b1",
                    "text": "It",
                    "start": 50,
                    "end": 52,
                }
            },
            "invalid_target_location",
        ),
        (
            {"antecedent": {"paragraph": "a", "sentence_id": "a1", "text": "the pump"}},
            "invalid_antecedent_location",
        ),
        ({"context_sentence_ids": ["a1", "a2", "z99"]}, "invalid_reference_context"),
        ({"context_sentence_ids": ["a2"]}, "invalid_reference_context"),
        (
            {
                "target": {
                    "paragraph": "b",
                    "sentence_id": "b3",
                    "text": "It",
                    "start": 67,
                    "end": 69,
                },
                "context_sentence_ids": ["a1", "b3"],
            },
            "nonreferential_pronoun",
        ),
        (
            {
                "distractors": [
                    distractor(text)
                    for text in ("backup generator", "The control panel", "The cooling fan")
                ]
            },
            "duplicate_distractor",
        ),
        (
            {
                "distractors": [
                    distractor(text)
                    for text in ("The blower", "The control panel", "The cooling fan")
                ]
            },
            "distractor_missing_from_passage",
        ),
    ],
)
def test_local_grounding_rejects_bad_candidates(indexed_passage, proposal, change, reason):
    candidate = preflight.ReferenceCandidate.model_validate(proposal | change)
    assert preflight.reference_issue(candidate, indexed_passage) == reason


@pytest.mark.parametrize("decision", ["ambiguous", "unsupported", "insufficient_context"])
def test_textual_existence_cannot_override_semantic_rejection(indexed_passage, proposal, decision):
    if decision == "unsupported":
        proposal["antecedent"]["text"] = "The concrete wall"
        proposal["distractors"][0] = distractor("the backup generator")
    candidate = preflight.ReferenceCandidate.model_validate(proposal)
    assert preflight.reference_issue(candidate, indexed_passage) is None
    approved, rejected = approve(
        indexed_passage, [candidate], verdict(candidate, decision=decision)
    )
    assert not approved
    assert ("multiple_defensible_antecedents" if decision == "ambiguous"
            else "unsupported_opportunity") in rejection_codes(rejected)[candidate.id]


def test_wrong_antecedent_with_unique_independent_resolution(indexed_passage, proposal):
    intended = preflight.ReferenceCandidate.model_validate(proposal)
    proposal["antecedent"]["text"] = "The concrete wall"
    proposal["distractors"][0] = distractor("the backup generator")
    wrong = preflight.ReferenceCandidate.model_validate(proposal)
    assert preflight.reference_issue(wrong, indexed_passage) is None
    approved, rejected = approve(
        indexed_passage,
        [wrong],
        verdict(wrong, resolved=intended.antecedent),
    )
    assert not approved
    assert "independent_opportunity_disagreement" in rejection_codes(rejected)[wrong.id]


def test_competing_antecedents_for_one_occurrence(indexed_passage, proposal):
    first = preflight.ReferenceCandidate.model_validate(proposal)
    other_proposal = deepcopy(proposal)
    other_proposal["id"] = "ref-2"
    other_proposal["antecedent"]["text"] = "The concrete wall"
    other_proposal["distractors"][0] = distractor("the backup generator")
    second = preflight.ReferenceCandidate.model_validate(other_proposal)
    assert preflight.reference_issue(second, indexed_passage) is None
    approved, rejected = approve(
        indexed_passage,
        [first, second],
        verdict(first),
        verdict(second),
    )
    assert not approved
    assert set(rejected) == {"ref-1", "ref-2"}
    assert all("multiple_defensible_antecedents" in codes
               for codes in rejection_codes(rejected).values())
    approved, rejected = approve(
        indexed_passage,
        [first, second],
        verdict(first),
        verdict(second, decision="ambiguous"),
    )
    assert not approved
    assert set(rejected) == {"ref-1", "ref-2"}
    assert all("multiple_defensible_antecedents" in codes
               for codes in rejection_codes(rejected).values())


@pytest.mark.parametrize("plausible,ruled_out", [(False, True), (True, False)])
def test_distractor_has_to_be_plausible_and_excluded(
    indexed_passage, proposal, plausible, ruled_out
):
    candidate = preflight.ReferenceCandidate.model_validate(proposal)
    approved, rejected = approve(
        indexed_passage,
        [candidate],
        verdict(candidate, plausible=plausible, ruled_out=ruled_out),
    )
    assert not approved
    assert rejection_codes(rejected) == {candidate.id: {
        "unruled_out_distractor" if plausible else "implausible_distractor"
    }}


@pytest.mark.parametrize("competency", ["R01", "R09"])
def test_global_opportunities_require_evidence_across_paragraphs(indexed_passage, competency):
    from test_reading_opportunities import fixture_packet

    ctx, _, _, _, raw = fixture_packet()
    row = next(r for r in raw["opportunities"] if r["competency"] == competency)
    row["context_sentence_ids"] = ["a1", "a2", "b1"]
    row["evidence_sentence_ids"] = ["a1", "a2"]
    for entry in row["distractors"]:
        entry["evidence_sentence_ids"] = ["a1"]
    response = preflight.FeasibilityResponse(
        passage_version=indexed_passage.version, opportunities=[preflight.Opportunity(**row)],
    )
    proposals, rejected = preflight.qualified_proposals(
        response, indexed_passage, ctx.blueprint.specs[0],
    )
    assert not proposals
    assert rejection_codes(rejected)[row["id"]] == {"insufficient_distributed_evidence"}
    row["evidence_sentence_ids"] = ["a1", "b1"]
    response.opportunities = [preflight.Opportunity(**row)]
    proposals, rejected = preflight.qualified_proposals(
        response, indexed_passage, ctx.blueprint.specs[0],
    )
    assert set(proposals) == {row["id"]} and not rejected
    row["evidence_sentence_ids"] = ["a1", "b99"]
    response.opportunities = [preflight.Opportunity(**row)]
    _, rejected = preflight.qualified_proposals(response, indexed_passage, ctx.blueprint.specs[0])
    assert rejection_codes(rejected)[row["id"]] == {"invalid_opportunity_evidence"}


def test_frozen_passage_token_binds_text_and_sentence_index(frozen, indexed_passage):
    packet = indexed_passage.packet()
    restored = FrozenPassageIndex.restore(frozen, packet)
    assert restored == indexed_passage
    with pytest.raises(TypeError):
        restored.sentences["a1"] = restored.sentences["a2"]
    changed = deepcopy(frozen)
    changed["paragraphs"][0]["text"] += " The noise surprised observers."
    with pytest.raises(ValueError, match="passage_version_mismatch"):
        FrozenPassageIndex.restore(changed, packet)
    packet["sentence_index"][0]["id"] = "a2"
    with pytest.raises(ValueError, match="passage_version_mismatch"):
        FrozenPassageIndex.restore(frozen, packet)


def test_draft_cannot_add_a_second_answer(indexed_passage, proposal):
    candidate = preflight.ReferenceCandidate.model_validate(proposal)
    approved, _ = approve(indexed_passage, [candidate], verdict(candidate))
    draft = DraftReference(
        slot=candidate.slot,
        family="REFERENCE_IDENTIFICATION",
        candidate_id=candidate.id,
        prompt="What does it refer to?",
        justification="A synthetic example.",
        expression={"paragraph": "a", "text": "It"},
        referent={"paragraph": "a", "text": "the backup generator"},
        answer="a",
        additional_anchors=[],
        options=[
            {"ref": letter, "text": text}
            for letter, text in zip(
                "abcd",
                [
                    candidate.antecedent.text,
                    "backup generator",
                    *(d.text for d in candidate.distractors[:2]),
                ],
                strict=True,
            )
        ],
    )
    with pytest.raises(bank.DraftFailure, match="unapproved_reference"):
        preflight.select_reference(draft, approved)


def test_sentence_offsets_exclude_trailing_paragraph_whitespace(frozen):
    frozen["paragraphs"][0]["text"] += "  \n"
    index = FrozenPassageIndex.freeze(frozen)
    target = preflight.Mention(paragraph="a", sentence_id="a2", text="It")
    assert preflight.mention_location(index, target) is not None
    assert FrozenPassageIndex.restore(frozen, index.packet()) == index


def test_repeated_expression_can_be_located_by_sentence(frozen, proposal):
    frozen["paragraphs"][0]["text"] += " It keeps the clinic lit."
    index = FrozenPassageIndex.freeze(frozen)
    first = preflight.ReferenceCandidate.model_validate(proposal)
    alternative = preflight.ReferenceCandidate.model_validate(
        proposal
        | {
            "id": "ref-2",
            "target": locate(index, "a", "a3", "It"),
            "context_sentence_ids": ["a1", "a2", "a3", "b1", "b2"],
        }
    )
    for candidate in (first, alternative):
        assert preflight.reference_issue(candidate, index) is None
    references, rejected = approve(
        index, [first, alternative], verdict(first), verdict(alternative)
    )
    assert not rejected
    assert {row.candidate.id for row in references} == {first.id, alternative.id}
    assert (
        preflight.reference_prompt(index, first)
        == "In paragraph A, in sentence 2, what does “It” refer to?"
    )
