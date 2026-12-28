import json
from contextlib import nullcontext
from copy import deepcopy

import pytest

from app.assessment.reading import bank, preflight, scope
from app.assessment.reading.assembly import assemble, assemble_review, slot_table
from app.assessment.reading.draft_contracts import DraftReference
from app.assessment.reading.fixtures import ReadingFixture, blind_draft
from app.assessment.reading.sentences import FrozenPassageIndex
from app.assessment.reading.skill import load_blueprint_contexts, select_allocations
from app.assessment.reading.validation import validate_candidate, validate_review
from app.config import get_settings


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


def approve(index, candidates, *verdicts, difficulty="C1"):
    return preflight.approve_references(
        preflight.ReferenceReviewResponse(passage_version=index.version, verdicts=list(verdicts)),
        index,
        candidates,
        {candidate.slot: difficulty for candidate in candidates},
    )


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
    assert rejection_codes(rejected) == {candidate.id: {
        "multiple_defensible_antecedents" if decision == "ambiguous" else decision
    }}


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
    assert rejection_codes(rejected) == {wrong.id: {"independent_antecedent_disagreement"}}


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
    assert rejection_codes(rejected) == {
        "ref-1": {"multiple_defensible_antecedents"}, "ref-2": {"multiple_defensible_antecedents"},
    }
    approved, rejected = approve(
        indexed_passage,
        [first, second],
        verdict(first),
        verdict(second, decision="ambiguous"),
    )
    assert not approved
    assert rejection_codes(rejected) == {
        "ref-1": {"multiple_defensible_antecedents"}, "ref-2": {"multiple_defensible_antecedents"},
    }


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
def test_global_slots_require_evidence_across_paragraphs(indexed_passage, competency):
    requirements = preflight.slot_requirements(
        {
            "questions": [
                {
                    "slot": "q-a-1",
                    "family": "MULTIPLE_CHOICE",
                    "competency": competency,
                    "difficulty": "C1",
                }
            ]
        },
        {competency: "An operation requiring the full passage."},
    )
    assert requirements[0]["reading_operation"].startswith("An operation")
    support = preflight.SlotFeasibility(
        slot="q-a-1",
        feasible=True,
        evidence_sentence_ids=["a1", "a2"],
        rationale="The initial example supports an interpretation.",
    )
    response = preflight.FeasibilityResponse(
        passage_version=indexed_passage.version,
        slots=[support],
        reference_candidates=[],
        coherence_issue=None,
    )
    with pytest.raises(bank.DraftFailure, match="infeasible_question_slot"):
        preflight.validate_feasibility(response, indexed_passage, requirements)
    support.evidence_sentence_ids = ["a2", "c2"]
    preflight.validate_feasibility(response, indexed_passage, requirements)
    support.feasible = False
    with pytest.raises(bank.DraftFailure, match="infeasible_question_slot"):
        preflight.validate_feasibility(response, indexed_passage, requirements)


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


def fixture_inputs(level):
    ctx = load_blueprint_contexts("en", level, "2.6.0", skill_version="2.6.0")["generate"]
    allocations = select_allocations(ctx.blueprint)
    details = {
        "_candidate_id": "preflight-offline-fixture",
        "slots": slot_table(ctx, allocations),
        "skill_version": ctx.skill_version,
        "_reading_operations": {"R09": "Integrate paragraphs"},
    }
    return ctx, allocations, details


