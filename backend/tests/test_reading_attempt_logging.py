import json
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from datetime import UTC, datetime

import psycopg
import pytest
from psycopg.rows import dict_row

from app.assessment.reading import attempt_log, bank, preflight, reviewer_benchmark
from app.assessment.reading.fixtures import ReadingFixture, blind_draft
from app.assessment.text_ai.configuration import ProviderError
from app.config import get_settings
from app.migrate import migrate


def read_journal(root):
    return [
        (path.parent, json.loads(path.read_text()))
        for path in sorted(root.glob("*/*/*/*/attempt.json"))
    ]


def journal_events(path):
    return [json.loads(event.read_text()) for event in sorted(path.glob("events/*.json"))]


@pytest.fixture
def local_bank(database):
    migrate(database)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        yield db


class Content:
    def __init__(self, transform=None):
        self.fixture = ReadingFixture()
        self.transform = transform
        self.calls = []

    def complete(self, schema, operation, data, system):
        stage = data.get("segment", operation)
        self.calls.append(stage)
        if stage == "review":
            assert len(data["public"]["questions"]) == len(self.fixture.draft.questions)
            assert not any(
                {"answer", "evidence", "justification"} & question.keys()
                for question in data["public"]["questions"]
            )
        value = self.fixture.complete(operation, data)
        if self.transform:
            value = self.transform(stage, deepcopy(value))
        return value, "synthetic-v1", {"total_tokens": 10}


def root():
    from pathlib import Path

    return Path(get_settings().reading_attempt_log_directory)


def test_c1_attempt_report_contains_all_stages(local_bank):
    content = Content()
    result = bank.generate(local_bank, "en", "C1", content, fixture=True)
    assert result.module_id, result.reasons
    ((path, metadata),) = read_journal(root())
    assert metadata["final_status"] == "approved"
    assert metadata["reading_skill_version"] == metadata["blueprint_version"] == "2.6.0"
    assert metadata["operation_count"] == 6
    report = (path / "README.md").read_text()
    for section in (
        "Generation configuration",
        "Passage generation",
        "Question generation",
        "Independent answers",
        "Reviews",
        "Final result",
    ):
        assert f"## {section}" in report
    assert "author_answers" in report
    assert "canonical-review" in report
    assert "suitability-record-validation" in report
    assert content.calls == [
        "passage", *preflight.STAGES, "questions", "review",
    ]


@pytest.mark.parametrize("repeat,count", [("Underlength.", 1), ("Overlength. " * 120, 120)])
def test_rejected_passage_remains_in_full(local_bank, monkeypatch, repeat, count):
    monkeypatch.setenv("READING_LENGTH_REPAIRS", "0")

    def transform(stage, value):
        if stage == "passage":
            for paragraph in value["passages"][0]["paragraphs"]:
                paragraph["text"] = repeat
        return value

    result = bank.generate(local_bank, "en", "B2", Content(transform), fixture=True)
    assert not result.module_id
    logs = read_journal(root())
    assert logs
    assert any(log["parent_attempt_id"] for _, log in logs[1:] + logs[:1])
    for path, metadata in logs:
        events = journal_events(path)
        passage = next(row["data"] for row in events if row["event"] == "decoded-response")
        paragraphs = passage["passages"][0]["paragraphs"]
        assert {p["text"] for p in paragraphs} == {repeat}
        validation = next(row["data"] for row in events if row["event"] == "passage-validation")
        assert validation["passage_words"] == count * len(paragraphs)
        assert metadata["final_status"] == "rejected"
        assert metadata["final_rejection_reason"] == "passage_length"
        assert metadata["generation_started_at"] == next(
            row["timestamp_utc"] for row in events
            if row["stage"] == "passage" and row["event"] == "operation-started"
        )
        assert metadata["generation_completed_at"] is not None
        assert metadata["generation_duration_ms"] >= 0
        assert metadata["generation_duration_seconds"] == round(
            metadata["generation_duration_ms"] / 1000, 3,
        )
        status = next(
            row for row in reversed(events)
            if row["stage"] == "attempt" and row["event"] == "status-changed"
        )
        for field in (
            "generation_started_at", "generation_completed_at",
            "generation_duration_ms", "generation_duration_seconds",
        ):
            assert status["data"][field] == metadata[field]
            assert f'"{field}":' in (path / "README.md").read_text().split(
                "## Final result", 1,
            )[1]
        assert "passage_length" in (path / "timeline.md").read_text()
        assert repeat.strip() in (path / "README.md").read_text()


