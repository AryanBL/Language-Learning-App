"""Replay the recorded December 30 GapGPT C1 qualification without a provider."""

import json
from copy import deepcopy
from pathlib import Path

import pytest

from app.assessment.reading import bank, preflight
from app.assessment.reading.allocation import select_opportunities, validate_revision
from app.assessment.reading.defects import DraftFailure
from app.assessment.reading.sentences import FrozenPassageIndex
from app.assessment.reading.text import ReadingError

TRAFFIC = "rw-ref-that-traffic"
LATTER = "rw-ref-latter"
SUBSIDY = "rw-yn-subsidise"
CONFLICT_PAIR = {"rw-r05-para-e-role", "rw-r04-northern-implication"}


@pytest.fixture
def campaign():
    path = Path(__file__).parent / "fixtures" / "reading_gapgpt_c1_165857_opportunities.json"
    data = json.loads(path.read_text())
    index = FrozenPassageIndex.freeze(data["passage"])
    blueprint = bank.load_blueprint_contexts("en", "C1", "2.6.0")["generate"].blueprint
    assert index.version == data["discovery"]["passage_version"]
    assert index.version == data["review"]["passage_version"]
    return data, index, blueprint


def proposals(index, blueprint, rows):
    response = preflight.PartialResponse(index.version, opportunities=tuple(rows))
    return preflight.qualified_proposals(response, index, blueprint.specs[0])


def qualification(campaign):
    data, index, blueprint = campaign
    # Use the same first 24 records in the oversized response to replay the review.
    in_limit = data["discovery"]["opportunities"][:preflight.INITIAL_OPPORTUNITIES]
    candidates, rejected = proposals(index, blueprint, in_limit)
    response = bank._validate_response(preflight.OpportunityReviewResponse, {
        **data["review"], "passage_repairs": [],
    })
    pool, discarded = preflight.approve_opportunities(response, index, candidates,
                                                      spec=blueprint.specs[0])
    return candidates, response, pool, rejected | discarded


def test_recorded_overflow_is_trimmed_to_the_limit(campaign):
    data, index, blueprint = campaign
    candidates, rejected = proposals(index, blueprint, data["discovery"]["opportunities"])
    assert len(candidates) + len(rejected) == preflight.INITIAL_OPPORTUNITIES
    assert "candidate_limit" not in {defects[0].code for defects in rejected.values()}


def test_trimming_keeps_the_only_easy_band_and_whole_tasks():
    path = Path(__file__).parent / "fixtures" / "reading_gapgpt_c1_235715_overflow.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    index = FrozenPassageIndex.freeze(data["passage"])
    rows = data["discovery"]["opportunities"]
    assert len(rows) == 30
    response = preflight.PartialResponse(index.version, opportunities=tuple(rows))

    kept = preflight.verify_discovery(response, index, 24).opportunities

    assert len(kept) <= 24
    assert {row["id"] for row in rows if row["difficulty"] == "A2"} <= {row["id"] for row in kept}
    for task in {row["task_id"] for row in kept if row["task_id"]}:
        members = [row for row in rows if row["task_id"] == task]
        assert all(row in kept for row in members)

    tight = preflight.verify_discovery(response, index, 5).opportunities
    assert {row["difficulty"] for row in tight} == {row["difficulty"] for row in rows}


def test_reviewer_writes_its_reason_before_the_key():
    fields = list(preflight.OpportunityVerdict.model_fields)
    assert fields.index("reason") < fields.index("answer") < fields.index("reference")


