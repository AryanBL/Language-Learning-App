import json
from collections import Counter
from copy import deepcopy
from pathlib import Path

import pytest
from test_reading_attempt_logging import Content, journal_events, read_journal, root
from test_reading_campaign_isolation import CampaignBank
from test_reading_opportunities import fixture_packet

from app.assessment.reading import bank, preflight
from app.assessment.reading.allocation import validate_revision
from app.assessment.reading.sentences import FrozenPassageIndex
from app.assessment.text_ai.configuration import ProviderError


def suitability(fixture, index, contract):
    return fixture.complete("generate", {
        **index.packet(), "segment": preflight.SUITABILITY, "assessment_contract": contract,
    })


def omit(row):
    row.update(suitability="unsuitable", viable_families=[], sentence_ids=[],
               potential_concepts=[], justification="The text lacks the evidence needed.")


def records(raw, index, contract):
    response = bank._validate_response(preflight.SuitabilityResponse, raw)
    return preflight.suitability_records(response, index, contract, set(contract["competencies"]))


@pytest.mark.parametrize(("band", "attempt"), [("B2", 0), ("B2", 1), ("C1", 0), ("C1", 1)])
def test_exact_gapgpt_suitability_failures_reach_discovery(band, attempt):
    # Decoded responses copied verbatim from the four manifest-verified event files.
    replay = json.loads(Path(__file__).with_name("fixtures").joinpath(
        "reading_suitability_failure_replay.json",
    ).read_text())[band]
    ctx, metadata, _, _, _ = fixture_packet(band)
    index = FrozenPassageIndex.freeze(replay["passage"])
    raw = replay["responses"][attempt]
    contract = preflight.passage_requirements(ctx.blueprint, {})
    valid, defects, corrections = records(raw, index, contract)
    assert not defects
    assert valid.keys() == contract["competencies"].keys()
    assert any(row["code"] == "derived_field_removed" for row in corrections)
    if band == "C1":
        assert (len(valid["R08"].potential_concepts) == 7 if attempt
                else len(valid["R08"].sentence_ids) == 13)
    else:
        detail = next(row for row in raw["competencies"] if row["competency"] == "R02")
        assert "h" in detail["paragraph_refs"]
        assert "h" not in {index.sentences[ref].paragraph for ref in valid["R02"].sentence_ids}

    class ReachedDiscovery(Exception):
        pass

    def request(schema, stage, data, *args, **kwargs):
        if stage == preflight.PLANNING:
            assert all(row["suitability"] != "unknown" for row in data["competency_suitability"])
            for row in data["competency_suitability"]:
                assert set(row["evidence_paragraph_refs"]) == {
                    index.sentences[ref].paragraph for ref in row["sentence_ids"]
                }
            raise ReachedDiscovery
        assert stage == preflight.SUITABILITY
        return bank._validate_response(schema, raw)

    with pytest.raises(ReachedDiscovery):
        bank._prepare_passage(
            request, {**index.packet(), "assessment_contract": contract,
                      "frozen_passages": [replay["passage"]]},
            index, ctx.blueprint, metadata, dict.fromkeys(preflight.STAGES, 3),
            lambda _: True, lambda: None,
        )


def test_deterministic_normalization_and_passage_wide_evidence():
    ctx, _, fixture, index, _ = fixture_packet()
    contract = preflight.passage_requirements(ctx.blueprint, {})
    raw = suitability(fixture, index, contract)
    row = raw["competencies"][0]
    row.update(sentence_ids=[*index.sentences, next(iter(index.sentences))],
               paragraph_refs=["H", "H"], worthwhile=False, justification="j" * 1200,
               potential_concepts=[str(i) + "x" * (800 - len(str(i))) for i in range(20)])
    row["potential_concepts"].append(row["potential_concepts"][0])
    raw["competencies"].append(deepcopy(row))
    valid, defects, corrections = records(raw, index, contract)
    assert not defects
    assert valid[row["competency"]].sentence_ids == list(index.sentences)
    assert {fix["code"] for fix in corrections} == {
        "derived_field_removed", "duplicates_removed", "identical_records_merged",
    }