@pytest.mark.parametrize("stage", ["questions", "review"])
def test_malformed_decoded_content_survives(local_bank, stage):
    def transform(current, value):
        return {"bad": "synthetic malformed payload"} if current == stage else value

    bank.generate(local_bank, "en", "B2", Content(transform), fixture=True)
    events = [event for path, _ in read_journal(root()) for event in journal_events(path)]
    assert any(
        row["stage"] == stage
        and row["event"] == "decoded-response"
        and row["data"] == {"bad": "synthetic malformed payload"}
        for row in events
    )
    assert any(row["event"] == "validation-rejected" for row in events)
    if stage == "review":
        assert any(row["event"] == "normalized-response" for row in events)


def test_invalid_answer_is_preserved_in_rejected_question(local_bank):
    def transform(stage, value):
        if stage == "questions":
            selected = next(item for item in value["questions"] if "options" in item)
            selected["answer"] = "z"
        return value

    bank.generate(local_bank, "en", "B2", Content(transform), fixture=True)
    events = [row for path, _ in read_journal(root()) for row in journal_events(path)]
    assert any(
        row["stage"] == "questions"
        and row["event"] == "decoded-response"
        and any(item.get("answer") == "z" for item in row["data"]["questions"])
        for row in events
    )
    assert any(row["event"] == "validation-rejected" for row in events)


def test_retry_and_resume_preserve_original_review_artifacts(local_bank, database):
    content = Content()
    original_complete = content.complete

    def fail_review(schema, operation, data, system):
        if operation == "review":
            raise ProviderError("configuration")
        return original_complete(schema, operation, data, system)

    content.complete = fail_review
    result = bank.generate(local_bank, "en", "C1", content, fixture=True)
    assert result.reasons[-1] == "review_pending"
    ((path, pending),) = read_journal(root())
    original = {event: event.read_bytes() for event in (path / "events").glob("*.json")}
    old_timeline = (path / "timeline.md").read_bytes()
    content.complete = original_complete
    module = local_bank.execute("SELECT id FROM reading_modules").fetchone()["id"]
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as recovery:
        resumed = bank.resume_review(recovery, str(module), content)
        assert resumed.module_id == str(module)
        assert bank.resume_review(recovery, str(module), content) is None
    ((_, complete),) = read_journal(root())
    assert complete["attempt_id"] == pending["attempt_id"]
    assert complete["final_status"] == "approved" and complete["recovery_count"] == 1
    assert complete["generation_started_at"] == pending["generation_started_at"]
    assert complete["generation_duration_ms"] >= pending["generation_duration_ms"]
    assert (path / "timeline.md").read_bytes().startswith(old_timeline)
    assert all(event.read_bytes() == value for event, value in original.items())
    assert content.calls == [
        "passage", *preflight.STAGES, "questions", "review",
    ]


def test_open_journal_survives_restart_and_marks_interruption(tmp_path):
    journal = attempt_log.AttemptLog.create(tmp_path, cefr_level="C1")
    journal.event(
        "passage", "decoded-response", data="Full synthetic text", section="Passage generation"
    )
    timeline = (journal.path / "timeline.md").read_bytes()
    attempt_log.mark_stale(tmp_path)
    assert json.loads((journal.path / "attempt.json").read_text())["final_status"] == "running"
    journal.close()
    attempt_log.mark_stale(tmp_path)
    ((_, interrupted),) = read_journal(tmp_path)
    assert interrupted["final_status"] == "interrupted"
    assert interrupted["completed"] is None
    assert interrupted["final_rejection_reason"] is None
    assert (journal.path / "timeline.md").read_bytes().startswith(timeline)
    assert "Full synthetic text" in (journal.path / "README.md").read_text()


