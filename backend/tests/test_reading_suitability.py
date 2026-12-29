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
    def __init__(self, mode, *, expire=None):
        super().__init__()
        self.mode = mode
        self.packets = []
        self.expire = expire

    def complete(self, schema, operation, data, system):
        stage = data.get("segment", operation)
        self.packets.append((stage, deepcopy(data)))
        value, model, usage = super().complete(schema, operation, data, system)
        first = self.calls.count("passage") == 1
        if stage == "passage" and self.mode == "preserve":
            if first:
                # The replacement restores the unedited fixture passage.
                self.original_source = deepcopy(self.fixture.source)
                value = deepcopy(value)
                paragraph = value["passages"][0]["paragraphs"][-1]
                paragraph["text"] = paragraph["text"].rstrip(".") + " in later discussions."
            else:
                self.fixture.source = self.original_source
                value["passages"][0]["paragraphs"] = self.original_source["passages"][0][
                    "paragraphs"
                ]
        if stage == "passage" and self.mode == "copy":
            passage, = value["passages"]
            if first:
                self.paragraphs = deepcopy(passage["paragraphs"])
            else:
                passage["paragraphs"] = self.paragraphs
        if stage == preflight.SUITABILITY:
            confirming = "confirmation_findings" in data
            if confirming:
                assert set(data["assessment_contract"]["competencies"]) == {"R02"}
                assert "genuinely exist" in system
            for row in value["competencies"]:
                if self.mode == "none" or (
                    row["competency"] == "R09" and (
                        self.mode == "persistent" or (first and self.mode in {"unsuitable", "copy"})
                    )
                ):
                    omit(row)
                if self.mode == "optional" and row["competency"] == "R06":
                    omit(row)
                if self.mode == "unavailable":
                    row["viable_families"] = [
                        family for family in row["viable_families"]
                        if family != "TRUE_FALSE_NOT_GIVEN"
                    ]
                if self.mode == "family_shortfall":
                    if "MULTIPLE_CHOICE" in row["viable_families"]:
                        row["viable_families"] = ["MULTIPLE_CHOICE"]
                    else:
                        omit(row)
                if first and row["competency"] in {"R03", "R08"} and self.mode in {
                    "borderline", "false_negative", "confirmed_absent", "invalid_confirmation",
                }:
                    row["viable_families"] = [
                        family for family in row["viable_families"]
                        if family not in {"SHORT_ANSWER", "SENTENCE_COMPLETION"}
                    ]
                if first and row["competency"] == "R02" and self.mode in {
                    "borderline", "false_negative", "confirmed_absent", "invalid_confirmation",
                }:
                    if not confirming:
                        row.update(suitability="moderate", worthwhile=False, viable_families=[])
                        if self.mode == "false_negative":
                            row["suitability"] = "unsuitable"
                    elif self.mode == "confirmed_absent":
                        omit(row)
                    elif self.mode == "invalid_confirmation":
                        row["sentence_ids"] = ["unknown"]
            if self.expire:
                self.expire()
        if stage == preflight.PLANNING:
            if "allocation_feedback" in data or self.mode == "none":
                value["opportunities"] = []
            elif self.mode == "persistent" or (
                first and self.mode in {"missed", "preserve", "copy"}
            ):
                value["opportunities"] = [
                    row for row in value["opportunities"] if row["competency"] != "R09"
                ]
        return value, model, usage


def test_generation_replans_and_replaces_the_passage(monkeypatch):
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "12")
    store, content = CampaignBank(), SuitabilityContent("missed")
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id and result.reasons == ("no_feasible_allocation",)
    assert content.calls.count("passage") == 2
    assert content.calls.count(preflight.PLANNING) == 3
    assert content.calls.count("questions") == content.calls.count("review") == 1

    first, revised = [packet for stage, packet in content.packets if stage == "passage"]
    plan = revised["passage_plan"]["competency_content_plan"]
    assert plan["minimum_distinct_competencies"] == 6
    assert len(plan["content_options"]) == 9
    assert "revision" not in first["passage_plan"]["competency_content_plan"]
    assert plan["revision"]["difficulty_shortfall"] == {"C2": 1}
    assert "R09" in plan["target_competencies"]
    assert plan["revision"]["distinct_competency_shortfall"] == 0
    assessments = [packet for stage, packet in content.packets if stage == preflight.SUITABILITY]
    assert len({packet["passage_version"] for packet in assessments}) == 2
    assert all(packet["assessment_contract"] == first["assessment_contract"]
               for packet in assessments)
    assert all(packet["blueprint_hash"] == first["blueprint_hash"] for _, packet in content.packets)
    rejected = next(row for row in store.rows.values() if row["status"] == "rejected")
    assert rejected["provenance"]["passage_disposition"]["action"] == "regenerate"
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
    assert result.reasons == ("no_feasible_allocation",) * 2
    assert content.calls.count("passage") == 2
    assert "questions" not in content.calls and "review" not in content.calls
    assert [row["provenance"]["passage_disposition"]["action"] for row in store.rows.values()] == [
        "regenerate", "reject",
    ]


