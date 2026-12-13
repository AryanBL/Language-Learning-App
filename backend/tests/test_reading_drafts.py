"""Offline regression and parity tests for the private reading wire contracts."""

from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from random import Random

import psycopg
import pytest
from psycopg.rows import dict_row
from pydantic import ValidationError
from reading_fixtures import FakeProvider, correct_responses

from app.assessment.reading import bank, skill
from app.assessment.reading.assembly import (
    assemble,
    assemble_review,
    enforce_preservation,
    exact_offset,
    slot_table,
)
from app.assessment.reading.contracts import BLUEPRINT_VERSION, Answered
from app.assessment.reading.defects import DraftFailure
from app.assessment.reading.draft_contracts import GenerationDraft, ReviewDraft
from app.assessment.reading.fixtures import blind_draft, draft_from_candidate, synthetic
from app.assessment.reading.skill import load_reading_skill, select_allocations
from app.assessment.reading.text import score
from app.assessment.reading.validation import validate_candidate, validate_review
from app.migrate import migrate

LANGUAGES = ("en", "fr")
BLUEPRINTS = ("screening", "A1", "A2", "B1", "B2", "C1", "C2")


def investigation_fixture(language, blueprint, seed, monkeypatch):
    ctx = load_reading_skill("generate", language, blueprint, BLUEPRINT_VERSION)
    with monkeypatch.context() as fixed:
        fixed.setattr(skill, "SystemRandom", lambda: Random(seed))
        allocations = select_allocations(ctx.blueprint, randomize=True)
    canonical = synthetic(ctx, seed=seed, allocations=allocations)
    slots = slot_table(ctx, allocations)
    return ctx, allocations, slots, canonical, draft_from_candidate(canonical, slots)


@pytest.mark.parametrize("language", LANGUAGES)
@pytest.mark.parametrize("blueprint", BLUEPRINTS)
@pytest.mark.parametrize("seed", [1, 2, 3])
def test_investigation_fixture_round_trip(language, blueprint, seed, monkeypatch):
    ctx, allocations, slots, original, draft = investigation_fixture(
        language, blueprint, seed, monkeypatch
    )
    assembly = assemble(draft, ctx, slots, "replay")
    candidate = assembly.candidate
    validate_candidate(candidate, ctx, allocations)
    validate_review(
        candidate, assemble_review(ReviewDraft.model_validate(blind_draft(draft)), assembly)
    )
    assert [p.text for p in candidate.public.passages] == [p.text for p in original.public.passages]
    assert draft_from_candidate(candidate, slots) == draft
    for module in (candidate, original):
        responses = {k: Answered.model_validate(v) for k, v in correct_responses(module).items()}
        scores = score(module.public, {k.unit_id: k for k in module.private_answers}, responses)
        assert list(scores.values()) == ["answered_correctly"] * 8


def test_replay_covers_every_family(monkeypatch):
    families = {
        unit.family
        for language in LANGUAGES
        for blueprint in BLUEPRINTS
        for seed in range(1, 4)
        for unit in investigation_fixture(language, blueprint, seed, monkeypatch)[4].questions
    }
    assert len(families) == 6


def test_draft_rejects_legacy_answer_and_evidence_fields(monkeypatch):
    _, _, _, _, draft = investigation_fixture("en", "screening", 1, monkeypatch)
    raw = draft.model_dump()
    extractive = next(
        q for q in raw["questions"] if q["family"] in {"SHORT_ANSWER", "SENTENCE_COMPLETION"}
    )
    extractive["answer"] = extractive["answer"][0]
    extractive["evidence"]["searched"] = ["a"]
    raw["passages"][0]["word_count"] = 200
    with pytest.raises(ValidationError) as error:
        GenerationDraft.model_validate(raw)
    assert {item["type"] for item in error.value.errors()} == {"list_type", "extra_forbidden"}


def test_missing_numeric_and_ambiguous_evidence_is_rejected(monkeypatch):
    ctx, _, slots, _, draft = investigation_fixture("fr", "screening", 1, monkeypatch)
    raw = draft.model_dump()
    extractive = next(
        q for q in raw["questions"] if q["family"] in {"SHORT_ANSWER", "SENTENCE_COMPLETION"}
    )
    anchor = extractive["evidence"]["anchors"][0]
    anchor["paragraph"] = 0
    with pytest.raises(ValidationError):
        GenerationDraft.model_validate(raw)
    anchor["paragraph"] = "unused-paragraph"
    with pytest.raises(DraftFailure, match="invalid_reference"):
        assemble(GenerationDraft.model_validate(raw), ctx, slots, "replay")
    with pytest.raises(DraftFailure, match="excerpt_not_found"):
        exact_offset("L’eau est froide.", "L'eau")
    with pytest.raises(DraftFailure, match="excerpt_ambiguous"):
        exact_offset("aaaa", "aa")
    assert exact_offset("Été — l’eau reste froide.", "l’eau") == (6, 11)