def test_invalid_records_are_isolated_and_precisely_reported():
    ctx, _, fixture, index, _ = fixture_packet()
    contract = preflight.passage_requirements(ctx.blueprint, {})
    raw = suitability(fixture, index, contract)
    missing, malformed, evidence, duplicate, inconsistent, *retained = raw["competencies"]
    malformed["potential_concepts"] = ["x" * 801]
    evidence["sentence_ids"] = ["unknown"]
    inconsistent["suitability"] = "unsuitable"
    raw["competencies"] = [malformed, evidence, duplicate, inconsistent, *retained,
                           {**duplicate, "justification": "Conflicting assessment."}, 13]
    valid, defects, _ = records(raw, index, contract)
    assert set(valid) == {row["competency"] for row in retained}
    entries = {item.entity: item for item in defects}
    assert entries[missing["competency"]].code == "missing_suitability_competency"
    assert entries[malformed["competency"]].path == ("competencies", 0, "potential_concepts", 0)
    issue = entries[evidence["competency"]]
    assert issue.code == "invalid_suitability_evidence"
    assert issue.observed["rejected"] == evidence
    assert issue.observed["actual"] == ["unknown"]
    assert issue.available_identifiers == tuple(index.sentences)
    assert entries[duplicate["competency"]].code == "conflicting_suitability_records"
    assert entries[inconsistent["competency"]].code == "inconsistent_suitability"
    assert entries[None].code == "unexpected_suitability_competency"


class RecoveryContent(Content):
    def __init__(self, mode):
        super().__init__()
        self.mode = mode
        self.packets = []
        self.original = None

    def complete(self, schema, operation, data, system):
        stage = data.get("segment", operation)
        self.packets.append((stage, deepcopy(data)))
        value, model, usage = super().complete(schema, operation, data, system)
        if stage != preflight.SUITABILITY:
            return value, model, usage
        if self.mode == "transport" and self.calls.count(stage) == 1:
            raise ProviderError("connection")
        if self.mode == "malformed":
            return {"competencies": "not a list"}, model, usage
        if self.mode == "wrong_passage":
            value["passage_version"] = "0" * 64
        if self.mode in {"repair", "exhaust"}:
            if self.calls.count(stage) == 1:
                self.original = deepcopy(value)
                value["competencies"] = [row for row in value["competencies"]
                                         if row["competency"] != "R09"]
            for row in value["competencies"]:
                if row["competency"] == "R02" and (
                    self.calls.count(stage) == 1 or self.mode == "exhaust"
                ):
                    row["sentence_ids"] = ["invalid"]
        if self.mode == "unsuitable":
            for row in value["competencies"]:
                omit(row)
        return value, model, usage


@pytest.mark.parametrize(("mode", "attempts", "unknown"), [
    ("repair", 2, set()), ("exhaust", 3, {"R02"}), ("malformed", 3, set(preflight.OPPORTUNITIES)),
    ("wrong_passage", 3, set(preflight.OPPORTUNITIES)), ("unsuitable", 1, set()),
    ("transport", 2, set()),
])
def test_suitability_recovery_preserves_findings_and_never_gates_discovery(
    monkeypatch, mode, attempts, unknown,
):
    monkeypatch.setattr(bank, "sleep", lambda _: None)
    store, content = CampaignBank(), RecoveryContent(mode)
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id and not result.reasons
    requests = [packet for stage, packet in content.packets if stage == preflight.SUITABILITY]
    assert len(requests) == attempts
    discoveries = [packet for stage, packet in content.packets if stage == preflight.PLANNING]
    discovery, = discoveries
    findings = {row["competency"]: row for row in discovery["competency_suitability"]}
    assert {id_ for id_, row in findings.items() if row["suitability"] == "unknown"} == unknown
    assert findings.keys() == discovery["assessment_contract"]["competencies"].keys()
    assert all(row["compatible_families"] for row in findings.values())
    if mode in {"repair", "exhaust"}:
        repaired = requests[1]
        assert repaired["target_competencies"] == ["R02", "R09"]
        assert {row["competency"] for row in repaired["retained_records"]} == (
            findings.keys() - {"R02", "R09"}
        )
        invalid = next(item for item in repaired["defects"] if item["competency"] == "R02")
        assert invalid["code"] == "invalid_suitability_evidence"
        assert invalid["original"]["sentence_ids"] == ["invalid"]
        assert invalid["path"][-1] == "sentence_ids"
        assert invalid["available_identifiers"] == [s["id"] for s in repaired["sentence_index"]]
        for original in content.original["competencies"]:
            if original["competency"] not in unknown:
                assert original.items() <= findings[original["competency"]].items()