@pytest.mark.parametrize("failure", ["slot", "semantic", "none", "nominal"])
def test_authoring_gates_questions_and_preserves_full_context(failure):
    ctx, allocations, details = fixture_inputs("C1")
    fixture = ReadingFixture()
    seen = {}

    def ask(schema, operation, data):
        segment = data["segment"]
        seen[segment] = data
        value = fixture.complete(operation, data)
        if segment == preflight.PLANNING and failure == "slot":
            value["slots"][0].update(feasible=False, evidence_sentence_ids=[])
        if segment == preflight.REVIEW and failure == "semantic":
            value["verdicts"][0].update(verdict="unsupported", resolved_antecedent=None)
        if failure == "nominal":
            if segment == "passage":
                paragraph = value["passages"][0]["paragraphs"][1]
                paragraph["text"] = paragraph["text"].replace(
                    "They are sunk.",
                    "These fixtures are sunk.",
                )
            if segment == preflight.PLANNING:
                candidate = value["reference_candidates"][0]
                candidate["target"]["text"] = "These fixtures"
                candidate["target"]["end"] = candidate["target"]["start"] + len("These fixtures")
                candidate["reference_type"] = "nominal"
            if segment == "questions":
                item = next(
                    q for q in value["questions"] if q["family"] == "REFERENCE_IDENTIFICATION"
                )
                item["expression"]["text"] = "These fixtures"
        return schema.model_validate(value)

    if failure in {"slot", "semantic"}:
        with pytest.raises(bank.DraftFailure, match="infeasible_question_slot"):
            bank._author_module(
                ask, lambda _: True, lambda *_: None, details,
                get_settings().model_copy(update={"reading_length_repairs": 0}),
            )
        assert "questions" not in seen
        assert (preflight.REVIEW in seen) == (failure == "semantic")
        return

    draft, preparation = bank._author_module(
        ask,
        lambda _: True,
        lambda *_: None,
        details,
        get_settings(),
    )
    assert list(seen) == ["passage", preflight.PLANNING, preflight.REVIEW, "questions"]
    reviewed = seen[preflight.REVIEW]["reference_candidates"][0]
    assert not {"antecedent", "distractors", "grammatical_explanation"}.intersection(reviewed)
    for name in (preflight.PLANNING, preflight.REVIEW, "questions"):
        assert seen[name]["passage_version"] == preparation.index.version
        if name != preflight.REVIEW:
            assert seen[name]["frozen_passages"] == seen["questions"]["frozen_passages"]
            assert seen[name]["sentence_index"] == preparation.index.packet()["sentence_index"]
    assert reviewed["passage"]["paragraphs"] == preflight.highlighted_passage(
        preparation.index, preparation.references[0].candidate,
    )
    assert seen["questions"]["approved_references"]
    allocation = details["slots"]
    assembled = assemble(draft, ctx, allocation, "offline-module", preparation=preparation)
    assert assembled.passages["passage-a"].sentences is preparation.index.sentences
    validate_candidate(
        assembled.candidate, ctx, allocations, sentence_indexes=assembled.sentence_indexes()
    )
    projection = bank._review_projection(assembled, ctx.skill_version)
    independent = bank.reviewed.Review.model_validate(blind_draft(draft, public=projection))
    review = assemble_review(independent, assembled)
    validate_review(assembled.candidate, review, sentence_indexes=assembled.sentence_indexes())
    assert len(projection["passages"][0]["sentences"]) == len(preparation.index.paragraphs)
    assert projection["passages"][0]["passage_version"] == preparation.index.version
    assert {q["contextual_scope"] for q in projection["questions"]} >= {
        "whole_passage",
        "cross_paragraph",
    }

    snapshot = bank.Jsonb(bank.configuration.current_config("en").model_dump())
    frozen = bank._freeze_review_input(
        snapshot, allocations, allocation, assembled, draft, [], None
    )
    restored = bank._restore_assembly(assembled.candidate, frozen)
    assert restored.preparation == preparation
    repair_scope = [row["slot"] for row in allocation[0]["questions"] if row["competency"] == "R09"]
    packet = scope.packet(
        {
            "skill_version": "2.6.0",
            "slots": allocation,
            "previous_draft": frozen["draft"],
            "repair_scope": repair_scope,
            **preparation.guidance(repair_scope),
        },
        index=preparation.index,
    )
    assert packet["sentence_index"] == seen["questions"]["sentence_index"]
    assert (
        packet["previous_draft"]["passages"][0]["paragraphs"]
        == draft.model_dump()["passages"][0]["paragraphs"]
    )

    raw = draft.model_dump()
    item = next(q for q in raw["questions"] if q["family"] == "REFERENCE_IDENTIFICATION")
    item["answer"] = "b"
    item["referent"]["text"] = "The cabinet"
    for prior in (None, assembled):
        with pytest.raises(bank.DraftFailure, match="unapproved_reference"):
            assemble(
                bank.scoped.GenerationResponse.model_validate(raw),
                ctx,
                allocation,
                "forged",
                previous=prior,
                previous_draft=draft if prior else None,
                preparation=preparation,
            )
    with pytest.raises(bank.DraftFailure, match="infeasible_question_slot"):
        preflight.for_refinement(
            preparation,
            allocation[0],
            draft.model_dump()["questions"],
            {item["slot"]},
            [{"stage": "review", "entity": item["slot"], "code": "review_ambiguous"}],
        )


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


