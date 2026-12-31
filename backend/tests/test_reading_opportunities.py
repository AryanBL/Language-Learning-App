from collections import Counter
from copy import deepcopy
from uuid import UUID

import pytest
from pydantic import ValidationError
from test_reading_attempt_logging import Content
from test_reading_reviewer_refinement import RecordingBank

from app.assessment.reading import bank, preflight
from app.assessment.reading.allocation import (
    allocation_for,
    select_opportunities,
    validate_revision,
)
from app.assessment.reading.assembly import identifier, slot_table
from app.assessment.reading.fixtures import ReadingFixture
from app.assessment.reading.sentences import FrozenPassageIndex
from app.assessment.reading.text import ReadingError
from app.assessment.text_ai.configuration import ProviderError
from app.config import get_settings


def ctx_hash(level):
    return bank.load_blueprint_contexts("en", level, "2.6.0")["generate"].blueprint_hash


def fixture_packet(level="B2"):
    ctx = bank.load_blueprint_contexts("en", level, "2.6.0")["generate"]
    metadata = bank.passage_plan(ctx.blueprint)
    data = {
        "slots": slot_table(ctx, [metadata]),
        "_candidate_id": str(UUID(int=175)),
        "skill_version": ctx.skill_version,
        "segment": "passage",
    }
    fixture = ReadingFixture()
    source = fixture.complete("generate", data)["passages"][0]
    index = FrozenPassageIndex.freeze(source)
    raw = fixture.complete("generate", {**index.packet(), "segment": preflight.PLANNING})
    return ctx, metadata, fixture, index, raw


def qualified(fixture, index, raw):
    value = preflight.FeasibilityResponse.model_validate(raw)
    ctx = bank.load_blueprint_contexts("en", fixture.plan["band"], "2.6.0")["generate"]
    candidates, rejected = preflight.qualified_proposals(value, index, ctx.blueprint.specs[0])
    fixture.opportunities = candidates
    blind = preflight.blind_opportunities(candidates)
    verdicts = fixture.complete(
        "generate", {**index.packet(), "segment": preflight.REVIEW, "opportunities": blind},
    )
    return candidates, rejected, blind, verdicts


def approve(ctx, index, candidates, verdicts):
    return preflight.approve_opportunities(
        preflight.OpportunityReviewResponse.model_validate(verdicts),
        index, candidates, spec=ctx.blueprint.specs[0],
    )


@pytest.mark.parametrize("level", ("B2", "C1"))
def test_passage_driven_allocation_obeys_contract_and_omits_reference(level):
    ctx, metadata, fixture, index, raw = fixture_packet(level)
    reference = next(o for o in raw["opportunities"] if o["family"] == "REFERENCE_IDENTIFICATION")
    extra = {**reference, "id": "o-12", "competency": "R03",
             "family": "VOCABULARY_IN_CONTEXT", "concept": "Meaning of register in context"}
    raw["opportunities"].append(extra)
    fixture.opportunity_answers[extra["id"]] = {"answer": "A temporary account", "reference": None}
    candidates, rejected, blind, verdicts = qualified(fixture, index, raw)
    assert not rejected
    verdict = next(v for v in verdicts["verdicts"] if v["id"] == reference["id"])
    verdict.update(quality="rejected", rejection_code="ambiguous_opportunity",
                   reason="Competing antecedents remain.")
    approved, rejected = approve(ctx, index, candidates, verdicts)
    defect, = rejected[reference["id"]]
    assert defect.code == "ambiguous_opportunity"
    assert defect.observed["reason"] == "Competing antecedents remain."
    selection = select_opportunities(ctx.blueprint, metadata, approved)
    allocation = allocation_for(metadata, selection)
    assert "REFERENCE_IDENTIFICATION" not in allocation.families
    assert Counter(allocation.families)["VOCABULARY_IN_CONTEXT"] == 2
    assert len({a.proposal.concept for a, _ in selection}) == 10
    assert ctx.blueprint.specs[0].accepts_difficulties(allocation.difficulties)
    assert set(a.proposal.id for a, _ in selection) == set(
        a.proposal.id for a, _ in select_opportunities(ctx.blueprint, metadata, approved[::-1])
    )
    validate_revision(ctx.blueprint, [allocation])
    assert all(
        {"concept", "reasoning", "evidence_sentence_ids"} <= row.keys()
        and not {"answer", "distractors", "probe", "feasibility"} & row.keys()
        for row in blind
    )