def test_recorded_outcomes_separate_reviewer_omissions_from_compatibility(campaign):
    data, _, blueprint = campaign
    candidates, _, pool, rejected = qualification(campaign)
    codes = {id_: defects[0].code for id_, defects in rejected.items()}
    labels = {
        "rw-yn-uneven-benefits": "NO", "rw-tf-redistribute": "FALSE",
        "rw-tf-company-interests": "TRUE", SUBSIDY: "NOT_GIVEN",
    }
    assert codes == {id_: code for id_, code in data["original_rejections"].items()
                     if id_ not in labels and code != "candidate_limit"}
    approved = {row.proposal.id: row for row in pool}
    assert set(approved) == set(data["original_approved"]) | labels.keys()
    for id_, label in labels.items():
        assert approved[id_].verdict.answer == label
    absence = approved[SUBSIDY].verdict
    assert absence.evidence_sentence_ids == [] and "never endorses" in absence.reason

    assert {"rw-f3-remote-split", "rw-f3-fixed-site", "rw-r05-sentence-order"} <= candidates.keys()
    for id_ in ("rw-f3-remote-split", "rw-f3-fixed-site", "rw-r05-sentence-order"):
        assert rejected[id_][0].path[-1] == "answer"
    assert rejected["rw-r05-consequence-ending"][0].code == "invalid_task_package"
    contract = preflight.passage_requirements(blueprint, {})
    assert "MATCHING_FEATURES" in contract["competencies"]["R02"]["families"]
    assert "MATCHING_SENTENCE_ENDINGS" in contract["competencies"]["R05"]["families"]
    assert "TRUE_FALSE_NOT_GIVEN" not in contract["competencies"]["R04"]["families"]


@pytest.mark.parametrize(("id_", "answer", "ids", "expected"), [
    (SUBSIDY, "\n Not  _  Given \t", [], "NOT_GIVEN"),
    (SUBSIDY, "  nOt   GiVeN  ", ["e5"], "invalid_opportunity_evidence"),
    (SUBSIDY, "Not-Given", [], "invalid_judgment_outcome"),
    (SUBSIDY, "False", ["e5"], "invalid_judgment_outcome"),
    ("rw-tf-redistribute", "  false \t", ["c3", "c6"], "FALSE"),
    ("rw-tf-redistribute", "NO", ["c3", "c6"], "invalid_judgment_outcome"),
    ("rw-tf-redistribute", "False", [], "invalid_opportunity_evidence"),
])
def test_recorded_judgment_keys_and_decisive_evidence(campaign, id_, answer, ids, expected):
    _, index, blueprint = campaign
    candidates, response, _, _ = qualification(campaign)
    verdict = next(row for row in response.verdicts if row["id"] == id_)
    revised = {**verdict, "answer": answer, "evidence_sentence_ids": ids}
    pool, rejected = preflight.approve_opportunities(
        preflight.PartialResponse(index.version, verdicts=(revised,)), index,
        {id_: candidates[id_]}, spec=blueprint.specs[0],
    )
    assert (pool[0].verdict.answer if pool else rejected[id_][0].code) == expected


def test_recorded_extracts_require_exact_words_and_compatible_families(campaign):
    _, index, blueprint = campaign
    candidates, response, _, rejected = qualification(campaign)
    assert len([rows for rows in rejected.values() if rows[0].code == "invalid_extractive_span"
                ]) == 5
    id_ = "rw-b1-pandemic-shops"
    vocabulary_id = "rw-vocab-left-to-drift"
    revised = {
        id_: candidates[id_].model_copy(update={
            "concept": "Complete: Apart from serving residents, some businesses adapted by …",
        }),
        vocabulary_id: candidates[vocabulary_id].model_copy(update={
            "family": "VOCABULARY_IN_CONTEXT",
        }),
    }
    answers = {id_: "offering deliveries", vocabulary_id: "allowed to develop without planning"}
    approved, rejected = preflight.approve_opportunities(
        preflight.PartialResponse(index.version, verdicts=tuple(
            {**row, "answer": answers[row["id"]]} for row in response.verdicts
            if row["id"] in answers
        )), index, revised, spec=blueprint.specs[0],
    )
    assert not rejected
    assert {row.proposal.id: row.verdict.answer for row in approved} == answers


def corrected_traffic(verdict):
    row = deepcopy(verdict)
    row["reference"]["antecedent"]["text"] = "travel to a central office each morning"
    return row