@pytest.mark.parametrize("first_failure", ["infeasible", "forged_reference"])
def test_generation_entry_point_recovers_without_changing_allocation(first_failure, monkeypatch):
    _, allocations, _ = fixture_inputs("B2")

    class RecordingBank:
        accepted = None
        closed = False
        rowcount = 1

        def execute(self, query, parameters=None):
            if "SET status='accepted'" in query:
                self.accepted = parameters
            return self

        def fetchall(self):
            return []

        def fetchone(self):
            return {"compatible": True}

        def transaction(self):
            return nullcontext()

    class SyntheticContent:
        def __init__(self):
            self.fixture = ReadingFixture()
            self.calls = []

        def complete(self, schema, operation, data, system):
            stage = data.get("segment", operation)
            self.calls.append((stage, data))
            value = self.fixture.complete(operation, data)
            count = sum(s == stage for s, _ in self.calls)
            if stage == preflight.PLANNING and first_failure == "infeasible" and count == 1:
                value["slots"][0]["feasible"] = False
            if stage == "questions" and first_failure == "forged_reference" and count == 1:
                question = next(
                    q for q in value["questions"] if q["family"] == "REFERENCE_IDENTIFICATION"
                )
                question["referent"]["text"] = "The cabinet"
                question["answer"] = "b"
            if stage == "refine":
                (slot,) = data["repair_scope"]
                item = next(q for q in self.fixture.draft.questions if q.slot == slot)
                value = {"questions": {slot: item.model_dump()}}
            return value, "offline-fixture", {}

    monkeypatch.setenv("READING_SIMILARITY_ENABLED", "false")
    db, provider = RecordingBank(), SyntheticContent()
    result = bank.generate(db, "en", "B2", provider, allocations=allocations, fixture=True)
    expected = (
        "infeasible_question_slot" if first_failure == "infeasible" else "unapproved_reference"
    )
    assert result.reasons == (expected,)
    assert result.module_id
    assert db.accepted is not None
    approved = db.accepted[-2].obj["review_input"]["preparation"]
    stages = [stage for stage, _ in provider.calls]
    if first_failure == "infeasible":
        assert stages[:3] == ["passage", preflight.PLANNING, "passage"]
        plans = [data for stage, data in provider.calls if stage == preflight.PLANNING]
        assert plans[0]["slots"] == plans[1]["slots"]
        assert plans[0]["passage_version"] != plans[1]["passage_version"]
    else:
        assert stages == [
            "passage",
            preflight.PLANNING,
            preflight.REVIEW,
            "questions",
            "refine",
            "review",
        ]
        refine = next(data for stage, data in provider.calls if stage == "refine")
        assert refine["passage_version"] == approved["passage_version"]
        assert len(refine["approved_references"]) == 1
        assert refine["approved_references"][0]["antecedent"]["text"] == "The register"