def test_discovery_inventory_is_compact_and_has_a_hard_cap():
    _, _, _, _, raw = fixture_packet()
    assert len(raw["opportunities"]) == 11
    first = raw["opportunities"][0]
    assert set(first) == {
        "id", "family", "competency", "difficulty", "concept", "reasoning",
        "evidence_sentence_ids", "explanation", "feasibility", "task_id",
    }
    with pytest.raises(ValidationError):
        preflight.FeasibilityResponse.model_validate({
            **raw, "opportunities": [{**first, "distractors": []}],
        })
    with pytest.raises(ValidationError):
        preflight.FeasibilityResponse.model_validate({
            **raw, "opportunities": [
                {**first, "id": f"extra-{i}"} for i in range(preflight.INITIAL_OPPORTUNITIES + 1)
            ],
        })


def test_allocator_rejects_duplicate_concepts_and_preserves_groups():
    ctx, metadata, fixture, index, raw = fixture_packet()
    rows = raw["opportunities"]
    rows[0]["concept"] = rows[1]["concept"]
    candidates, rejected, _, verdicts = qualified(fixture, index, raw)
    assert not rejected
    next(v for v in verdicts["verdicts"] if v["id"] == "o-01")["quality"] = "adequate"
    verdicts["conflicts"].append(dict(
        left="o-01", right="o-02", reason="duplicate_concept",
        explanation="Both prompts ask which register records the same opening time.",
    ))
    approved, rejected = approve(ctx, index, candidates, verdicts)
    assert not rejected
    selected = select_opportunities(ctx.blueprint, metadata, approved)
    ids = {item.proposal.id for item, _ in selected}
    assert "o-02" in ids
    assert "o-11" in ids and len(ids & {"o-01", "o-02"}) == 1
    assert {"o-06", "o-07", "o-08"} <= ids
    with pytest.raises(ReadingError, match="no_feasible_allocation"):
        select_opportunities(ctx.blueprint, metadata, approved, excluded={"o-06"})


@pytest.mark.parametrize(
    ("issue", "code"),
    [
        ("one_paragraph", "insufficient_distributed_evidence"),
        ("difficulty", "opportunity_difficulty_mismatch"),
        ("shortcut", "unnecessary_reasoning"),
        ("no_answer", "unsupported_opportunity"),
        ("no_alternatives", "infeasible_distractors"),
        ("wrong_family", "incompatible_task"),
    ],
)
def test_independent_feasibility_rejects_inadequate_synthesis(issue, code):
    ctx, _, fixture, index, raw = fixture_packet()
    candidates, _, _, verdicts = qualified(fixture, index, raw)
    item = next(q for q in candidates.values() if q.competency == "R09")
    row = next(q for q in verdicts["verdicts"] if q["id"] == item.id)
    if issue == "one_paragraph":
        row["evidence_sentence_ids"] = row["evidence_sentence_ids"][:1]
    elif issue == "difficulty":
        row["estimated_difficulty"] = "B2"
    elif issue in {"shortcut", "wrong_family"}:
        row.update(quality="rejected", rejection_code=code)
    elif issue == "no_answer":
        row["answer"] = None
    else:
        row["distractors_feasible"] = False
    _, rejected = approve(ctx, index, candidates, verdicts)
    assert code in {d.code for d in rejected[item.id]}


