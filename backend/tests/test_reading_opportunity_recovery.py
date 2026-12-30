"""Offline recovery regressions using recorded defects and deterministic bank exchanges."""

import json
from copy import deepcopy
from pathlib import Path

import pytest
from test_reading_attempt_logging import Content, read_journal, root
from test_reading_opportunities import approve, fixture_packet, qualified
from test_reading_reviewer_refinement import RecordingBank

from app.assessment.reading import bank, preflight
from app.assessment.reading.allocation import select_opportunities
from app.assessment.reading.sentences import FrozenPassageIndex
from app.assessment.reading.text import ReadingError


@pytest.fixture
def recording():
    path = Path(__file__).parent / "fixtures" / "reading_opportunity_failure_replay.json"
    return json.loads(path.read_text())


def spec(band):
    return bank.load_blueprint_contexts("en", band, "2.6.0")["generate"].blueprint.specs[0]


def discover(index, proposals, band):
    response = bank._validate_response(preflight.FeasibilityResponse, {
        "passage_version": index.version, "opportunities": proposals,
    })
    return preflight.qualified_proposals(response, index, spec(band))


def test_recorded_global_scope_and_extractive_verdict_are_checked_separately(recording):
    replay = recording["B2"]
    index = FrozenPassageIndex.freeze(replay["passage"])
    scope, extract = replay["scope"], replay["extract"]
    found, rejected = discover(index, [scope, extract], "B2")
    assert set(found) == {scope["id"], extract["id"]} and not rejected
    scope_id = scope["id"]
    row, = preflight.blind_opportunities({scope_id: found[scope_id]}, index)
    assert row["reading_scope"]["paragraph_refs"] == list(index.paragraphs)
    assert row["evidence_sentence_ids"] == scope["evidence_sentence_ids"]
    assert len(set(row["reading_scope"]["paragraph_refs"]) - set(scope["paragraph_refs"])) > 0
    assert not {"answer", "explanation"} & row.keys()

    extract_id = extract["id"]
    verdict = replay["extract_verdict"]
    passage_version = index.version
    candidates = {extract_id: found[extract_id]}
    approved, rejected = preflight.approve_opportunities(
        preflight.PartialResponse(passage_version, verdicts=(verdict,)), index, candidates,
        spec=spec("B2"),
    )
    assert not approved
    failure, = rejected[extract_id]
    assert failure.code == "invalid_extractive_span" and failure.path[-1] == "answer"
    assert failure.observed["actual"] == "Thirty thousand"
    assert "6 words" in failure.expected
    assert any("Offer: thirty thousand." in sentence["text"]
               for sentence in failure.observed["evidence"])
    approved, rejected = preflight.approve_opportunities(
        preflight.PartialResponse(
            passage_version, verdicts=({**verdict, "answer": "thirty thousand"},),
        ), index, candidates, spec=spec("B2"),
    )
    assert len(approved) == 1 and not rejected


def test_recorded_discovery_length_and_bad_package_allow_partial_recovery(recording):
    replay = recording["length"]
    index = FrozenPassageIndex.freeze(replay["passage"])
    raw = replay["opportunity"]
    assert all(len(raw[field]) > 180 for field in ("concept", "reasoning", "explanation"))
    valid = {**raw, "task_id": None}
    malformed = {**valid, "id": "over-limit", "reasoning": "x" * 601}
    proposals, rejected = discover(index, [valid, malformed], "C1")
    assert proposals[raw["id"]].reasoning == raw["reasoning"]
    defect, = rejected["over-limit"]
    assert defect.code == "schema_string_too_long" and defect.path[-1] == "reasoning"
    assert defect.observed["actual"] == malformed["reasoning"]
    assert "600" in defect.expected

    replay = recording["C1"]
    index = FrozenPassageIndex.freeze(replay["passage"])
    _, rejected = discover(index, [replay["group"]], "C1")
    group = replay["group"]
    defect, = rejected[group["id"]]
    assert defect.code == "invalid_task_package" and defect.path[-1] == "task_id"
    assert defect.observed["rejected"] == group