def test_refinement_preserves_private_content_and_remaps_changed_ids(monkeypatch):
    ctx, allocations, slots, _, draft = investigation_fixture("en", "screening", 1, monkeypatch)
    source = assemble(draft, ctx, slots, "parent")
    replacement = deepcopy(draft)
    target = replacement.questions[0]
    target.prompt += " Consider the exact wording."
    allowed = {target.slot}
    enforce_preservation(draft, replacement, allowed)
    successor = assemble(
        replacement,
        ctx,
        slots,
        "successor",
        previous=source,
        previous_draft=draft,
        replaces="parent",
    )
    bank._check_refinement(source.candidate, successor.candidate)
    validate_candidate(successor.candidate, ctx, allocations)
    assert successor.candidate.public.passages == source.candidate.public.passages
    assert (
        successor.candidate.public.scoring_units[0].id
        != source.candidate.public.scoring_units[0].id
    )
    assert successor.candidate.private_answers[1:] == source.candidate.private_answers[1:]
    replacement.questions[1].justification = "Outside scope."
    with pytest.raises(DraftFailure, match="refinement_scope"):
        enforce_preservation(draft, replacement, allowed)


@pytest.mark.parametrize(
    "reason,code",
    [
        ("ambiguous", "review_ambiguous"),
        ("unanswerable", "review_unanswerable"),
        ("insufficient_evidence", "review_missing_evidence"),
        ("external_knowledge", "review_external_knowledge"),
    ],
)
def test_reviewer_reports_unsolved_without_inventing_answer(reason, code, monkeypatch):
    ctx, _, slots, _, draft = investigation_fixture("en", "B1", 1, monkeypatch)
    result = assemble(draft, ctx, slots, "replay")
    raw = blind_draft(draft)
    raw["units"][0] = {
        "family": "UNSOLVED",
        "question": raw["units"][0]["question"],
        "reason": reason,
    }
    review = assemble_review(ReviewDraft.model_validate(raw), result)
    assert review.units[0].answer is None and review.units[0].evidence is None
    with pytest.raises(ValueError, match=code):
        validate_review(result.candidate, review)


def test_invalid_reviewer_output_retries_public_only_and_never_refines(database):
    migrate(database)
    content = FakeProvider(defects=(None, "malformed", "malformed"))
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        result = bank.generate(db, "en", "screening", content, fixture=True)
        assert result.module_id is None
        row = db.execute("SELECT status, provenance FROM reading_modules").fetchone()
    assert [operation for operation, _, _ in content.calls] == ["generate", "review", "review"]
    assert content.calls[1][1] == content.calls[2][1]
    assert row["status"] == "rejected"
    assert row["provenance"]["calls"][-1]["failure_stage"] == "draft_schema"
    assert row["provenance"]["trace_usage"]["operations"] == 3


def test_generation_reserves_blind_review_capacity(database, monkeypatch):
    from app.config import get_settings

    settings = get_settings().model_copy(update={"reading_max_calls_per_module": 3})
    monkeypatch.setattr(bank, "get_settings", lambda: settings)
    migrate(database)
    content = FakeProvider(defects=(None, "disagreement"))
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        result = bank.generate(db, "en", "screening", content, fixture=True)
    assert result.module_id is None
    assert [operation for operation, _, _ in content.calls] == ["generate", "review"]


def test_strict_schema_keeps_closed_discriminated_answer_and_evidence_variants():
    schema = bank.structured_schema(GenerationDraft)
    definitions = schema["$defs"]
    assert definitions["DraftExtractive"]["properties"]["answer"]["type"] == "array"
    assert definitions["DraftMultipleChoice"]["properties"]["answer"]["type"] == "string"
    assert definitions["TextJudgment"]["properties"]["answer"]["enum"] == ["TRUE", "FALSE"]
    assert definitions["AbsenceJudgment"]["properties"]["answer"]["enum"] == ["NOT_GIVEN"]
    assert "searched" not in definitions["TextEvidence"]["properties"]
    assert "anchors" not in definitions["AbsenceEvidence"]["properties"]
    assert all(not obj["additionalProperties"] for obj in definitions.values())


def test_out_of_scope_refinement_is_rejected_without_widening_next_scope(database):
    class DriftingProvider(FakeProvider):
        def complete(self, schema, operation, data, system):
            result, model, usage = super().complete(schema, operation, data, system)
            refinements = [payload for op, payload, _ in self.calls if op == "refine"]
            if operation == "refine" and len(refinements) == 1:
                question = next(
                    q for q in result["questions"] if q["slot"] not in data["repair_scope"]
                )
                question["justification"] = "Out-of-scope change."
            return result, model, usage

    content = DriftingProvider(defects=(None, "disagreement"))
    migrate(database)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        result = bank.generate(db, "en", "screening", content, fixture=True)
        assert result.module_id
        rows = db.execute(
            "SELECT status, provenance FROM reading_modules ORDER BY generated_at"
        ).fetchall()
    assert [row["status"] for row in rows] == ["rejected", "rejected", "accepted"]
    first, second = [data for op, data, _ in content.calls if op == "refine"]
    assert first["repair_scope"] == second["repair_scope"]
    assert first["previous_draft"] == second["previous_draft"]
    assert rows[1]["provenance"]["defects"][0]["code"] == "refinement_scope"


