import asyncio
import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from threading import Event
from time import monotonic, sleep
from uuid import uuid4

import pytest

from app.assessment.text_ai import transport
from app.assessment.text_ai.configuration import ProviderError, resolve_reading
from app.assessment.writing_v3 import audit, contracts, policy, worker
from app.config import Settings
from app.db import get_pool
from tests.conftest import signin


def choice(level, quote="The route"):
    return {
        "level": level, "rationale": "Observable control in this sample.",
        "evidence": [] if level == "NOT_OBSERVED" else [{"quote": quote, "start": 0}],
        "limitations": [],
    }


def rating(level, quote="The route", **overrides):
    dimensions = {
        dimension: choice(overrides.get(dimension, level), quote)
        for dimension in contracts.Profile.model_fields
    }
    return {
        "dimensions": dimensions, "basic_communication": True, "fulfillment": "Addresses the task.",
        "readability": {"serious_impairment": False, "rationale": "Readable.", "evidence": []},
    }


def task_set():
    return {"tasks": [
        {
            "position": position, "title": title,
            "scenario": "A town is planning a public service.",
            "audience": "Town council", "purpose": purpose, "genre": genre,
            "instructions": ["Write about the public service using the supplied scenario."],
        }
        for position, title, purpose, genre in (
            (1, "Bus stop notice", "Inform residents", "Notice"),
            (2, "Library hours", "Recommend opening times", "Proposal"),
            (3, "Repair grants", "Weigh competing funding models", "Analysis"),
        )
    ]}


def test_configured_word_limits():
    assert policy.MINIMUMS == (50, 240, 500)
    assert policy.RANGES == ((50, 100), (240, 420), (500, 800))


def test_word_count_and_evidence():
    assert policy.word_count("Don’t re‑open under 2.75 — café 3") == 6
    assert policy.word_count("e\u0301cole 👍 ;") == 1
    assert policy.word_count("  … ") == 0
    assert [policy.word_count("go " * size) for size in (19, 20, 49, 50, 79, 80)] == [
        19, 20, 49, 50, 79, 80
    ]
    text = "Hola mundo. The route doesn’t run on Sunday. Hola."
    language = contracts.Language.model_validate({
        "status": "MIXED_LANGUAGE", "rationale": "English and Spanish passages.",
        "english": [{"quote": "The route doesn’t run on Sunday.", "start": None}],
        "other_language": [{"quote": "Hola mundo.", "start": 0}],
    })
    intervals = policy.language_ranges(text, language)
    assert sum(policy.word_count(text[a:b]) for a, b in intervals) == 6
    with pytest.raises(policy.Defect, match="ineligible_quote"):
        policy.verify_spans(text, language.other_language, "/evidence", intervals)
    with pytest.raises(policy.Defect, match="quote_mismatch"):
        policy.span_range(text, contracts.Span(quote="The bus", start=12), "/evidence")


def test_v3_migration_preserves_existing_diagnostic_tables(database, tmp_path):
    import psycopg

    from app.migrate import FILES, migrate

    for migration in FILES.glob("[0-9][0-9][0-9]_*.sql"):
        if migration.name.startswith("028_"):
            continue
        (tmp_path / migration.name).symlink_to(migration.resolve())
    migrate(database, tmp_path)
    with psycopg.connect(database) as db:
        before = db.execute("SELECT name,checksum FROM schema_migrations ORDER BY name").fetchall()
    migrate(database)
    migrate(database)
    with psycopg.connect(database) as db:
        after = db.execute("SELECT name,checksum FROM schema_migrations ORDER BY name").fetchall()
        assert after[:-1] == before
        assert after[-1][0] == "028_writing_diagnostics_v3.sql"
        assert db.execute("SELECT to_regclass('writing_v2_attempts')").fetchone()[0]
        assert db.execute("SELECT to_regclass('assessment_attempts')").fetchone()[0]


