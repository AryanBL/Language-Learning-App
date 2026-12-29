from collections import Counter
from copy import deepcopy
from uuid import UUID

import pytest
from test_reading_attempt_logging import Content
from test_reading_reviewer_refinement import RecordingBank

from app.assessment.reading import bank, policy_v6, preflight
from app.assessment.reading.allocation import (
    allocation_for,
    select_opportunities,
    validate_revision,
)
from app.assessment.reading.assembly import identifier, slot_table
from app.assessment.reading.fixtures import ReadingFixture
from app.assessment.reading.sentences import FrozenPassageIndex
from app.assessment.reading.text import ReadingError
from app.config import get_settings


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
    blind = preflight.blind_opportunities(index, candidates)
    verdicts = fixture.complete(
        "generate",
        {
            **index.packet(),
            "segment": preflight.REVIEW,
            "opportunities": blind,
        },
    )
    return candidates, rejected, blind, verdicts


@pytest.mark.parametrize("level", ("B2", "C1"))
def test_passage_driven_allocation_obeys_contract_and_omits_reference(level):
    ctx, metadata, fixture, index, raw = fixture_packet(level)
    reference = next(o for o in raw["opportunities"] if o["reference"])
    reference.update(ambiguity="Competing antecedents remain.")
    extra = deepcopy(raw["opportunities"][0])
    extra.update(
        id="o-12",
        competency="R03",
        difficulty=reference["difficulty"],
        families=["MULTIPLE_CHOICE"],
        answer_span=None,
        answer="A temporary account",
        concept_key="temporary-acct",
        concept="Meaning of register in context",
        probe="What sense of register is used in this context?",
    )
    template = next(o for o in raw["opportunities"] if o["families"] == ["VOCABULARY_IN_CONTEXT"])
    extra["distractors"] = deepcopy(template["distractors"])
    # The C1 layout already has two generic multiple-choice items. Reformat the
    # alternate as contextual vocabulary, which assesses the same competency.
    extra["families"].append("VOCABULARY_IN_CONTEXT")
    raw["opportunities"].append(extra)
    candidates, rejected, blind, verdicts = qualified(fixture, index, raw)
    assert not rejected
    verdict = next(v for v in verdicts["verdicts"] if v["id"] == reference["id"])
    verdict.update(alternatives=["another antecedent"])
    verdict = next(v for v in verdicts["verdicts"] if v["id"] == extra["id"])
    verdict["eligible_families"] = ["VOCABULARY_IN_CONTEXT"]
    approved, rejected = preflight.approve_opportunities(
        preflight.OpportunityReviewResponse.model_validate(verdicts),
        index,
        candidates,
    )
    assert "ambiguous_opportunity" in {d.code for d in rejected[reference["id"]]}
    selection = select_opportunities(ctx.blueprint, metadata, approved)
    allocation = allocation_for(metadata, selection)
    assert "REFERENCE_IDENTIFICATION" not in allocation.families
    assert Counter(allocation.families)["VOCABULARY_IN_CONTEXT"] == 2
    assert len({a.proposal.concept_key for a, _ in selection}) == 10
    assert Counter(allocation.difficulties) == policy_v6.QUOTAS[level]
    assert set(a.proposal.id for a, _ in selection) == set(
        a.proposal.id for a, _ in select_opportunities(ctx.blueprint, metadata, approved[::-1])
    )
    validate_revision(ctx.blueprint, [allocation])
    assert all(
        not {"answer", "distractors", "evidence_sentence_ids", "reasoning"} & row.keys()
        for row in blind
    )


def test_selection_prefers_the_reviewers_compatible_format():
    ctx, metadata, fixture, index, raw = fixture_packet()
    row = raw["opportunities"][0]
    row["families"].append("SENTENCE_COMPLETION")
    candidates, _, _, reviewed = qualified(fixture, index, raw)
    verdict = next(v for v in reviewed["verdicts"] if v["id"] == row["id"])
    verdict["eligible_families"] = ["SENTENCE_COMPLETION", "SHORT_ANSWER"]
    pool, _ = preflight.approve_opportunities(
        preflight.OpportunityReviewResponse.model_validate(reviewed), index, candidates,
    )
    selected = select_opportunities(ctx.blueprint, metadata, pool)
    assert next(f for a, f in selected if a.proposal.id == row["id"]) == "SENTENCE_COMPLETION"


