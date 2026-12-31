"""Offline recovery regressions using recorded defects and deterministic bank exchanges."""

import json
from copy import deepcopy
from pathlib import Path

import pytest
from test_reading_attempt_logging import Content, journal_events, read_journal, root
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
    assert len(approved) == 1 and not rejected
    assert approved[0].verdict.answer == "thirty thousand"
    for answer, expected in [
        ("THIRTY   THOUSAND", "thirty thousand"),
        (None, None),
        ("thirty ... thousand", "invalid_extractive_span"),
    ]:
        approved, rejected = preflight.approve_opportunities(
            preflight.PartialResponse(
                passage_version, verdicts=({**verdict, "answer": answer},),
            ), index, candidates, spec=spec("B2"),
        )
        if expected == "invalid_extractive_span":
            failure, = rejected[extract_id]
            assert failure.code == expected and failure.path[-1] == "answer"
            assert failure.observed["actual"] == answer
        else:
            assert approved[0].verdict.answer == expected and not rejected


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
    group = replay["group"]
    found, rejected = discover(index, [group], "C1")
    assert found[group["id"]].task_id is None and not rejected
    broken = {**group, "family": "MATCHING_SENTENCE_ENDINGS", "competency": "R05",
              "task_id": None}
    _, rejected = discover(index, [broken], "C1")
    defect, = rejected[group["id"]]
    assert defect.code == "invalid_task_package" and defect.path[-1] == "task_id"
    assert defect.observed["rejected"] == broken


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
                if self.mode != "malformed-opportunities":
                    payload["opportunities"] = [
                        row for row in payload["opportunities"] if row["id"] != "o-11"
                    ]
                if self.mode == "unresolved-review":
                    payload["opportunities"] = [
                        row for row in payload["opportunities"]
                        if row["id"] not in {"o-03", "o-04"}
                    ]
                if self.mode == "reclassify":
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
    if mode in {"malformed-opportunities", "semantic-revision", "reclassify"}:
        initial, revision = discoveries
        targets = revision["revision_targets"]
        assert {row["opportunity_id"] for row in targets} == revised_ids
        revised = {row["replacement_id"] for row in targets}
        assert revised <= {row["id"] for row in reviews[-1]["opportunities"]}
        assert revised_ids.isdisjoint(row["id"] for row in reviews[-1]["opportunities"])
        if mode == "malformed-opportunities":
            assert len(reviews) == 2 and len(reviews[1]["compare_to"]) >= 7
            invalid = next(row for row in targets if row["opportunity_id"] == "o-06")
            failure, = invalid["defects"]
            assert failure["actual"] == "X" * 501 and failure["invalid_field"] == ["concept"]
        else:
            assert len(reviews) == 2 and len(reviews[1]["compare_to"]) >= 9
            assert targets[0]["defects"][0]["code"] == (
                "invalid_extractive_span" if mode == "semantic-revision"
                else "opportunity_difficulty_mismatch"
            )
            assert revision["allocation_feedback"]["question_shortfall"] == 1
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


def test_refinement_is_refused_when_its_review_and_blind_solve_do_not_fit(monkeypatch):
    # Ten operations reach the first answer review. A refinement needs its own answer
    # review and the blind re-solve that follows, so at twelve it is refused instead of
    # leaving the module with a refined draft it can never verify.
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "12")
    monkeypatch.setenv("READING_MAX_HTTP_ATTEMPTS", "12")

    class Unaffordable(Content):
        def complete(self, schema, operation, data, system):
            response, model, usage = super().complete(schema, operation, data, system)
            stage = data.get("segment", operation)
            if stage == "questions":
                choice = next(row for row in response["questions"]
                              if row["family"] == "MULTIPLE_CHOICE")
                option = next(row for row in choice["options"] if row["ref"] == choice["answer"])
                option["text"] += " with different wording"
            if stage == "refine":
                slot, = data["repair_scope"]
                replacement = response["questions"][slot]
                option = next(row for row in replacement["options"]
                              if row["ref"] == replacement["answer"])
                option["text"] += " again"
            return response, model, usage

    content = Unaffordable()
    result = bank.generate(RecordingBank(), "en", "B2", content, fixture=True)
    assert not result.module_id
    assert result.reasons == ("opportunity_answer_changed", "opportunity_answer_changed")
    assert content.calls == [
        "passage", *preflight.STAGES, "questions", "answer_semantics",
        "rejection_adjudication", "refine", "answer_semantics", "rejection_adjudication",
    ]