@pytest.mark.parametrize("valid", product((False, True), repeat=3))
def test_eligibility_matrix(valid):
    outcomes = [
        {"status": "VALID" if available else "EMPTY", "level": score if available else None}
        for available, score in zip(valid, ("A2", "B2", "C2"), strict=True)
    ]
    expected = "C2" if all(valid) else "B2" if any(valid[1:]) else "A2" if valid[0] else None
    assert policy.classify(outcomes)["level"] == expected


def test_task_scores_use_intact_observed_profiles():
    observed = contracts.Rating.model_validate(rating("C2", coherence="B1"))
    assert [policy.task_level(slot, observed) for slot in (1, 2, 3)] == ["A2", "B2", "B2"]
    limited = contracts.Rating.model_validate(rating("B2", coherence="NOT_OBSERVED"))
    assert policy.task_level(3, limited) == "B2"
    limited.dimensions.vocabulary.level = "NOT_OBSERVED"
    assert policy.task_level(3, limited) is None
    incomplete = contracts.Rating.model_validate(
        rating("C2", coherence="NOT_OBSERVED", flexibility="NOT_OBSERVED")
    )
    assert policy.task_level(3, incomplete) == "B2"
    # Task 2 and Task 3 have complementary weaknesses. Neither earns B2 on its own.
    scores = [
        policy.task_level(2, contracts.Rating.model_validate(rating("B2", grammar="A2"))),
        policy.task_level(3, contracts.Rating.model_validate(rating("B2", style_register="A2"))),
    ]
    assert policy.classify(
        [{"status": "EMPTY", "level": None}]
        + [{"status": "VALID", "level": score} for score in scores],
    )["level"] == "B1"
    assert policy.classify([
        {"status": "VALID", "level": level} for level in ("A2", "B2", "A1")
    ])["level"] == "B2"


def test_reading_diagnostic_routes():
    config = Settings(
        _env_file=None, reading_provider="custom", reading_model="primary",
        custom_base_url="https://unused.invalid", reading_review_provider="custom",
        reading_review_model="reviewer",
        reading_independent_review_enabled=True,
    )
    assert config.reading_independent_review_enabled
    assert resolve_reading(config, "generate", reviewer=False).model == "primary"
    assert resolve_reading(config, "refine", reviewer=False).model == "primary"
    assert resolve_reading(config, "review", reviewer=False).model == "primary"
    assert resolve_reading(config, "review", reviewer=True).model == "reviewer"
    assert resolve_reading(config, "report", reviewer=False).model == "primary"
    unmigrated = config.model_copy(update={
        "reading_provider": None, "reading_model": "",
    })
    with pytest.raises(ProviderError, match="configuration"):
        resolve_reading(unmigrated, "generate", reviewer=False)


@pytest.mark.usefixtures("setup_v3")
def test_new_combined_diagnostic_uses_v3_without_resuming_legacy_attempts(site):
    client, mail = site
    signin(client, mail)
    profile = client.post(
        "/api/profiles", json={"learning_language": "en", "support_language": "en"}
    ).json()["id"]
    legacy = uuid4()
    request_id = str(uuid4())
    with get_pool().connection() as db:
        db.execute(
            "INSERT INTO diagnostics(id,profile_id,request_id) VALUES (%s,%s,%s)",
            (legacy, profile, request_id),
        )
    path = f"/api/profiles/{profile}/diagnostics"
    response = client.post(path, json={"request_id": request_id})
    assert response.status_code == 200
    group = response.json()
    assert [task["skill"] for task in group["attempts"]] == ["reading", "writing", "listening"]
    writing = group["attempts"][1]
    assert writing["writing_v3"] and client.get("/api/writing-v3/" + writing["id"]).is_success
    assert client.post(path, json={"request_id": request_id}).json()["id"] == group["id"]
    assert client.get(f"/api/diagnostics/{legacy}").status_code == 404
    assert client.get(path).json()[0]["id"] == group["id"]
    archived = client.post("/api/diagnostics/" + group["id"] + "/archive", json={})
    assert archived.is_success and archived.json()["attempts"][1]["state"] == "archived"
    with get_pool().connection() as db:
        old = db.execute("SELECT abandoned_at FROM diagnostics WHERE id=%s", (legacy,)).fetchone()
    assert old["abandoned_at"] is None