def test_runtime_timezone_and_daylight_saving(tmp_path, monkeypatch):
    monkeypatch.setenv("TZ", "Europe/Stockholm")
    assert attempt_log.zone_name() == "Europe/Stockholm"
    early = datetime(2026, 10, 25, 0, 30, tzinfo=UTC)
    late = datetime(2026, 10, 25, 1, 30, tzinfo=UTC)
    first, second = [attempt_log.stamp(attempt_log.zone_name(), utc) for utc in (early, late)]
    assert first["timestamp_local"].startswith("2026-10-25T02:30:00+02:00")
    assert second["timestamp_local"].startswith("2026-10-25T02:30:00+01:00")
    assert first["timestamp_utc"] < second["timestamp_utc"]
    journal = attempt_log.AttemptLog.create(tmp_path, cefr_level="B2")
    journal.close()
    assert "Europe/Stockholm" in (journal.path / "README.md").read_text()


def test_concurrent_journals_and_secret_redaction(tmp_path):
    def write(index):
        journal = attempt_log.AttemptLog.create(tmp_path, secrets=("fixture-token-string",))
        journal.event(
            "review",
            "wire-response",
            section="Reviews",
            data={
                "index": index,
                "authorization": "unknown-auth",
                "raw": "fixture-token-string Bearer invented-bearer https://u:p@localhost/test",
            },
        )
        journal.close()
        return journal.path

    with ThreadPoolExecutor(max_workers=4) as executor:
        paths = list(executor.map(write, range(8)))
    assert len(set(paths)) == 8
    for index, path in enumerate(paths):
        assert journal_events(path)[1]["data"]["index"] == index
        for file in path.rglob("*"):
            if file.is_file():
                value = file.read_text()
                for secret in ("fixture-token-string", "unknown-auth", "invented-bearer", "u:p@"):
                    assert secret not in value


def test_journal_error_prevents_bank_approval(local_bank, monkeypatch):
    original = attempt_log.AttemptLog.event

    def broken(self, stage, kind, **kwargs):
        if stage == "approval":
            raise OSError("test storage unavailable")
        return original(self, stage, kind, **kwargs)

    monkeypatch.setattr(attempt_log.AttemptLog, "event", broken)
    with pytest.raises(OSError, match="test storage unavailable"):
        bank.generate(local_bank, "en", "C1", Content(), fixture=True)
    assert not local_bank.execute(
        "SELECT id FROM reading_modules WHERE status='accepted'"
    ).fetchone()


def test_benchmark_accounting_keeps_inconclusive_separate():
    ctx, _, _, raw = reviewer_benchmark._source()
    response = blind_draft(bank.scoped.GenerationResponse.model_validate(raw))

    def solve(_schema, _operation, data, _instructions):
        assert "private_answers" not in data and len(data["public"]["questions"]) == 10
        return deepcopy(response), {}

    results = reviewer_benchmark.run(solve, cases=reviewer_benchmark.CASES[:2])
    report = reviewer_benchmark.summarize(results)
    assert report["total"] == report["correct"] + report["incorrect"] + report["inconclusive"]
    assert report["true_negative"] == report["true_positive"] == 1
    assert ctx.skill_version == "2.6.0"

    def unavailable(*_):
        raise ProviderError("timeout")

    report = reviewer_benchmark.summarize(
        reviewer_benchmark.run(
            unavailable,
            cases=reviewer_benchmark.CASES[:1],
        )
    )
    assert report["inconclusive"] == 1
    assert report["errors"] == {"provider": 1}