class OpportunityContent(Content):
    def __init__(self, mode):
        super().__init__()
        self.mode = mode
        self.packets = []
        self.original = None

    def complete(self, schema, operation, data, system):
        stage = data.get("segment", operation)
        self.packets.append((stage, deepcopy(data)))
        count = self.calls.count(stage) + 1
        if stage == preflight.PLANNING and self.mode in {"timeout", "truncated"}:
            if count == 1 or self.mode == "truncated":
                self.calls.append(stage)
                code = "timeout" if self.mode == "timeout" else "truncated_json"
                raise ProviderError(code, metadata={"finish_reason": "length"}
                                    if self.mode == "truncated" else {})
        if stage == "length_repair":
            plan = data["passage_repair"]
            assert plan["mode"] == "opportunity"
            (paragraph,) = plan["paragraphs"]
            ref = paragraph["ref"]
            old = next(
                p["text"] for p in data["previous_passages"][0]["paragraphs"] if p["ref"] == ref
            )
            if self.mode == "short":
                old = "The case changed."
            elif self.mode == "duplicate":
                old = data["previous_passages"][0]["paragraphs"][2]["text"]
            elif self.mode == "double-repair" and ref == "e":
                old += " The following record then put those events into a different context."
            else:
                old += " Later accounts clarified how the earlier decisions were understood."
            self.calls.append(stage)
            return {"replacements": [{"ref": ref, "text": old}]}, "offline", {}
        value, model, usage = super().complete(schema, operation, data, system)
        if stage == "passage" and self.mode == "short":
            for paragraph in value["passages"][0]["paragraphs"][-2:]:
                paragraph["text"] = " ".join(paragraph["text"].split()[:-58])
        if stage == preflight.PLANNING:
            if self.mode == "supplement":
                if count == 1:
                    self.missing = next(
                        o for o in value["opportunities"] if o["competency"] == "R09"
                    )
                    value["opportunities"].remove(self.missing)
                else:
                    original_id = self.missing["id"]
                    added = {**self.missing, "id": "extra-synthesis"}
                    value["opportunities"] = [added] if "allocation_feedback" in data else []
                    self.fixture.opportunities[added["id"]] = (
                        preflight.Opportunity.model_validate(added)
                    )
                    self.fixture.templates[added["id"]] = self.fixture.templates[original_id]
                    self.fixture.opportunity_answers[added["id"]] = (
                        self.fixture.opportunity_answers[original_id]
                    )
            if self.mode == "family_reassignment":
                next(o for o in value["opportunities"] if o["id"] == "o-11")[
                    "family"
                ] = "SENTENCE_COMPLETION"
                self.fixture.opportunities["o-11"].family = "SENTENCE_COMPLETION"
            assert not {"slot_requirements", "slots"} & data.keys()
            retrying_passage = count >= 2 and not (
                data.get("allocation_feedback") or data.get("revision_targets")
            )
            if self.mode == "stale" and retrying_passage:
                value["passage_version"] = next(
                    packet["passage_version"]
                    for stage, packet in self.packets
                    if stage == preflight.PLANNING
                )
            if self.mode == "stale_ids" and retrying_passage:
                value["opportunities"] = [
                    row for row in value["opportunities"]
                    if row["id"] not in {"o-03", "o-04", "o-11"}
                ]
                first = next(
                    packet for stage, packet in self.packets if stage == preflight.PLANNING
                )
                stale_id = next(
                    row["id"] for row in first["sentence_index"] if row["paragraph"] == "d"
                )
                for row in value["opportunities"]:
                    if row["competency"] == "R09":
                        row["evidence_sentence_ids"] = [stale_id]
        if stage == preflight.REVIEW:
            assert not {"frozen_passages", "private_answers", "question_blueprints"} & data.keys()
            if self.mode == "double-repair" and count in {1, 2}:
                for row in value["verdicts"]:
                    competency = self.fixture.opportunities[row["id"]].competency
                    if row["id"] in {"o-03", "o-04", "o-11"} or competency == "R09":
                        row.update(quality="rejected", rejection_code="unsupported_opportunity")
                value["passage_issue"] = "One comparison needs a clearer transition."
                value["passage_repairs"] = [
                    {"paragraph": "d" if count == 1 else "e", "objective": "Connect the cases."}
                ]
            if count == 1 and self.mode == "supplement":
                next(row for row in value["verdicts"] if row["id"] == "o-11").update(
                    quality="rejected", rejection_code="unsupported_opportunity",
                )
            if count == 1 and self.mode in {
                "repair",
                "stale",
                "stale_ids",
                "budget",
                "short",
                "duplicate",
            }:
                synthesis = next(q["id"] for q in data["opportunities"] if q["competency"] == "R09")
                for row in value["verdicts"]:
                    if row["id"] in {"o-03", "o-04", "o-11", synthesis}:
                        row.update(quality="rejected", rejection_code="unsupported_opportunity")
                value["passage_issue"] = "The comparison in paragraph D omits both cases."
                value["passage_repairs"] = [
                    {"paragraph": "d", "objective": "Connect the two cases."}
                ]
        if stage == "review":
            assert (
                not {"approved_references", "private_answers", "question_blueprints"} & data.keys()
            )
            assert all(
                not {"answer", "justification", "evidence"} & q.keys()
                for q in data["public"]["questions"]
            )
            if self.mode in {"replacement", "family_reassignment"}:
                if self.original is None:
                    self.original = deepcopy(data["public"])
                if count <= 2:
                    unit = value["units"][0]
                    unit.clear()
                    unit.update(
                        question="q-a-1",
                        family="UNSOLVED",
                        reason="ambiguous",
                        explanation="Two details could satisfy the stem.",
                    )
        if stage == "refine":
            defect = data["defects"][0]
            assert defect["question_id"] and defect["opportunity_id"] == "o-01"
            assert any(o["id"] == "o-11" for o in defect["alternative_opportunities"])
            replacement = value["questions"]["q-a-1"]
            replacement["prompt"] += f" Give the full detail on attempt {count}."
            assert ("replacement_opportunity_id" in defect) is (count == 2)
            self.fixture.draft.questions[0] = bank.scoped.GenerationResponse.model_validate(
                {
                    **self.fixture.draft.model_dump(),
                    "questions": [replacement, *self.fixture.draft.model_dump()["questions"][1:]],
                }
            ).questions[0]
        return value, model, usage