def test_recorded_reference_positions_and_antecedent_limit(campaign):
    _, index, blueprint = campaign
    candidates, response, _, rejected = qualification(campaign)
    verdicts = {row["id"]: row for row in response.verdicts if row["id"] in {TRAFFIC, LATTER}}
    for id_ in verdicts:
        verdict = preflight.OpportunityVerdict.model_validate(verdicts[id_])
        relationship = preflight._relationship(verdict, index, id_)
        assert relationship is not None
        assert {d.code for d in preflight.reference_relationship_defects(relationship, index)} == {
            "antecedent_word_limit",
        }
        assert "antecedent_word_limit" in rejected[id_][0].expected

    valid = corrected_traffic(verdicts[TRAFFIC])
    approved, rejected = preflight.approve_opportunities(
        preflight.PartialResponse(index.version, verdicts=(valid, verdicts[LATTER])), index,
        {id_: candidates[id_] for id_ in verdicts}, spec=blueprint.specs[0],
    )
    item, = approved
    assert item.verdict.answer == "travel to a central office each morning"
    relationship, = preflight.Preparation(
        index, approved, (("q-a-1", TRAFFIC, "REFERENCE_IDENTIFICATION"),),
    ).references
    target = relationship.target
    assert index.paragraphs["b"][target.start:target.end] == "that traffic"
    assert rejected[LATTER][0].code == "invalid_reference_positions"

    other_id = "rw-ref-ambiguous-traffic"
    ambiguous = deepcopy(valid)
    ambiguous.update(id=other_id, quality="rejected", rejection_code="ambiguous_opportunity")
    ambiguous["reference"]["antecedent"] = None
    approved, rejected = preflight.approve_opportunities(
        preflight.PartialResponse(index.version, verdicts=(valid, ambiguous)), index,
        {TRAFFIC: candidates[TRAFFIC], other_id: candidates[TRAFFIC].model_copy(
            update={"id": other_id},
        )}, spec=blueprint.specs[0],
    )
    assert not approved
    assert any(defect.code == "multiple_defensible_antecedents" for defect in rejected[TRAFFIC])


def test_recorded_conflict_requires_grounded_dependency(campaign):
    _, index, blueprint = campaign
    candidates, response, pool, _ = qualification(campaign)
    assert all(not CONFLICT_PAIR.intersection(item.conflicts) for item in pool)
    _, _, links, _, _, audit = preflight.review_records(
        response, index, candidates, known_ids=candidates.keys(),
    )
    assert [row.reason for row in links] == ["duplicate_concept"]
    weak, = audit
    assert weak["code"] == "unsubstantiated_conflict"
    assert {weak["original"][key] for key in ("left", "right")} == CONFLICT_PAIR

    # A hypothetical dependent stem explicitly builds its answer on that specific premise.
    source, target = "rw-r05-para-e-role", "rw-r04-northern-implication"
    target_text = "the district's problems predate remote work"
    candidates[target] = candidates[target].model_copy(update={
        "concept": f"Use the finding that {target_text} to infer the limits of the policy.",
    })
    proof = dict(source=source, clue=target_text, sentence_id="e5", target_text=target_text)
    link = {**weak["original"], "support": proof,
            "explanation": "The first key gives the timing premise required by the other item."}
    for clue, expected in ((target_text, True), ("same topic", False)):
        revised = preflight.PartialResponse(
            index.version, verdicts=response.verdicts,
            conflicts=({**link, "support": {**proof, "clue": clue}},),
        )
        approved, _ = preflight.approve_opportunities(revised, index, candidates,
                                                      spec=blueprint.specs[0])
        row = next(item for item in approved if item.proposal.id == source)
        assert (target in row.conflicts) is expected