@pytest.mark.parametrize("outcome", ["fixed", "persistent", "period", "ellipsis", "ambiguous"])
def test_choice_answer_mismatch_repairs_the_original_opportunity(outcome, monkeypatch):
    if outcome == "persistent":
        # Two refinements, each with its answer review and blind re-solve, after the
        # passage preflight. A tighter budget stops the second repair on budget instead.
        monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "14")

    class ChoiceContent(Content):
        target = None
        authored = None

        def complete(self, schema, operation, data, system):
            response, model, usage = super().complete(schema, operation, data, system)
            if data.get("segment") == "questions":
                self.authored = deepcopy(response["questions"])
                choice = next(q for q in response["questions"] if q["family"] == "MULTIPLE_CHOICE")
                self.target = choice["slot"]
                option = next(row for row in choice["options"] if row["ref"] == choice["answer"])
                if outcome == "period":
                    text = option["text"]
                    option["text"] = text[:-1] if text.endswith(".") else text + "."
                elif outcome == "ellipsis":
                    option["text"] += "..."
                else:
                    option["text"] += " with different wording"
            if operation == "refine":
                blueprint, = data["question_blueprints"]
                original = next(row for row in self.authored if row["slot"] == self.target)
                assert data["repair_scope"] == [self.target]
                mismatch = next(
                    d for d in data["defects"] if d["code"] == "opportunity_answer_changed"
                )
                assert mismatch["repair_action"] == "restore_answer_in_context"
                assert mismatch["editable_fields"] == (
                    [["prompt"], ["options", original["answer"]]]
                    + ([["options", option["ref"]] for option in original["options"]
                        if option["ref"] != original["answer"]] if outcome == "ambiguous" else [])
                )
                assert "private_key" in mismatch["immutable_fields"]
                assert mismatch["observed"]["approved_answer"] == blueprint["correct_answer"]
                assert mismatch["supporting_evidence"]["independent"] == list(
                    blueprint["supporting_sentence_ids"]
                )
                if outcome in {"fixed", "ellipsis", "ambiguous"}:
                    response["questions"][self.target] = original
                elif self.calls.count("refine") == 1:
                    replacement = response["questions"][self.target]
                    option = next(
                        row for row in replacement["options"] if row["ref"] == replacement["answer"]
                    )
                    option["text"] += " again"
            if outcome == "ambiguous" and self.calls[-2:] == ["questions", "answer_semantics"]:
                for verdict in response["verdicts"]:
                    verdict.update(verdict="ambiguous", unique=False)
            return response, model, usage

    content = ChoiceContent()
    store = RecordingBank()
    result = bank.generate(store, "en", "B2", content, fixture=True)
    assert content.calls.count("passage") == 1
    if outcome == "period":
        assert result.module_id, result.reasons
        assert content.calls[-2:] == ["questions", "review"]
    elif outcome in {"fixed", "ellipsis", "ambiguous"}:
        assert result.module_id, result.reasons
        assert content.calls[-6:] == [
            "questions", "answer_semantics", "rejection_adjudication", "refine",
            "answer_semantics", "review",
        ]
        original, repaired = store.candidates
        changed = {
            unit["id"] for unit, after in zip(
                original["public"]["scoring_units"], repaired["public"]["scoring_units"],
                strict=True,
            ) if unit != after
        }
        assert len(changed) == 1
        assert [row for row in original["private_answers"] if row["unit_id"] not in changed] == [
            row for row in repaired["private_answers"] if row["unit_id"] not in changed
        ]
        ((path, _),) = read_journal(root())
        before, after = [
            event["data"]["questions"] for event in journal_events(path)
            if event["event"] == "validated-response" and event["stage"] in {"questions", "refine"}
        ]
        assert [row for row in before if row["slot"] != content.target] == [
            row for row in after if row["slot"] != content.target
        ]
    else:
        assert result.reasons == (
            "opportunity_answer_changed", "opportunity_answer_changed",
            "refinement_unchanged", "refinement_unchanged",
        )
        assert not result.module_id and "review" not in content.calls


