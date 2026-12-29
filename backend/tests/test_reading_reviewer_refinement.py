from contextlib import nullcontext
from copy import deepcopy
from datetime import UTC, datetime
from types import SimpleNamespace

import pytest
from test_reading_attempt_logging import Content, journal_events, read_journal, root

from app.assessment.reading import bank, refinement, reviewer_benchmark
from app.assessment.reading.defects import Defect, DraftFailure, feedback_records
from app.assessment.reading.fixtures import blind_draft
from app.assessment.reading.text import ReadingError
from app.assessment.text_ai.configuration import ProviderError


def _fixture():
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    assessment = reviewer_benchmark._assemble(raw, ctx, allocations, slots)
    response = blind_draft(bank.scoped.GenerationResponse.model_validate(raw))
    public = bank._review_projection(assessment, ctx.skill_version)
    return assessment, response, public


@pytest.mark.parametrize(("flag", "finding", "severity", "code"), [
    (True, False, None, None),
    (False, False, None, "review_quality_free_of_cross_item_leakage"),
    (True, True, "major", "review_quality_free_of_cross_item_leakage"),
    (False, True, "advisory", None),
    (False, True, "blocking", "review_leakage"),
])
def test_leakage_flag_consistency_and_severity(flag, finding, severity, code):
    assessment, response, public = _fixture()
    response["quality"]["free_of_cross_item_leakage"] = flag
    if finding:
        response["findings"].append({
            "dimension": "leakage",
            "severity": severity,
            "affected": ["q-a-5", "q-a-9"],
            "reason": "Question nine states the proposal asked about in question five.",
            "evidence": ["q-a-9"],
        })
    warnings = []

    def validate():
        parsed = bank._validate_review_response(response, {"public": public}, [])
        bank._check_review_contract(parsed, bank.for_skill("2.6.0"))
        review = bank._assemble_review(parsed, assessment, "2.6.0", {})
        bank.validate_review(assessment.candidate, review, warnings=warnings)

    if code:
        with pytest.raises(ReadingError, match=code):
            validate()
    else:
        validate()
        assert ("review_leakage" in warnings) == finding


@pytest.mark.parametrize(("reason", "code"), [
    ("ambiguous", "review_ambiguous"),
    ("external_knowledge", "review_external_knowledge"),
    ("unanswerable", "review_unanswerable"),
])
def test_unsolved_blocks_independently_of_positive_summary_flags(reason, code):
    assessment, response, public = _fixture()
    response["units"][4] = {
        "question": "q-a-5", "family": "UNSOLVED", "reason": reason,
        "explanation": "No uniquely defensible answer can be selected from the given text.",
        "option_evaluations": response["units"][4]["option_evaluations"],
    }
    parsed = bank._validate_review_response(response, {"public": public}, [])
    review = bank._assemble_review(parsed, assessment, "2.6.0", {})
    with pytest.raises(ReadingError, match=code):
        bank.validate_review(assessment.candidate, review)
    forged = review.model_copy(update={
        "units": [*review.units[:4], review.units[4].model_copy(update={reason: False}),
                  *review.units[5:]],
    })
    with pytest.raises(ReadingError, match="review_unit_consistency"):
        bank.validate_review(assessment.candidate, forged)


def test_reference_and_synthesis_feedback_includes_the_source():
    _, _, _, source = reviewer_benchmark._source()
    questions, passages = source["questions"], source["passages"]
    records = feedback_records((
        Defect("reference_resolution", "reference_target", "q-a-4"),
        Defect("educational_validation", "synthesis_span", "q-a-10"),
    ), passages, questions)
    ref, synthesis = records
    for record in records:
        assert all(record[name] for name in (
            "stage", "code", "entity", "path", "expected", "observed", "passage_context",
            "available_identifiers", "required_correction", "immutable_fields", "recoverability",
        ))
    context = ref["passage_context"]
    assert context["expression"]["text"] == "It"
    assert context["proposed_antecedent"]["text"] == "The evening bus"
    assert context["paragraphs"][0]["text"].startswith("The evening bus stops beside the library.")
    assert set(synthesis["passage_context"]["sentence_ids"]) >= {"f3", "g3"}
    assert synthesis["passage_context"]["paragraphs"] == passages[0]["paragraphs"]


def test_invalid_finding_evidence_reports_exact_field():
    assessment, response, public = _fixture()
    response["findings"] = [{
        "dimension": "reference", "severity": "major",
        "affected": ["q-a-4"], "reason": "The antecedent may be unclear.",
        "evidence": ["b99"],
    }]
    parsed = bank._validate_review_response(response, {"public": public}, [])
    with pytest.raises(DraftFailure, match="finding_evidence") as error:
        bank._assemble_review(parsed, assessment, "2.6.0", {})
    (defect,) = error.value.defects
    assert defect.path == ("findings", 0, "evidence", 0)
    assert defect.invalid_reference == "b99"
    assert "b2" in defect.available_identifiers