def run(level, mode, monkeypatch, *, limit=10):
    monkeypatch.setenv("READING_SIMILARITY_ENABLED", "false")
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", str(limit))
    get_settings.cache_clear()
    monkeypatch.setattr(bank, "_retry_delay", lambda *_args, **_kwargs: 0)
    store, content = RecordingBank(), OpportunityContent(mode)
    result = bank.generate(store, "en", level, content, fixture=True)
    return result, store, content


@pytest.mark.parametrize("level", ("B2", "C1"))
@pytest.mark.parametrize("mode", ("clean", "repair"))
def test_generation_batches_complete_passage_and_freezes_the_plan(monkeypatch, level, mode):
    result, store, content = run(level, mode, monkeypatch, limit=12 if mode == "repair" else 10)
    assert result.module_id, result.reasons
    extra = ["length_repair", *preflight.STAGES] if mode == "repair" else []
    assert content.calls == ["passage", *preflight.STAGES, *extra, "questions", "review"]
    (candidate,) = store.accepted
    assert 600 <= candidate["passages"][0]["word_count"] <= 950
    assert len(candidate["scoring_units"]) == 10
    assert candidate["passages"][0]["id"] == identifier(result.module_id, "passage", "passage-a")
    packets = dict(content.packets)
    complete = packets["questions"]
    index = FrozenPassageIndex.restore(complete["frozen_passages"][0], complete)
    assert set(index.sentences) == {
        sentence["id"] for sentence in packets[preflight.REVIEW]["sentence_index"]
    }
    assert len(packets["review"]["public"]["passages"][0]["paragraphs"]) == len(index.paragraphs)
    assert len(complete["question_blueprints"]) == 10
    assert all(
        {"tested_concept", "required_reasoning", "correct_answer", "distractor_difficulty"}
        <= row.keys() and "distractor_requirements" not in row
        for row in complete["question_blueprints"]
    )
    assert all(
        p["blueprint_hash"] == ctx_hash(level) and p["blueprint_version"] == "2.6.0"
        for _, p in content.packets
    )
    if mode == "repair":
        discovery = [p for stage, p in content.packets if stage == preflight.PLANNING]
        assert discovery[0]["passage_version"] != index.version
        for row in discovery[0]["sentence_index"]:
            assert (row["id"] in index.sentences) is (row["paragraph"] != "d")
        retained = {row["id"] for row in discovery[-1]["retained_proposals"]}
        assert {"o-01", "o-02"} <= retained
        assert retained <= {row["id"] for row in packets[preflight.REVIEW]["opportunities"]}


