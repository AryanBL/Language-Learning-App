"""Offline checks for scoped adjudication and the normal bank lifecycle."""

import json
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace

import pytest
import test_reading_attempt_logging
from test_reading_attempt_logging import Content, journal_events, read_journal, root

from app.assessment.reading import adjudication, bank, preflight
from app.assessment.reading.authoring import WriterClaim
from app.assessment.reading.defects import Defect, DraftFailure
from app.assessment.reading.draft_contracts import DraftTFNG
from app.assessment.reading.fixtures import blind_draft
from app.assessment.reading.sentences import FrozenPassageIndex
from app.assessment.text_ai.configuration import ProviderError

local_bank = test_reading_attempt_logging.local_bank


def _blueprint(band):
    return bank.load_blueprint_contexts("en", band, "2.6.0")["generate"].blueprint


def _response(schema, packet, *, verdict="backend_false_positive"):
    return schema.model_validate({"verdicts": [
        {
            "id": request["id"], "verdict": verdict,
            "explanation": "The original passage supports the proposed item under this rule.",
            "evidence": [{
                "sentence_id": sentence["id"], "quote": sentence["text"],
            }],
        }
        for request in packet["rejections"]
        for sentence in [next(s for s in packet["passage"]
                              if s["id"] in request["evidence_sentence_ids"])]
    ]})


@pytest.mark.parametrize(("family", "competency", "positive", "negative", "draft_type"), [
    ("TRUE_FALSE_NOT_GIVEN", "R02", "TRUE", "FALSE", DraftTFNG),
    ("YES_NO_NOT_GIVEN", "R07", "YES", "NO", WriterClaim),
])
def test_market_hall_judgment_binds_the_reviewed_statement(
    family, competency, positive, negative, draft_type,
):
    prompt = "The traders' association's reply proves that the market hall plan is wrong."
    quote = "The reply does not prove the plan is wrong."
    index = FrozenPassageIndex.freeze({
        "slot": "passage-a", "title": "The market hall",
        "paragraphs": [
            {"ref": "d", "text": "The council published its plan. The proposal drew comments. "
                                 "The traders met to discuss it. Their reply arrived on Monday. "
                                 + quote},
        ],
    })
    spec = _blueprint("C1").specs[0]
    proposal = {
        "id": "q06", "family": family, "competency": competency, "difficulty": "B1",
        "concept": "What the reply establishes", "reasoning": "Proposed reasoning with a key",
        "explanation": "Evaluate the reply.", "evidence_sentence_ids": ["d5"],
        "feasibility": "promising",
    }
    response = preflight.PartialResponse(index.version, opportunities=(proposal,))
    _, defects = preflight.qualified_proposals(
        response, index, spec, require_judgment_proposition=True,
    )
    assert defects["q06"][0].code == "invalid_judgment_proposition"
    proposal["judgment_proposition"] = prompt
    candidates, defects = preflight.qualified_proposals(
        response, index, spec, require_judgment_proposition=True,
    )
    assert not defects
    visible, = preflight.blind_opportunities(candidates)
    assert visible["judgment_proposition"] == prompt and "reasoning" not in visible
    verdict = preflight.OpportunityVerdict(
        id="q06", reason="d5 contradicts the statement.", answer=positive,
        judgment_relation="contradicted", evidence_sentence_ids=["d5"], estimated_difficulty="B1",
        quality="strong", rejection_code=None, distractors_feasible=True, reference=None,
    )
    out = preflight.OpportunityReviewResponse(
        passage_version=index.version, verdicts=[verdict], conflicts=[], passage_repairs=[],
        passage_issue=None,
    )
    pool, defects = preflight.approve_opportunities(out, index, candidates, spec=spec)
    assert not defects
    assert pool[0].verdict.answer == negative

    for searched in (False, True):
        absence = verdict.model_copy(update={
            "judgment_relation": "unstated", "evidence_sentence_ids": [],
            "searched_full_passage": searched,
        })
        absence_out = out.model_copy(update={"verdicts": [absence]})
        absent, defects = preflight.approve_opportunities(absence_out, index, candidates, spec=spec)
        if searched:
            assert not defects and absent[0].verdict.answer == "NOT_GIVEN"
        else:
            assert not absent and defects["q06"][0].code == "invalid_judgment_outcome"

    def ask(schema, packet):
        request, = packet["rejections"]
        assert request["judgment_binding"]["proposition"] == prompt
        return schema.model_validate({"verdicts": [{
            "id": request["id"], "verdict": "backend_correct",
            "judgment_relation": "contradicted", "judgment_scope_matches": True,
            "explanation": "Sentence d5 contradicts the statement.",
            "evidence": [{"sentence_id": "d5", "quote": quote}],
        }]})

    def draft(key, text):
        question = draft_type.model_validate({
            "slot": "q-a-3", "family": family, "prompt": text,
            "justification": "d5 denies the claim.",
            "judgment": {"answer": key, "evidence": {
                "kind": "text", "anchors": [{"paragraph": "d", "text": quote, "sentence_id": "d5"}],
            }},
        })
        return SimpleNamespace(questions=[question])

    provenance = {}
    reviewer = adjudication.Adjudicator(provenance, {}, ask=ask, room=lambda _: True)
    preparation = preflight.Preparation(
        index, pool, (("q-a-3", "q06", family),), adjudicator=reviewer,
    )
    preparation.check_answers(draft(negative, prompt.replace("'", "’").removesuffix(".")))
    with pytest.raises(DraftFailure, match="judgment_proposition_changed"):
        preparation.check_answers(draft(positive, prompt.replace("proves", "does not prove")))
    with pytest.raises(DraftFailure, match="judgment_key_changed"):
        preparation.check_answers(draft(positive, prompt))

    # A stale upstream key must not trump an evidenced solve of the exact same statement.
    opportunity = pool[0].model_copy(update={
        "verdict": verdict.model_copy(update={"judgment_relation": "supported"}),
    })
    revised = replace(preparation, pool=(opportunity,))
    authored = draft(negative, prompt)
    revised.check_answers(authored)
    entry = list(provenance["adjudications"].values())[-1]
    assert entry["response"]["verdict"] == "backend_correct" and entry["forced_approval"]
    revised.check_answers(authored, cached_only=True)


