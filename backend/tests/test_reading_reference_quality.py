import json
from copy import deepcopy
from html import unescape
from pathlib import Path

import pytest
from pydantic import ValidationError
from test_reading_preflight import approve, distractor, locate, rejection_codes, verdict

from app.assessment.reading import bank, diagnostic, preflight
from app.assessment.reading.draft_contracts import DraftReference
from app.assessment.reading.sentences import FrozenPassageIndex

CASES = json.loads(
    (Path(__file__).parent / "fixtures" / "reading_gapgpt_c1_references.json").read_text(),
)


def campaign_candidate(case, index, number=0, occurrence=None):
    raw = deepcopy(case["planning"]["reference_candidates"][number])
    mention = raw["target"]
    target = locate(index, mention["paragraph"], mention["sentence_id"], mention["text"])
    if occurrence is not None:
        start = occurrence
        target.update(start=start, end=start + len(mention["text"]))
    raw["target"] = target
    raw["distractors"] = [distractor(text, target["sentence_id"]) for text in raw["distractors"]]
    return preflight.ReferenceCandidate.model_validate(raw)


def competing_symbols():
    return [
        preflight.CandidateDistractor(
            text=text,
            initial_plausibility=plausibility,
            shared_features="A singular means of giving collective memory public form.",
            elimination=elimination,
            evidence_sentence_ids=ids,
        )
        for text, plausibility, elimination, ids in (
            (
                "A brass plaque",
                "A physical marker could turn an event into a public symbol.",
                "The plaque fixes names in paragraph A. Paragraph D describes the flood mark "
                "that later residents consult when another storm comes.",
                ["a2", "d2", "d8"],
            ),
            (
                "A shared story",
                "A common account can carry a moral obligation forward.",
                "Paragraph C uses a story to explain belonging. Paragraph D's symbol "
                "is the mark residents keep on the wall for years.",
                ["c2", "d2", "d5"],
            ),
            (
                "A ceremony",
                "A commemorative practice can transform an event into a symbol.",
                "Paragraph E assigns the ceremony a silencing role. Residents' shared duty "
                "in the flood example comes from the line on the wall.",
                ["e6", "d5", "d8"],
            ),
        )
    ]


def campaign_verdict(candidate, raw):
    """Attach the recorded judgments to current option IDs and keep the original explanations."""
    by_text = {row["text"]: row for row in raw["distractors"]}
    row = verdict(candidate)
    return row.model_copy(
        update={
            "explanation": raw["explanation"],
            "resolved_antecedent": preflight.Mention.model_validate(raw["resolved_antecedent"]),
            "distractors": [
                item.model_copy(
                    update={
                        "semantically_compatible": by_text[text]["plausible"],
                        "contextually_plausible": by_text[text]["plausible"],
                        "difficulty_appropriate": by_text[text]["plausible"],
                        "ruled_out": by_text[text]["ruled_out"],
                        "explanation": by_text[text]["explanation"],
                    }
                )
                for item in row.distractors
                if (text := preflight.review_options(candidate)[item.option_id]) in by_text
            ],
        }
    )


@pytest.mark.parametrize("count", (2, 3))
def test_exact_highlight_with_repeated_unicode_and_punctuation(count):
    sentence = "In Québec 📚, ‘it’ survived because Ana kept it"
    if count == 3:
        sentence += "—it mattered"
    source = {
        "slot": "passage-a",
        "title": "Notes & records",
        "paragraphs": [
            {"ref": "a", "text": "The record arrived.  " + sentence + ".\n"},
            {"ref": "b", "text": "Before anyone asked, Ana said it was safe. <u> remains literal."},
        ],
    }
    index = FrozenPassageIndex.freeze(source)
    packet = index.packet()
    case = CASES["remember"]
    matches = preflight._occurrences(index.sentences["a2"].text, "it")
    assert len(matches) == count
    coordinates = preflight.pronoun_coordinates(index)
    assert len([row for row in coordinates["a2"] if row[2] == "it"]) == count
    for number, match in enumerate(matches, 1):
        start = index.sentences["a2"].start + match.start()
        assert [start, start + 2, "it"] in coordinates["a2"]
        candidate = campaign_candidate(case, index)
        candidate.target = preflight.ReferenceTarget(
            paragraph="a",
            sentence_id="a2",
            text="it",
            start=start,
            end=start + 2,
        )
        rendered = preflight.highlighted_passage(index, candidate)
        assert rendered[0]["text"].count("<u>it</u>") == 1
        assert rendered[0]["text"].index("<u>it</u>") == start
        assert f"occurrence {number} of “it”" in preflight.reference_prompt(index, candidate)
        assert "<u>" not in rendered[1]["text"]
        assert [unescape(row["text"].replace("<u>it</u>", "it")) for row in rendered] == [
            row["text"] for row in source["paragraphs"]
        ]
    assert index.packet() == packet
    assert index.matches(source)


