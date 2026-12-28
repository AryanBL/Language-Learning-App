import json
from copy import deepcopy
from pathlib import Path

import pytest

from app.assessment.reading import reviewer_benchmark

REPLAY = json.loads(
    (Path(__file__).parent / "fixtures" / "reading_corrected_review_replay.json").read_text(),
)


@pytest.mark.parametrize(
    ("name", "accepted", "code"),
    [
        ("clean", True, None),
        ("advisory", True, None),
        ("wrong_key", False, "review_disagreement"),
        ("unanswerable", False, "review_unanswerable"),
        ("leakage", False, "review_leakage"),
        ("ambiguous", True, None),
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

    result = reviewer_benchmark.run(replay, [case])[0]["runs"][0]
    assert result["schema_valid"] and result["contract_valid"]
    assert result["accepted"] is accepted
    assert result.get("review_error") == code
    if name == "ambiguous":
        assert result["decision"] == "incorrect_acceptance"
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
        return {"units": deepcopy(REPLAY["clean"]["units"])}, {}

    result = reviewer_benchmark.run(solve, [case], critic=critic)[0]["runs"][0]
    assert result["schema_valid"] and result["contract_valid"]
    assert result["answer_agreement"]["value"] == 1
    assert result["decision"] == "correct_rejection"
    assert result["review_error"] == "review_ambiguity"
    assert result["findings"]["true_positive"] == 1