def test_recorded_c1_invalid_reference_and_missing_questions_never_reach_adjudication():
    root = Path(__file__).parent / "fixtures"
    recording = json.loads((root / "reading_gapgpt_c1_165857_opportunities.json").read_text())
    index = FrozenPassageIndex.freeze(recording["passage"])
    target = "rw-ref-that-traffic"
    item = next(row for row in recording["discovery"]["opportunities"] if row["id"] == target)
    proposal = preflight.Opportunity.model_validate(preflight.without_derived_context(item))
    verdict = next(row for row in recording["review"]["verdicts"] if row["id"] == target)
    blueprint = _blueprint("C1")
    provenance = {}
    judge = adjudication.Adjudicator(
        provenance, blueprint.model_dump(), room=lambda _: True,
        ask=lambda *_: pytest.fail("A bad passage reference must never be adjudicated"),
    )
    approved, rejected = preflight.approve_opportunities(
        preflight.PartialResponse(index.version, verdicts=({
            **verdict, "estimated_difficulty": "C2",
        },)),
        index, {target: proposal}, spec=blueprint.specs[0], adjudicator=judge,
    )
    assert not approved and rejected[target][0].code == "invalid_reference_positions"

    replay = json.loads((root / "reading_gapgpt_20261230_question_replay.json").read_text())["C1"]
    questions = {q["slot"]: q for q in replay["draft"]["questions"]}
    questions.pop("q-a-10")
    with pytest.raises(DraftFailure, match="allocation") as error:
        bank._unpack_generation_slots({"questions": questions}, [replay["plan"]], records=[])
    defect, = error.value.defects
    assert defect.missing_ids == ("q-a-10",)
    assert adjudication.classify(defect) == adjudication.Classification.HARD
    case = adjudication.Case(defect, {"questions": questions})
    assert judge.approve(index, [case], reserve=0) == set()
    assert not provenance


def test_scope_and_conflicting_verdicts_are_bound_to_identical_content():
    index = FrozenPassageIndex.freeze({
        "slot": "passage-a", "title": "Numbered routes",
        "paragraphs": [{"ref": "a", "text": "The bus ran twice. The ferry ran eight times."}],
    })
    accepted = adjudication.Case(
        Defect("educational_validation", "count_variant", "q-a-1"),
        {"prompt": "How many times did the bus run?", "answer": "twice"},
        ("a1",),
    )
    rejected = adjudication.Case(
        Defect("educational_validation", "cross_question_leakage", "q-a-1"),
        accepted.content, ("a1",),
    )
    provenance = {}

    def ask(schema, packet):
        response = _response(schema, packet)
        row = response.verdicts[0]
        if packet["rejections"][0]["rejection"]["code"] == "count_variant":
            return response
        return schema.model_validate({"verdicts": [
            row.model_dump(), row.model_dump() | {"verdict": "backend_correct"},
        ]})

    judge = adjudication.Adjudicator(provenance, {}, ask=ask, room=lambda _: True)
    assert judge.approve(index, [accepted], reserve=0) == {accepted.key}
    assert judge.approve(index, [rejected], reserve=0) == set()
    changed = replace(accepted, content={**accepted.content, "answer": "eight times"})
    assert judge.approve(index, [changed], reserve=0, cached_only=True) == set()
    wrong_citation = replace(accepted, evidence_ids=("a99",))
    assert judge.approve(index, [wrong_citation], reserve=0) == set()
    assert len(provenance["adjudications"]) == 2