def test_equivalent_verdict_cannot_override_the_final_blind_solve():
    class DisagreeingContent(Content):
        target = None
        authored = None

        def complete(self, schema, operation, data, system):
            payload, model, usage = super().complete(schema, operation, data, system)
            stage = data.get("segment", operation)
            if stage == "questions":
                choice = next(
                    row for row in payload["questions"] if row["family"] == "MULTIPLE_CHOICE"
                )
                self.target, self.authored = choice["slot"], deepcopy(choice)
                next(row for row in choice["options"] if row["ref"] == choice["answer"])[
                    "text"
                ] += " with different wording"
            if stage == "answer_semantics":
                for verdict in payload["verdicts"]:
                    verdict.update(verdict="equivalent", unique=True, grounded=True,
                                   question_compatible=True, problem_field=None)
            if stage == "review" and self.calls.count(stage) == 1:
                assert not {"comparisons", "approved_answer", "keyed_option"} & data.keys()
                unit = next(row for row in payload["units"] if row["question"] == self.target)
                options = {row["option"]: row for row in unit["option_evaluations"]}
                old = options.pop(unit["answer"])
                new = next(iter(options.values()))
                old.update(support="contradicted", defensible=False,
                           distractor_check=new.pop("distractor_check"))
                new.update(support="supported", defensible=True)
                unit["answer"] = new["option"]
            if stage == "refine":
                assert data["repair_scope"] == [self.target]
                assert any(d["code"] == "review_disagreement" for d in data["defects"])
                payload["questions"][self.target] = self.authored
            return payload, model, usage

    content = DisagreeingContent()
    store = RecordingBank()
    result = bank.generate(store, "en", "B2", content, fixture=True)
    assert result.module_id, result.reasons
    assert content.calls[-5:] == ["questions", "answer_semantics", "review", "refine", "review"]
    before, after = store.candidates
    assert before["private_answers"] == after["private_answers"]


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
    pairs = (("o-01", "o-02"), ("o-11", "o-02"), ("o-01", "o-11"))
    for left, right in pairs:
        clue = fixture.opportunity_answers[left]["answer"]
        row = next(item for item in raw["opportunities"] if item["id"] == right)
        row["concept"] += f". The record gives {clue}."
    candidates, _, _, verdicts = qualified(fixture, index, raw)
    verdicts["conflicts"].extend(
        {"left": left, "right": right, "reason": "answer_leakage",
         "explanation": "The second prompt prints the exact record requested by the first.",
         "support": {"source": right, "clue": fixture.opportunity_answers[left]["answer"],
                     "target_text": candidates[left].concept}}
        for left, right in pairs
    )
    pool, _ = approve(ctx, index, candidates, verdicts)
    feedback = {}
    with pytest.raises(ReadingError, match="no_feasible_allocation"):
        select_opportunities(ctx.blueprint, metadata, pool, feedback=feedback)
    assert len(pool) == 11 and len(feedback["selectable_opportunities"]) == 9
    assert feedback["difficulty_shortfall"] == {}
    assert ["o-01", "o-02"] in feedback["conflicts"]