def test_offsets_are_exact_and_scoped_to_the_frozen_sentence_and_paragraph():
    case = CASES["streets"]
    index = FrozenPassageIndex.freeze(case["passage"])
    target = campaign_candidate(case, index, 2).target
    assert preflight.target_location(index, target) == (target.start, target.end)
    for change in (
        {"start": -1},
        {"end": len(index.paragraphs["d"]) + 1},
        {"start": target.start - 2, "end": target.start},
        {"sentence_id": "d6"},
        {"paragraph": "e"},
        {"text": "It"},
    ):
        assert preflight.target_location(index, target.model_copy(update=change)) is None
    clipped = locate(index, "d", "d7", "pre")
    assert (
        preflight.target_location(index, preflight.ReferenceTarget.model_validate(clipped)) is None
    )


def test_remember_preserves_the_line_and_rejects_answer_in_distractor_array():
    case = CASES["remember"]
    index = FrozenPassageIndex.freeze(case["passage"])
    assert index.version == case["planning"]["passage_version"] == case["review"]["passage_version"]
    candidate = campaign_candidate(case, index)
    (raw,) = case["review"]["verdicts"]
    assert raw["resolved_antecedent"]["text"] == "The line"
    assert len(raw["distractors"]) == 4
    with pytest.raises(ValidationError):
        preflight.ReferenceReviewResponse.model_validate(case["review"])
    review = campaign_verdict(candidate, raw)
    correct_id = next(
        key
        for key, text in preflight.review_options(candidate).items()
        if text == candidate.antecedent.text
    )
    polluted = review.model_copy(
        update={
            "distractors": [
                review.distractors[0].model_copy(update={"option_id": correct_id}),
                *review.distractors[1:],
            ]
        }
    )
    assert rejection_codes(approve(index, [candidate], polluted)[1]) == {
        candidate.id: {"reference_review_structure"},
    }
    redundant = review.model_dump()
    redundant["distractors"].append(polluted.distractors[0].model_dump())
    records = []
    packet = preflight.review_candidates(index, [candidate], {candidate.slot: "C1"})
    canonical = preflight.exclude_extra_resolved_option(
        {"passage_version": index.version, "verdicts": [redundant]},
        packet,
        records,
    )
    parsed = preflight.ReferenceReviewResponse.model_validate(canonical)
    assert parsed.verdicts == [review]
    assert len(redundant["distractors"]) == 4
    assert records == [
        {
            "rule": "exclude_extra_resolved_reference_option",
            "candidate_id": candidate.id,
            "option_id": correct_id,
        }
    ]
    approved, rejected = approve(index, [candidate], review)
    assert not approved
    assert review.resolved_antecedent == candidate.antecedent
    assert {defect.path for defect in rejected[candidate.id]} == {
        ("distractors", "B"),
        ("distractors", "C"),
        ("distractors", "D"),
    }
    assert "semantic_distractor_mismatch" in rejection_codes(rejected)[candidate.id]