@pytest.fixture
def setup_v3(monkeypatch, tmp_path):
    import app.main

    async def manual_worker(stop):
        await stop.wait()

    monkeypatch.setattr(app.main, "writing_v3_worker", manual_worker)
    for name, val in {
        "APP_ENVIRONMENT": "test", "WRITING_DIAGNOSTIC_V3_ENABLED": "true",
        "WRITING_PROVIDER": "custom", "WRITING_MODEL": "primary",
        "WRITING_REVIEW_PROVIDER": "custom", "WRITING_REVIEW_MODEL": "reviewer",
        "WRITING_INDEPENDENT_REVIEW_ENABLED": "true", "CUSTOM_BASE_URL": "https://unused.invalid",
        "WRITING_V3_ATTEMPT_LOG_DIRECTORY": str(tmp_path / "writing-v3"),
    }.items():
        monkeypatch.setenv(name, val)


class Wire:
    def __init__(self, *, level="B2"):
        self.level = level
        self.started = {slot: Event() for slot in range(1, 4)}
        self.release = {slot: Event() for slot in range(1, 4)}
        self.calls = []
        self.reject_linguistic = False
        self.tasks_error = None
        self.fail_slot = None
        self.defer_slot = None
        self.deferrals = 0
        self.private_wire_marker = ""

    async def exchange(self, config, body, metadata, max_bytes, deadline, *, session=None):
        data = json.loads(body["messages"][1]["content"])
        stage = data["operation"]
        slot = data.get("task", {}).get("position")
        self.calls.append((stage, slot, config.model, session, data))
        if stage == "tasks":
            if self.tasks_error:
                raise ProviderError(self.tasks_error)
            result = task_set() if "artifact" not in data else self.review()
        elif stage == "language":
            if slot == self.fail_slot:
                raise ProviderError("context_window_exhausted")
            if slot == self.defer_slot and self.deferrals == 0:
                self.deferrals += 1
                raise ProviderError("timeout")
            if config.model == "primary":
                self.started[slot].set()
                assert self.release[slot].wait(12)
            result = {"status": "PREDOMINANTLY_ENGLISH", "english": [], "other_language": [],
                      "rationale": "English response."}
        elif stage == "sufficiency":
            result = {"status": "SUFFICIENT", "rationale": "Meaningful English.", "padding": []}
            if "Padding example" in data["original"]:
                result = {
                    "status": "INSUFFICIENT_CONTENT", "rationale": "No meaningful development.",
                    "padding": [{"quote": "Padding example", "start": 0}],
                }
        elif stage == "relevance":
            relevant = "Unrelated example" not in data["original"]
            result = {"relevant": relevant, "rationale": "Relevance judgment.", "evidence": []}
        elif stage == "linguistic":
            result = rating(self.level)
            if self.reject_linguistic and "repair" not in data:
                result["dimensions"]["grammar"]["evidence"][0]["quote"] = "A fake quote"
        else:
            assert stage == "report"
            example = data["classification"]["source_task"]
            original = data["originals"][example - 1]
            if data["outcomes"][2]["status"] == "VALID":
                example, original = 3, data["originals"][2]
            quote = "A final insight." if "A final insight." in original else "The route"
            result = self.review() if "artifact" in data else {
                "summary": "Your writing communicated clearly.", "strengths": [],
                "weaknesses": [], "priorities": ["Compare two options in one paragraph."],
                "examples": [{"task_position": example, "evidence": {"quote": quote, "start": None},
                              "kind": "STRENGTH", "explanation": "Makes a final point.",
                              "suggested_revision": None}],
            }
        raw = json.dumps({
            "trace": self.private_wire_marker,
            "model": config.model, "choices": [{
                "message": {"content": json.dumps(result)}, "finish_reason": "stop",
            }],
        }).encode()
        metadata["_on_body"](raw, status=200, complete=True)
        return 200, raw

    @staticmethod
    def review():
        return {"accepted": True, "affected_paths": [], "explanation": "Accepted."}


