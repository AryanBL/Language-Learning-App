from copy import deepcopy

import pytest
import reading_reference_replay as archived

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
    return archived.ReferenceVerdict(
        id=candidate.id,
        verdict=decision,
        resolved_antecedent=(resolved or candidate.antecedent) if decision == "unique" else None,
        explanation="Only the generating unit can supply power when the grid fails.",
        distractors=[
            archived.DistractorVerdict(
                option_id=option_id,
                grammatically_compatible=True,
                semantically_compatible=True,
                contextually_plausible=plausible,
                ruled_out=ruled_out,
                difficulty_appropriate=True,
                explanation="The passage gives this entity a different role.",
                evidence_sentence_ids=[candidate.target.sentence_id],
            )
            for option_id, text in archived.review_options(candidate).items()
            if text != candidate.antecedent.text
        ],
    )


def opportunity(index, candidate, difficulty="C1"):
    ids = list(dict.fromkeys([candidate.target.sentence_id, candidate.antecedent.sentence_id]))
    return preflight.Opportunity(
        id=candidate.id, family="REFERENCE_IDENTIFICATION", competency="R06",
        difficulty=difficulty, concept=f"Resolve reference {candidate.id}",
        reasoning="Use grammatical agreement and context to identify the antecedent.",
        evidence_sentence_ids=ids, explanation="The text can establish the reference.",
        task_id=None, feasibility="promising",
    )


def opportunity_verdict(index, proposal, candidate, row):
    def selection(mention):
        sentence = index.sentences[mention.sentence_id]
        location = preflight.mention_location(index, mention)
        matches = preflight._occurrences(sentence.text, mention.text)
        context = None
        if len(matches) > 1 and location:
            start, end = location
            initial = start - sentence.start
            for extra in range(1, len(sentence.text) - (end - sentence.start) + 1):
                excerpt = sentence.text[initial:end - sentence.start + extra].rstrip()
                if len(preflight._occurrences(sentence.text, excerpt)) == 1:
                    context = excerpt
                    break
        return preflight.SpanSelection(
            sentence_id=mention.sentence_id, text=mention.text, context=context,
        )

    rejection = {
        "ambiguous": "ambiguous_opportunity", "unsupported": "unsupported_opportunity",
        "insufficient_context": "unsupported_opportunity",
    }.get(row.verdict)
    return preflight.OpportunityVerdict(
        id=proposal.id, answer=row.resolved_antecedent.text if row.resolved_antecedent else None,
        evidence_sentence_ids=proposal.evidence_sentence_ids,
        estimated_difficulty=proposal.difficulty, quality="rejected" if rejection else "strong",
        rejection_code=rejection, distractors_feasible=True, reason=row.explanation[:180],
        reference=preflight.ReferencePlan(
            kind=candidate.reference_type, target=selection(candidate.target),
            antecedent=selection(row.resolved_antecedent or candidate.antecedent),
            relationship=row.explanation[:600] or "The coreference was evaluated from the passage.",
        ),
    )


def approve(index, candidates, *verdicts, difficulty="C1"):
    """Replay the archived reference records through the two current quality boundaries."""
    from test_reading_opportunities import approve as approve_concepts
    from test_reading_opportunities import fixture_packet

    ctx, *_ = fixture_packet()
    proposals = {row.id: opportunity(index, row, difficulty) for row in candidates}
    rows = [
        opportunity_verdict(index, proposals[candidate.id], candidate, row)
        for candidate, row in zip(candidates, verdicts, strict=True)
    ]
    accepted, rejected = approve_concepts(ctx, index, proposals, {
        "passage_version": index.version, "verdicts": rows, "conflicts": [], "passage_repairs": [],
    })
    refs = []
    for item in accepted:
        candidate, row = next(
            (candidate, row) for candidate, row in zip(candidates, verdicts, strict=True)
            if candidate.id == item.proposal.id
        )
        issues = archived.reference_defects(candidate, index) or archived._review_defects(
            candidate, row, index,
        )
        if issues:
            rejected[candidate.id] = issues
        else:
            refs.append(archived.ApprovedReference(
                passage_version=index.version, difficulty=difficulty,
                candidate=candidate, review=row,
            ))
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
    candidate = archived.ReferenceCandidate.model_validate(proposal)
    assert archived.reference_issue(candidate, indexed_passage) is None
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
    candidate = archived.ReferenceCandidate.model_validate(proposal | change)
    assert archived.reference_issue(candidate, indexed_passage) == reason