def test_consecutive_scoped_passage_repairs_requalify_instead_of_regenerating(monkeypatch):
    result, _, content = run("C1", "double-repair", monkeypatch, limit=14)
    assert result.module_id, result.reasons
    assert content.calls == [
        "passage", *preflight.STAGES, "length_repair", *preflight.STAGES,
        "length_repair", *preflight.STAGES, "questions", "review",
    ]
    reviewed = [packet for stage, packet in content.packets if stage == preflight.REVIEW]
    assert len({packet["passage_version"] for packet in reviewed}) == 3
    assert all(packet["opportunities"] for packet in reviewed)



def test_combined_discovery_fills_shortfall_without_rewriting_passage(monkeypatch):
    result, store, content = run("C1", "supplement", monkeypatch)
    assert result.module_id, result.reasons
    assert content.calls == [
        "passage", *preflight.STAGES, "rejection_adjudication",
        *preflight.OPPORTUNITY_STAGES, "questions", "review",
    ]
    first, second = [packet for stage, packet in content.packets if stage == preflight.PLANNING]
    assert first["passage_version"] == second["passage_version"]
    assert first["sentence_index"] == second["sentence_index"]
    assert second["candidate_limit"] == preflight.SUPPLEMENT_OPPORTUNITIES + 1
    assert second["revision_targets"][0]["opportunity_id"] == "o-11"
    feedback = second["allocation_feedback"]
    assert "R09" in feedback["candidate_competencies_for_added_coverage"]
    assert feedback["question_shortfall"] == 1
    assert feedback["difficulty_shortfall"] == {}
    assert feedback["approved"]
    assert [row["opportunity_id"] for row in feedback["rejected"]] == ["o-11"]
    selected = store.rows[result.module_id]["provenance"]["opportunity_plan"]["selected"]
    assert "extra-synthesis" in {row[1] for row in selected}


@pytest.mark.parametrize(("mode", "accepted", "code"), [
    ("timeout", True, "timeout"), ("truncated", False, "truncated_json"),
])
def test_discovery_distinguishes_transport_from_compact_response_retry(
    monkeypatch, mode, accepted, code,
):
    result, store, content = run("B2", mode, monkeypatch, limit=16)
    assert bool(result.module_id) is accepted
    assert content.calls.count("passage") == 1
    first, *retries = [p for stage, p in content.packets if stage == preflight.PLANNING]
    assert len(retries) == (1 if accepted else 2)
    for packet in retries:
        assert packet["candidate_limit"] == first["candidate_limit"]
        assert packet["sentence_index"] == first["sentence_index"]
        assert packet["_retry_kind"] == (
            "transport_retries" if accepted else "provider_response_retries"
        )
        assert packet.get("retry_mode") == (None if accepted else "compact")
    if accepted:
        call = next(c for c in store.rows[result.module_id]["provenance"]["calls"]
                    if c.get("outcome") == code)
        assert call["failure_stage"] == "provider_transport"
        assert call["request_bytes"] > 0 and not call["truncated"]
    else:
        assert result.reasons == (code,)
        assert "questions" not in content.calls