def run_batch():
    return asyncio.run(worker.run_batch())


def start_attempt(client, mail, monkeypatch, wire):
    signin(client, mail)
    created = client.post(
        "/api/profiles", json={"learning_language": "en", "support_language": "en"}
    )
    assert created.status_code == 201
    profile = created.json()["id"]
    monkeypatch.setattr(transport, "_exchange", wire.exchange)
    response = client.post(f"/api/profiles/{profile}/writing-v3", json={"request_id": str(uuid4())})
    assert response.status_code == 200
    path = "/api/writing-v3/" + response.json()["id"]
    assert client.get(f"/api/profiles/{profile}/writing-v2").status_code == 404
    assert run_batch()
    assert [task["position"] for task in client.get(path).json()["tasks"]] == [1, 2, 3]
    return path


def submit(client, path, originals):
    drafts = client.put(path + "/draft", json={"revision": 0, "originals": originals})
    assert drafts.status_code == 200
    body = {
        "originals": originals, "revision": drafts.json()["revision"], "request_id": str(uuid4()),
    }
    assert client.post(path + "/submit", json=body).status_code == 200
    assert client.post(path + "/submit", json=body).status_code == 200
    return body


def wait_done(client, path, position):
    deadline = monotonic() + 8
    while monotonic() < deadline:
        response = client.get(path).json()
        if response["progress"][position - 1]["state"] == "done":
            return response
        sleep(0.03)
    pytest.fail(f"Task {position} did not settle")


@pytest.mark.usefixtures("setup_v3")
def test_parallel_sessions_barrier_audit_and_immutability(site, monkeypatch, tmp_path):
    from app.config import get_settings

    client, mail = site
    wire = Wire()
    wire.private_wire_marker = "synthetic-writing-v3-secret"
    monkeypatch.setenv("CUSTOM_API_KEY", wire.private_wire_marker)
    get_settings.cache_clear()
    path = start_attempt(client, mail, monkeypatch, wire)
    original = "The route " + "adds accessible transport. " * 34 + "A final insight."
    body = submit(client, path, [original, original, original])
    with ThreadPoolExecutor(max_workers=1) as threads:
        pending = threads.submit(run_batch)
        try:
            assert all(signal.wait(6) for signal in wire.started.values())
            assert len({id(session) for stage, _, role, session, _ in wire.calls
                        if stage == "language" and role == "primary"}) == 3
            wire.release[3].set()
            first = wait_done(client, path, 3)
            assert first["state"] == "evaluating" and first["classification"] is None
            wire.release[1].set()
            assert wait_done(client, path, 1)["classification"] is None
        finally:
            for signal in wire.release.values():
                signal.set()
        assert pending.result(timeout=12)
    assert not any(stage == "report" for stage, *_ in wire.calls)
    assert client.get(path).json()["state"] == "reporting"
    assert run_batch()
    public = client.get(path).json()
    assert public["classification"]["level"] == "B2"
    assert public["feedback"]["examples"][0]["evidence"]["quote"] == "A final insight."
    assert all(value == original for value in public["originals"])
    assert [level["level"] for level in public["outcomes"]] == ["A2", "B2", "B2"]
    assert [role for stage, _, role, *_ in wire.calls if stage == "report"] == [
        "primary", "reviewer",
    ]
    body["originals"][0] += " edit"
    assert client.post(path + "/submit", json=body).status_code == 409
    assert client.put(
        path + "/draft", json={"revision": 1, "originals": body["originals"]}
    ).status_code == 409
    assert audit.export_next()
    timeline, = (tmp_path / "writing-v3").rglob("timeline.md")
    assert "evaluation_barrier" in timeline.read_text()
    assert all("A final insight." not in file.read_text()
               for file in timeline.parent.rglob("*.json"))
    with get_pool().connection() as db:
        captured = db.execute(
            """SELECT payload->>'wire_response' AS body FROM writing_v3_audit_payloads
               WHERE payload ? 'wire_response' LIMIT 1"""
        ).fetchone()
        assert "[redacted]" in captured["body"]
        assert wire.private_wire_marker not in captured["body"]
        db.execute("UPDATE writing_v3_attempts SET closed_at=now()-interval '31 days'")
    assert audit.expire_payloads() > 0
    assert "evaluation_barrier" in timeline.read_text()
    assert client.get(path).json()["classification"]["level"] == "B2"
    client.post("/api/auth/logout")
    signin(client, mail, "other@example.org")
    assert client.get(path).status_code == 404


