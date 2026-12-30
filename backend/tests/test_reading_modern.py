import json
from copy import deepcopy

import pytest
from psycopg.types.json import Jsonb

from app.assessment.reading import bank, configuration, diagnostic, preflight
from app.assessment.reading.fixtures import ReadingFixture, fixture_allocations
from app.assessment.reading.sentences import FrozenPassageIndex
from app.assessment.reading.text import ReadingError
from app.config import get_settings


@pytest.mark.parametrize("old", ["1.0.0", "1.1.0", "2.0.0", "2.3.0", "2.5.0"])
def test_obsolete_generation_versions_are_rejected(monkeypatch, old):
    with pytest.raises(ReadingError, match=r"Use 2\.6\.0"):
        configuration.current_config("en", skill_version=old)
    with pytest.raises(ReadingError, match=r"Use 2\.6\.0"):
        bank.generate(None, "en", "B2", None, snapshot=Jsonb({"skill_version": old}))
    monkeypatch.setenv("READING_TIMED_SKILL", old)
    get_settings.cache_clear()
    with pytest.raises(ReadingError, match=r"remove READING_TIMED_SKILL"):
        configuration.current_config("en")


def test_retired_feature_flags_cannot_select_an_old_pipeline(monkeypatch):
    for name in ("READING_DIAGNOSTIC_V2_ENABLED", "READING_DIAGNOSTIC_V3_ENABLED",
                 "READING_SEGMENTED_GENERATION"):
        monkeypatch.setenv(name, "false")
    current = configuration.current_config("en")
    assert current.skill_version == current.output_contract_version == "2.6.0"
    assert tuple(current.blueprints) == ("B2", "C1")
    assert current.blueprint_version == "2.6.0"


def test_old_blueprint_is_not_resolved():
    with pytest.raises(ReadingError, match="unsupported_blueprint_version"):
        bank.load_blueprint_contexts("en", "B2", "2.0.0", skill_version="2.6.0")