@pytest.mark.parametrize(("setting", "limit", "attempts"), [
    ("READING_MAX_CALLS_PER_MODULE", "5", 0),
    ("READING_MAX_HTTP_ATTEMPTS", "6", 1),
    ("READING_SUITABILITY_ATTEMPTS", "1", 1),
])
def test_suitability_preserves_downstream_capacity(monkeypatch, setting, limit, attempts):
    monkeypatch.setenv(setting, limit)
    content = RecoveryContent("exhaust")
    result = bank.generate(CampaignBank(), "en", "C1", content, fixture=True)
    assert result.module_id
    assert content.calls.count(preflight.SUITABILITY) == attempts
    assert content.calls[-4:] == [*preflight.OPPORTUNITY_STAGES, "questions", "review"]


def test_suitability_journal_preserves_original_and_logs_targeted_repair():
    content = RecoveryContent("repair")
    assert bank.generate(CampaignBank(), "en", "C1", content, fixture=True).module_id
    ((path, _),) = read_journal(root())
    events = [event for event in journal_events(path) if event["stage"] == preflight.SUITABILITY]
    original = next(row["data"] for row in events if row["event"] == "decoded-response")
    assert any(row["sentence_ids"] == ["invalid"] for row in original["competencies"])
    validation = next(row for row in events if row["event"] == "suitability-record-validation")
    assert validation["data"]["unknown"] == ["R02", "R09"]
    assert len(validation["data"]["retained"]) == 7
    assert validation["timestamp_local"] and validation["utc_offset"]
    repair = next(row for row in events if row["event"] == "suitability-repair-requested")
    assert repair["data"]["target_competencies"] == ["R02", "R09"]


def test_all_six_stages_have_independent_attempts_and_actionable_feedback(monkeypatch):
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "12")
    monkeypatch.setenv("READING_CANDIDATE_ATTEMPTS", "1")
    requests = {}
    original = {}

    class CorrectingContent(Content):
        def complete(self, schema, operation, data, system):
            stage = data.get("segment", operation)
            requests.setdefault(stage, []).append(deepcopy(data))
            value, model, usage = super().complete(schema, operation, data, system)
            if self.calls.count(stage) == 1:
                if stage == "passage":
                    value["passages"][0]["title"] = 42
                elif stage == preflight.SUITABILITY:
                    value["competencies"][0]["justification"] = "x" * 1201
                elif stage == preflight.PLANNING:
                    value["opportunities"] = "invalid"
                elif stage == preflight.REVIEW:
                    value["verdicts"][0]["reason"] = "x" * 801
                elif stage == "questions":
                    value["questions"][0]["prompt"] = 42
                else:
                    value["units"][0]["answer"] = {"invalid": 42}
                original[stage] = deepcopy(value)
            return value, model, usage

    content = CorrectingContent()
    result = bank.generate(CampaignBank(), "en", "B2", content, fixture=True)
    assert result.module_id, result.reasons
    assert Counter(content.calls) == dict.fromkeys(("passage", *preflight.STAGES,
                                                  "questions", "review"), 2)
    for stage, packets in requests.items():
        retry = packets[1]
        issues = retry.get("verdict_corrections", retry.get("defects"))
        assert issues
        issue = issues[0]
        assert issue["code"] and issue["path"] and issue["expected"]
        assert issue["original"] is not None
        if stage != "passage":
            assert issue["available_identifiers"] and issue["passage_context"]
    question_issues = requests["questions"][1]["defects"]
    issue = next(row for row in question_issues if row["path"][-1] == "prompt")
    assert issue["original"] == original["questions"]["questions"][0]
    assert issue["actual"] == 42 and issue["competency"] == "R02"
    assert len(issue["retained_records"]) == 9


