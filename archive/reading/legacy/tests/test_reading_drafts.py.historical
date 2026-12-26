"""Offline regression and parity tests for the private reading wire contracts."""

from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from random import Random

import psycopg
import pytest
from psycopg.rows import dict_row
from pydantic import ValidationError
from reading_fixtures import FakeProvider, correct_responses

from app.assessment.reading import bank, inventory, skill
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


def test_blind_reference_repair_uses_only_exact_public_slot_options():
    options = [{"ref": "a", "text": "Doctor Lopez"}, {"ref": "b", "text": "the keys"}]
    question = {"slot": "q-a-4", "family": "REFERENCE_IDENTIFICATION", "options": options}
    public = {"questions": [question]}
    unit = {"question": "q-a-4", "family": question["family"], "answer": "Doctor Lopez"}
    for change in ({"question": "q-b-4"}, {"answer": "Doctor"}, {"answer": "doctor lopez"}):
        raw = {"units": [{**unit, **change}]}
        assert bank._repair_draft(deepcopy(raw), public) == raw
    raw = {"units": [unit]}
    assert bank._repair_draft(deepcopy(raw), public)["units"][0]["answer"] == "a"
    options.append({"ref": "c", "text": "Doctor Lopez"})
    assert bank._repair_draft(deepcopy(raw), public) == raw


def test_extractive_keys_follow_declared_case_rules_before_review(monkeypatch):
    ctx, allocations, slots, _, draft = investigation_fixture("en", "B2", 4, monkeypatch)
    item = next(q for q in draft.questions if q.family in ("SHORT_ANSWER", "SENTENCE_COMPLETION"))
    item.normalization.ignore_case = True
    item.answer = [item.answer[0].upper()]
    result = assemble(draft, ctx, slots, "case-test")
    validate_candidate(result.candidate, ctx, allocations)
    key = next(
        k
        for k in result.candidate.private_answers
        if k.unit_id == result.questions[item.slot].public["id"]
    )
    assert key.answer == [item.answer[0].casefold()]
    item.normalization.ignore_case = False
    strict = assemble(draft, ctx, slots, "case-test")
    with pytest.raises(ValueError, match="extract_not_in_passage"):
        validate_candidate(strict.candidate, ctx, allocations)


@pytest.mark.parametrize(
    ("answer", "quantity"),
    [
        ("twelve thousand cars", "twelve thousand"),
        ("twelve thousand", "twelve thousand"),
        ("one hundred and five passengers", "one hundred and five"),
        ("twenty-one seats", "twenty-one"),
        ("two dozen bicycles", "two dozen"),
        ("12,000 cars", "12,000"),
        ("six cars", "six"),
    ],
)
def test_count_variant_uses_the_whole_quantity(answer, quantity):
    from app.assessment.reading.validation import COUNT_PREFIX

    match = COUNT_PREFIX.match(answer)
    assert match is not None
    assert match.group() == quantity


def test_passage_assembles_at_any_length_without_length_limit(monkeypatch):
    ctx, _, slots, _, draft = investigation_fixture("en", "C1", 4, monkeypatch)
    # A passage far above the blueprint max must still assemble — no upper limit.
    draft.passages[0].paragraphs[0].text = (
        draft.passages[0].paragraphs[0].text + " " + "Extra detail sentence added for length. " * 40
    )
    result = assemble(draft, ctx, slots, "any-length")
    assert result.candidate is not None


def test_scoped_patch_preserves_unrequested_content_and_rejects_drift(monkeypatch):
    _, _, slots, _, draft = investigation_fixture("en", "B2", 4, monkeypatch)
    original = draft.model_dump()
    items = [q for p in slots for q in p["questions"]]
    schema = bank._slot_schema(
        GenerationDraft.model_json_schema(), items, review=False, passages=slots
    )
    key = items[0]["slot"]
    patch_schema = bank._patch_schema(schema, [key])
    assert patch_schema["required"] == ["questions"]
    assert patch_schema["properties"]["questions"]["required"] == [key]
    updated = {**original["questions"][0], "prompt": "Replacement question?"}
    patch = {"questions": {key: updated}}
    merged = GenerationDraft.model_validate(bank._merge_patch(patch, original, [key]))
    enforce_preservation(draft, merged, {key})
    assert merged.questions[0].prompt == "Replacement question?"
    tolerated = bank._merge_patch({**patch, "passages": {}}, original, [key])
    assert tolerated["questions"] == bank._merge_patch(patch, original, [key])["questions"]
    for bad in (
        {"questions": {}},
        {"questions": {key: original["questions"][1]}},
        {"passages": {"passage-b": original["passages"][1]}},
    ):
        with pytest.raises(DraftFailure, match="refinement_scope"):
            bank._merge_patch(bad, original, [key])