def test_malformed_wire_body_is_durable_before_decoder(local_bank, monkeypatch):
    for role in ("GENERATION", "REVIEW", "REFINEMENT"):
        monkeypatch.setenv(f"READING_{role}_PROVIDER", "openai")
        monkeypatch.setenv(f"READING_{role}_MODEL", "gpt-4.1-mini")
    monkeypatch.setenv("READING_PASSAGE_ATTEMPTS", "1")
    monkeypatch.setenv("READING_CANDIDATE_ATTEMPTS", "1")
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", str(bank.GENERATION_OPERATIONS))

    async def exchange(config, body, metadata, max_bytes, deadline):
        metadata.update(request_attempted=True, http_attempts=1, http_status=200)
        return 200, json.dumps(
            {
                "model": config.model,
                "choices": [
                    {
                        "finish_reason": "stop",
                        "message": {"content": '{"passages": broken'},
                    }
                ],
            }
        ).encode()

    result = bank.generate(
        local_bank, "en", "C1", bank.ConfiguredContent(exchange=exchange, replay=True)
    )
    assert not result.module_id
    ((path, metadata),) = read_journal(root())
    events = journal_events(path)
    envelope = next(row for row in events if row["event"] == "wire-body")
    raw = next(row for row in events if row["event"] == "wire-response")
    rejected = next(row for row in events if row["event"] == "validation-rejected")
    assert envelope["sequence"] < raw["sequence"] < rejected["sequence"]
    assert envelope["data"]["complete"] is True
    assert json.loads(envelope["data"]["body"])["choices"][0]["message"]["content"] == raw["data"]
    assert raw["data"] == '{"passages": broken'
    assert rejected["code"] == metadata["final_rejection_reason"] == "invalid_json"


def test_full_review_runs_again_after_scoped_revision(local_bank):
    class ScopedContent(Content):
        target = None
        original = None
        amended = False

        def complete(self, schema, operation, data, system):
            if operation == "review" and self.target is None:
                value, model, usage = super().complete(schema, operation, data, system)
                unit = next(unit for unit in value["units"] if unit["family"] == "SHORT_ANSWER")
                self.target = unit["question"]
                unit.clear()
                unit.update(
                    family="UNSOLVED",
                    question=self.target,
                    reason="ambiguous",
                    explanation="The fixture identifies an ambiguous reading.",
                )
                self.original = data["public"]
                return value, model, usage
            if operation == "refine":
                self.calls.append("refine")
                assert data["repair_scope"] == [self.target]
                old = next(q for q in self.fixture.draft.questions if q.slot == self.target)
                amended = old.model_copy(
                    update={"prompt": "Identify the specific detail. " + old.prompt}
                )
                self.fixture.draft = self.fixture.draft.model_copy(
                    update={
                        "questions": [
                            amended if q.slot == self.target else q
                            for q in self.fixture.draft.questions
                        ],
                    }
                )
                self.amended = True
                return {"questions": {self.target: amended.model_dump()}}, "synthetic-v1", {}
            if operation == "review":
                assert self.amended and self.original["passages"] == data["public"]["passages"]
                old_questions = {q["slot"]: q for q in self.original["questions"]}
                for question in data["public"]["questions"]:
                    if question["slot"] != self.target:
                        assert old_questions[question["slot"]] == question
            return super().complete(schema, operation, data, system)

    content = ScopedContent()
    result = bank.generate(local_bank, "en", "B2", content, fixture=True)
    assert result.module_id, result.reasons
    assert content.calls == [
        "passage", *preflight.STAGES, "questions",
        "review", "refine", "review",
    ]
    ((path, metadata),) = read_journal(root())
    assert metadata["final_status"] == "approved"
    records = journal_events(path)
    first_start = next(
        row["timestamp_utc"] for row in records
        if row["stage"] == "passage" and row["event"] == "operation-started"
    )
    assert metadata["generation_started_at"] == first_start
    assert any(row["stage"] == "refine" and row["event"] == "operation-started"
               for row in records)
    assert sum(row["event"] == "canonical-review" for row in records) == 2
    assert any(row["event"] == "before-refinement" for row in records)
    (decision,) = [row for row in records if row["event"] == "fresh-review-decision"]
    assert decision["data"] == {
        "original_defects_resolved": True,
        "remaining_original_defects": [],
        "new_blocking_defects": [],
    }
    assert (
        sum(row["stage"] == "refine" and row["event"] == "validated-response" for row in records)
        == 1
    )