def test_whole_passage_absence_and_local_labels(monkeypatch):
    ctx, allocations, slots, _, draft = investigation_fixture("fr", "screening", 1, monkeypatch)
    raw = draft.model_dump()
    item = next(q for q in raw["questions"] if q["family"] == "TRUE_FALSE_NOT_GIVEN")
    passage_slot = next(
        p["slot"] for p in slots if any(q["slot"] == item["slot"] for q in p["questions"])
    )
    passage = next(p for p in raw["passages"] if p["slot"] == passage_slot)
    searched = [p["ref"] for p in passage["paragraphs"]]
    item["judgment"] = {
        "answer": "NOT_GIVEN",
        "evidence": {
            "kind": "not_given",
            "searched": searched,
            "support_absent": "Information absente.",
            "contradiction_absent": "Aucun élément contraire.",
            "nearby": [],
        },
    }
    parsed = GenerationDraft.model_validate(raw)
    result = assemble(parsed, ctx, slots, "absence")
    validate_candidate(result.candidate, ctx, allocations)
    validate_review(
        result.candidate, assemble_review(ReviewDraft.model_validate(blind_draft(parsed)), result)
    )
    unit = result.questions[item["slot"]].public
    assert [choice["text"] for choice in unit["response"]["options"]] == [
        "Vrai",
        "Faux",
        "Non indiqué",
    ]
    invalid_review = blind_draft(parsed)
    review_item = next(row for row in invalid_review["units"] if row["question"] == item["slot"])
    review_item["judgment"]["evidence"]["searched"] = searched[:-1]
    with pytest.raises(DraftFailure, match="not_given_scope") as error:
        assemble_review(ReviewDraft.model_validate(invalid_review), result)
    assert error.value.defects[0].stage == "review_response_evidence"

    item["judgment"]["evidence"]["searched"] = searched[:-1]
    result = assemble(GenerationDraft.model_validate(raw), ctx, slots, "incomplete")
    with pytest.raises(ValueError, match="not_given_scope"):
        validate_candidate(result.candidate, ctx, allocations)


def test_openrouter_probe_settings_and_post_cap():
    from reading_live_probe import Budget, operation_settings

    from app.assessment.text_ai.adapters import ADAPTERS
    from app.assessment.text_ai.configuration import ProviderError, resolve_reading
    from app.config import Settings

    settings = Settings(_env_file=None, openrouter_api_key="fixture-only-key")
    settings = settings.model_copy(update=operation_settings())
    for op, effort in (("generate", "low"), ("review", "medium"), ("refine", "low")):
        config = resolve_reading(settings, op)
        body = ADAPTERS["openrouter"].body(config, [], "Draft", {}, {})
        assert body["reasoning"] == {"effort": effort}
        assert body["max_tokens"] == 12000
        assert body["provider"]["allow_fallbacks"] is False
    budget = Budget(12)
    for _ in range(12):
        budget.claim()
    with pytest.raises(ProviderError, match="configuration"):
        budget.claim()
    assert budget.count == 12


def test_probe_assignment_verification_keeps_learner_operations_in_isolated_bank(database):
    from reading_fixtures import stock
    from reading_live_probe import verify_screening_delivery

    migrate(database)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        module_id, _ = stock(db, "en", "screening", 104)
    assert verify_screening_delivery(database, module_id, "en", "http://localhost:3000") == {
        "assignment_status": 200,
        "retake_status": 503,
    }


def test_concurrent_duplicate_candidates_only_approve_once(database, monkeypatch):
    from app.config import get_settings

    migrate(database)
    settings = get_settings().model_copy(
        update={
            "reading_generation_attempts": 1,
            "reading_max_calls_per_module": 2,
        }
    )
    monkeypatch.setattr(bank, "get_settings", lambda: settings)
    monkeypatch.setattr(
        bank, "select_allocations", lambda blueprint, **_: select_allocations(blueprint)
    )

    def stock_same_input(_):
        with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
            return bank.generate(db, "en", "screening", FakeProvider(seed=112), fixture=True)

    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(stock_same_input, range(2)))
    assert sum(result.module_id is not None for result in results) == 1
    assert any("exact_duplicate" in result.reasons for result in results)
    with psycopg.connect(database, row_factory=dict_row) as db:
        assert db.execute(
            "SELECT COUNT(*) AS n FROM reading_modules WHERE status='accepted'"
        ).fetchone() == {"n": 1}


def test_unscoped_review_quality_flag_does_not_authorize_rewriting(monkeypatch):
    from app.assessment.reading.assembly import repair_scope
    from app.assessment.reading.text import ReadingError

    ctx, _, slots, _, draft = investigation_fixture("en", "screening", 1, monkeypatch)
    result = assemble(draft, ctx, slots, "replay")
    raw = blind_draft(draft)
    raw["quality"]["distractors_plausible"] = False
    review = assemble_review(ReviewDraft.model_validate(raw), result)
    with pytest.raises(ReadingError, match="review_quality") as error:
        validate_review(result.candidate, review)
    defects = bank._review_defects(review, result, error.value).defects
    assert repair_scope(list(defects), slots) == set()