@pytest.fixture
def latest_campaign():
    path = (Path(__file__).parents[2] / "docs" / "reading"
            / "gapgpt-campaign-20261230-104959")
    outcomes = json.loads((path / "campaign.json").read_text())["sessions"]
    passages = json.loads((path / "candidate-passages.json").read_text())
    return {
        band: (FrozenPassageIndex.freeze(passages[band]["passage"]),
               outcomes[band]["defects"][0]["observed"]) for band in outcomes
    }


def test_latest_campaign_repairs_exact_source_answers(latest_campaign):
    index, observed = latest_campaign["B2"]
    records = {row["opportunity_id"]: row for row in observed["discarded"]}
    row = records["r02-cancel-terms"]
    candidates, rejected = discover(index, [row["original"]], "B2")
    assert not rejected
    verdict = row["review_findings"]
    approved, rejected = preflight.approve_opportunities(
        preflight.PartialResponse(index.version, verdicts=(verdict,)),
        index, candidates, spec=spec("B2"),
    )
    assert approved[0].verdict.answer == "at least one hour before the meeting begins"
    assert not rejected

    row = records["revision-8"]
    assert row["code"] == "invalid_reference_positions"
    candidates, rejected = discover(index, [row["original"]], "B2")
    assert not rejected
    verdict = deepcopy(row["review_findings"])
    reference = verdict["reference"]
    reference["target"]["text"] = "these spaces"
    reference["antecedent"]["text"] = "Rooms 12 and 14"
    reference["relationship"] = (
        "The demonstrative phrase refers to the pair of bookable rooms just named."
    )
    verdict["answer"] = "An unnecessary duplicate answer field"
    approved, rejected = preflight.approve_opportunities(
        preflight.PartialResponse(index.version, verdicts=(verdict,)),
        index, candidates, spec=spec("B2"),
    )
    assert not rejected
    item, = approved
    relation, = preflight.Preparation(
        index, approved, (("q-a-1", item.proposal.id, item.proposal.family),),
    ).references
    assert item.verdict.answer == "Rooms 12 and 14"
    assert index.paragraphs[relation.target.paragraph][relation.target.start:relation.target.end]
    assert relation.target.text == "these spaces"


def test_latest_campaign_packages_and_real_deficits(latest_campaign):
    for band, (index, observed) in latest_campaign.items():
        records = observed["discarded"]
        judgments = [
            row["original"] for row in records if row["code"] == "invalid_task_package"
            and row["original"]["family"] in {"TRUE_FALSE_NOT_GIVEN", "YES_NO_NOT_GIVEN"}
        ]
        for judgment in judgments:
            found, rejected = discover(index, [judgment], band)
            assert found[judgment["id"]].task_id is None and not rejected
        for issue in ("incompatible_task", "unsupported_opportunity"):
            for record in (row for row in records if row["code"] == issue):
                verdict = record["review_findings"]
                if issue == "unsupported_opportunity" and verdict["quality"] != "rejected":
                    continue
                found, rejected = discover(index, [record["original"]], band)
                if issue == "incompatible_task":
                    assert rejected[record["opportunity_id"]][0].code == issue
                elif found:
                    _, rejected = preflight.approve_opportunities(
                        preflight.PartialResponse(index.version, verdicts=(verdict,)),
                        index, found, spec=spec(band),
                    )
                    assert rejected[record["opportunity_id"]][0].code == issue

        ctx = bank.load_blueprint_contexts("en", band, "2.6.0")["generate"]
        # Replay the original approved supply. The relaxed limits still require missing
        # competency coverage for B2 and a supported B1 opportunity for C1.
        pool = tuple(preflight.ApprovedOpportunity.model_validate(row)
                     for row in observed["approved_pool"])
        feedback = {}
        with pytest.raises(ReadingError, match="no_feasible_allocation"):
            select_opportunities(ctx.blueprint, bank.passage_plan(ctx.blueprint), pool,
                                 feedback=feedback)
        assert feedback["difficulty_shortfall"] == ({"A2": 1} if band == "B2" else {"B1": 1})
        assert feedback["distinct_competency_shortfall"] >= (1 if band == "B2" else 0)