def test_generation_timer_starts_at_first_passage_operation_started(tmp_path, monkeypatch):
    ticks = iter([100.0, 102.5])
    monkeypatch.setattr(attempt_log, "monotonic", lambda: next(ticks))
    journal = attempt_log.AttemptLog.create(tmp_path, cefr_level="C1")
    started = attempt_log.stamp(None, datetime(2026, 1, 1, 12, 0, tzinfo=UTC))
    journal.event(
        "configuration", "assessment-contract", status="passed",
        data={"stage_configuration": {"provider": "test"}},
    )
    journal.event(
        "passage", "operation-started", status="running", timestamp=started,
    )
    journal.event("passage", "operation-started", status="running")
    journal.event("refine", "operation-started", status="running")
    journal.finish("approved")
    journal.close()
    assert (journal.path / "timer.json").is_file()
    metadata = json.loads((journal.path / "attempt.json").read_text())
    events = journal_events(journal.path)
    status = next(row for row in reversed(events) if row["event"] == "status-changed")
    assert metadata["generation_started_at"] == started["timestamp_utc"]
    assert metadata["generation_completed_at"] == status["timestamp_utc"]
    assert metadata["generation_duration_ms"] == 2500
    assert metadata["generation_duration_seconds"] == 2.5
    assert status["data"]["elapsed_ms"] >= 0
    for field in (
        "generation_started_at", "generation_completed_at",
        "generation_duration_ms", "generation_duration_seconds",
    ):
        assert status["data"][field] == metadata[field]
    final_result = (journal.path / "README.md").read_text().split("## Final result", 1)[1]
    assert f'"generation_started_at": "{metadata["generation_started_at"]}"' in final_result
    assert f'"generation_duration_ms": {metadata["generation_duration_ms"]}' in final_result
    assert (
        f'"generation_duration_seconds": {metadata["generation_duration_seconds"]}'
        in final_result
    )


def test_interrupted_attempt_recovers_persisted_generation_timer(tmp_path, monkeypatch):
    ticks = iter([50.0, 65.25])
    monkeypatch.setattr(attempt_log, "monotonic", lambda: next(ticks))
    journal = attempt_log.AttemptLog.create(tmp_path, cefr_level="B2")
    started = attempt_log.stamp(None, datetime(2026, 1, 2, 9, 30, tzinfo=UTC))
    journal.event(
        "passage", "operation-started", status="running", timestamp=started,
    )
    journal.close()
    resumed = attempt_log.AttemptLog(journal.path)
    assert resumed.acquire()
    resumed.finish("failed", reason="provider")
    resumed.close()
    metadata = json.loads((journal.path / "attempt.json").read_text())
    assert metadata["final_status"] == "failed"
    assert metadata["generation_started_at"] == started["timestamp_utc"]
    assert metadata["generation_duration_ms"] == 15250
    assert metadata["generation_duration_seconds"] == 15.25