def test_recorded_incomplete_group_can_be_replaced_as_one_package(campaign):
    _, index, blueprint = campaign
    candidates, response, _, rejected = qualification(campaign)
    members = {"rw-r05-sentence-order", "rw-r05-consequence-ending"}
    assert members <= rejected.keys()
    assert preflight.revision_batch({id_: rejected[id_] for id_ in members}, 1) == {}
    shared = [candidates[id_].model_copy(update={
        "concept": "Match the letter's openings to their endings.",
    }) for id_ in members]
    valid, rejected = proposals(index, blueprint, shared)
    assert not valid and set(rejected) == members
    assert all("its own specific concept" in failure[0].expected for failure in rejected.values())
    revised = {
        id_: candidates[id_].model_copy(update={"task_id": "rw-revised-moves"}) for id_ in members
    }
    first = "rw-r05-sentence-order"
    revised[first] = revised[first].model_copy(update={
        "concept": "Complete the stem that introduces a complication with the relevant contrast.",
        "evidence_sentence_ids": ["f1", "f2", "f3"],
    })
    rows = tuple(
        {**row, "answer": "remote work is unevenly distributed across staff",
         "evidence_sentence_ids": ["f1", "f2", "f3"]} if row["id"] == first else row
        for row in response.verdicts if row["id"] in members
    )
    approved, rejected = preflight.approve_opportunities(
        preflight.PartialResponse(index.version, verdicts=rows), index, revised,
        spec=blueprint.specs[0],
    )
    assert not rejected
    assert {item.proposal.id for item in approved} == members
    assert {item.proposal.task_id for item in approved} == {"rw-revised-moves"}
    duplicate_keys = tuple({**row, "answer": rows[0]["answer"]} for row in rows)
    approved, rejected = preflight.approve_opportunities(
        preflight.PartialResponse(index.version, verdicts=duplicate_keys), index, revised,
        spec=blueprint.specs[0],
    )
    assert not approved
    assert {id_: defects[0].code for id_, defects in rejected.items()} == dict.fromkeys(
        members, "invalid_task_package",
    )


def test_original_and_corrected_allocation_deficits(campaign):
    data, index, blueprint = campaign
    candidates, response, approved, _ = qualification(campaign)
    verdicts = {row["id"]: row for row in response.verdicts}
    original = tuple(preflight.ApprovedOpportunity(
        proposal=candidates[id_],
        verdict=preflight.OpportunityVerdict.model_validate(verdicts[id_]),
        conflicts=next(([right] if id_ == left else [left] for left, right in
                        data["original_deficits"]["conflicts"] if id_ in {left, right}), []),
    ) for id_ in data["original_approved"])
    metadata = bank.passage_plan(blueprint)
    feedback = {}
    with pytest.raises(ReadingError, match=data["original_deficits"]["reason"]):
        select_opportunities(blueprint, metadata, original, feedback=feedback)
    assert {key: feedback[key] for key in data["original_deficits"] if key != "reason"} == {
        key: value for key, value in data["original_deficits"].items() if key != "reason"
    }

    with pytest.raises(ReadingError, match="no_feasible_allocation"):
        select_opportunities(blueprint, metadata, approved, feedback=feedback)
    assert feedback["question_shortfall"] == 1 and feedback["difficulty_shortfall"] == {"B1": 1}
    repaired, rejected = preflight.approve_opportunities(
        preflight.PartialResponse(index.version, verdicts=(corrected_traffic(verdicts[TRAFFIC]),)),
        index, {TRAFFIC: candidates[TRAFFIC]}, previous=approved, spec=blueprint.specs[0],
    )
    assert not rejected
    assert {item.proposal.id for item in repaired} == {item.proposal.id for item in approved} | {
        TRAFFIC,
    }
    selected = select_opportunities(blueprint, metadata, repaired)
    assert len(selected) == 10
    assert [item.proposal.id for item, _ in selected if item.proposal.difficulty == "B1"] == [
        TRAFFIC,
    ]