def test_allocator_rejects_duplicate_concepts_and_preserves_groups():
    ctx, metadata, fixture, index, raw = fixture_packet()
    rows = raw["opportunities"]
    rows[1]["concept_key"] = rows[0]["concept_key"]
    candidates, rejected, _, verdicts = qualified(fixture, index, raw)
    assert not rejected
    approved, _ = preflight.approve_opportunities(
        preflight.OpportunityReviewResponse.model_validate(verdicts),
        index,
        candidates,
    )
    selected = select_opportunities(ctx.blueprint, metadata, approved)
    ids = {item.proposal.id for item, _ in selected}
    assert "o-11" in ids and len(ids & {"o-01", "o-02"}) == 1
    assert {"o-06", "o-07", "o-08"} <= ids
    with pytest.raises(ReadingError, match="no_feasible_allocation"):
        select_opportunities(ctx.blueprint, metadata, approved, excluded={"o-06"})


@pytest.mark.parametrize(
    ("field", "value", "code"),
    [
        ("plausible", False, "implausible_distractor"),
        ("difficulty_appropriate", False, "distractor_difficulty_mismatch"),
        ("ruled_out", False, "unruled_out_distractor"),
        ("defensible", True, "ambiguous_opportunity"),
        ("grammatical", False, "incompatible_antecedent"),
        ("semantic", False, "incompatible_antecedent"),
    ],
)
def test_review_rejects_specific_distractor(field, value, code):
    _, _, fixture, index, raw = fixture_packet()
    candidates, _, blind, verdicts = qualified(fixture, index, raw)
    proposal = next(q for q in candidates.values() if q.reference)
    verdict = next(q for q in verdicts["verdicts"] if q["id"] == proposal.id)
    option = next(row for row in verdict["options"] if not row["defensible"])
    option[field] = value
    approved, rejected = preflight.approve_opportunities(
        preflight.OpportunityReviewResponse.model_validate(verdicts),
        index,
        candidates,
    )
    assert proposal.id not in {row.proposal.id for row in approved}
    defect = next(d.record() for d in rejected[proposal.id] if d.code == code)
    assert defect["path"][-1] == option["option_id"]
    assert defect["observed"]["review_findings"]["options"]
    assert defect["observed"]["context"]
    row = next(q for q in blind if q["id"] == proposal.id)
    assert "<u>" in row["target"]["highlighted_sentence"]
    assert not {"correct_answer", "antecedent", "reasoning"} & row.keys()