@pytest.mark.parametrize(("finish", "output", "code"), [
    ("length", '{"opportunities":[', "truncated_json"),
    ("stop", '{"opportunities":[', "truncated_json"),
    ("stop", '{"opportunities":broken}', "invalid_json"),
])
def test_discovery_wire_distinguishes_truncated_and_malformed_json(finish, output, code):
    from test_reading_260_reliability import _content, _reply

    ctx, _, _, index, _ = fixture_packet()

    async def exchange(config, body, metadata, max_bytes, deadline):
        metadata.update(request_attempted=True, http_attempts=1, http_status=200)
        return 200, _reply(output, reason=finish)

    provider = _content(exchange=exchange)
    packet = {**bank._config(ctx), **index.packet(), "segment": preflight.PLANNING}
    with pytest.raises(ProviderError, match=code):
        provider.complete(
            preflight.FeasibilityResponse, "generate", packet,
            preflight.instruction(preflight.PLANNING),
        )
    assert provider.metadata["request_bytes"] > len(output)
    assert provider.metadata["output_bytes"] == len(output)
    assert provider.metadata["finish_reason"] == finish


@pytest.mark.parametrize(
    ("mode", "limit", "reason"),
    [
        # Allow the repair but leave too few calls to regenerate a whole passage.
        ("short", 9, "passage_length"),
        ("duplicate", 9, "repeated_paragraph"),
        ("stale", 10, "passage_version_mismatch"),
        ("stale_ids", 10, "no_feasible_allocation"),
        ("budget", 6, "passage_coherence"),
    ],
)
def test_unrecoverable_passage_is_bounded(monkeypatch, mode, limit, reason):
    result, _, content = run("B2", mode, monkeypatch, limit=limit)
    assert not result.module_id and reason in result.reasons
    assert content.calls.count("length_repair") == (mode != "budget")
    assert not {"questions", "review"} & set(content.calls)
    assert len(content.calls) <= limit


@pytest.mark.parametrize("mode", ("replacement", "family_reassignment"))
def test_replacement_reuses_pool_and_preserves_other_items(monkeypatch, mode):
    answer_reviews = ["answer_semantics"] if mode == "family_reassignment" else []
    # Each refinement reserves its own answer review and blind re-solve, so the
    # second repair is admitted only when all three calls still fit.
    result, store, content = run("B2", mode, monkeypatch, limit=12 + len(answer_reviews))
    assert result.module_id, result.reasons
    assert content.calls == [
        "passage",
        *preflight.STAGES,
        "questions",
        "review",
        "refine",
        "review",
        "refine",
        *answer_reviews,
        "review",
    ]
    before, _, after = store.candidates
    assert before["public"]["passages"] == after["public"]["passages"]
    assert before["public"]["scoring_units"][1:] == after["public"]["scoring_units"][1:]
    assert before["private_answers"][1:] == after["private_answers"][1:]
    assert before["private_answers"][0]["answer"] != after["private_answers"][0]["answer"]
    if mode == "family_reassignment":
        assert after["public"]["scoring_units"][0]["family"] == "SENTENCE_COMPLETION"


@pytest.mark.parametrize("reason", ("answer_leakage", "overlapping_evidence"))
def test_review_conflicts_and_missing_verdicts_block_selection(reason):
    ctx, metadata, fixture, index, raw = fixture_packet()
    clue = fixture.opportunity_answers["o-01"]["answer"]
    raw["opportunities"][1]["concept"] += f". The opening time is {clue}."
    candidates, _, _, verdicts = qualified(fixture, index, raw)
    verdicts["conflicts"].append(dict(
        left="o-01", right="o-02", reason=reason,
        explanation="The second stem gives the opening time that the first asks learners to find.",
        support={"source": "o-02", "clue": clue, "target_text": candidates["o-01"].concept},
    ))
    pool, _ = approve(ctx, index, candidates, verdicts)
    selected = select_opportunities(ctx.blueprint, metadata, pool)
    assert "o-02" in {a.proposal.id for a, _ in selected}
    assert ("o-01" in {a.proposal.id for a, _ in selected}) == (reason == "overlapping_evidence")
    verdicts["verdicts"] = [row for row in verdicts["verdicts"] if row["id"] != "o-05"]
    approved, rejected = approve(ctx, index, candidates, verdicts)
    assert len(approved) == len(candidates) - 1
    assert rejected["o-05"][0].code == "missing_verdict"