def test_contradictory_conflict_pair_is_never_used_for_allocation():
    ctx, _, fixture, index, raw = fixture_packet()
    candidates, _, _, verdicts = qualified(fixture, index, raw)
    explanation = "The second stem prints the opening time requested by the first prompt."
    verdicts["conflicts"] = [
        {"left": "o-01", "right": "o-02", "reason": "answer_leakage", "explanation": explanation},
        {"left": "o-02", "right": "o-01", "reason": "no_conflict",
         "explanation": "The questions ask about separate facts."},
    ]
    response = preflight.OpportunityReviewResponse.model_validate(verdicts)
    _, _, links, _, _, audit = preflight.review_records(
        response, index, candidates, known_ids=candidates.keys(),
    )
    assert not links
    assert {row["code"] for row in audit} == {"contradictory_conflict"}
    pool, _ = approve(ctx, index, candidates, verdicts)
    assert all(not item.conflicts for item in pool)


def test_allocator_accepts_six_choices_and_no_extracts_with_two_formats():
    ctx, metadata, fixture, index, replay = fixture_packet()
    template = replay["opportunities"][0]
    competencies = ("R01", "R02", "R03", "R04", "R05", "R07", "R08", "R02", "R07", "R08")
    difficulties = ("A2", "A2", "A2", "A2", "B1", "B2", "B2", "C1", "C2", "C2")
    opportunities = []
    for i, (competency, difficulty) in enumerate(zip(competencies, difficulties, strict=True)):
        id_ = f"distinct-{i}"
        choice = i < 6
        opportunities.append({
            **template, "id": id_, "competency": competency, "difficulty": difficulty,
            "family": "MULTIPLE_CHOICE" if choice else "TRUE_FALSE_NOT_GIVEN",
            "concept": f"Distinct recorded reading target {i}.",
        })
        fixture.opportunity_answers[id_] = {
            "answer": "A common answer string for separate choice prompts" if choice else "TRUE",
            "reference": None,
        }
    candidates, rejected, _, verdicts = qualified(fixture, index, {
        "passage_version": index.version, "opportunities": opportunities,
    })
    assert not rejected
    pool, rejected = approve(ctx, index, candidates, verdicts)
    assert not rejected
    choices = select_opportunities(ctx.blueprint, metadata, pool)
    assert len(choices) == 10
    assert sum(family == "MULTIPLE_CHOICE" for _, family in choices) == 6
    illegal = [item if item.proposal.id != "distinct-9" else item.model_copy(
        update={"proposal": item.proposal.model_copy(update={"family": "MULTIPLE_CHOICE"})},
    ) for item in pool]
    with pytest.raises(ReadingError, match="no_feasible_allocation"):
        select_opportunities(ctx.blueprint, metadata, illegal)


def test_budget_uses_shorter_allocation_without_spending_reserved_calls(monkeypatch):
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "7")
    monkeypatch.setenv("READING_MAX_HTTP_ATTEMPTS", "7")
    content = RecoveryContent("semantic-revision")
    store = RecordingBank()
    result = bank.generate(store, "en", "B2", content, fixture=True)
    assert result.module_id and len(store.accepted[0]["scoring_units"]) == 9
    assert content.calls == ["passage", *preflight.STAGES, "questions", "review"]
    ((path, journal),) = read_journal(root())
    row = next(event["data"] for event in journal_events(path)
               if event["event"] == "recovery-skipped"
               and event["data"]["operation"] == "combined-opportunity-revision")
    assert row["reason"] == "insufficient_requests_after_downstream_reserve"
    assert row["budget"]["global_http_requests_remaining"] == 3
    assert row["budget"]["reserved_downstream_calls"] == 4
    assert row["required_calls"] == 5
    assert row["deficits"]["question_shortfall"] == 1
    assert journal["final_status"] == "approved"