def test_scoped_replacement_can_use_another_approved_occurrence(indexed_passage, proposal):
    first = preflight.ReferenceCandidate.model_validate(proposal)
    alternative = preflight.ReferenceCandidate.model_validate(
        proposal
        | {
            "id": "ref-2",
            "reference_type": "nominal",
            "target": locate(indexed_passage, "c", "c1", "This reserve unit"),
            "context_sentence_ids": ["a1", "a2", "b1", "b2", "c1"],
        }
    )
    approved, _ = approve(
        indexed_passage,
        [first, alternative],
        verdict(first),
        verdict(alternative),
    )
    preparation = preflight.Preparation(indexed_passage, (), approved)

    def draft(candidate):
        return DraftReference(
            slot=candidate.slot,
            family="REFERENCE_IDENTIFICATION",
            candidate_id=candidate.id,
            prompt="What does this expression refer to?",
            justification="The context identifies it.",
            expression=candidate.target.model_dump(include={"paragraph", "text"}),
            referent=candidate.antecedent.model_dump(exclude={"sentence_id"}),
            answer="a",
            additional_anchors=[],
            options=[
                {"ref": letter, "text": text}
                for letter, text in zip(
                    "abcd",
                    [candidate.antecedent.text, *(d.text for d in candidate.distractors)],
                    strict=True,
                )
            ],
        )

    plan = {"questions": [{"slot": first.slot, "family": "REFERENCE_IDENTIFICATION"}]}
    scoped = preflight.for_refinement(
        preparation,
        plan,
        [draft(first).model_dump()],
        {first.slot},
        [{"stage": "review", "entity": first.slot, "code": "review_ambiguous"}],
    )
    assert (
        preflight.select_reference(draft(alternative), scoped.references).candidate == alternative
    )
    with pytest.raises(bank.DraftFailure, match="unapproved_reference"):
        preflight.select_reference(draft(first), scoped.references)


@pytest.mark.parametrize("output_mode", ["strict_json_schema", "json_object"])
def test_preflight_transport_uses_configured_question_model(output_mode, monkeypatch):
    monkeypatch.setenv("READING_GENERATION_PROVIDER", "openai")
    monkeypatch.setenv("READING_GENERATION_MODEL", "gpt-4.1")
    monkeypatch.setenv("READING_QUESTIONS_MODEL", "gpt-4.1-mini")
    monkeypatch.setenv("READING_GENERATION_OUTPUT_MODE", output_mode)
    seen = []

    async def exchange(config, body, metadata, max_bytes, deadline):
        assert config.model == "gpt-4.1-mini"
        packet = json.loads(body["messages"][-1]["content"])
        stage = packet["segment"]
        seen.append(stage)
        if output_mode == "strict_json_schema":
            schema = body["response_format"]["json_schema"]["schema"]
            assert set(schema["properties"]) == (
                {"passage_version", "slots", "reference_candidates", "coherence_issue"}
                if stage == preflight.PLANNING
                else {"passage_version", "verdicts"}
            )
        field = "slots" if stage == preflight.PLANNING else "verdicts"
        response = {"passage_version": packet["passage_version"], field: []}
        if stage == preflight.PLANNING:
            if output_mode == "strict_json_schema":
                slots_schema = schema["properties"]["slots"]
                assert slots_schema["required"] == ["q-a-1"]
                assert slots_schema["additionalProperties"] is False
                assert "slot" not in schema["$defs"]["SlotFeasibility"]["properties"]
            response.update(slots={"q-a-1": {
                "feasible": True, "evidence_sentence_ids": ["a1"], "rationale": "Explicit fact.",
            }}, reference_candidates=[], coherence_issue=None)
        metadata.update(request_attempted=True, http_attempts=1, http_status=200)
        return 200, json.dumps(
            {
                "model": config.model,
                "usage": {"prompt_tokens": 1, "completion_tokens": 1},
                "choices": [
                    {"finish_reason": "stop", "message": {"content": json.dumps(response)}}
                ],
            }
        ).encode()

    provider = bank.ConfiguredContent(exchange=exchange, replay=True)
    for stage, schema in (
        (preflight.PLANNING, preflight.FeasibilityResponse),
        (preflight.REVIEW, preflight.ReferenceReviewResponse),
    ):
        result, model, _ = provider.complete(
            schema,
            "generate",
            {
                "skill_version": "2.6.0",
                "segment": stage,
                "passage_version": "wire-fixture",
                "slot_requirements": [{"slot": "q-a-1", "family": "REFERENCE_IDENTIFICATION"}],
            },
            preflight.instruction(stage),
        )
        assert schema.model_validate(result).passage_version == "wire-fixture"
        assert model == "gpt-4.1-mini"
    assert seen == list(preflight.STAGES)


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
    guidance = preflight.Preparation(index, (), references).guidance([first.slot])
    assert [row["id"] for row in guidance["approved_references"]] == [first.id, alternative.id]
    assert (
        preflight.reference_prompt(index, first)
        == "In paragraph A, in sentence 2, what does “It” refer to?"
    )