def test_missing_replay_is_rejected_before_provider_or_database(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(diagnostic, "reading_providers", lambda *_: pytest.fail("Route resolved"))
    monkeypatch.setattr(diagnostic, "disposable_bank", lambda *_: pytest.fail("Database opened"))
    monkeypatch.setattr("sys.argv", ["reading_diagnostic", "--replay", str(tmp_path)])
    with pytest.raises(SystemExit) as exc:
        diagnostic.main()
    assert exc.value.code == 2
    assert "Unreplayable" in capsys.readouterr().err


@pytest.mark.parametrize("mode", ["full", "partial", "tampered", "pending", "recover"])
def test_wire_replay_reuses_production_lifecycle(database, monkeypatch, tmp_path, mode):
    for role in ("GENERATION", "REVIEW", "REFINEMENT"):
        monkeypatch.setenv(f"READING_{role}_PROVIDER", "openai")
        monkeypatch.setenv(f"READING_{role}_MODEL", "gpt-4.1-mini")
    monkeypatch.setenv("OPENAI_API_KEY", "offline-test-credential")
    monkeypatch.setenv("DIAGNOSTIC_LLM_LOG", "off")
    get_settings.cache_clear()
    fixture = ReadingFixture()
    original = {}
    seen = []
    fail_review = mode in {"pending", "recover"}
    fail_once_in_recovery = False
    frozen_paragraphs = None

    async def exchange(config, body, metadata, max_bytes, deadline):
        nonlocal fail_once_in_recovery, frozen_paragraphs
        packet = json.loads(body["messages"][-1]["content"])
        operation = packet.pop("operation")
        segment = packet.get("segment", operation)
        seen.append(segment)
        metadata.update(request_attempted=True, http_attempts=1, http_status=200)
        schema = body["response_format"]["json_schema"]["schema"]
        if segment in ("passage", "length_repair"):
            assert set(schema["properties"]) == (
                {"passages"} if segment == "passage" else {"replacements"}
            )
            assert "natural reading-assessment passage" in body["messages"][0]["content"]
            # The compact transport packet keeps passage metadata in the trace.
            snapshot = configuration.AssessmentConfig.model_validate(trace["snapshot"])
            ctx = bank.load_blueprint_contexts("en", "B2", snapshot.blueprint_version,
                                               skill_version=snapshot.skill_version)["generate"]
            metadata = bank.PassagePlan.model_validate(trace["passage_plans"][0])
            packet["slots"] = bank.slot_table(ctx, [metadata])
        if segment == "questions":
            packet["frozen_passages"] = [
                {k: v for k, v in fixture.source["passages"][0].items() if k != "groups"}
            ]
            frozen_paragraphs = packet["frozen_passages"][0]["paragraphs"]
            count = packet["slots"][0]["paragraphs"]
            assert count["min"] <= len(frozen_paragraphs) <= count["max"]
            assert set(p["ref"] for p in frozen_paragraphs) == {
                sentence["paragraph"] for sentence in packet["sentence_index"]
            }
        if segment == "refine":
            assert packet["previous_draft"]["passages"][0]["paragraphs"] == frozen_paragraphs
            assert len(packet["sentences"]) == len(frozen_paragraphs)
            value = {"questions": {original["slot"]: original}}
        else:
            value = fixture.complete(operation, packet | {"_candidate_id": "wire-replay-offline"})
        if segment == preflight.REVIEW:
            private = {"question_blueprints", "private_answers", "approved_references"}
            assert not private & packet.keys()
        if segment == "passage":
            value = deepcopy(value)
            for paragraph in value["passages"][0]["paragraphs"]:
                paragraph["text"] = "Too short."
        if segment == "questions" and mode not in {"pending", "recover"}:
            reference = next(q for q in value["questions"]
                             if q["family"] == "REFERENCE_IDENTIFICATION")
            original.update(deepcopy(reference))
            reference["candidate_id"] = "unknown-occurrence"
        if segment == "review":
            public = packet["public"]
            paragraphs = public["passages"][0]["paragraphs"]
            assert all(p["id"] for p in paragraphs)
            assert [{k: p[k] for k in ("ref", "text")} for p in paragraphs] == frozen_paragraphs
            assert len(public["passages"][0]["sentences"]) == len(frozen_paragraphs)
            assert len(public["questions"]) == 10
            assert set(packet) <= {
                "language", "target_band", "skill_version", "blueprint_id",
                "blueprint_version", "blueprint_hash", "draft_version", "public", "defects",
            }
            assert all(
                not {"answer", "evidence", "justification"} & question.keys()
                for question in public["questions"]
            )
            if packet.get("defects"):
                defect, = packet["defects"]
                assert defect["path"] == ["findings"]
                assert defect["expected_type"] == "array"
                assert defect["actual_type"] == "missing"
            if mode == "recover" and fail_review:
                return 429, b'{"error":{"message":"Offline fixture throttled"}}'
            if fail_review or fail_once_in_recovery:
                del value["findings"]
                fail_once_in_recovery = False
        raw = {
            "model": config.model, "usage": {"prompt_tokens": 2, "completion_tokens": 3},
            "choices": [{"finish_reason": "stop", "message": {"content": json.dumps(value)}}],
        }
        return 200, json.dumps(raw).encode()

    monkeypatch.setattr(diagnostic.transport, "_exchange", exchange)
    settings = get_settings()
    trace = {
        "format": diagnostic.TRACE_FORMAT, "finished": False, "entry_point": "generate",
        "blueprint": "B2", "snapshot": configuration.current_config("en").model_dump(mode="json"),
        "budgets": {key: getattr(settings, key) for key in diagnostic.BUDGET_FIELDS},
        "passage_plans": [], "exchanges": [], "candidate_ids": [],
    }
    with diagnostic.disposable_bank(database) as db:
        recorded = diagnostic.run(db, trace, replay=False)
    if mode in {"pending", "recover"}:
        assert recorded["outcome"] == "awaiting_independent_review"
        assert not recorded["bank_approval_completed"]
        assert seen.count("review") == (1 if mode == "recover" else 2)
    else:
        assert recorded["bank_approval_completed"], recorded
        assert seen == [
            "passage", "length_repair", *preflight.STAGES,
            "questions", "refine", "review",
        ]
    if mode == "recover":
        with diagnostic.disposable_bank(database) as db:
            pending = trace["pending"]
            diagnostic.checkpoint(db, pending)
            content = bank.ConfiguredContent(
                exchange=lambda *_: pytest.fail("Changed review route"),
            )
            content.settings = content.settings.model_copy(
                update={"reading_review_model": "gpt-4.1"},
            )
            assert bank.resume_review(db, pending["id"], content) is None
            pending["provenance"]["recovery"]["next_eligible_at"] = "2000-01-01T00:00:00Z"
        with diagnostic.disposable_bank(database) as db:
            diagnostic.checkpoint(db, pending)
            held = bank.resume_review(db, pending["id"], content)
            assert held.reasons == ("stage_configuration_changed",)

        fail_review = False
        fail_once_in_recovery = True
        trace = trace | {
            "entry_point": "resume_review", "exchanges": [], "candidate_ids": [],
            "passage_plans": [], "finished": False,
        }
        with diagnostic.disposable_bank(database) as db:
            recorded = diagnostic.run(db, trace, replay=False)
        assert recorded["bank_approval_completed"], recorded
        assert [event for event in seen if event == "length_repair"] == ["length_repair"]
    monkeypatch.setattr(diagnostic.transport, "_exchange", lambda *_: pytest.fail("Network"))
    if mode == "partial":
        trace["finished"] = False
        trace["exchanges"] = trace["exchanges"][:2]
    if mode == "tampered":
        trace["exchanges"][2]["request"]["messages"][0]["content"] = "changed prompt"
    (tmp_path / "trace.json").write_text(json.dumps(trace, default=str))
    loaded = diagnostic.load_trace(tmp_path)
    with diagnostic.disposable_bank(database) as db:
        if mode == "tampered":
            with pytest.raises(diagnostic.Unreplayable, match="request or route differs"):
                diagnostic.run(db, loaded, replay=True)
            return
        replayed = diagnostic.run(db, loaded, replay=True)
        row = db.execute(
            "SELECT public_module FROM reading_modules WHERE status='accepted'",
        ).fetchone()
    if mode == "partial":
        assert replayed["partial"] and replayed["passage_valid"]
        assert not replayed["questions_projected"] and not replayed["bank_approval_completed"]
    else:
        if mode in {"pending", "recover"}:
            assert replayed["recovery"]["status"] == recorded["recovery"]["status"]
            replayed.pop("recovery")
            recorded.pop("recovery")
        assert replayed == recorded
    if mode == "full":
        packets = [
            json.loads(entry["request"]["messages"][-1]["content"])
            for entry in trace["exchanges"]
        ]
        packet = next(p for p in packets if p.get("segment") == "question_feasibility")
        passage, = row["public_module"]["passages"]
        frozen, = next(
            candidate["provenance"]["frozen_passages"] for candidate in trace["candidates"]
            if "frozen_passages" in candidate["provenance"]
        )
        assert [p["text"] for p in frozen["paragraphs"]] == [
            p["text"] for p in passage["paragraphs"]
        ]
        index = FrozenPassageIndex.freeze(frozen)
        assert packet["passage_version"] == index.version
        assert packet["sentence_index"] == [
            {"id": sentence.id, "paragraph": sentence.paragraph, "text": sentence.text}
            for sentence in index.sentences.values()
        ]


def test_historical_shapes_cannot_pass_modern_segment_validation():
    from pathlib import Path

    fixture = json.loads(
        (Path(__file__).parent / "fixtures" / "reading_curl_slot_failures.json").read_text()
    )
    ctx = bank.load_blueprint_contexts("en", "B2", "2.6.0", skill_version="2.6.0")["generate"]
    slots = bank.slot_table(ctx, fixture_allocations(ctx.blueprint))
    raw = deepcopy(fixture["responses"]["intellect_4"]["draft"])
    # The historical reply used invalid paragraph refs. Modern validation rejects the
    # association even if the body is shortened to a single passage.
    passage = raw["passages"][1]
    passage_only = {key: passage[key] for key in ("slot", "title", "paragraphs")}
    passage_only["slot"] = slots[0]["slot"]
    with pytest.raises(bank.DraftFailure, match="schema_validation"):
        typed = bank._validate_response(bank.scoped.PassageResponse, {"passages": [passage_only]})
        bank._check_segment_slots(typed, {"slots": slots, "segment": "passage"})
    historical_questions = fixture["responses"]["muse_ember"]["draft"]["questions"]
    with pytest.raises(bank.DraftFailure, match="schema_validation"):
        typed = bank._validate_response(bank.scoped.QuestionResponse, {
            "passages": [{"slot": slots[0]["slot"], "groups": []}],
            "questions": historical_questions, "rationale": "Historical incomplete allocation",
        })
        bank._check_segment_slots(typed, {"slots": slots, "segment": "questions"})