def test_scoped_patch_normalizes_draft_shaped_free_model_replies(monkeypatch):
    _, _, slots, _, draft = investigation_fixture("en", "B2", 4, monkeypatch)
    original = draft.model_dump()
    key = original["questions"][0]["slot"]
    passage_key = original["passages"][0]["slot"]
    changed = deepcopy(original)
    changed["questions"][0]["prompt"] = "Replacement question?"
    changed["passages"][0]["paragraphs"][0]["text"] += " Extra detail."
    for output in ("list", "top-level"):
        if output == "list":
            passage = {
                **changed["passages"][0],
                "paragraphs": {p["ref"]: p["text"] for p in changed["passages"][0]["paragraphs"]},
            }
            if "groups" in changed["passages"][0]:
                passage["groups"] = {g["ref"]: g for g in changed["passages"][0]["groups"]}
            raw = {
                **changed,
                "passages": [passage],
                "rationale": "Rechecked the affected slots.",
            }
        else:
            passage = {k: v for k, v in changed["passages"][0].items() if k != "slot"}
            passage["paragraphs"] = {p["ref"]: p for p in passage["paragraphs"]}
            raw = {
                passage_key: passage,
                "questions": {
                    key: {k: v for k, v in changed["questions"][0].items() if k != "slot"}
                },
                "rationale": "Rechecked the affected slots.",
            }
        merged = bank._repair_draft(bank._merge_patch(raw, original, [passage_key, key]))
        checked = GenerationDraft.model_validate(merged)
        enforce_preservation(draft, checked, {passage_key, key})
        assert checked.questions[0].prompt == "Replacement question?"
        assert checked.passages[0].paragraphs[0].text.endswith("Extra detail.")


def test_normalize_generate_shape_lifts_draft_shaped_free_model_output(monkeypatch):
    _, _, slots, _, draft = investigation_fixture("en", "B2", 4, monkeypatch)
    original = draft.model_dump()
    changed = deepcopy(original)
    changed["passages"][0]["paragraphs"][0]["text"] += " Extra detail."
    changed["questions"][0]["prompt"] = "Replacement question?"
    # Draft-shaped output: top-level passage-* and q-*-* keys, map paragraphs/groups.
    raw = {}
    for ps in changed["passages"]:
        raw[ps["slot"]] = {
            k: v for k, v in ps.items() if k != "slot"
        }
        raw[ps["slot"]]["paragraphs"] = {
            p["ref"]: p["text"] for p in ps["paragraphs"]
        }
        if ps.get("groups"):
            raw[ps["slot"]]["groups"] = {g["ref"]: g for g in ps["groups"]}
    for q in changed["questions"]:
        raw[q["slot"]] = {k: v for k, v in q.items() if k != "slot"}
    raw["rationale"] = "Rechecked."
    normalized = bank._normalize_generate_shape(raw, slots)
    normalized = bank._unpack_slots(normalized, "passages", slots, "slot")
    questions = [question for passage in slots for question in passage["questions"]]
    normalized = bank._unpack_slots(normalized, "questions", questions, "slot")
    assert normalized == {**changed, "rationale": "Rechecked."}


def test_normalize_generate_shape_is_noop_for_nested_keyed_output(monkeypatch):
    _, _, slots, _, draft = investigation_fixture("en", "B2", 4, monkeypatch)
    raw = draft.model_dump()
    assert bank._normalize_generate_shape(raw, slots) == raw


def test_review_units_keyed_by_slot_with_question_text_are_unpacked():
    questions = [
        {"slot": "q-a-1", "family": "MULTIPLE_CHOICE", "prompt": "Which option matches?"},
        {"slot": "q-a-2", "family": "TRUE_FALSE_NOT_GIVEN", "prompt": "Is the statement true?"},
    ]
    units = {
        "q-a-2": {"question": "Is the statement true?", "family": "TRUE_FALSE_NOT_GIVEN"},
        "q-a-1": {"question": "Which option matches?", "family": "MULTIPLE_CHOICE"},
    }
    unpacked = bank._unpack_slots({"units": units}, "units", questions, "question")
    assert unpacked == {
        "units": [
            {"question": "q-a-1", "family": "MULTIPLE_CHOICE"},
            {"question": "q-a-2", "family": "TRUE_FALSE_NOT_GIVEN"},
        ]
    }