def test_restored_review_binds_the_pool_to_the_frozen_passage(monkeypatch):
    result, store, _ = run("C1", "clean", monkeypatch)
    assert result.module_id
    candidate, = store.candidates
    frozen = store.rows[result.module_id]["provenance"]["review_input"]
    candidate = bank.Candidate.model_validate(candidate)
    assembly = bank._restore_assembly(candidate, frozen)
    assert len(assembly.preparation.selected) == 10
    incompatible = deepcopy(frozen)
    incompatible["preparation"].pop("opportunity_version")
    with pytest.raises(ReadingError, match="incompatible_opportunity_artifact"):
        bank._restore_assembly(candidate, incompatible)
    changed = deepcopy(frozen)
    changed["draft"]["passages"][0]["paragraphs"][0]["text"] += " A later revision."
    with pytest.raises(ValueError, match="passage_version_mismatch"):
        bank._restore_assembly(candidate, changed)


@pytest.mark.parametrize("stage", preflight.STAGES)
def test_preflight_wire_schema_and_independent_model_route(stage):
    import json

    from pydantic import SecretStr
    from test_reading_260_reliability import _content, _reply

    ctx, _, fixture, index, raw = fixture_packet()
    _, _, blind, reviewed = qualified(fixture, index, raw)
    contract = preflight.passage_requirements(ctx.blueprint, {})
    suitability = fixture.complete("generate", {
        **index.packet(), "segment": preflight.SUITABILITY, "assessment_contract": contract,
    })

    async def exchange(config, body, metadata, max_bytes, deadline):
        packet = json.loads(body["messages"][-1]["content"])
        schema = body["response_format"]["json_schema"]["schema"]
        assert len({row["paragraph"] for row in packet["sentence_index"]}) == len(index.paragraphs)
        assert not {"slots", "frozen_passages", "private_answers"} & packet.keys()
        if stage == preflight.REVIEW:
            assert config.model == "gpt-4.1"
            assert set(schema["properties"]) == {
                "passage_version", "verdicts", "conflicts", "passage_repairs", "passage_issue",
            }
            assert all(not {"answer", "distractors", "probe"} & row.keys()
                       for row in packet["opportunities"])
        elif stage == preflight.PLANNING:
            assert config.model == "gpt-4.1-mini"
            assert set(schema["properties"]) == {"passage_version", "opportunities"}
            assert "Return at most 12 opportunities" in body["messages"][0]["content"]
            assert all(family in packet["assessment_contract"]["family_answers"]
                       for family in ctx.blueprint.specs[0].allowed_families)
        else:
            assert config.model == "gpt-4.1-mini"
            assert set(schema["properties"]) == {"passage_version", "competencies"}
            assert packet["assessment_contract"] == contract
            assert body["max_completion_tokens"] == 16000
            fields = schema["$defs"]["CompetencySuitability"]["properties"]
            assert fields["sentence_ids"]["items"]["enum"] == list(index.sentences)
            assert not {"paragraph_refs", "worthwhile", "reading_scope"} & fields.keys()
        metadata.update(request_attempted=True, http_attempts=1, http_status=200)
        value = {preflight.SUITABILITY: suitability, preflight.PLANNING: raw,
                 preflight.REVIEW: reviewed}[stage]
        return 200, _reply(json.dumps(value))

    provider = _content(exchange=exchange)
    provider.settings = provider.settings.model_copy(update={
        "openai_api_key": SecretStr("mock-wire-test"),
        "reading_generation_provider": "openai",
        "reading_generation_output_mode": "strict_json_schema",
        "reading_questions_model": "gpt-4.1-mini",
        "reading_review_provider": "openai",
        "reading_review_model": "gpt-4.1",
        "reading_review_output_mode": "strict_json_schema",
    })
    schema = {
        preflight.SUITABILITY: preflight.SuitabilityResponse,
        preflight.PLANNING: preflight.FeasibilityResponse,
        preflight.REVIEW: preflight.OpportunityReviewResponse,
    }[stage]
    packet = {**bank._config(ctx), **index.packet(), "segment": stage,
              "assessment_contract": contract}
    if stage == preflight.REVIEW:
        packet["opportunities"] = blind
    if stage == preflight.PLANNING:
        packet["candidate_limit"] = 12
    if stage == preflight.SUITABILITY:
        packet["target_competencies"] = sorted(contract["competencies"])
    decoded, _, _ = provider.complete(schema, "generate", packet, preflight.instruction(stage))
    assert schema.model_validate(decoded).passage_version == index.version