def test_streets_replays_location_errors_and_museum_ownership():
    case = CASES["streets"]
    index = FrozenPassageIndex.freeze(case["passage"])
    assert index.version == case["planning"]["passage_version"]
    threshold, museum, memory = (campaign_candidate(case, index, i) for i in range(3))
    assert {candidate.slot for candidate in (threshold, museum, memory)} == {"q-a-10"}
    assert preflight.reference_issue(threshold, index) == "invalid_antecedent_location"
    assert preflight.mention_location(
        index,
        threshold.antecedent.model_copy(
            update={"text": "The threshold"},
        ),
    )
    unresolved = memory.model_copy(
        update={
            "target": memory.target.model_copy(
                update={"start": 0, "end": 0},
            )
        }
    )
    assert preflight.reference_issue(unresolved, index) == "ambiguous_target_occurrence"
    sentence = index.sentences["d7"]
    first, second = [
        sentence.start + m.start() for m in preflight._occurrences(sentence.text, "it")
    ]
    assert "power preserved <u>it</u> but because families kept it" in next(
        p["text"] for p in preflight.highlighted_passage(index, memory) if p["ref"] == "d"
    )
    second_memory = campaign_candidate(case, index, 2, occurrence=second)
    assert "power preserved it but because families kept <u>it</u>" in next(
        p["text"] for p in preflight.highlighted_passage(index, second_memory) if p["ref"] == "d"
    )
    assert preflight.target_location(index, memory.target) == (first, first + 2)
    (raw,) = case["review"]["verdicts"]
    review = campaign_verdict(museum, raw)
    assert review.resolved_antecedent.text == "the little museum"
    approved, rejected = approve(index, [museum], review)
    assert not approved
    assert {row.path for row in rejected[museum.id]} == {
        ("distractors", "B"),
        ("distractors", "C"),
        ("distractors", "D"),
    }
    assert all(
        row.grammatically_compatible and not row.semantically_compatible
        for row in review.distractors
    )
    assert "contained item" in " ".join(row.explanation for row in review.distractors)

    # A corrected location still needs independent resolution and viable alternatives.
    corrected = threshold.model_copy(
        update={
            "antecedent": threshold.antecedent.model_copy(
                update={"text": "The threshold"},
            )
        }
    )
    assert preflight.reference_issue(corrected, index) is None
    assert rejection_codes(
        approve(index, [corrected], verdict(corrected, decision="ambiguous"))[1]
    ) == {
        corrected.id: {"multiple_defensible_antecedents"},
    }


def test_same_sentence_candidates_keep_their_own_ids_and_frozen_occurrences():
    case = CASES["streets"]
    index = FrozenPassageIndex.freeze(case["passage"])
    first = campaign_candidate(case, index, 2)
    first.distractors = [
        preflight.CandidateDistractor.model_validate(distractor(text, sentence))
        for text, sentence in [
            ("a transcript", "c6"),
            ("a dominant account", "f3"),
            ("the record", "f3"),
        ]
    ]
    second = first.model_copy(
        update={
            "id": "ref-drawers",
            "target": campaign_candidate(
                case,
                index,
                2,
                occurrence=index.paragraphs["d"].index("it in drawers"),
            ).target,
        }
    )
    references, rejected = approve(index, [first, second], verdict(first), verdict(second))
    assert not rejected
    draft = DraftReference(
        family="REFERENCE_IDENTIFICATION",
        candidate_id=second.id,
        slot=second.slot,
        prompt="What does it refer to?",
        justification="The clause resumes memory.",
        expression=second.target.model_dump(include={"paragraph", "text"}),
        referent=second.antecedent.model_dump(include={"paragraph", "text"}),
        options=[
            {"ref": ref, "text": text}
            for ref, text in zip(
                "abcd",
                [second.antecedent.text, *(d.text for d in second.distractors)],
                strict=True,
            )
        ],
        answer="a",
        additional_anchors=[],
    )
    selected = preflight.select_reference(draft, references)
    assert selected.candidate == second
    assert preflight.approved_reference_issue(selected, index, "A2") == (
        "distractor_difficulty_mismatch"
    )
    stale = FrozenPassageIndex.freeze({**case["passage"], "title": "A later version"})
    assert preflight.approved_reference_issue(selected, stale, "C1") == "passage_version_mismatch"
    response = preflight.ReferenceReviewResponse(
        passage_version=index.version,
        verdicts=[verdict(first)],
    )
    with pytest.raises(bank.DraftFailure, match="passage_version_mismatch"):
        preflight.approve_references(response, stale, [first], {first.slot: "C1"})


@pytest.mark.parametrize(("level", "expected"), [("A2", True), ("C1", False)])
def test_clear_elimination_is_acceptable_at_a2_when_it_would_be_too_easy_at_c1(level, expected):
    case = CASES["remember"]
    index = FrozenPassageIndex.freeze(case["passage"])
    candidate = campaign_candidate(case, index).model_copy(
        update={"distractors": competing_symbols()}
    )
    requirement = {
        "slot": candidate.slot,
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": level,
    }
    (plan,) = preflight.slot_requirements({"questions": [requirement]}, {})
    assert ("clear contextual elimination" if expected else "discourse-level") in plan[
        "distractor_expectation"
    ]
    (packet,) = preflight.review_candidates(index, [candidate], {candidate.slot: level})
    assert packet["difficulty"] == level
    assert packet["distractor_expectation"] == plan["distractor_expectation"]
    row = verdict(candidate)
    row.distractors[0].difficulty_appropriate = expected
    references, rejected = approve(index, [candidate], row, difficulty=level)
    assert bool(references) == expected
    if not expected:
        assert rejection_codes(rejected) == {candidate.id: {"distractor_difficulty_mismatch"}}