@pytest.mark.usefixtures("setup_v3")
def test_disabled_review_still_repairs_and_empty_tasks_signal(site, monkeypatch):
    from app.config import get_settings

    monkeypatch.setenv("WRITING_INDEPENDENT_REVIEW_ENABLED", "false")
    get_settings.cache_clear()
    client, mail = site
    wire = Wire()
    wire.reject_linguistic = True
    wire.release[1].set()
    path = start_attempt(client, mail, monkeypatch, wire)
    submit(client, path, ["The route brings more buses to the public park and opens later in "
                          "the evening for other visitors from the surrounding area.", "", ""])
    assert run_batch()
    assert run_batch()
    state = client.get(path).json()
    assert state["classification"]["level"] == "A2"
    assert [row["status"] for row in state["outcomes"]] == ["VALID", "EMPTY", "EMPTY"]
    calls = [data for stage, _, _, _, data in wire.calls if stage == "linguistic"]
    assert len(calls) == 2 and calls[1]["repair"]["path"] == "/dimensions/grammar"
    assert all(role != "reviewer" for _, _, role, *_ in wire.calls)
    with get_pool().connection() as db:
        count = db.execute(
            """SELECT count(*) AS total FROM writing_v3_events
               WHERE data->>'status'='SKIPPED_BY_CONFIGURATION'"""
        ).fetchone()
        assert count["total"] >= 5


@pytest.mark.usefixtures("setup_v3")
def test_short_original_round_trips_without_linguistic_assessment(site, monkeypatch):
    client, mail = site
    wire = Wire()
    wire.release[1].set()
    path = start_attempt(client, mail, monkeypatch, wire)
    original = "I don't know ; ' --\r\n"
    submit(client, path, [original, "", ""])
    assert run_batch()
    assert run_batch()
    result = client.get(path).json()
    assert result["originals"] == [original, "", ""]
    assert result["classification"]["status"] == "INSUFFICIENT"
    assert result["outcomes"][0]["status"] == "BELOW_MINIMUM"
    assert not any(stage in {"linguistic", "report"} for stage, *_ in wire.calls)


@pytest.mark.usefixtures("setup_v3")
def test_deferred_task_resumes_without_replaying_completed_siblings(site, monkeypatch):
    client, mail = site
    wire = Wire()
    wire.defer_slot = 3
    for signal in wire.release.values():
        signal.set()
    path = start_attempt(client, mail, monkeypatch, wire)
    original = "The route " + "adds accessible transport. " * 34 + "A final insight."
    submit(client, path, [original] * 3)
    assert run_batch()
    state = client.get(path).json()
    assert state["state"] == "evaluating" and state["classification"] is None
    assert [job["state"] for job in state["progress"]] == ["done", "done", "queued"]
    with get_pool().connection() as db:
        db.execute("UPDATE writing_v3_jobs SET due_at=now() WHERE slot=3")
    assert run_batch()
    assert run_batch()
    assert client.get(path).json()["classification"]["status"] == "CONFIRMED"
    assert [slot for stage, slot, role, *_ in wire.calls
            if stage == "language" and role == "primary"].count(1) == 1