def test_combined_revision_leaves_capacity_for_semantic_review_and_blind_solve(monkeypatch):
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "9")
    monkeypatch.setenv("READING_MAX_HTTP_ATTEMPTS", "9")

    class SemanticContent(RecoveryContent):
        def complete(self, schema, operation, data, system):
            value, model, usage = super().complete(schema, operation, data, system)
            if data.get("segment") == "questions":
                choice = next(row for row in value["questions"]
                              if row["family"] == "MULTIPLE_CHOICE")
                option = next(row for row in choice["options"] if row["ref"] == choice["answer"])
                option["text"] = option["text"].upper()
            elif data.get("segment") == "answer_semantics":
                comparison, = data["comparisons"]
                assert comparison["keyed_option"]["text"] == comparison["approved_answer"].upper()
                verdict, = value["verdicts"]
                verdict.update(verdict="equivalent", problem_field=None, grounded=True,
                               question_compatible=True, unique=True)
            return value, model, usage

    store = RecordingBank()
    content = SemanticContent("semantic-revision")
    result = bank.generate(store, "en", "B2", content, fixture=True)
    assert result.module_id, result.reasons
    assert content.calls == [
        "passage", *preflight.STAGES, *preflight.OPPORTUNITY_STAGES,
        "questions", "answer_semantics", "review",
    ]
    provenance = store.rows[result.module_id]["provenance"]
    assert sum(row["http_attempts_reserved"] for row in provenance["calls"]) == 9
    reserves = {stage: packet["_http_reserve"] for stage, packet in content.packets
                if stage != "review"}
    assert reserves[preflight.PLANNING] == 4
    assert reserves[preflight.REVIEW] == 3
    assert reserves["questions"] == 2
    assert reserves["answer_semantics"] == 1


def test_oversized_discovery_is_trimmed_without_spending_a_retry(monkeypatch):
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "7")

    class OverflowContent(RecoveryContent):
        def complete(self, schema, operation, data, system):
            value, model, usage = Content.complete(self, schema, operation, data, system)
            if data.get("segment") == preflight.PLANNING:
                self.packets.append(deepcopy(data))
                first = value["opportunities"][0]
                # One task too large to fit, so every surplus row is padding.
                value["opportunities"] += [
                    {**first, "id": f"pad-{i}", "family": "MATCHING_FEATURES",
                     "task_id": "pad-task"}
                    for i in range(data["candidate_limit"] + 1)
                ]
            return value, model, usage

    content = OverflowContent("overflow")
    result = bank.generate(RecordingBank(), "en", "C1", content, fixture=True)

    assert result.module_id, result.reasons
    assert len(content.packets) == 1
    assert content.calls.count(preflight.PLANNING) == 1
    assert content.calls.count(preflight.REVIEW) == 1


@pytest.mark.parametrize(("limit", "rounds"), [(12, 2), (16, 3)])
def test_later_revisions_leave_calls_for_refinement(limit, rounds, monkeypatch):
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", str(limit))

    class NeverRepaired(RecoveryContent):
        def complete(self, schema, operation, data, system):
            value, model, usage = super().complete(schema, operation, data, system)
            if data.get("segment") == preflight.PLANNING:
                self.originals.update({row["id"]: dict(row) for row in value["opportunities"]})
            if data.get("segment") == preflight.REVIEW:
                for row in value["verdicts"]:
                    if row["id"] == "o-02" or row["id"].startswith(("revision", "supplement")):
                        row["answer"] = "A plausible paraphrase outside the passage"
            return value, model, usage

    content = NeverRepaired("semantic-revision")
    store = RecordingBank()
    result = bank.generate(store, "en", "B2", content, fixture=True)

    assert result.module_id and len(store.accepted[0]["scoring_units"]) == 9
    assert content.calls.count(preflight.PLANNING) == rounds
