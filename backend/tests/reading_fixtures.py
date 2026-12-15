"""Synthetic V2 modules for contract and application tests only."""

import json

from app.assessment.reading import bank
from app.assessment.reading.contracts import Candidate
from app.assessment.reading.draft_contracts import GenerationDraft
from app.assessment.reading.fixtures import blind_draft, blind_result, draft_from_candidate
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
        self.index = 0
        self.draft = None
        self.generation_count = 0

    def complete(self, schema, operation, data, system):
        defect = self.defects[self.index] if self.index < len(self.defects) else None
        self.index += 1
        self.calls.append((operation, data, system))
        if defect == "malformed":
            return {"unknown": "invalid"}, "fixture-generation", {}
        if operation == "review":
            assert "private_answers" not in str(data)
            assert "previous_content" not in data and "previous_draft" not in data
            assert self.draft
            return (
                blind_draft(self.draft, disagreement=defect == "disagreement"),
                ("fixture-blind-review"),
                {"total_tokens": 1},
            )
        if operation == "refine":
            self.draft = GenerationDraft.model_validate(data["previous_draft"])
        else:
            ctx = load_reading_skill(
                operation,
                data["language"],
                data["blueprint_id"],
                data["blueprint_version"],
            )
            allocations = [
                Allocation(
                    genre=p["genre"],
                    topic=p["topic"],
                    families=[q["family"] for q in p["questions"]],
                    competencies=[q["competency"] for q in p["questions"]],
                )
                for p in data["slots"]
            ]
            self.draft = draft_from_candidate(
                synthetic(
                    ctx,
                    seed=self.seed + self.generation_count,
                    allocations=allocations,
                ),
                data["slots"],
            )
            self.generation_count += 1
        return self.draft.model_dump(), "fixture-generation", {"total_tokens": 1}


def stock(db, language, blueprint, seed=1, *, semantic=None):
    provider = FakeProvider(seed=seed)
    result = bank.generate(db, language, blueprint, provider, semantic=semantic, fixture=True)
    assert result.module_id, result.reasons
    row = db.execute(
        """SELECT language, blueprint_id, blueprint_version, skill_version,
        public_module, frozen_keys FROM reading_modules WHERE id=%s""",
        (result.module_id,),
    ).fetchone()
    return result.module_id, Candidate.model_validate(
        {
            "candidate_id": result.module_id,
            "skill_version": row["skill_version"],
            "contract_id": "reading-module-candidate",
            "contract_version": "1.0.0",
            "public": row["public_module"],
            "private_answers": row["frozen_keys"],
            "generation": {"rationale": "Synthetic test data", "replaces_candidate_id": None},
        }
    )