def test_matching_package_replacement_keeps_the_shared_bank_and_other_assignments():
    ctx, metadata, fixture, index, raw = fixture_packet()
    group = [o for o in raw["opportunities"] if o["task_id"] == "g-a"]
    for row in group:
        raw["opportunities"].append({
            **row, "id": f"alt-{row['id']}", "task_id": "alt-endings",
            "concept": f"Alternative {row['concept']}",
        })
        fixture.opportunity_answers[f"alt-{row['id']}"] = fixture.opportunity_answers[row["id"]]
    candidates, _, _, verdicts = qualified(fixture, index, raw)
    for row in verdicts["verdicts"]:
        if row["id"].startswith("alt-"):
            row["quality"] = "adequate"
    pool, _ = approve(ctx, index, candidates, verdicts)
    initial = tuple(sorted(select_opportunities(ctx.blueprint, metadata, pool),
                           key=lambda record: record[0].proposal.id))
    allocation = allocation_for(metadata, initial)
    preparation = preflight.Preparation(index, pool, tuple(
        (f"q-a-{i}", item.proposal.id, family)
        for i, (item, family) in enumerate(initial, 1)
    ))
    scope = {
        slot for slot, _, family in preparation.selected if family == "MATCHING_SENTENCE_ENDINGS"
    }
    assert bank._replacement_plan(ctx, preparation, [allocation], {min(scope)}) is None
    successor, plans, slots = bank._replacement_plan(
        ctx, preparation, [allocation], scope, previous=fixture.source,
    )
    validate_revision(ctx.blueprint, plans)
    assert slots[0]["groups"] == slot_table(ctx, [allocation])[0]["groups"]
    for previous, revised in zip(preparation.selected, successor.selected, strict=True):
        assert (previous != revised) is (previous[0] in scope)


def test_both_opportunity_operations_keep_every_sentence_of_950_word_passage():
    ctx, metadata, fixture, _, _ = fixture_packet("C1")
    passage = deepcopy(fixture.source["passages"][0])
    del passage["groups"]
    count = sum(bank.word_count(p["text"]) for p in passage["paragraphs"])
    additions = [f"record-{i}" for i in range(950 - count)]
    passage["paragraphs"][-1]["text"] += " " + " ".join(additions) + "."
    index = FrozenPassageIndex.freeze(passage)
    packets = {}

    def request(schema, stage, packet, attempts, reserve, *, validate=None):
        remaining[stage] -= 1
        packets[stage] = packet
        response = fixture.complete("generate", {**packet, "segment": stage})
        parsed = bank._validate_response(schema, response)
        return validate(parsed, packet) if validate else parsed

    remaining = dict.fromkeys(preflight.STAGES, 2)
    preparation, allocation, authoring_reserve = bank._prepare_passage(
        request, {**index.packet(), "assessment_contract": preflight.passage_requirements(
            ctx.blueprint, {},
        ), "frozen_passages": [passage]}, index, ctx.blueprint, metadata,
        remaining, lambda _: True, lambda: None,
    )
    for packet in packets.values():
        assert sum(bank.word_count(row["text"]) for row in packet["sentence_index"]) == 950
        assert packet["sentence_index"][-1]["text"].endswith(additions[-1] + ".")
        assert [row["id"] for row in packet["sentence_index"]] == list(index.sentences)
    assert preparation.index == index
    assert authoring_reserve == 1
    validate_revision(ctx.blueprint, [allocation])