def test_suitability_deadline_still_prevents_dispatch(monkeypatch):
    now = [0]
    monkeypatch.setattr(bank, "monotonic", lambda: now[0])
    monkeypatch.setenv("READING_MODULE_DEADLINE_SECONDS", "1")

    def expire(stage, value):
        if stage == preflight.SUITABILITY:
            now[0] = 2
        return value

    content = Content(expire)
    result = bank.generate(CampaignBank(), "en", "C1", content, fixture=True)
    assert result.reasons == ("module_deadline",)
    assert content.calls == ["passage", preflight.SUITABILITY]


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
            for row in value["competencies"]:
                if self.mode == "none" or (row["competency"] == "R09" and self.mode in {
                    "persistent", "unsuitable",
                }):
                    omit(row)
            if self.expire:
                self.expire()
        if stage == preflight.PLANNING:
            if "allocation_feedback" in data or self.mode == "none":
                value["opportunities"] = []
            elif self.mode == "persistent" or (
                first and self.mode in {"missed", "preserve", "copy"}
            ):
                value["opportunities"] = [
                    row for row in value["opportunities"]
                    if row["competency"] != "R09" and row["id"] not in {"o-03", "o-04", "o-11"}
                ]
        if stage == preflight.REVIEW and self.mode in {"missed", "preserve", "copy"}:
            if self.calls.count(stage) == 1:
                value["passage_issue"] = "The account omits the second case needed for comparison."
        return value, model, usage


def test_generation_replans_and_replaces_the_passage(monkeypatch):
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "12")
    store, content = CampaignBank(), SuitabilityContent("missed")
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id and result.reasons == ("passage_coherence",)
    assert content.calls.count("passage") == 2
    assert content.calls.count(preflight.PLANNING) == 2
    assert content.calls.count("questions") == content.calls.count("review") == 1

    first, revised = [packet for stage, packet in content.packets if stage == "passage"]
    plan = revised["passage_plan"]["competency_content_plan"]
    assert plan["minimum_distinct_competencies"] == 6
    assert len(plan["content_options"]) == 9
    assert "revision" not in first["passage_plan"]["competency_content_plan"]
    assert plan["revision"]["difficulty_shortfall"] == {}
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
    assert ctx.blueprint.specs[0].accepts_difficulties(allocation.difficulties)


@pytest.mark.parametrize("mode", ("persistent", "none"))
def test_unsuitable_passages_exhaust_only_the_candidate_bound(monkeypatch, mode):
    monkeypatch.setenv("READING_CANDIDATE_ATTEMPTS", "2")
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "16")
    store, content = CampaignBank(), SuitabilityContent(mode)
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id is None and not store.accepted
    assert result.reasons == ("no_feasible_allocation",)
    assert content.calls.count("passage") == 1
    assert "questions" not in content.calls and "review" not in content.calls
    assert [row["provenance"]["passage_disposition"]["action"] for row in store.rows.values()] == [
        "reject",
    ]


def test_regeneration_rejects_repeated_prose_before_another_analysis(monkeypatch):
    monkeypatch.setenv("READING_CANDIDATE_ATTEMPTS", "2")
    monkeypatch.setenv("READING_OPPORTUNITY_DISCOVERY_ATTEMPTS", "1")
    monkeypatch.setenv("READING_OPPORTUNITY_REVIEW_ATTEMPTS", "1")
    store, content = CampaignBank(), SuitabilityContent("copy")
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id is None and not store.accepted
    assert result.reasons == ("passage_coherence", "regenerated_passage_unchanged")
    assert content.calls == ["passage", *preflight.STAGES, "passage"]


def test_regeneration_preserves_unchanged_approved_evidence_for_fresh_review(monkeypatch):
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "10")
    monkeypatch.setenv("READING_OPPORTUNITY_DISCOVERY_ATTEMPTS", "1")
    monkeypatch.setenv("READING_OPPORTUNITY_REVIEW_ATTEMPTS", "1")
    store, content = CampaignBank(), SuitabilityContent("preserve")
    result = bank.generate(store, "en", "C1", content, fixture=True)
    assert result.module_id and result.reasons == ("passage_coherence",)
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