@pytest.mark.parametrize(
    ("field", "code"),
    [
        ("grammatically_compatible", "grammatical_distractor_mismatch"),
        ("semantically_compatible", "semantic_distractor_mismatch"),
        ("contextually_plausible", "implausible_distractor"),
        ("ruled_out", "unruled_out_distractor"),
    ],
)
def test_review_defects_identify_only_the_affected_alternative(field, code):
    case = CASES["remember"]
    index = FrozenPassageIndex.freeze(case["passage"])
    candidate = campaign_candidate(case, index).model_copy(
        update={"distractors": competing_symbols()}
    )
    row = verdict(candidate)
    option_id = row.distractors[0].option_id
    target_text = preflight.review_options(candidate)[option_id]
    position = next(i for i, d in enumerate(candidate.distractors) if d.text == target_text)
    setattr(row.distractors[0], field, False)
    references, rejected = approve(index, [candidate], row)
    assert not references
    (defect,) = rejected[candidate.id]
    assert defect.code == code
    assert defect.path == ("distractors", "BCD"[position])
    row.distractors[0].evidence_sentence_ids = ["retired-sentence"]
    assert (
        "missing_distractor_support"
        in rejection_codes(
            approve(index, [candidate], row)[1],
        )[candidate.id]
    )


@pytest.mark.parametrize(
    "mode", ("all", "single", "changed_target", "failed_review", "exhausted", "no_room")
)
def test_gapgpt_reference_repair_uses_existing_stages_and_fresh_review(mode):
    case = CASES["remember"]
    index = FrozenPassageIndex.freeze(case["passage"])
    original = campaign_candidate(case, index)
    good = competing_symbols()
    archived_review = campaign_verdict(original, case["review"]["verdicts"][0])
    if mode == "single":
        original.distractors[1:] = good[1:]
    requirement = {
        "slot": original.slot,
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "C1",
    }
    requirements = preflight.slot_requirements({"questions": [requirement]}, {})
    planned = {
        "passage_version": index.version,
        "slots": [item for item in case["planning"]["slots"] if item["slot"] == original.slot],
        "reference_candidates": [original.model_dump()],
        "coherence_issue": None,
    }
    submitted = original
    plan_seen = []
    calls = []
    remaining = dict.fromkeys(preflight.STAGES, 2)
    if mode == "exhausted":
        remaining[preflight.PLANNING] = 1

    def request(schema, stage, data, attempts, reserve):
        nonlocal submitted
        assert attempts > 0
        remaining[stage] -= 1
        calls.append(schema)
        if schema is preflight.FeasibilityResponse:
            return schema.model_validate(planned)
        if schema is preflight.ReferenceRepairResponse:
            (plan,) = data["reference_repairs"]
            plan_seen.append(plan)
            ids = {row["path"][1] for row in plan["defects"]}
            assert ids == ({"B"} if mode == "single" else set("BCD"))
            assert data["frozen_passages"] == [case["passage"]]
            patch = schema(
                passage_version=index.version,
                repairs=[
                    preflight.ReferencePatch(
                        id=original.id,
                        target=original.target if mode == "changed_target" else None,
                        antecedent=None,
                        context_sentence_ids=None,
                        distractors=[
                            preflight.DistractorReplacement(option_id=key, distractor=item)
                            for key, item in zip("BCD", good, strict=True)
                            if key in ids
                        ],
                    )
                ],
            )
            if mode != "changed_target":
                (submitted,) = preflight.apply_reference_repairs(
                    patch,
                    index,
                    {original.id: original},
                    {original.id: plan},
                )
            return patch
        (tested,) = data["reference_candidates"]
        assert data["passage_version"] == index.version
        assert tested["target"] == original.target.model_dump()
        assert "antecedent" not in tested and "distractors" not in tested
        assert "<u>It</u> supported the reason" in next(
            row["text"] for row in tested["passage"]["paragraphs"] if row["ref"] == "d"
        )
        first = calls.count(schema) == 1
        review = verdict(submitted)
        if first and mode != "single":
            review = archived_review
        if first and mode == "single" or not first and mode == "failed_review":
            fault = next(
                item
                for item in review.distractors
                if preflight.review_options(submitted)[item.option_id]
                == submitted.distractors[0].text
            )
            fault.semantically_compatible = False
        return schema(passage_version=index.version, verdicts=[review])

    failures = []
    data = {"frozen_passages": [case["passage"]], **index.packet()}
    if mode in {"all", "single"}:
        prepared = bank._prepare_passage(
            request,
            data,
            index,
            requirements,
            remaining,
            lambda _: True,
            lambda failure, **_: failures.append(failure),
        )
        (item,) = prepared.references
        assert item.candidate.id == original.id and item.candidate.slot == original.slot
        assert (
            item.candidate.target == original.target
            and item.candidate.antecedent == original.antecedent
        )
        assert item.candidate.distractors == good
        assert item.difficulty == "C1" and prepared.index.matches(case["passage"])
        assert calls[-1] is preflight.ReferenceReviewResponse
        assert not failures
    else:
        with pytest.raises(bank.DraftFailure, match="infeasible_question_slot"):
            bank._prepare_passage(
                request,
                data,
                index,
                requirements,
                remaining,
                lambda _: mode != "no_room",
                lambda failure, **_: failures.append(failure),
            )
        if mode == "changed_target":
            assert [str(error) for error in failures] == ["refinement_scope"]
        if mode in {"exhausted", "no_room"}:
            assert calls == [preflight.FeasibilityResponse, preflight.ReferenceReviewResponse]
            assert not plan_seen
    assert calls.count(preflight.ReferenceRepairResponse) <= 1