@pytest.mark.usefixtures("setup_v3")
def test_invalid_tasks_do_not_prevent_a_valid_result(site, monkeypatch):
    client, mail = site
    wire = Wire()
    for signal in wire.release.values():
        signal.set()
    path = start_attempt(client, mail, monkeypatch, wire)
    sample = "The route " + "adds accessible transport. " * 34
    submit(client, path, ["Padding example " * 20, sample, "Unrelated example " * 50])
    assert run_batch()
    assert run_batch()
    result = client.get(path).json()
    assert result["classification"]["level"] == "B2"
    assert [task["status"] for task in result["outcomes"]] == [
        "INSUFFICIENT_CONTENT", "VALID", "OFF_TOPIC",
    ]
    assert {slot for stage, slot, *_ in wire.calls if stage == "linguistic"} == {2}


@pytest.mark.usefixtures("setup_v3")
def test_permanent_provider_failure_is_not_retryable(site, monkeypatch):
    client, mail = site
    wire = Wire()
    wire.tasks_error = "quota_exhausted"
    signin(client, mail)
    profile = client.post(
        "/api/profiles", json={"learning_language": "en", "support_language": "en"}
    ).json()["id"]
    monkeypatch.setattr(transport, "_exchange", wire.exchange)
    response = client.post(
        f"/api/profiles/{profile}/writing-v3", json={"request_id": str(uuid4())}
    )
    assert response.status_code == 200
    path = "/api/writing-v3/" + response.json()["id"]
    assert run_batch()
    result = client.get(path).json()
    assert result["state"] == "failed"
    assert result["error"] == "quota_exhausted"
    assert result["status"] is None
    assert result["tasks"] == []
    assert not result["retry_available"]
    assert client.post(path + "/retry", json={}).status_code == 409


@pytest.mark.usefixtures("setup_v3")
def test_context_failure_signals_and_preserves_sibling_results(site, monkeypatch):
    client, mail = site
    wire = Wire()
    wire.fail_slot = 3
    for signal in wire.release.values():
        signal.set()
    path = start_attempt(client, mail, monkeypatch, wire)
    sample = "The route " + "adds accessible transport. " * 34
    submit(client, path, [sample] * 3)
    assert run_batch()
    result = client.get(path).json()
    assert result["state"] == "failed"
    assert result["classification"] is None
    assert result["error"] == "response_context_limit"
    assert [row["state"] for row in result["progress"]] == ["done", "done", "failed"]
    assert not run_batch()
    with get_pool().connection() as db:
        rows = db.execute(
            """SELECT outcome FROM writing_v3_jobs WHERE slot IN (1,2) ORDER BY slot"""
        ).fetchall()
    assert [row["outcome"]["level"] for row in rows] == ["A2", "B2"]


@pytest.mark.usefixtures("setup_v3")
@pytest.mark.parametrize(("stage_cap", "attempt_cap", "code"), [
    (1, 80, "stage_budget_exhausted"),
    (8, 5, "attempt_budget_exhausted"),
])
def test_concurrent_dispatch_budgets(site, monkeypatch, stage_cap, attempt_cap, code):
    client, mail = site
    wire = Wire()
    for signal in wire.release.values():
        signal.set()
    path = start_attempt(client, mail, monkeypatch, wire)
    sample = "The route " + "adds accessible transport. " * 34
    submit(client, path, [sample] * 3)
    # Keep task-set admission intact and exercise small caps on the three concurrent jobs.
    monkeypatch.setattr(policy, "STAGE_CAP", stage_cap)
    monkeypatch.setattr(policy, "ATTEMPT_CAP", attempt_cap)
    assert run_batch()
    result = client.get(path).json()
    assert result["state"] == "failed" and result["error"] == code
    with get_pool().connection() as db:
        rows = db.execute(
            """SELECT count(*) AS total FROM writing_v3_events
               WHERE event='call_dispatched' GROUP BY slot, stage"""
        ).fetchall()
    assert sum(row["total"] for row in rows) <= attempt_cap
    assert len({slot for stage, slot, *_ in wire.calls if stage == "language"}) <= 3