@pytest.mark.parametrize("decision", ["ambiguous", "unsupported", "insufficient_context"])
def test_textual_existence_cannot_override_semantic_rejection(indexed_passage, proposal, decision):
    if decision == "unsupported":
        proposal["antecedent"]["text"] = "The concrete wall"
        proposal["distractors"][0] = distractor("the backup generator")
    candidate = archived.ReferenceCandidate.model_validate(proposal)
    assert archived.reference_issue(candidate, indexed_passage) is None
    approved, rejected = approve(
        indexed_passage, [candidate], verdict(candidate, decision=decision)
    )
    assert not approved
    assert ("ambiguous_opportunity" if decision == "ambiguous"
            else "unsupported_opportunity") in rejection_codes(rejected)[candidate.id]


def test_wrong_antecedent_with_unique_independent_resolution(indexed_passage, proposal):
    intended = archived.ReferenceCandidate.model_validate(proposal)
    proposal["antecedent"]["text"] = "The concrete wall"
    proposal["distractors"][0] = distractor("the backup generator")
    wrong = archived.ReferenceCandidate.model_validate(proposal)
    assert archived.reference_issue(wrong, indexed_passage) is None
    approved, rejected = approve(
        indexed_passage,
        [wrong],
        verdict(wrong, resolved=intended.antecedent),
    )
    assert not approved
    assert "independent_antecedent_disagreement" in rejection_codes(rejected)[wrong.id]


def test_competing_antecedents_for_one_occurrence(indexed_passage, proposal):
    first = archived.ReferenceCandidate.model_validate(proposal)
    other_proposal = deepcopy(proposal)
    other_proposal["id"] = "ref-2"
    other_proposal["antecedent"]["text"] = "The concrete wall"
    other_proposal["distractors"][0] = distractor("the backup generator")
    second = archived.ReferenceCandidate.model_validate(other_proposal)
    assert archived.reference_issue(second, indexed_passage) is None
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
        indexed_passage, [first, second], verdict(first), verdict(second, decision="ambiguous"),
    )
    assert not approved
    assert set(rejected) == {"ref-1", "ref-2"}
    assert all("multiple_defensible_antecedents" in codes
               for codes in rejection_codes(rejected).values())


@pytest.mark.parametrize("plausible,ruled_out", [(False, True), (True, False)])
def test_distractor_has_to_be_plausible_and_excluded(
    indexed_passage, proposal, plausible, ruled_out
):
    candidate = archived.ReferenceCandidate.model_validate(proposal)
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
def test_reading_scope_is_independent_of_decisive_evidence(indexed_passage, competency):
    from test_reading_opportunities import fixture_packet

    ctx, _, _, _, raw = fixture_packet()
    row = next(r for r in raw["opportunities"] if r["competency"] == competency)
    row["evidence_sentence_ids"] = ["a1", "a2"]
    response = preflight.FeasibilityResponse(
        passage_version=indexed_passage.version, opportunities=[preflight.Opportunity(**row)],
    )
    proposals, rejected = preflight.qualified_proposals(
        response, indexed_passage, ctx.blueprint.specs[0],
    )
    if competency == "R09":
        assert not proposals
        assert rejection_codes(rejected)[row["id"]] == {"insufficient_distributed_evidence"}
    else:
        assert not rejected
        assert preflight.reading_scope(indexed_passage, proposals[row["id"]]) == {
            "mode": "whole_passage", "paragraph_refs": list(indexed_passage.paragraphs),
        }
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
    candidate = archived.ReferenceCandidate.model_validate(proposal)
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
        archived.select_reference(draft, approved)


def test_sentence_offsets_exclude_trailing_paragraph_whitespace(frozen):
    frozen["paragraphs"][0]["text"] += "  \n"
    index = FrozenPassageIndex.freeze(frozen)
    target = preflight.Mention(paragraph="a", sentence_id="a2", text="It")
    assert preflight.mention_location(index, target) is not None
    assert FrozenPassageIndex.restore(frozen, index.packet()) == index


def test_repeated_expression_can_be_located_by_sentence(frozen, proposal):
    frozen["paragraphs"][0]["text"] += " It keeps the clinic lit."
    index = FrozenPassageIndex.freeze(frozen)
    first = archived.ReferenceCandidate.model_validate(proposal)
    alternative = archived.ReferenceCandidate.model_validate(
        proposal
        | {
            "id": "ref-2",
            "target": locate(index, "a", "a3", "It"),
            "context_sentence_ids": ["a1", "a2", "a3", "b1", "b2"],
        }
    )
    for candidate in (first, alternative):
        assert archived.reference_issue(candidate, index) is None
    references, rejected = approve(
        index, [first, alternative], verdict(first), verdict(alternative)
    )
    assert not rejected
    assert {row.candidate.id for row in references} == {first.id, alternative.id}
    assert (
        preflight.reference_prompt(index, first)
        == "In paragraph A, in sentence 2, what does “It” refer to?"
    )