def test_review_draft_repairs_benign_shape_and_reference_anchors():
    public = {
        "questions": [
            {
                "slot": "q-a-1",
                "family": "REFERENCE_IDENTIFICATION",
                "passage": "passage-a",
                "options": [{"ref": "a", "text": "Groups"}, {"ref": "b", "text": "Values"}],
                "expression": {"paragraph": "b", "text": "They"},
            }
        ],
        "passages": [
            {
                "slot": "passage-a",
                "paragraphs": [
                    {"ref": "a", "text": "Values shape memory."},
                    {"ref": "b", "text": "Groups work. They help."},
                ],
            }
        ],
    }
    raw = {
        "units": [
            {
                "question": "q-a-1",
                "prompt": "What does They refer to?",
                "family": "REFERENCE_IDENTIFICATION",
                "answer": "a",
                "evidence": {"anchors": [{"paragraph": "b", "text": "Groups work."}]},
            }
        ]
    }
    repaired = bank._repair_draft(deepcopy(raw), public)
    unit = repaired["units"][0]
    assert "prompt" not in unit
    assert unit["evidence"] == {
        "kind": "text",
        "anchors": [
            {"paragraph": "b", "text": "They"},
            {"paragraph": "b", "text": "Groups"},
        ],
    }


def test_review_draft_repairs_single_citation_shape_but_keeps_invalid_choice():
    public = {
        "questions": [
            {
                "slot": "q-a-2",
                "family": "REFERENCE_IDENTIFICATION",
                "passage": "passage-a",
                "options": [
                    {"ref": "a", "text": "Groups"},
                    {"ref": "b", "text": "Values"},
                ],
                "expression": {"paragraph": "e", "text": "they"},
            }
        ],
        "passages": [
            {
                "slot": "passage-a",
                "paragraphs": [
                    {"ref": "e", "text": "Groups gather. They disagree."},
                ],
            }
        ],
    }
    raw = {
        "units": [
            {
                "question": "q-a-2",
                "family": "REFERENCE_IDENTIFICATION",
                "answer": "e",
                "evidence": {"paragraph": "e", "text": "they"},
            }
        ],
        "quality": {"answerable": True},
        "findings": [],
    }
    repaired = bank._repair_draft(deepcopy(raw), public)
    unit = repaired["units"][0]
    assert unit["answer"] == "e"
    assert unit["evidence"] == {
        "kind": "text",
        "anchors": [{"paragraph": "e", "text": "they"}],
    }


def test_reviewer_citation_sloppiness_falls_back_to_validated_key_evidence(monkeypatch):
    ctx, _, slots, _, draft = investigation_fixture("en", "B2", 4, monkeypatch)
    result = assemble(draft, ctx, slots, "replay")
    raw = blind_draft(draft)
    review_item = next(row for row in raw["units"] if "evidence" in row)
    review_item["evidence"]["anchors"] = [
        {"paragraph": review_item["evidence"]["anchors"][0]["paragraph"], "text": "fabricated reason"}
    ]
    review = assemble_review(ReviewDraft.model_validate(raw), result)
    validate_review(result.candidate, review)
    assert review.units is not None


def test_repairs_redundant_judgment_wrapper_and_matching_paragraph():
    absence = {"kind": "not_given", "searched": ["a"]}
    questions = [
        {"judgment": {
            "answer": "NOT_GIVEN",
            "evidence": {"answer": "NOT_GIVEN", "evidence": absence},
        }},
        {"family": "MATCHING_INFORMATION", "answer": "a", "paragraph": "a"},
        {"family": "MATCHING_INFORMATION", "answer": "a", "paragraph": "b"},
    ]
    bank._repair_draft({"questions": questions})
    assert questions[0]["judgment"]["evidence"] == absence
    assert "paragraph" not in questions[1]
    assert questions[2]["paragraph"] == "b"


def test_placeholder_rejected_before_review(monkeypatch):
    ctx, allocations, slots, _, draft = investigation_fixture("en", "B2", 7, monkeypatch)
    draft.questions[0].prompt = "PLACEHOLDER"
    candidate = assemble(draft, ctx, slots, "placeholder-test").candidate
    with pytest.raises(ValueError, match="placeholder_prompt"):
        validate_candidate(candidate, ctx, allocations)


