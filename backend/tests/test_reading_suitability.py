from collections import Counter
from copy import deepcopy

import pytest
from test_reading_attempt_logging import Content
from test_reading_campaign_isolation import CampaignBank
from test_reading_opportunities import fixture_packet

from app.assessment.reading import bank, policy_v6, preflight
from app.assessment.reading.allocation import validate_revision


def suitability(fixture, index, contract):
    return fixture.complete("generate", {
        **index.packet(), "segment": preflight.SUITABILITY, "assessment_contract": contract,
    })


def omit(row):
    row.update(suitability="unsuitable", worthwhile=False, viable_families=[],
               paragraph_refs=[], sentence_ids=[], potential_concepts=[],
               justification="The text lacks the evidence needed for this operation.")


@pytest.mark.parametrize("level", ("B2", "C1"))
def test_suitability_validates_all_competencies_and_frozen_evidence(level):
    ctx, _, fixture, index, _ = fixture_packet(level)
    contract = preflight.passage_requirements(ctx.blueprint, {})
    raw = suitability(fixture, index, contract)
    response = preflight.SuitabilityResponse.model_validate(raw)
    result = preflight.validate_suitability(response, index, contract)
    assert set(preflight.viable_pairs(result)) == set(ctx.blueprint.specs[0].allowed_competencies)
    assert not any(preflight.suitability_limits(contract, preflight.viable_pairs(result)).values())
    assert all(row.worthwhile and row.suitability == "strong" for row in result.competencies)

    for bad_response, code in (
        ({**raw, "passage_version": "0" * 64}, "passage_version_mismatch"),
        ({**raw, "competencies": raw["competencies"][:-1]}, "schema_validation"),
        ({**raw, "competencies": [raw["competencies"][0], *raw["competencies"][:-1]]},
         "schema_validation"),
        ({**raw, "competencies": [
            {**raw["competencies"][0], "sentence_ids": ["unknown"]}, *raw["competencies"][1:],
        ]}, "schema_validation"),
    ):
        with pytest.raises(bank.DraftFailure, match=code):
            preflight.validate_suitability(
                preflight.SuitabilityResponse.model_validate(bad_response), index, contract,
            )


def test_partial_suitability_filters_families_without_capping_each_competency():
    ctx, _, fixture, index, raw = fixture_packet()
    contract = preflight.passage_requirements(ctx.blueprint, {})
    analysis = suitability(fixture, index, contract)
    for row in analysis["competencies"]:
        if row["competency"] == "R06":
            omit(row)
        if row["competency"] == "R02":
            row.update(suitability="moderate", viable_families=["SHORT_ANSWER"])
    result = preflight.validate_suitability(
        preflight.SuitabilityResponse.model_validate(analysis), index, contract,
    )
    viable = preflight.viable_pairs(result)
    assert "R06" not in viable
    assert not any(preflight.suitability_limits(contract, viable).values())
    raw["opportunities"].append({
        **raw["opportunities"][0], "id": "sentence-test", "family": "SENTENCE_COMPLETION",
        "concept": "A different opening detail for sentence completion",
    })
    proposals, rejected = preflight.qualified_proposals(
        preflight.FeasibilityResponse.model_validate(raw), index, ctx.blueprint.specs[0],
        viable=viable,
    )
    assert {defects[0].code for defects in rejected.values()} == {"unsuitable_opportunity"}
    assert "sentence-test" in rejected
    assert all(row.family != "REFERENCE_IDENTIFICATION" for row in proposals.values())
    assert sum(row.competency == "R02" and row.family == "SHORT_ANSWER"
               for row in proposals.values()) == 3