def test_each_candidate_attempt_has_an_independent_generation_timer(tmp_path, monkeypatch):
    ticks = iter([10.0, 12.0, 30.0, 35.0])
    monkeypatch.setattr(attempt_log, "monotonic", lambda: next(ticks))
    first = attempt_log.AttemptLog.create(tmp_path, cefr_level="B2")
    first_started = attempt_log.stamp(None, datetime(2026, 1, 3, 8, 0, tzinfo=UTC))
    first.event(
        "passage", "operation-started", status="running", timestamp=first_started,
    )
    first.event("passage", "operation-started", status="running")
    first.finish("approved")
    first.close()
    second = attempt_log.AttemptLog.create(tmp_path, cefr_level="B2", retry=1)
    second_started = attempt_log.stamp(None, datetime(2026, 1, 3, 8, 5, tzinfo=UTC))
    second.event(
        "passage", "operation-started", status="running", timestamp=second_started,
    )
    second.finish("rejected", reason="passage_length")
    second.close()
    first_meta = json.loads((first.path / "attempt.json").read_text())
    second_meta = json.loads((second.path / "attempt.json").read_text())
    assert first_meta["generation_duration_ms"] == 2000
    assert second_meta["generation_duration_ms"] == 5000
    assert first_meta["generation_started_at"] == first_started["timestamp_utc"]
    assert second_meta["generation_started_at"] == second_started["timestamp_utc"]


def test_forward_migration_preserves_other_skills(database, tmp_path):
    from shutil import copyfile
    from uuid import uuid4

    from app.assessment import diagnostics
    from app.migrate import FILES

    for migration in FILES.glob("*.sql"):
        if migration.name < "022_":
            copyfile(migration, tmp_path / migration.name)
    migrate(database, tmp_path)
    owner, profile, diagnostic, reading, writing, listening = [uuid4() for _ in range(6)]
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        db.execute(
            "INSERT INTO accounts(id,email,password_hash) VALUES (%s,'test@example.org','fake')",
            (owner,),
        )
        db.execute(
            "INSERT INTO language_profiles(id,owner_id,learning_language,support_language) "
            "VALUES (%s,%s,'en','en')",
            (profile, owner),
        )
        db.execute(
            "INSERT INTO diagnostics(id,profile_id,request_id) VALUES (%s,%s,gen_random_uuid())",
            (diagnostic, profile),
        )
        for skill, attempt in (
            ("reading", reading),
            ("writing", writing),
            ("listening", listening),
        ):
            db.execute(
                """INSERT INTO assessment_attempts(id,profile_id,request_id,skill,language,
                   support_language,rubric_version,state,diagnostic_id)
                   VALUES (%s,%s,gen_random_uuid(),%s,'en','en','cefr-1','generating',%s)""",
                (attempt, profile, skill, diagnostic),
            )
        db.execute(
            """INSERT INTO reading_modules(id,language,blueprint_id,blueprint_version,
               skill_version,blueprint_hash,status,provenance)
               VALUES (gen_random_uuid(),'en','B2','2.0.0','2.5.0','old','candidate','{}')"""
        )
    migrate(database)
    migrate(database)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        assert {row["id"] for row in db.execute("SELECT id FROM assessment_attempts")} == {
            writing,
            listening,
        }
        assert db.execute("SELECT id FROM accounts").fetchone()["id"] == owner
        assert db.execute("SELECT id FROM language_profiles").fetchone()["id"] == profile
        loaded = diagnostics.detail(db, owner, diagnostic)
        assert loaded["completed_at"] is None and loaded["abandoned_at"] is None
        current_reading = db.execute(
            "SELECT id, reading_config FROM assessment_attempts WHERE skill='reading'"
        ).fetchone()
        assert current_reading["id"] != reading
        assert current_reading["reading_config"]["skill_version"] == "2.6.0"
        assert current_reading["reading_config"]["snapshot_version"] == 6
        assert len(diagnostics.detail(db, owner, diagnostic)["attempts"]) == 3
        assert not db.execute("SELECT * FROM reading_modules").fetchone()
        assert (
            db.execute("SELECT to_regclass('reading_deliveries') AS old").fetchone()["old"] is None
        )
        assert db.execute("SELECT to_regclass('reading_prefetch') AS old").fetchone()["old"] is None
        with pytest.raises(psycopg.errors.CheckViolation):
            db.execute(
                """INSERT INTO reading_modules(id,language,blueprint_id,blueprint_version,
                   skill_version,blueprint_hash,status,provenance)
                   VALUES (gen_random_uuid(),'en','B2','2.0.0','2.5.0','old','candidate','{}')"""
            )