def test_regeneration_rejects_repeated_prose_before_another_analysis(monkeypatch):
    monkeypatch.setenv("READING_CANDIDATE_ATTEMPTS", "2")
    monkeypatch.setenv("READING_QUESTION_ATTEMPTS", "1")
    store, content = CampaignBank(), SuitabilityContent("copy")
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id is None and not store.accepted
    assert result.reasons == ("no_feasible_allocation", "regenerated_passage_unchanged")
    assert content.calls == ["passage", *preflight.STAGES, "passage"]


def test_optional_unsuitable_competency_allows_discovery_and_review(monkeypatch):
    monkeypatch.setenv("READING_CANDIDATE_ATTEMPTS", "1")
    monkeypatch.setenv("READING_QUESTION_ATTEMPTS", "1")
    store, content = CampaignBank(), SuitabilityContent("optional")
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id and not result.reasons
    assert content.calls == ["passage", *preflight.STAGES, "questions", "review"]
    review = dict(content.packets)[preflight.REVIEW]
    assert all(row["competency"] != "R06" for row in review["opportunities"])


def test_unavailable_family_is_not_required_when_the_blueprint_can_be_met():
    store, content = CampaignBank(), SuitabilityContent("unavailable")
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id and not result.reasons
    assert content.calls == ["passage", *preflight.STAGES, "questions", "review"]
    discovery = dict(content.packets)[preflight.PLANNING]
    assert not any("TRUE_FALSE_NOT_GIVEN" in row["viable_families"]
                   for row in discovery["competency_suitability"])


def test_discovery_can_correct_an_inaccurate_suitability_family_shortfall(monkeypatch):
    monkeypatch.setenv("READING_CANDIDATE_ATTEMPTS", "1")
    store, content = CampaignBank(), SuitabilityContent("family_shortfall")
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id and not result.reasons
    assert content.calls == ["passage", *preflight.STAGES, "questions", "review"]
    limits = dict(content.packets)[preflight.PLANNING]["suitability_limits"]
    assert limits["family_shortfall"] > 0 and limits["insufficient_family_capacity"]


@pytest.mark.parametrize("mode", ("borderline", "false_negative", "confirmed_absent"))
def test_only_uncertain_competency_affecting_family_capacity_is_confirmed(mode):
    store, content = CampaignBank(), SuitabilityContent(mode)
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id and not result.reasons
    initial, confirmation = [
        packet for stage, packet in content.packets if stage == preflight.SUITABILITY
    ]
    assert initial["passage_version"] == confirmation["passage_version"]
    finding, = confirmation["confirmation_findings"]
    assert finding["competency"] == "R02" and not finding["worthwhile"]
    assert set(finding["sentence_ids"]) <= {row["id"] for row in confirmation["sentence_index"]}
    assert confirmation["assessment_contract"]["competencies"]["R02"] == (
        initial["assessment_contract"]["competencies"]["R02"]
    )
    assert content.calls == ["passage", preflight.SUITABILITY, *preflight.STAGES,
                             "questions", "review"]


@pytest.mark.parametrize(("setting", "value"), [
    ("READING_MAX_CALLS_PER_MODULE", "6"),
    ("READING_MAX_HTTP_ATTEMPTS", "6"),
    ("READING_QUESTION_ATTEMPTS", "1"),
])
def test_confirmation_respects_existing_budgets(monkeypatch, setting, value):
    monkeypatch.setenv(setting, value)
    store, content = CampaignBank(), SuitabilityContent("borderline")
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id and not result.reasons
    assert content.calls == ["passage", *preflight.STAGES, "questions", "review"]
    assert not any("confirmation_findings" in packet for _, packet in content.packets)


def test_confirmation_respects_module_deadline(monkeypatch):
    now = [0]
    monkeypatch.setattr(bank, "monotonic", lambda: now[0])
    monkeypatch.setenv("READING_MODULE_DEADLINE_SECONDS", "1")
    store = CampaignBank()
    content = SuitabilityContent("borderline", expire=lambda: now.__setitem__(0, 2))
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.reasons == ("module_deadline",)
    assert content.calls == ["passage", preflight.SUITABILITY]


def test_confirmation_requires_valid_evidence_and_does_not_retry(monkeypatch):
    monkeypatch.setenv("READING_CANDIDATE_ATTEMPTS", "1")
    store, content = CampaignBank(), SuitabilityContent("invalid_confirmation")
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.reasons == ("schema_validation",)
    assert content.calls == ["passage", preflight.SUITABILITY, preflight.SUITABILITY]


def test_regeneration_preserves_unchanged_approved_evidence_for_fresh_review(monkeypatch):
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "10")
    monkeypatch.setenv("READING_QUESTION_ATTEMPTS", "1")
    store, content = CampaignBank(), SuitabilityContent("preserve")
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id and result.reasons == ("no_feasible_allocation",)
    assert content.calls == ["passage", *preflight.STAGES, "passage", *preflight.STAGES,
                             "questions", "review"]
    first, revised = [packet for stage, packet in content.packets if stage == preflight.PLANNING]
    assert first["passage_version"] != revised["passage_version"]
    retained = {row["id"] for row in revised["retained_proposals"]}
    assert {"o-01", "o-02"} <= retained
    reviewed = dict(content.packets)[preflight.REVIEW]["opportunities"]
    assert retained <= {row["id"] for row in reviewed}
    plan = dict(content.packets)["passage"]["passage_plan"]["competency_content_plan"]
    assert retained <= {row["id"] for row in plan["revision"]["preserve_opportunities"]}