def test_shared_pool_circuit_and_recovery(database):
    from time import monotonic

    from app.assessment.reading import reliability

    migrate(database)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        first = reliability.acquire(db, "free", 0, monotonic() + 60)
        second = reliability.acquire(db, "free", 0, monotonic() + 60)
        third = reliability.acquire(db, "free", 0, monotonic() + 60)
        error = bank.ProviderError("rate_limit", metadata={"retry_after": "75"})
        reliability.report(db, "free", 0, second, error, cooldown=120)
        reliability.report(db, "free", 0, third, error, cooldown=120)
        reliability.report(db, "free", 0, first)
        with pytest.raises(bank.ProviderError, match="circuit_open") as exc:
            reliability.acquire(db, "free", 0, monotonic() + 100)
        assert exc.value.metadata["retry_after"] > 60
        reliability.acquire(db, "other", 0, monotonic() + 100)
        db.execute("UPDATE reading_provider_cooldowns SET available_at=now()")
        probe = reliability.acquire(db, "free", 0, monotonic() + 100)
        reliability.report(db, "free", 0, probe)
        assert (
            db.execute(
                "SELECT failures FROM reading_provider_cooldowns WHERE route='free'"
            ).fetchone()["failures"]
            == 0
        )


def test_rate_limit_budget_preserves_generation_and_review(database, monkeypatch):
    class Limited(FakeProvider):
        def complete(self, schema, operation, data, system):
            if not self.calls or self.calls[-1][0] != operation:
                self.calls.append((operation, data, system))
                raise bank.ProviderError("rate_limit", metadata={"http_status": 429})
            return super().complete(schema, operation, data, system)

    settings = bank.get_settings().model_copy(
        update={"reading_max_calls_per_module": 2, "reading_max_http_attempts": 4}
    )
    monkeypatch.setattr(bank, "get_settings", lambda: settings)
    monkeypatch.setattr(bank, "sleep", lambda delay: None)
    migrate(database)
    content = Limited()
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        result = bank.generate(db, "en", "B2", content, fixture=True)
        assert result.module_id
        trace = db.execute(
            "SELECT provenance FROM reading_modules WHERE id=%s", (result.module_id,)
        ).fetchone()["provenance"]
    assert trace["content_operations"] == 2
    assert trace["request_budget_used"] == 4
    assert [op for op, _, _ in content.calls] == ["generate", "generate", "review", "review"]


LANGUAGES = ("en",)
BLUEPRINTS = ("screening", "A1", "A2", "B1", "B2", "C1", "C2")


def test_impossible_competency_pairing_is_rejected():
    bp = load_reading_skill("generate", "en", "B2", BLUEPRINT_VERSION).blueprint
    # Every passage requires an extractive task, but no permitted competency supports it.
    bp.passage_specs[0].allowed_competencies.remove("R02")
    with pytest.raises(skill.ReadingError, match="invalid_blueprint"):
        select_allocations(bp)


def test_replenishment_excludes_fixtures_and_serializes_workers(database, monkeypatch):
    migrate(database)
    with (
        psycopg.connect(database, autocommit=True, row_factory=dict_row) as db,
        psycopg.connect(database, autocommit=True, row_factory=dict_row) as other,
    ):
        assert bank.generate(db, "en", "B2", FakeProvider(), fixture=True).module_id
        assert next(inventory.inventory(db, "en", ["B2"]))["compatible"] == 0
        assert not inventory.metrics(db)

        def reject(*args):
            return bank.GenerationResult("test", None, ("review_clarity",))

        monkeypatch.setattr(bank, "generate", reject)
        args = (["en"], ["B2", "C1"], 1, 1, 1)
        jobs = inventory.replenish(db, *args)
        assert next(jobs)["blueprint"] == "B2"
        assert list(inventory.replenish(other, *args)) == [{"status": "busy"}]
        assert list(jobs) == []
        assert len(list(inventory.replenish(other, *args))) == 1


def test_worker_recovers_after_outage_and_stops_at_compatible_targets(database, monkeypatch):
    migrate(database)
    generate = bank.generate
    seeds = iter(range(50, 60))

    def offline(db, language, blueprint, content):
        seed = next(seeds)
        if seed == 50:
            return bank.GenerationResult("outage", None, ("circuit_open",))
        return generate(db, language, blueprint, FakeProvider(seed=seed))

    monkeypatch.setattr(bank, "generate", offline)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        bands = ["screening", "B2"]
        args = (db, ["en"], bands, 5, 3, 2)
        assert [r["reasons"] for r in inventory.replenish(*args)] == [("circuit_open",)]
        for _ in range(4):
            batch = list(inventory.replenish(*args))
            assert len(batch) == 2 and all(r["module_id"] for r in batch), batch
        assert list(inventory.replenish(*args)) == []
        assert [r["compatible"] for r in inventory.inventory(db, "en", bands)] == [5, 3]
        db.execute(
            """UPDATE reading_modules SET status='retired' WHERE id=(
               SELECT id FROM reading_modules WHERE blueprint_id='B2' LIMIT 1)"""
        )
        assert [r["blueprint"] for r in inventory.replenish(*args)] == ["B2"]
        assert list(inventory.replenish(*args)) == []


