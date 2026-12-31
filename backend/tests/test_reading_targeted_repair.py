from copy import deepcopy

import pytest
from test_reading_attempt_logging import Content
from test_reading_attempt_logging import local_bank as _local_bank

from app.assessment.reading import bank, preflight

local_bank = _local_bank


def finding(response, dimension, slots, reason, **details):
    response["findings"].append({
        "dimension": dimension, "affected": slots, "severity": "major",
        "reason": reason, **details,
    })
    if dimension == "leakage":
        response["quality"]["free_of_cross_item_leakage"] = False


class RepairScenario(Content):
    def __init__(self, mode):
        super().__init__()
        self.mode = mode
        self.reviews = []
        self.repairs = []
        self.target = None
        self.dependent = None

    def complete(self, schema, operation, data, system):
        response, model, usage = super().complete(schema, operation, data, system)
        stage = data.get("segment", operation)
        if self.mode == "reference":
            self.reference_fixture(stage, data, response)
        if self.mode == "reference_option":
            self.reference_option_fixture(stage, data, response)
        if stage == "review":
            self.check_or_reject(data["public"], response)
        if stage == "refine":
            self.repair(data, response)
        return response, model, usage

    def _add_reference_alternative(self, data, response):
        def span(phrase):
            sentence = next(s for s in data["sentence_index"] if phrase in s["text"])
            return {"sentence_id": sentence["id"], "text": phrase}

        source = next(q for q in response["opportunities"]
                      if q["family"] == "REFERENCE_IDENTIFICATION")
        target, antecedent = span("This scanner"), span("A scanner")
        candidate = {
            **source, "id": "ref-inspector", "concept": "What the scanner phrase identifies",
            "evidence_sentence_ids": [antecedent["sentence_id"], target["sentence_id"]],
        }
        response["opportunities"].append(candidate)
        self.fixture.opportunities[candidate["id"]] = (
            preflight.Opportunity.model_validate(candidate)
        )
        self.fixture.opportunity_answers[candidate["id"]] = {
            "answer": "A scanner",
            "reference": {
                "kind": "nominal", "target": target, "antecedent": antecedent,
                "relationship": "The demonstrative phrase resumes the scanner on the desk.",
            },
        }

    def reference_option_fixture(self, stage, data, response):
        if stage == "passage":
            response["passages"][0]["paragraphs"][1]["text"] += " A journal stayed closed."

    def reference_fixture(self, stage, data, response):
        if stage == "passage":
            response["passages"][0]["paragraphs"][1]["text"] += (
                ". A scanner stood on the desk. This scanner recorded the seals."
            )
        elif stage == preflight.PLANNING:
            self._add_reference_alternative(data, response)
        elif stage == preflight.REVIEW:
            next(row for row in response["verdicts"] if row["id"] == "ref-inspector")[
                "quality"
            ] = "adequate"

    def check_or_reject(self, public, response):
        if self.reviews:
            assert public["passages"] == self.reviews[0]["passages"]
            fixed = {self.target}
            if self.mode == "dependencies" and len(self.repairs) >= 2:
                fixed.add(self.dependent)
            assert [q for q in public["questions"] if q["slot"] not in fixed] == [
                q for q in self.reviews[0]["questions"] if q["slot"] not in fixed
            ]
        self.reviews.append(deepcopy(public))
        if len(self.reviews) == 2 and self.mode == "dependencies":
            finding(
                response, "leakage", [self.target, self.dependent],
                "One prompt now supplies the answer to the other.",
                relationship="answer_leakage",
            )
        if len(self.reviews) != 1 and self.mode != "persistent":
            return
        target = next(row for row in public["questions"] if {
            "distractor": row["family"] == "MULTIPLE_CHOICE",
            "distractor_drift": row["family"] == "MULTIPLE_CHOICE",
            "evidence": row["family"] == "SHORT_ANSWER",
            "reference": row["family"] == "REFERENCE_IDENTIFICATION",
            "reference_option": row["family"] == "REFERENCE_IDENTIFICATION",
            "synthesis": row["competency"] == "R09",
            "dependencies": row["family"] == "SHORT_ANSWER",
            "budget": row["family"] == "SHORT_ANSWER",
            "persistent": row["family"] == "SHORT_ANSWER",
        }[self.mode])
        self.target = target["slot"]
        unit = next(row for row in response["units"] if row["question"] == self.target)
        if self.mode in {"distractor", "distractor_drift"}:
            evaluations = unit["option_evaluations"]
            next(row for row in evaluations if row["option"] == "b").update(
                support="supported", defensible=True, partially_correct=True, ambiguous=True,
                explanation="Option b expresses a competing reading of the same criterion.",
            )
            response["units"][response["units"].index(unit)] = {
                "question": self.target, "family": "UNSOLVED", "reason": "ambiguous",
                "explanation": "Options a and b are both defensible.",
                "option_evaluations": evaluations,
            }
            response["findings"].append({
                "dimension": "ambiguity", "severity": "blocking", "affected": [self.target],
                "reason": "Option b is a second answer to the existing stem.",
            })
            response["quality"]["distractors_plausible"] = False
            finding(response, "distractors", [self.target], "One option is defensible.")
        elif self.mode == "evidence":
            finding(response, "evidence", [self.target], "The key needs a more precise citation.")
        elif self.mode == "reference":
            finding(response, "reference", [self.target], "The original target is ambiguous.")
        elif self.mode == "reference_option":
            option = next(o for o in unit["option_evaluations"] if o["option"] == "b")
            option.update(
                support="supported", defensible=True, ambiguous=True,
                explanation="The cabinet can also fill the intended semantic role.",
            )
        elif self.mode == "synthesis":
            unit["synthesis"]["requires_combination"] = False
            unit["synthesis"]["explanation"] = "One paragraph can answer this alone."
        else:
            finding(response, "clarity", [self.target], "The prompt needs an explicit criterion.")
            if self.mode == "dependencies":
                self.dependent = next(row["slot"] for row in public["questions"]
                                      if row["family"] == "MULTIPLE_CHOICE")
                response["findings"].append({
                    "dimension": "dependency", "severity": "advisory",
                    "relationship": "shared_evidence", "affected": [self.target, self.dependent],
                    "reason": "The questions draw on a shared passage location.",
                })

    def repair(self, data, response):
        self.repairs.append(deepcopy(data))
        changes = response["questions"]
        if self.mode in {"distractor", "distractor_drift"}:
            changes[self.target]["options"][1]["text"] = "A new plausible alternative."
            if self.mode == "distractor_drift":
                changes[self.target]["options"][2]["text"] = "An unauthorized option change."
        elif self.mode == "evidence":
            old = changes[self.target]["evidence"]["anchors"][0]
            sentence = next(row for row in data["sentence_index"]
                            if row["paragraph"] == old["paragraph"] and old["text"] in row["text"])
            changes[self.target]["evidence"].update(anchors=[], sentence_ids=[sentence["id"]])
        elif self.mode == "reference":
            reference, = data["approved_references"]
            assert reference["id"].startswith("s-")
            assert reference["antecedent"]["sentence_id"]
            assert {"start", "end"}.isdisjoint(reference["target"])
            assert {"start", "end"}.isdisjoint(reference["antecedent"])
            question = changes[self.target]
            question.update(
                candidate_id=reference["id"],
                expression={k: reference["target"][k] for k in ("paragraph", "text")},
                referent={k: reference["antecedent"][k] for k in ("paragraph", "text")},
                options=[
                    {"ref": ref, "text": text}
                    for ref, text in zip(
                        "abcd", [reference["antecedent"]["text"], "The cabinet", "the ledger",
                                 "the noticeboard"],
                        strict=True,
                    )
                ],
            )
        elif self.mode == "reference_option":
            reference, = data["approved_references"]
            assert reference["id"] == changes[self.target]["candidate_id"]
            option = next(row for row in changes[self.target]["options"] if row["ref"] == "b")
            option["text"] = "A journal"
        else:
            for question in changes.values():
                question["prompt"] += f" Apply reading criterion {len(self.repairs)}."
        updated = self.fixture.draft.model_dump()
        updated["questions"] = [changes.get(q["slot"], q) for q in updated["questions"]]
        self.fixture.draft = bank.scoped.GenerationResponse.model_validate(updated)