class RecoveryContent(Content):
    def __init__(self, mode):
        super().__init__()
        self.mode = mode
        self.packets = []
        self.originals = {}

    def complete(self, schema, operation, data, system):
        stage = data.get("segment", operation)
        self.packets.append((stage, deepcopy(data)))
        payload, model, usage = super().complete(schema, operation, data, system)
        if stage == preflight.PLANNING:
            targets = data.get("revision_targets")
            if targets:
                proposals = []
                for target in targets:
                    old_id, new_id = target["opportunity_id"], target["replacement_id"]
                    raw = {**self.originals[old_id], "id": new_id}
                    if raw["task_id"]:
                        raw["task_id"] = "repaired-group"
                    self.fixture.opportunities[new_id] = preflight.Opportunity.model_validate(raw)
                    self.fixture.opportunity_answers[new_id] = (
                        self.fixture.opportunity_answers[old_id]
                    )
                    self.fixture.templates[new_id] = self.fixture.templates[old_id]
                    proposals.append(raw)
                payload["opportunities"] = proposals
            else:
                self.originals = {row["id"]: deepcopy(row) for row in payload["opportunities"]}
                if self.mode == "malformed-opportunities":
                    target = next(row for row in payload["opportunities"] if row["id"] == "o-06")
                    target["concept"] = "X" * 501
                elif self.mode == "reclassify":
                    target = next(row for row in payload["opportunities"] if row["id"] == "o-02")
                    target["difficulty"] = "A2"
        if stage == preflight.REVIEW and self.mode == "unresolved-review":
            for row in payload["verdicts"]:
                if row["id"] == "o-02":
                    row["reason"] = "x" * 801
        if stage == preflight.REVIEW and self.calls.count(stage) == 1:
            row = next(row for row in payload["verdicts"] if row["id"] == "o-02")
            if self.mode == "malformed-verdict":
                row["reason"] = "x" * 801
            if self.mode == "semantic-revision":
                row["answer"] = "A plausible paraphrase outside the passage"
        return payload, model, usage


@pytest.mark.parametrize(("mode", "revised_ids"), [
    ("malformed-opportunities", {"o-06", "o-07", "o-08"}),
    ("malformed-verdict", {"o-02"}),
    ("semantic-revision", {"o-02"}),
    ("reclassify", {"o-02"}),
])
def test_bank_recovers_only_affected_records_and_blindly_reviews_changes(mode, revised_ids):
    store = RecordingBank()
    content = RecoveryContent(mode)
    result = bank.generate(store, "en", "B2", content, fixture=True)
    assert result.module_id, result.reasons
    assert content.calls[0] == "passage" and content.calls.count("passage") == 1
    assert content.calls[-2:] == ["questions", "review"]
    reviews = [packet for stage, packet in content.packets if stage == preflight.REVIEW]
    discoveries = [packet for stage, packet in content.packets if stage == preflight.PLANNING]
    for packet in reviews:
        assert all(not {"answer", "correct_answer", "review_findings"} & row.keys()
                   for row in packet["opportunities"] + packet["compare_to"])
        assert packet["sentence_index"] == discoveries[0]["sentence_index"]
    if mode in {"malformed-opportunities", "semantic-revision"}:
        initial, revision = discoveries
        targets = revision["revision_targets"]
        assert {row["opportunity_id"] for row in targets} == revised_ids
        revised = {row["replacement_id"] for row in targets}
        assert revised <= {row["id"] for row in reviews[-1]["opportunities"]}
        assert revised_ids.isdisjoint(row["id"] for row in reviews[-1]["opportunities"])
        if mode == "malformed-opportunities":
            assert len(reviews) == 1
            invalid = next(row for row in targets if row["opportunity_id"] == "o-06")
            failure, = invalid["defects"]
            assert failure["actual"] == "X" * 501 and failure["invalid_field"] == ["concept"]
        else:
            assert len(reviews) == 2 and len(reviews[1]["compare_to"]) >= 9
            assert targets[0]["defects"][0]["code"] == "invalid_extractive_span"
    else:
        assert len(discoveries) == 1 and len(reviews) == 2
        assert {row["id"] for row in reviews[-1]["opportunities"]} == revised_ids
        assert len(reviews[-1]["compare_to"]) >= 9
        if mode == "malformed-verdict":
            correction, = reviews[1]["verdict_corrections"]
            assert correction["invalid_field"] == ["reason"]
            assert correction["code"] == "schema_string_too_long"
            assert correction["actual"] == correction["original"]["reason"] == "x" * 801
            assert correction["competency"] == "R02"
            assert correction["available_identifiers"] and correction["retained_records"]
        else:
            assert reviews[0]["opportunities"][1]["difficulty"] == "A2"
            assert reviews[1]["opportunities"][0]["difficulty"] == "B2"

    ((path, journal),) = read_journal(root())
    assert journal["final_status"] == "approved"
    timeline = (path / "timeline.md").read_text()
    assert "opportunities-qualified" in timeline and "allocation-succeeded" in timeline