def test_repaired_locations_can_change_only_the_declared_metadata():
    case = CASES["streets"]
    index = FrozenPassageIndex.freeze(case["passage"])
    threshold = campaign_candidate(case, index)
    memory = campaign_candidate(case, index, 2)
    memory.target = memory.target.model_copy(update={"start": 0, "end": 0})
    candidates = [threshold, memory]
    defects = {
        candidate.id: preflight.reference_defects(candidate, index) for candidate in candidates
    }
    plan = preflight.repair_plan(candidates, defects, [], {threshold.slot: "C1"})
    second = index.paragraphs["d"].index("it in drawers")
    patch = preflight.ReferenceRepairResponse.model_validate(
        {
            "passage_version": index.version,
            "repairs": [
                {
                    "id": threshold.id,
                    "target": None,
                    "antecedent": threshold.antecedent.model_dump() | {"text": "The threshold"},
                    "context_sentence_ids": None,
                    "distractors": [],
                },
                {
                    "id": memory.id,
                    "target": memory.target.model_dump() | {"start": second, "end": second + 2},
                    "antecedent": None,
                    "context_sentence_ids": None,
                    "distractors": [
                        {"option_id": "D", "distractor": distractor("the record", "f3")},
                    ],
                },
            ],
        }
    )
    fixed_threshold, fixed_memory = preflight.apply_reference_repairs(
        patch,
        index,
        {candidate.id: candidate for candidate in candidates},
        plan,
    )
    assert preflight.reference_issue(fixed_threshold, index) is None
    assert preflight.reference_issue(fixed_memory, index) is None
    assert fixed_memory.target.start == second
    assert fixed_memory.antecedent == memory.antecedent
    assert fixed_memory.distractors[:2] == memory.distractors[:2]
    with pytest.raises(bank.DraftFailure, match="passage_version_mismatch"):
        preflight.apply_reference_repairs(
            patch.model_copy(update={"passage_version": "stale"}),
            index,
            {candidate.id: candidate for candidate in candidates},
            plan,
        )


def test_diagnostic_reports_blocking_stage_and_trace_wide_counts():
    result = diagnostic.outcome(
        {
            "status": "rejected",
            "provenance": {
                "stages": {"passage_length_check": "passed", "question_feasibility": "failed"},
                "defects": [{"category": "structural", "stage": "question_feasibility"}],
                "recovery_events": [{"stage": "passage_length_check"}],
                "call_counts": {"passage": 1, "question_feasibility": 1},
                "trace_call_counts": {"passage": 2, "length_repair": 1, "question_feasibility": 2},
            },
        }
    )
    assert result["passage_valid"]
    assert result["first_failing_stage"] == "question_feasibility"
    assert result["resource_accounting"]["call_counts"] == {
        "passage": 2, "length_repair": 1, "question_feasibility": 2,
    }