@pytest.mark.parametrize(("band", "mode", "action"), [
    ("B2", "distractor", "replace_distractor"),
    ("C1", "evidence", "correct_evidence"),
    ("B2", "reference", "replace_opportunity"),
    ("B2", "reference_option", "replace_distractor"),
    ("C1", "synthesis", "reconstruct_synthesis"),
    ("B2", "dependencies", "rewrite_prompt"),
])
def test_targeted_repair_uses_frozen_source_and_fresh_full_review(local_bank, band, mode, action):
    scenario = RepairScenario(mode)
    result = bank.generate(
        local_bank, "en", band, scenario, fixture=True,
    )
    assert result.module_id, result.reasons
    expected = [*preflight.STAGES, "questions", "review", "refine", "review"]
    if mode == "dependencies":
        expected += ["refine", "review"]
    assert scenario.calls == ["passage", *expected]
    request = scenario.repairs[0]
    assert request["repair_scope"] == [scenario.target]
    record = request["defects"][0]
    assert record["repair_action"] == action
    assert record["slot_id"] == scenario.target and record["question_id"]
    assert all(record[name] for name in (
        "family", "competency", "difficulty", "required_correction", "passage_context",
        "immutable_fields", "supporting_evidence", "reviewer_explanation",
    ))
    if mode in {"distractor", "reference_option"}:
        before, after = [
            next(q for q in value["questions"] if q["slot"] == scenario.target)
            for value in scenario.reviews
        ]
        assert before["prompt"] == after["prompt"] and before["id"] == after["id"]
        assert [o for o in before["options"] if o["ref"] != "b"] == [
            o for o in after["options"] if o["ref"] != "b"
        ]
        if mode == "reference_option":
            assert before["expression"] == after["expression"]
    rows = local_bank.execute(
        "SELECT status, candidate, provenance, frozen_keys FROM reading_modules "
        "ORDER BY generated_at",
    ).fetchall()
    initial = rows[0]["candidate"]
    final = rows[-1]
    assert final["status"] == "accepted"
    fixed_ids = {row["id"] for row in scenario.reviews[0]["questions"]
                 if row["slot"] not in {scenario.target, scenario.dependent}}
    assert [row for row in initial["private_answers"] if row["unit_id"] in fixed_ids] == [
        row for row in final["frozen_keys"] if row["unit_id"] in fixed_ids
    ]
    if mode == "dependencies":
        assert set(scenario.repairs[1]["repair_scope"]) == {scenario.target, scenario.dependent}
        assert any(
            defect["code"] == "review_leakage"
            for defect in final["provenance"]["refinement_history"][0]["new_defects"]
        )