def test_worker_rechecks_external_stock_before_spending_budget(database, monkeypatch):
    migrate(database)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        generate = bank.generate
        monkeypatch.setattr(
            bank, "generate", lambda *_: bank.GenerationResult("test", None, ("review_clarity",))
        )
        jobs = inventory.replenish(db, ["en"], ["B2", "C1", "C2"], 1, 1, 2)
        assert next(jobs)["blueprint"] == "B2"
        assert generate(db, "en", "C1", FakeProvider()).module_id
        assert [row["blueprint"] for row in jobs] == ["C2"]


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
    ctx, _, slots, _, draft = investigation_fixture("en", "screening", 1, monkeypatch)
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
        exact_offset("The trip to Zurich is long.", "Zürich")
    with pytest.raises(DraftFailure, match="excerpt_ambiguous"):
        exact_offset("aaaa", "aa")
    assert exact_offset("Slowly—don’t go.", "don’t") == (7, 12)
    assert exact_offset("visit it", "it") == (6, 8)
    with pytest.raises(DraftFailure, match="excerpt_ambiguous"):
        exact_offset("visit it and check it", "it")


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


def test_recovered_review_keeps_call_defect_without_failing_candidate(database):
    migrate(database)
    content = FakeProvider(defects=(None, "malformed", None))
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        result = bank.generate(db, "en", "screening", content, fixture=True)
        assert result.module_id
        trace = db.execute(
            "SELECT provenance FROM reading_modules WHERE id=%s", (result.module_id,)
        ).fetchone()["provenance"]
    assert trace["calls"][1]["failure_stage"] == "draft_schema"
    assert "failed" not in trace["stages"].values()
    assert trace["stages"]["review"] == "passed"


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


def test_review_can_retry_with_last_call_after_rate_limit(database, monkeypatch):
    class Throttled(FakeProvider):
        def complete(self, schema, operation, data, system):
            if operation == "review" and len(self.calls) == 1:
                self.calls.append((operation, data, system))
                raise bank.ProviderError("rate_limit", metadata={"retry_after": "25"})
            return super().complete(schema, operation, data, system)

    delays = []
    settings = bank.get_settings().model_copy(update={"reading_max_calls_per_module": 3})
    monkeypatch.setattr(bank, "get_settings", lambda: settings)
    monkeypatch.setattr(bank, "sleep", delays.append)
    migrate(database)
    content = Throttled()
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        result = bank.generate(db, "en", "screening", content, fixture=True)
    assert result.module_id
    assert delays == [25]
    assert [op for op, _, _ in content.calls] == ["generate", "review", "review"]
    assert content.calls[1] == content.calls[2]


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


def test_strict_schema_constraints_survive_when_the_provider_guides_on_them():
    schema = bank._strict_schema(GenerationDraft.model_json_schema(), keep_constraints=True)
    questions = schema["properties"]["questions"]
    assert (questions["minItems"], questions["maxItems"]) == (8, 8)
    assert (schema["properties"]["passages"]["minItems"]) == 2
    # Union members must stay constraint-free: value keywords inside anyOf
    # branches break Google's guided branch selection (every item collapses
    # onto the first branch), so the count guarantees live outside them.
    value_keywords = {
        "pattern",
        "minLength",
        "maxLength",
        "minimum",
        "maximum",
        "minItems",
        "maxItems",
    }
    union_defs = bank._union_reachable_defs(GenerationDraft.model_json_schema())
    assert {"DraftMultipleChoice", "DraftTFNG"} <= union_defs

    def value_constraints(node, path=()):
        found = []
        if isinstance(node, dict):
            for key, child in node.items():
                if key in value_keywords:
                    found.append((*path, key))
                found += value_constraints(child, (*path, key))
        elif isinstance(node, list):
            for index, child in enumerate(node):
                found += value_constraints(child, (*path, index))
        return found

    for name in union_defs:
        assert value_constraints(schema["$defs"][name]) == [], name
    assert not value_constraints(questions["items"])
    assert all(not obj["additionalProperties"] for obj in schema["$defs"].values())
    # Branch choice itself stays guided: the family enum survives.
    mc = schema["$defs"]["DraftMultipleChoice"]["properties"]
    assert mc["family"]["enum"] == ["MULTIPLE_CHOICE"]