@pytest.mark.parametrize(
    ("issue", "code"),
    [
        ("one_paragraph", "insufficient_distributed_evidence"),
        ("difficulty", "opportunity_difficulty_mismatch"),
        ("shortcut", "unnecessary_reasoning"),
        ("wrong_answer", "independent_opportunity_disagreement"),
    ],
)
def test_independent_synthesis_review_checks_reasoning_and_evidence(issue, code):
    _, _, fixture, index, raw = fixture_packet()
    candidates, _, _, verdicts = qualified(fixture, index, raw)
    item = next(q for q in candidates.values() if q.competency == "R09")
    row = next(q for q in verdicts["verdicts"] if q["id"] == item.id)
    if issue == "one_paragraph":
        row["evidence_sentence_ids"] = row["evidence_sentence_ids"][:1]
    elif issue == "difficulty":
        row["estimated_difficulty"] = "B2"
    elif issue == "shortcut":
        row["reasoning_necessary"] = False
    else:
        row["answer"] = next(o["option_id"] for o in row["options"] if not o["defensible"])
    _, rejected = preflight.approve_opportunities(
        preflight.OpportunityReviewResponse.model_validate(verdicts),
        index,
        candidates,
    )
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
            else:
                old += " Later accounts clarified how the earlier decisions were understood."
            self.calls.append(stage)
            return {"replacements": [{"ref": ref, "text": old}]}, "offline", {}
        value, model, usage = super().complete(schema, operation, data, system)
        if stage == "passage" and self.mode == "short":
            paragraph = value["passages"][0]["paragraphs"][-1]
            paragraph["text"] = " ".join(paragraph["text"].split()[:-15])
        if stage == preflight.PLANNING:
            if self.mode == "family_reassignment":
                next(o for o in value["opportunities"] if o["id"] == "o-11")["families"] = [
                    "SENTENCE_COMPLETION",
                ]
                self.fixture.opportunities["o-11"].families = ["SENTENCE_COMPLETION"]
            assert not {"slot_requirements", "slots"} & data.keys()
            if self.mode == "stale" and count == 2:
                value["passage_version"] = next(
                    packet["passage_version"]
                    for stage, packet in self.packets
                    if stage == preflight.PLANNING
                )
            if self.mode == "stale_ids" and count == 2:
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
            if count == 1 and self.mode in {
                "repair",
                "stale",
                "stale_ids",
                "budget",
                "short",
                "duplicate",
            }:
                synthesis = next(q["id"] for q in data["opportunities"] if q["competency"] == "R09")
                next(row for row in value["verdicts"] if row["id"] == synthesis)["supported"] = (
                    False
                )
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
    store, content = RecordingBank(), OpportunityContent(mode)
    result = bank.generate(store, "en", level, content, fixture=True)
    return result, store, content


@pytest.mark.parametrize("level", ("B2", "C1"))
@pytest.mark.parametrize("mode", ("clean", "repair"))
def test_generation_batches_complete_passage_and_freezes_the_plan(monkeypatch, level, mode):
    result, store, content = run(level, mode, monkeypatch)
    assert result.module_id, result.reasons
    extra = ["length_repair", *preflight.STAGES] if mode == "repair" else []
    assert content.calls == ["passage", *preflight.STAGES, *extra, "questions", "review"]
    (candidate,) = store.accepted
    assert 600 <= candidate["passages"][0]["word_count"] <= 750
    assert len(candidate["scoring_units"]) == 10
    assert candidate["passages"][0]["id"] == identifier(result.module_id, "passage", "passage-a")
    packets = dict(content.packets)
    complete = packets["questions"]
    index = FrozenPassageIndex.restore(complete["frozen_passages"][0], complete)
    assert set(index.sentences) == {
        sentence["id"] for sentence in packets[preflight.REVIEW]["sentence_index"]
    }
    assert len(packets["review"]["public"]["passages"][0]["paragraphs"]) == len(index.paragraphs)
    assert all(
        {"tested_concept", "required_reasoning", "correct_answer"} <= row.keys()
        for row in complete["question_blueprints"]
    )
    if mode == "repair":
        discovery = [p for stage, p in content.packets if stage == preflight.PLANNING]
        assert discovery[0]["passage_version"] != index.version
        for row in discovery[0]["sentence_index"]:
            assert (row["id"] in index.sentences) is (row["paragraph"] != "d")