class SuitabilityContent(Content):
    def __init__(self, mode):
        super().__init__()
        self.mode = mode
        self.packets = []

    def complete(self, schema, operation, data, system):
        stage = data.get("segment", operation)
        self.packets.append((stage, deepcopy(data)))
        value, model, usage = super().complete(schema, operation, data, system)
        first = self.calls.count("passage") == 1
        if stage == "passage" and self.mode == "copy":
            passage, = value["passages"]
            if first:
                self.paragraphs = deepcopy(passage["paragraphs"])
            else:
                passage["paragraphs"] = self.paragraphs
        if stage == preflight.SUITABILITY and self.mode != "missed":
            for row in value["competencies"]:
                if self.mode == "none" or (
                    row["competency"] == "R09" and (first or self.mode == "persistent")
                ):
                    omit(row)
        if stage == preflight.PLANNING and first and self.mode == "missed":
            value["opportunities"] = [
                row for row in value["opportunities"] if row["competency"] != "R09"
            ]
        return value, model, usage


@pytest.mark.parametrize(("mode", "limit", "reason"), [
    ("unsuitable", 10, "insufficient_passage_potential"),
    ("missed", 12, "no_feasible_allocation"),
])
def test_generation_replans_and_replaces_the_passage(monkeypatch, mode, limit, reason):
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", str(limit))
    store, content = CampaignBank(), SuitabilityContent(mode)
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id and result.reasons == (reason,)
    assert content.calls.count("passage") == 2
    assert content.calls.count("questions") == content.calls.count("review") == 1
    assert content.calls.count(preflight.PLANNING) == (3 if mode == "missed" else 2)

    first, revised = [packet for stage, packet in content.packets if stage == "passage"]
    plan = revised["passage_plan"]["competency_content_plan"]
    assert {"R02", "R03", "R04", "R05", "R07", "R08", "R09"} <= plan["content_options"].keys()
    assert "revision" not in first["passage_plan"]["competency_content_plan"]
    assert ["R09"] in plan["revision"]["uncovered_competency_groups"]
    assert (["R09"] in plan["revision"]["unsupported_competency_groups"]) == (mode == "unsuitable")
    assessments = [packet for stage, packet in content.packets if stage == preflight.SUITABILITY]
    assert len({packet["passage_version"] for packet in assessments}) == 2
    assert all(packet["assessment_contract"] == first["assessment_contract"]
               for packet in assessments)
    assert all(packet["blueprint_hash"] == first["blueprint_hash"] for _, packet in content.packets)
    assert set(assessments[0]["sentence_index"][0]) == {"id", "paragraph", "text"}

    rejected = next(row for row in store.rows.values() if row["status"] == "rejected")
    assert rejected["provenance"]["passage_disposition"]["action"] == "regenerate"
    assert rejected["provenance"]["passage_disposition"]["reason"] == {
        key: value for key, value in plan["revision"].items() if key != "source_passage_version"
    }
    frozen = store.rows[result.module_id]["provenance"]["review_input"]
    ctx = bank.load_blueprint_contexts("en", "C1", "2.6.0")["generate"]
    allocation = bank.Allocation.model_validate(frozen["allocations"][0])
    validate_revision(ctx.blueprint, [allocation])
    assert Counter(allocation.difficulties) == policy_v6.QUOTAS["C1"]


@pytest.mark.parametrize("mode", ("persistent", "none"))
def test_unsuitable_passages_exhaust_only_the_candidate_bound(monkeypatch, mode):
    monkeypatch.setenv("READING_CANDIDATE_ATTEMPTS", "2")
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "16")
    store, content = CampaignBank(), SuitabilityContent(mode)
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id is None and not store.accepted
    assert result.reasons == ("insufficient_passage_potential",) * 2
    expected = preflight.STAGES if mode == "persistent" else (preflight.SUITABILITY,)
    assert content.calls == ["passage", *expected] * 2
    assert [row["provenance"]["passage_disposition"]["action"] for row in store.rows.values()] == [
        "regenerate", "reject",
    ]


def test_regeneration_rejects_repeated_prose_before_another_analysis(monkeypatch):
    monkeypatch.setenv("READING_CANDIDATE_ATTEMPTS", "2")
    store, content = CampaignBank(), SuitabilityContent("copy")
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id is None and not store.accepted
    assert result.reasons == ("insufficient_passage_potential", "regenerated_passage_unchanged")
    assert content.calls == ["passage", *preflight.STAGES, "passage"]
