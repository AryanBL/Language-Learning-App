"""Synthetic V2 modules for contract and application tests only."""

import json

from app.assessment.reading import bank
from app.assessment.reading.contracts import Candidate
from app.assessment.reading.fixtures import blind_result
from app.assessment.reading.fixtures import synthetic as synthetic
from app.assessment.reading.skill import ROOT, Allocation, load_reading_skill

VERSION = "1.0.0"

def authored(example):
    public = json.loads((ROOT / "examples/valid" / f"{example}-public.json").read_text())
    payload = json.loads((ROOT / "examples/valid" / f"{example}-private.json").read_text())
    payload.pop("generation_metadata")
    for key in payload["private_answers"]:
        key["evidence"] = {
            "searched_paragraph_ids": [],
            "support_absent": None,
            "contradiction_absent": None,
            **key["evidence"],
        }
        key.setdefault("normalization", None)
        if key["normalization"]:
            key["normalization"]["surrounding_punctuation"] = ""
    return Candidate.model_validate(
        {
            **payload,
            "public": public,
            "generation": {"rationale": "Authored skill example", "replaces_candidate_id": None},
        }
    )


def correct_responses(candidate):
    return {
        entry["unit_id"]: {"status": "answered", "answer": entry["answer"]}
        for entry in blind_result(candidate)["units"]
    }


class FakeProvider:
    def __init__(self, *, seed=1, defects=()):
        self.seed = seed
        self.defects = list(defects)
        self.calls = []
        self.generated = {}

    def complete(self, schema, operation, data, system):
        defect = self.defects.pop(0) if self.defects else None
        self.calls.append((operation, data, system))
        if defect == "malformed":
            return {"unknown": "invalid"}, "fixture-generation", {}
        if operation == "review":
            assert "private_answers" not in str(data)
            assert "previous_content" not in data and "rejected_candidate" not in data
            candidate = next(
                c for c in self.generated.values() if c.public.model_dump() == data["public"]
            )
            value = blind_result(candidate)
            if defect == "disagreement":
                value["units"][0]["answer"] = "wrong"
            return value, "fixture-blind-review", {"total_tokens": 1}
        ctx = load_reading_skill(operation, data["language"], data["blueprint_id"], VERSION)
        previous = data.get("rejected_candidate")
        candidate = synthetic(
            ctx,
            seed=self.seed + len(self.generated),
            allocations=[Allocation.model_validate(row) for row in data["allocations"]],
            candidate_id=data["candidate_id"],
            replaces=previous["candidate_id"] if previous else None,
        )
        if previous:
            # Alternate passages and units need fresh IDs.
            candidate = type(candidate).model_validate_json(
                candidate.model_dump_json().replace("passage-", "replacement-")
            )
        self.generated[candidate.candidate_id] = candidate
        return candidate.model_dump(), "fixture-generation", {"total_tokens": 2}


def stock(db, language, blueprint, seed=1, *, semantic=None):
    provider = FakeProvider(seed=seed)
    result = bank.generate(db, language, blueprint, provider, semantic=semantic, fixture=True)
    assert result.module_id, result.reasons
    return result.module_id, provider.generated[result.module_id]