def test_adjudication_reserves_blind_solve_and_recovery_does_not_repeat_interrupted_request():
    index = FrozenPassageIndex.freeze({
        "slot": "passage-a", "title": "Numbered routes",
        "paragraphs": [{"ref": "a", "text": "The evening bus ran twice."}],
    })
    case = adjudication.Case(
        Defect("answer_semantics", "opportunity_answer_changed", "q-a-1"),
        {"key": "twice"}, ("a1",),
    )
    budget = {}
    judge = adjudication.Adjudicator(
        budget, {}, room=lambda count: count <= 1,
        ask=lambda *_: pytest.fail("The blind solve reservation must take priority"),
    )
    assert judge.approve(index, [case], reserve=1) == set()
    entry, = budget["adjudications"].values()
    assert entry["status"] == "budget_unavailable"

    durable = {}
    checkpoint = ""

    def persist():
        nonlocal checkpoint
        checkpoint = json.dumps(durable)

    def interrupted(*_):
        assert json.loads(checkpoint)["adjudication_batches"] == 1
        raise InterruptedError

    judge = adjudication.Adjudicator(
        durable, {}, ask=interrupted, room=lambda _: True, checkpoint=persist,
    )
    with pytest.raises(InterruptedError):
        judge.approve(index, [case], reserve=1)
    restored = json.loads(checkpoint)
    judge = adjudication.Adjudicator(
        restored, {}, room=lambda _: True,
        ask=lambda *_: pytest.fail("An interrupted adjudication has already been charged"),
    )
    assert judge.approve(index, [case], reserve=1) == set()
    entry, = restored["adjudications"].values()
    assert entry["status"] == "interrupted" and not entry["forced_approval"]


@pytest.mark.parametrize("outcome", ["accepted", "disagreement", "recovered"])
def test_scoped_opportunity_approval_persists_and_still_requires_blind_agreement(
    local_bank, monkeypatch, outcome,
):
    monkeypatch.setenv("READING_QUESTION_REFINEMENTS", "0")

    class Reviewer(Content):
        def complete(self, schema, operation, data, system):
            stage = data.get("segment", operation)
            payload, model, usage = super().complete(schema, operation, data, system)
            if stage == preflight.REVIEW:
                candidate = next(row for row in data["opportunities"]
                                 if row["family"] == "MULTIPLE_CHOICE")
                self.target = candidate["id"]
                row = next(row for row in payload["verdicts"] if row["id"] == self.target)
                row["estimated_difficulty"] = (
                    "C2" if row["estimated_difficulty"] != "C2" else "B1"
                )
            elif stage == adjudication.STAGE:
                assert operation == "review" and system == adjudication.INSTRUCTION
                rejection, = data["rejections"]
                assert rejection["rejection"]["entity"] == self.target
                assert rejection["rejection"]["code"] == "opportunity_difficulty_mismatch"
                payload = _response(schema, data).model_dump()
            elif stage == "review":
                assert "rejections" not in data and "blueprint" not in data
                if outcome == "disagreement":
                    payload = blind_draft(
                        self.fixture.draft, public=data["public"], disagreement=True,
                    )
                if outcome == "recovered" and self.calls.count("review") == 1:
                    raise ProviderError("configuration")
            return payload, model, usage

    content = Reviewer()
    result = bank.generate(local_bank, "en", "B2", content, fixture=True)
    row = local_bank.execute("SELECT id, status, provenance FROM reading_modules").fetchone()
    if outcome == "recovered":
        assert result.reasons[-1] == "review_pending"
        assert row["status"] == "validating"
        result = bank.resume_review(local_bank, str(row["id"]), content)
        row = local_bank.execute("SELECT id, status, provenance FROM reading_modules").fetchone()
    assert content.calls.count(adjudication.STAGE) == 1
    assert content.calls.index(adjudication.STAGE) < content.calls.index("review")
    assert row["status"] == ("rejected" if outcome == "disagreement" else "accepted")
    if outcome == "disagreement":
        assert "review_disagreement" in result.reasons
    provenance = row["provenance"]
    entry, = provenance["adjudications"].values()
    assert entry["forced_approval"] and entry["model"] == "synthetic-v1"
    assert entry["overridden_validation"]["rule"] == "opportunity_difficulty_mismatch"
    assert entry["final_outcome"] == row["status"]
    assert entry["response"]["evidence"]
    stats = provenance["adjudication_by_rule"]["opportunity_review/opportunity_difficulty_mismatch"]
    assert stats == {"rejections": 1, "verdicts": 1, "false_positives": 1, "false_positive_rate": 1}
    audit = [event for path, _ in read_journal(root()) for event in journal_events(path)]
    assert {"adjudication-request", "adjudication-verdict"} <= {row["event"] for row in audit}
    assert any(
        event["data"].get("adjudication_outcomes", {}).get(entry["response"]["id"])
        == entry["final_outcome"]
        for event in audit if event["event"] == "status-changed"
    )