@pytest.mark.parametrize("available", [3, 4, 5])
def test_recorded_recovery_targets_b1_and_protects_reviews(campaign, available):
    data, index, blueprint = campaign
    calls = []
    budget = 2 + available
    attempts_left = dict.fromkeys(preflight.OPPORTUNITY_STAGES, 2) | {preflight.SUITABILITY: 0}
    first = deepcopy(data["discovery"]["opportunities"][:preflight.INITIAL_OPPORTUNITIES])
    review = deepcopy(data["review"])
    yes_no_statements = {
        "rw-yn-uneven-benefits": "The author regards remote work's benefits as reaching all staff.",
        SUBSIDY: "The author endorses the company's direct subsidy of local businesses.",
    }
    propositions = {}
    for row in first:
        if row["family"] in {"TRUE_FALSE_NOT_GIVEN", "YES_NO_NOT_GIVEN"}:
            row["judgment_proposition"] = (
                yes_no_statements.get(row["id"]) or row["concept"].removeprefix("Statement: ")
            )
            propositions[row["id"]] = row["judgment_proposition"]
    relations = {
        "True": "supported", "Yes": "supported", "False": "contradicted", "No": "contradicted",
        "Not Given": "unstated",
    }
    for row in review["verdicts"]:
        if row["id"] in propositions and row["answer"] in relations:
            row.update(judgment_relation=relations[row["answer"]],
                       searched_full_passage=row["answer"] == "Not Given", answer=None)
    original = next(row for row in first if row["id"] == TRAFFIC)
    original_verdict = next(row for row in review["verdicts"] if row["id"] == TRAFFIC)
    new_id = None

    def room(count):
        return count + len(calls) <= budget

    def request(schema, stage, packet, attempts, reserve, *, validate):
        nonlocal new_id
        assert room(1 + reserve) and attempts == attempts_left[stage]
        calls.append((stage, reserve))
        attempts_left[stage] -= 1
        if stage == preflight.PLANNING:
            if feedback := packet.get("allocation_feedback"):
                targets = feedback["targets"]
                assert targets["scoring_units"] == 1 and targets["difficulty"] == {"B1": 1}
                assert targets["competency_options"] == targets["family_options"] == []
                assert set(targets["broken_tasks"]["rw-match-discourse-moves"]) == {
                    "rw-r05-sentence-order", "rw-r05-consequence-ending",
                }
                assert len(feedback["approved"]) == 12
                assert {row["opportunity_id"] for row in packet["revision_targets"]} == {
                    TRAFFIC, "rw-b1-pandemic-shops", "rw-f3-remote-split", "rw-f3-fixed-site",
                }
                target = next(row for row in packet["revision_targets"]
                              if row["opportunity_id"] == TRAFFIC)
                new_id = target["replacement_id"]
                rows = [{**original, "id": new_id}]
            else:
                rows = first
            response = {**data["discovery"], "opportunities": rows}
        elif new_id:
            assert [row["id"] for row in packet["opportunities"]] == [new_id]
            assert len(packet["compare_to"]) == 12
            assert all("answer" not in row for row in packet["compare_to"])
            response = {**review, "conflicts": [], "passage_repairs": [],
                        "verdicts": [corrected_traffic({**original_verdict, "id": new_id})]}
        else:
            response = {**review, "passage_repairs": []}
        return validate(bank._validate_response(schema, response), packet)

    metadata = bank.passage_plan(blueprint)

    def prepare():
        return bank._prepare_passage(
            request, {**index.packet(), "frozen_passages": [data["passage"]],
                      "assessment_contract": preflight.passage_requirements(blueprint, {})},
            index, blueprint, metadata, attempts_left, room, lambda: None,
        )

    assert data["original_recovery"]["global_http_requests_remaining"] == 3
    initial = [(preflight.PLANNING, 3), (preflight.REVIEW, 2)]
    if available < 5:
        with pytest.raises(DraftFailure, match="no_feasible_allocation") as failure:
            prepare()
        revision = failure.value.defects[0].observed["content_plan_revision"]
        assert revision["difficulty_shortfall"] == {"B1": 1}
        assert revision["terminal_reason"] == "insufficient_requests_after_downstream_reserve"
        assert calls == initial
    else:
        preparation, allocation, authoring_reserve = prepare()
        validate_revision(blueprint, [allocation])
        assert allocation.opportunity_ids[allocation.difficulties.index("B1")] == new_id
        assert len(preparation.pool) == 13
        assert calls == initial + [(preflight.PLANNING, 4), (preflight.REVIEW, 3)]
        assert authoring_reserve == 2
        assert room(3) and not room(4)
