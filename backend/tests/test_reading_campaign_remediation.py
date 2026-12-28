import json
from copy import deepcopy
from pathlib import Path

import pytest

from app.assessment.reading import bank, reviewer_benchmark, scope
from app.config import get_settings

REPLAY = json.loads(
    (Path(__file__).parent / "fixtures" / "reading_corrected_review_replay.json").read_text(),
)


def test_recorded_c1_repairs_reach_range_before_a_separate_draft_fails_length():
    fixture = Path(__file__).parent / "fixtures" / "reading_corrected_c1_passage_replay.json"
    replay = json.loads(fixture.read_text())
    ctx = bank.load_blueprint_contexts("en", "C1", "2.6.0", skill_version="2.6.0")["generate"]
    slots = bank.slot_table(ctx, bank.select_allocations(ctx.blueprint))
    data = {"slots": slots}
    original = scope.PassageResponse.model_validate(
        bank._unpack_generation_slots(replay["initial"], slots, passage_only=True, records=[]),
    )
    patches = iter(replay["repairs"])
    repairs = []

    def ask(schema, operation, packet):
        assert schema is scope.ParagraphRepair and operation == "generate"
        repairs.append(packet["passage_repair"]["original_words"])
        passage = scope.PassageResponse.model_validate({"passages": packet["previous_passages"]})
        patch = schema.model_validate(next(patches))
        return bank._apply_passage_repair(passage, patch, packet)

    frozen = bank._repair_passage(
        ask, lambda _: True, lambda *args, **kwargs: None, data,
        get_settings().model_copy(update={"reading_length_repairs": 2}), slots[0], original,
    )
    assert repairs == [247, 532]
    assert bank._passage_metrics(frozen.model_dump()["passages"])["passage_words"] == 623
    separate = scope.PassageResponse.model_validate(bank._unpack_generation_slots(
        replay["next_candidate"], slots, passage_only=True, records=[],
    ))
    assert bank._passage_metrics(separate.model_dump()["passages"])["passage_words"] == 553


@pytest.mark.parametrize(
    ("name", "accepted", "code"),
    [
        ("clean", True, None),
        ("advisory", True, None),
        ("wrong_key", False, "review_disagreement"),
        ("unanswerable", False, "review_unanswerable"),
        ("leakage", False, "review_leakage"),
        ("ambiguous", False, "review_ambiguity"),
    ],
)
def test_recorded_reviews_keep_contract_and_semantic_results_separate(name, accepted, code):
    case = next(case for case in reviewer_benchmark.CASES if case.name == name)

    def replay(schema, operation, packet, system):
        assert operation == "review"
        assert not {"correct_answer", "private_answers", "selected_evidence"} & packet.keys()
        assert all(
            not {"answer", "justification", "evidence"} & question.keys()
            for question in packet["public"]["questions"]
        )
        return deepcopy(REPLAY[name]), {}

    result = reviewer_benchmark.run(replay, [case], historical_scope=True)[0]["runs"][0]
    assert result["schema_valid"] and result["contract_valid"]
    assert result["accepted"] is accepted
    assert result.get("review_error") == code
    if name == "ambiguous":
        assert result["decision"] == "correct_rejection"
        assert result["findings"]["false_negative"] == 1


def test_reported_ambiguity_blocks_even_when_answers_agree():
    case = next(case for case in reviewer_benchmark.CASES if case.name == "multiple_answers")

    def critic(schema, operation, packet, system):
        assert operation == "critique"
        question = next(q for q in packet["public"]["questions"] if q["slot"] == "q-a-5")
        assert "Test a staffed evening at one branch first." in [
            option["text"] for option in question["options"]
        ]
        return {
            "quality": REPLAY["clean"]["quality"],
            "findings": [{
                "dimension": "ambiguity", "severity": "blocking", "affected": ["q-a-5"],
                "reason": "Two options describe the proposed limited trial at one branch.",
            }],
        }, {}

    def solve(schema, operation, packet, system):
        assert operation == "solve"
        units = deepcopy(REPLAY["clean"]["units"])
        units["q-a-5"]["evidence"]["sentence_ids"].append("h4")
        return {"units": units}, {}

    result = reviewer_benchmark.run(solve, [case], critic=critic)[0]["runs"][0]
    assert result["schema_valid"] and result["contract_valid"]
    assert result["answer_agreement"]["value"] == 1
    assert result["decision"] == "correct_rejection"
    assert result["review_error"] == "review_ambiguity"
    assert result["findings"]["true_positive"] == 1


@pytest.mark.parametrize(
    ("citations", "contract_valid", "expected_counts"),
    [
        (["f3", "g3"], True, (2, 0, 0)),
        (["f3", "g1"], True, (1, 1, 1)),
        (["f3", "g3", "g4"], True, (2, 1, 0)),
        (["f3"], False, None),
        (["f3", "g99"], False, None),
    ],
)
def test_synthesis_evidence_requires_both_relevant_contributions(
    citations, contract_valid, expected_counts,
):
    def replay(schema, operation, packet, system):
        passage = packet["public"]["passages"][0]
        assert {p["ref"] for p in passage["paragraphs"]} >= {"f", "g"}
        assert {"f3", "g3"} <= set(passage["sentence_ids"])
        value = deepcopy(REPLAY["clean"])
        value["units"]["q-a-5"]["evidence"]["sentence_ids"].append("h4")
        value["units"]["q-a-10"]["evidence"] = {
            "kind": "text", "anchors": [], "sentence_ids": citations,
        }
        return value, {}

    clean = reviewer_benchmark.CASES[0]
    result = reviewer_benchmark.run(replay, [clean])[0]["runs"][0]
    assert result["contract_valid"] is contract_valid
    if expected_counts is None:
        assert "evidence" not in result
        return
    tp, fp, fn = expected_counts
    # The other items contribute eleven matches, including the paragraph h claim.
    assert result["evidence"] == {
        "true_positive": 11 + tp, "false_positive": fp, "false_negative": fn,
    }
    assert result["evidence_precision"]["value"] == (11 + tp) / (11 + tp + fp)
    assert result["evidence_recall"]["value"] == (11 + tp) / (11 + tp + fn)


def test_current_benchmark_applies_frozen_whole_passage_evidence_contract():
    result = reviewer_benchmark.run(
        lambda *_: (deepcopy(REPLAY["clean"]), {}), [reviewer_benchmark.CASES[0]],
    )[0]["runs"][0]
    assert result["schema_valid"] and not result["contract_valid"]
    assert result["review_error"] == "whole_passage_evidence"


def test_aligned_citations_do_not_credit_incomplete_or_overbroad_quotes():
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    assembly = reviewer_benchmark._assemble(raw, ctx, allocations, slots)
    passage = assembly.questions["q-a-1"].passage
    paragraph = passage.paragraphs["a"]
    a1 = passage.sentences["a1"]
    a2 = passage.sentences["a2"]

    def location(start, end):
        return (passage.public["id"], paragraph["id"], start, end)

    expected = ({location(0, len("On King Street,"))}, set(), False, False)
    actual = ({
        location(a1.start, a2.end),
        location(0, len("On King Street,")),
    }, set(), False, False)
    assert reviewer_benchmark._evidence_counts(actual, expected, passage, {}) == {
        "true_positive": 1, "false_positive": 1, "false_negative": 0,
    }
    actual = ({location(0, len("On King"))}, set(), False, False)
    assert reviewer_benchmark._evidence_counts(actual, expected, passage, {}) == {
        "true_positive": 0, "false_positive": 1, "false_negative": 1,
    }