def test_pin_allocations_binds_each_family_branch_to_its_own_slots():
    slots = [
        {
            "slot": "passage-a",
            "questions": [
                {"slot": "q-a-1", "family": "MULTIPLE_CHOICE"},
                {"slot": "q-a-2", "family": "TRUE_FALSE_NOT_GIVEN"},
            ],
        },
        {
            "slot": "passage-b",
            "questions": [
                {"slot": "q-b-1", "family": "MULTIPLE_CHOICE"},
                {"slot": "q-b-2", "family": "SHORT_ANSWER"},
            ],
        },
    ]
    original = GenerationDraft.model_json_schema()
    questions = [q for p in slots for q in p["questions"]]
    adapted = bank._slot_schema(original, questions, review=False, passages=slots)
    assert len(original["properties"]["questions"]["items"]["oneOf"]) == 5
    strict = bank._strict_schema(adapted, keep_constraints=True)
    fields = strict["properties"]["questions"]
    assert strict["properties"]["passages"]["required"] == ["passage-a", "passage-b"]
    assert fields["required"] == [q["slot"] for q in questions]
    assert fields["additionalProperties"] is False
    items = {q["slot"]: q for q in reversed(questions)}
    assert bank._unpack_slots({"questions": items}, "questions", questions, "slot") == {
        "questions": questions
    }
    items["q-a-1"] = items["q-b-1"]
    assert bank._unpack_slots({"questions": items}, "questions", questions, "slot") == {
        "questions": items
    }
    for q in questions:
        props = fields["properties"][q["slot"]]["properties"]
        assert props["slot"]["enum"] == [q["slot"]]
        assert props["family"]["enum"] == [q["family"]]
    review = bank._slot_schema(bank.ReviewDraft.model_json_schema(), questions, review=True)
    units = bank._strict_schema(review, keep_constraints=True)["properties"]["units"]
    for q in questions:
        choices = units["properties"][q["slot"]]["anyOf"]
        assert [c["properties"]["family"]["enum"] for c in choices] == [[q["family"]], ["UNSOLVED"]]


def test_repair_draft_maps_an_option_text_back_to_its_reference():
    def mc(answer, options=None):
        return {
            "family": "MULTIPLE_CHOICE",
            "answer": answer,
            "options": options
            or [
                {"ref": "a", "text": "8 a.m."},
                {"ref": "b", "text": "9 a.m."},
                {"ref": "c", "text": "10 a.m."},
                {"ref": "d", "text": "No service"},
            ],
        }

    ambiguous = mc("8 a.m.")
    ambiguous["options"][1]["text"] = "8 a.m."
    raw = {"questions": [mc("8 a.m."), mc("a"), mc("totally different"), ambiguous]}
    repaired = bank._repair_draft(raw)
    assert [q["answer"] for q in repaired["questions"]] == ["a", "a", "totally different", "8 a.m."]
    # Non-draft payloads pass through untouched.
    assert bank._repair_draft([1, 2, 3]) == [1, 2, 3]
    assert bank._repair_draft({"questions": "not-a-list"}) == {"questions": "not-a-list"}


def test_repair_draft_turns_a_word_for_the_punctuation_set_into_the_empty_set():
    def extractive(punctuation):
        return {
            "family": "SENTENCE_COMPLETION",
            "answer": ["six"],
            "normalization": {"ignore_case": True, "surrounding_punctuation": punctuation},
        }

    raw = {
        "questions": [
            extractive("none"),
            extractive("None."),
            extractive(" ., "),
            extractive("."),
            extractive(""),
        ]
    }
    repaired = bank._repair_draft(raw)
    assert [q["normalization"]["surrounding_punctuation"] for q in repaired["questions"]] == [
        "",
        "",
        " ., ",
        ".",
        "",
    ]
    assert bank._repair_punctuation_set("n/a") == "n/a"
    assert bank._repair_punctuation_set("’") == "’"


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
    ctx, allocations, slots, _, draft = investigation_fixture("en", "screening", 1, monkeypatch)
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
            "support_absent": "No paragraph states it.",
            "contradiction_absent": "No paragraph contradicts it.",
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
        "True",
        "False",
        "Not given",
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