@pytest.mark.parametrize(("band", "mode", "repairs"), [
    ("B2", "budget", 0), ("C1", "persistent", 2),
])
def test_offline_lifecycle_rejects_exhausted_or_persistent_repairs(
    local_bank, monkeypatch, band, mode, repairs,
):
    monkeypatch.setenv("READING_CANDIDATE_ATTEMPTS", "1")
    monkeypatch.setenv("READING_QUESTION_REFINEMENTS", "2")
    bank.get_settings.cache_clear()
    if mode == "budget":
        monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "6")
        bank.get_settings.cache_clear()
    scenario = RepairScenario(mode)
    result = bank.generate(
        local_bank, "en", band, scenario, fixture=True,
    )
    assert result.module_id is None and result.reasons[-1] == "review_clarity"
    assert scenario.calls.count("passage") == 1
    assert scenario.calls.count("refine") == repairs
    assert scenario.calls.count("review") == 1 + (repairs if mode == "persistent" else 0)
    row = local_bank.execute(
        "SELECT status, provenance FROM reading_modules ORDER BY generated_at DESC LIMIT 1",
    ).fetchone()
    assert row["status"] == "rejected"
    assert row["provenance"]["refinement_exhausted"]["scope"] == [scenario.target]


def test_distractor_repair_discards_changes_outside_the_repair_plan():
    from test_reading_reviewer_refinement import RecordingBank

    scenario, store = RepairScenario("distractor_drift"), RecordingBank()
    result = bank.generate(store, "en", "C1", scenario, fixture=True)
    assert result.module_id, result.reasons
    assert scenario.calls.count("refine") == 1
    before, after = [
        next(q for q in packet["questions"] if q["slot"] == scenario.target)
        for packet in scenario.reviews
    ]
    assert next(o for o in after["options"] if o["ref"] == "b")["text"] == (
        "A new plausible alternative."
    )
    assert [o for o in before["options"] if o["ref"] != "b"] == [
        o for o in after["options"] if o["ref"] != "b"
    ]


@pytest.mark.parametrize("mode", ["reference", "reference_option"])
def test_reference_replacements_use_the_approved_pool_with_fresh_review(mode):
    from test_reading_reviewer_refinement import RecordingBank

    scenario, store = RepairScenario(mode), RecordingBank()
    result = bank.generate(store, "en", "B2", scenario, fixture=True)
    assert result.module_id, result.reasons
    assert scenario.calls == [
        "passage", *preflight.STAGES, "questions", "review", "refine", "review",
    ]
    repair, = scenario.repairs
    defect = repair["defects"][0]
    if mode == "reference":
        assert defect["replacement_opportunity_id"] == "ref-inspector"
    else:
        assert "replacement_opportunity_id" not in defect
    before, after = scenario.reviews
    assert before["passages"] == after["passages"]
    old, new = (
        next(q for q in packet["questions"] if q["slot"] == scenario.target)
        for packet in scenario.reviews
    )
    if mode == "reference_option":
        assert defect["repair_action"] == "replace_distractor"
        assert old["expression"] == new["expression"]
        assert [o for o in old["options"] if o["ref"] != "b"] == [
            o for o in new["options"] if o["ref"] != "b"
        ]
    else:
        assert old["expression"] != new["expression"]