class RecordingBank:
    closed = False
    autocommit = True

    def __init__(self):
        self.candidates = []
        self.accepted = []
        self.rows = {}

    def transaction(self):
        return nullcontext()

    def execute(self, query, params=()):
        result = {"compatible": True, "locked": True}
        if "INSERT INTO reading_modules" in query:
            module_id, language, blueprint, version, skill, digest, _ = params
            self.rows[module_id] = {
                "language": language, "blueprint_id": blueprint, "blueprint_version": version,
                "skill_version": skill, "blueprint_hash": digest, "generated_at": datetime.now(UTC),
            }
        elif "SET status='validating',candidate=" in query or "SET candidate=" in query:
            self.candidates.append(deepcopy(params[0].obj))
            self.rows[params[-1]]["candidate"] = self.candidates[-1]
        elif "SET status='validating',provenance=" in query:
            self.rows[params[-1]]["provenance"] = deepcopy(params[0].obj)
        elif "WHERE id=%s AND status='validating' AND provenance" in query:
            result = deepcopy(self.rows[params[0]])
        elif "SET status='accepted'" in query:
            self.accepted.append(params[0].obj)
            self.rows[params[-1]]["provenance"] = deepcopy(params[-2].obj)
        return SimpleNamespace(rowcount=1, fetchone=lambda: result, fetchall=list)


@pytest.mark.parametrize("outcome", ["fixed", "recovered", "persistent", "immutable", "unchanged"])
def test_scoped_repair_runs_the_normal_lifecycle(outcome):
    class RepairContent(Content):
        target = None
        original = None
        repair_attempts = 0
        deferred = False

        def complete(self, schema, operation, data, system):
            response, model, usage = super().complete(schema, operation, data, system)
            if data.get("segment") == bank.preflight.PLANNING and outcome == "unchanged":
                response["opportunities"] = [
                    q for q in response["opportunities"] if q["id"] != "o-11"
                ]
            if operation == "review":
                if outcome == "recovered" and not self.deferred:
                    self.deferred = True
                    raise ProviderError("configuration")
                projection = data["public"]
                if self.target is None:
                    self.original = deepcopy(projection)
                    self.target = next(
                        unit["question"] for unit in response["units"]
                        if unit["family"] == "SHORT_ANSWER"
                    )
                else:
                    assert projection["passages"] == self.original["passages"]
                    assert [q for q in projection["questions"] if q["slot"] != self.target] == [
                        q for q in self.original["questions"] if q["slot"] != self.target
                    ]
                if self.repair_attempts == 0 or outcome == "persistent":
                    unit = next(u for u in response["units"] if u["question"] == self.target)
                    unit.clear()
                    unit.update(
                        family="UNSOLVED", question=self.target, reason="ambiguous",
                        explanation="The fixture still identifies two defensible answers.",
                    )
            if operation == "refine":
                self.repair_attempts += 1
                assert data["repair_scope"] == [self.target]
                assert any(d["code"] == "review_ambiguous" for d in data["defects"])
                if outcome == "immutable":
                    response["passages"] = data["previous_draft"]["passages"]
                elif outcome in {"fixed", "recovered", "persistent"}:
                    replacement = response["questions"][self.target]
                    replacement["prompt"] += f" Give detail {self.repair_attempts}."
                    for question in self.fixture.draft.questions:
                        if question.slot == self.target:
                            question.prompt = replacement["prompt"]
            return response, model, usage

    store, content = RecordingBank(), RepairContent()
    ctx, allocations, _, _ = reviewer_benchmark._source()
    result = bank.generate(
        store, "en", ctx.blueprint_id, content, fixture=True, passage_metadata=bank.PassagePlan(
            genre=allocations[0].genre, topic=allocations[0].topic,
        ),
    )
    if outcome == "recovered":
        assert result.reasons[-1] == "review_pending"
        (module_id,) = store.rows
        result = bank.resume_review(store, module_id, content)
        assert not result.reasons
    if outcome in {"fixed", "recovered"}:
        assert result.module_id and len(store.accepted) == 1
        assert content.calls[-3:] == ["review", "refine", "review"]
        before, after = store.candidates
        assert before["public"]["passages"] == after["public"]["passages"]
        assert before["public"]["groups"] == after["public"]["groups"]
        assert [q["id"] for q in before["public"]["scoring_units"]] == [
            q["id"] for q in after["public"]["scoring_units"]
        ]
        assert sum(
            old != new for old, new in zip(
                before["public"]["scoring_units"], after["public"]["scoring_units"], strict=True,
            )
        ) == 1
    else:
        assert not result.module_id and not store.accepted
        assert content.repair_attempts == 2
        expected_reviews = 3 if outcome == "persistent" else 1
        assert content.calls.count("review") == expected_reviews
        ((path, metadata),) = read_journal(root())
        assert metadata["final_status"] == "rejected"
        assert any(event["event"] == "unresolved-failure" for event in journal_events(path))


def test_history_distinguishes_new_defects_and_repeated_outputs():
    scope = ["q-a-1"]
    before = {"questions": [{"slot": "q-a-1", "prompt": "Identify the train."}]}
    after = {"questions": [
        {"slot": "q-a-1", "prompt": "Identify the train!", "justification": "x"},
    ]}
    version = refinement.attempt_version(before, after, scope, "same-output")
    assert version["changed_questions"] == []
    before["questions"][0]["answer"] = ["king street"]
    after["questions"][0]["answer"] = ["King Street"]
    assert refinement.changed_questions(before, after, scope) == scope
    history = []
    original = Defect("review", "review_ambiguous", "q-a-1").record()
    other = Defect("review", "review_external_knowledge", "q-a-1").record()
    assert not refinement.record_rejection(
        history, version, [original], [original, other], stall_limit=2,
    )
    unresolved = refinement.record_rejection(
        history, version, [original, other], [original, other], stall_limit=2,
    )
    assert history[0]["new_defects"] == [other]
    assert not history[0]["identical_output"] and history[1]["identical_output"]
    assert unresolved == [original]