def test_exhausted_malformed_reviewer_does_not_trigger_passage_regeneration():
    content = RecoveryContent("unresolved-review")
    result = bank.generate(RecordingBank(), "en", "B2", content, fixture=True)
    assert result.module_id is None and result.reasons == ("opportunity_review_inconclusive",)
    assert content.calls.count("passage") == 1
    assert content.calls.count(preflight.REVIEW) == 3
    assert not {"questions", "review"} & set(content.calls)


def test_invalid_ancillary_review_shape_preserves_valid_verdicts():
    ctx, _, fixture, index, raw = fixture_packet()
    candidates, _, _, verdicts = qualified(fixture, index, raw)
    parsed = bank._validate_response(preflight.OpportunityReviewResponse, {
        **verdicts, "conflicts": {"invalid": "expected an array"},
    })
    rows, rejected, conflicts, _, _, audit = preflight.review_records(
        parsed, index, candidates, known_ids=candidates.keys(),
    )
    assert rows.keys() == candidates.keys()
    assert not rejected and not conflicts
    issue, = audit
    assert issue["code"] == "invalid_review_metadata" and issue["field"] == "conflicts"



@pytest.mark.parametrize("alternatives", [
    {"R04": "R05", "R07": "R08", "R09": "R01"},
    {"R02": "R03", "R07": "R08", "R09": "R01"},
])
def test_flexible_coverage_omits_three_competencies_while_preserving_extracts(alternatives):
    ctx, metadata, fixture, index, raw = fixture_packet()
    for row in raw["opportunities"]:
        row["competency"] = alternatives.get(row["competency"], row["competency"])
    candidates, rejected, _, verdicts = qualified(fixture, index, raw)
    assert not rejected
    pool, rejected = approve(ctx, index, candidates, verdicts)
    assert not rejected
    selected = select_opportunities(ctx.blueprint, metadata, pool)
    covered = {item.proposal.competency for item, _ in selected}
    assert len(covered) == 6 and covered.isdisjoint(alternatives)
    assert any(family == "SHORT_ANSWER" for _, family in selected)


def test_allocation_feedback_counts_compatible_units_instead_of_raw_supply():
    ctx, metadata, fixture, index, raw = fixture_packet()
    candidates, _, _, verdicts = qualified(fixture, index, raw)
    verdicts["conflicts"].extend(
        {"left": id_, "right": "o-02", "reason": "answer_leakage", "explanation": "Overlaps."}
        for id_ in ("o-01", "o-11")
    )
    pool, _ = approve(ctx, index, candidates, verdicts)
    feedback = {}
    with pytest.raises(ReadingError, match="no_feasible_allocation"):
        select_opportunities(ctx.blueprint, metadata, pool, feedback=feedback)
    assert len(pool) == 11 and len(feedback["selectable_opportunities"]) == 9
    assert feedback["difficulty_shortfall"] == {"B2": 1}
    assert ["o-01", "o-02"] in feedback["conflicts"]