@pytest.mark.parametrize(
    ("mode", "limit", "reason"),
    [
        ("short", 8, "passage_length"),
        ("duplicate", 8, "repeated_paragraph"),
        ("stale", 8, "passage_version_mismatch"),
        ("stale_ids", 8, "no_feasible_allocation"),
        ("budget", 5, "no_feasible_allocation"),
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
    result, store, content = run("B2", mode, monkeypatch)
    assert result.module_id, result.reasons
    assert content.calls == [
        "passage",
        *preflight.STAGES,
        "questions",
        "review",
        "refine",
        "review",
        "refine",
        "review",
    ]
    before, _, after = store.candidates
    assert before["public"]["passages"] == after["public"]["passages"]
    assert before["public"]["scoring_units"][1:] == after["public"]["scoring_units"][1:]
    assert before["private_answers"][1:] == after["private_answers"][1:]
    assert before["private_answers"][0]["answer"] != after["private_answers"][0]["answer"]
    if mode == "family_reassignment":
        assert after["public"]["scoring_units"][0]["family"] == "SENTENCE_COMPLETION"


def test_review_conflicts_and_incomplete_option_coverage_block_selection():
    ctx, metadata, fixture, index, raw = fixture_packet()
    candidates, _, _, verdicts = qualified(fixture, index, raw)
    verdicts["conflicts"].append(dict(
        left="o-01", right="o-02", reason="answer_leakage",
        explanation="The second probe gives away the first key.",
    ))
    qualified_review = preflight.OpportunityReviewResponse.model_validate(verdicts)
    pool, _ = preflight.approve_opportunities(qualified_review, index, candidates)
    selected = select_opportunities(ctx.blueprint, metadata, pool)
    assert len({a.proposal.id for a, _ in selected} & {"o-01", "o-02"}) == 1
    row = next(verdict for verdict in qualified_review.verdicts if verdict.id == "o-05")
    row.options.pop()
    pool, rejected = preflight.approve_opportunities(qualified_review, index, candidates)
    assert "opportunity_option_coverage" in {d.code for d in rejected["o-05"]}
    with pytest.raises(ReadingError, match="no_feasible_allocation"):
        select_opportunities(ctx.blueprint, metadata, pool)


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
def test_batched_opportunity_wire_schema_and_independent_model_route(stage):
    import json

    from pydantic import SecretStr
    from test_reading_260_reliability import _content, _reply

    ctx, _, fixture, index, raw = fixture_packet()
    _, _, blind, reviewed = qualified(fixture, index, raw)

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
            assert all(not {"answer", "distractors", "evidence_sentence_ids"} & row.keys()
                       for row in packet["opportunities"])
        else:
            assert config.model == "gpt-4.1-mini"
            assert set(schema["properties"]) == {"passage_version", "opportunities"}
        metadata.update(request_attempted=True, http_attempts=1, http_status=200)
        return 200, _reply(json.dumps(reviewed if stage == preflight.REVIEW else raw))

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
    schema = (
        preflight.OpportunityReviewResponse if stage == preflight.REVIEW
        else preflight.FeasibilityResponse
    )
    packet = {**bank._config(ctx), **index.packet(), "segment": stage}
    if stage == preflight.REVIEW:
        packet["opportunities"] = blind
    else:
        packet["assessment_contract"] = preflight.passage_requirements(ctx.blueprint, {})
    decoded, _, _ = provider.complete(schema, "generate", packet, preflight.instruction(stage))
    assert schema.model_validate(decoded).passage_version == index.version


def test_matching_package_replacement_keeps_the_shared_bank_and_other_assignments():
    ctx, metadata, fixture, index, raw = fixture_packet()
    group = [o for o in raw["opportunities"] if o["task_id"] == "g-a"]
    for row in group:
        raw["opportunities"].append({
            **row, "id": f"alt-{row['id']}", "task_id": "alt-endings",
            "concept_key": f"alt-{row['id']}", "concept": f"Alternative {row['concept']}",
        })
    candidates, _, _, verdicts = qualified(fixture, index, raw)
    for row in verdicts["verdicts"]:
        if row["id"].startswith("alt-"):
            row["quality"] = "adequate"
    pool, _ = preflight.approve_opportunities(
        preflight.OpportunityReviewResponse.model_validate(verdicts), index, candidates,
    )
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
    successor, plans, slots = bank._replacement_plan(ctx, preparation, [allocation], scope)
    validate_revision(ctx.blueprint, plans)
    assert slots[0]["groups"] == slot_table(ctx, [allocation])[0]["groups"]
    for previous, revised in zip(preparation.selected, successor.selected, strict=True):
        assert (previous != revised) is (previous[0] in scope)
