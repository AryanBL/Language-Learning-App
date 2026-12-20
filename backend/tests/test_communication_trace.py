import json
from datetime import UTC, datetime
from types import SimpleNamespace
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from app import communication_trace as trace
from app.auth.router import current_account
from app.config import get_settings
from app.db import get_db
from app.learning import router as learning

ORIGIN = "http://localhost:3000"


@pytest.fixture
def capture(tmp_path, monkeypatch):
    monkeypatch.setenv("APP_ENVIRONMENT", "test")
    monkeypatch.setenv("COMMUNICATION_TRACE", "true")
    monkeypatch.setattr(trace, "TRACE_FILE", tmp_path / "communication" / "traffic.jsonl")
    from app.main import app

    return TestClient(app, headers={"Origin": ORIGIN}), trace.TRACE_FILE


def client_event(client_id, **changes):
    return {
        "timestamp": datetime.now(UTC).isoformat(),
        "source": "browser",
        "event": "request_end",
        "transport": "json",
        "method": "POST",
        "route": "/api/auth/login",
        "client_trace_id": client_id,
        "outcome": "http",
        "elapsed_ms": 43,
        **changes,
    }


def entries(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def test_correlates_origin_rejection_and_records_preflights(capture):
    client, file = capture
    client_id = str(uuid4())
    preflight = client.options(
        "/api/auth/login",
        headers={
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": f"Content-Type, {trace.TRACE_HEADER}",
        },
    )
    assert preflight.status_code == 200
    assert trace.TRACE_HEADER.lower() in preflight.headers["Access-Control-Allow-Headers"].lower()
    denied = client.options(
        "/api/auth/login",
        headers={"Origin": "http://other.invalid", "Access-Control-Request-Method": "POST"},
    )
    assert denied.status_code == 400
    rejected = client.post(
        "/api/auth/login?verification=private-query",
        headers={
            "Origin": "http://other.invalid",
            "Cookie": "session=private-cookie",
            "Authorization": "Bearer private-header",
            trace.TRACE_HEADER: client_id,
        },
        json={"email": "private-mail@example.test", "password": "private-password"},
    )
    assert rejected.status_code == 403
    request_id = rejected.headers["X-Request-ID"]
    upload = client.post(
        trace.COLLECTOR_PATH,
        json={
            "events": [
                client_event(client_id, status=403, request_id=request_id),
                client_event(
                    str(uuid4()),
                    source="nextjs",
                    method="GET",
                    route="/api/profiles",
                    outcome="network",
                ),
            ]
        },
    )
    assert upload.status_code == 204
    assert "private-" not in file.read_text()
    ready, denied, api_entry, browser, nextjs = entries(file)
    assert [(row["method"], row["status"]) for row in (ready, denied)] == [
        ("OPTIONS", 200),
        ("OPTIONS", 400),
    ]
    assert ready["client_trace_id"] is None
    assert api_entry["source"] == "fastapi"
    assert browser["source"] == "browser"
    for row in (api_entry, browser):
        assert row["route"] == "/api/auth/login"
        assert row["client_trace_id"] == client_id
        assert row["request_id"] == request_id
        assert row["status"] == 403
    assert nextjs["source"] == "nextjs"


def test_native_audio_requests_share_media_trace(capture, monkeypatch):
    client, file = capture
    account_id, activity_id, client_id = uuid4(), uuid4(), str(uuid4())

    async def account():
        return SimpleNamespace(id=account_id, role="learner")

    async def database():
        return None

    monkeypatch.setitem(client.app.dependency_overrides, current_account, account)
    monkeypatch.setitem(client.app.dependency_overrides, get_db, database)
    monkeypatch.setattr(learning.practice, "media", lambda *_: b"test waveform")
    path = f"/api/practice/{activity_id}/audio?{trace.MEDIA_TRACE_PARAM}={client_id}"
    for _ in range(2):
        result = client.get(path, headers={"Range": "bytes=0-"})
        assert result.status_code == 200
        assert result.headers["Content-Type"] == "audio/wav"
    first, second = entries(file)
    assert first["client_trace_id"] == second["client_trace_id"] == client_id
    assert first["request_id"] != second["request_id"]
    assert first["route"] == second["route"] == trace.PRACTICE_AUDIO
    assert str(activity_id) not in file.read_text()
    assert "test waveform" not in file.read_text()


def test_collector_rejects_untrusted_data_without_logging_it(capture):
    client, file = capture
    event = client_event(str(uuid4()))
    for invalid in [
        {**event, "route": "/api/profiles/private-data"},
        {**event, "client_trace_id": "private-token"},
        {**event, "payload": {"token": "private-token"}},
        {**event, "source": "fastapi"},
    ]:
        assert client.post(trace.COLLECTOR_PATH, json={"events": [invalid]}).status_code == 400
    assert client.post(trace.COLLECTOR_PATH, json={"events": [event] * 21}).status_code == 400
    assert client.post(trace.COLLECTOR_PATH, json={"oversize": "x" * 32768}).status_code == 413
    assert (
        client.post(
            trace.COLLECTOR_PATH,
            json={"events": [event]},
            headers={"Origin": "http://other.invalid"},
        ).status_code
        == 403
    )
    assert not file.exists()


@pytest.mark.parametrize(("environment", "enabled"), [("production", "true"), ("test", "false")])
def test_capture_disabled(capture, monkeypatch, environment, enabled):
    client, file = capture
    monkeypatch.setenv("APP_ENVIRONMENT", environment)
    monkeypatch.setenv("COMMUNICATION_TRACE", enabled)
    get_settings.cache_clear()
    result = client.get("/no-such-route")
    assert result.status_code == 404
    assert result.headers["X-Request-ID"]
    assert client.post(trace.COLLECTOR_PATH, json={"events": []}).status_code == 404
    assert not file.exists()


def test_trace_rotation_and_write_failure(capture, monkeypatch):
    client, file = capture
    monkeypatch.setattr(trace, "LOG_BYTES", 500)
    ids = []
    for _ in range(6):
        ids.append(client.get("/no-such-route").headers["X-Request-ID"])
    files = [file, *(file.with_suffix(f".jsonl.{index}") for index in range(1, 4))]
    assert [entries(path)[0]["request_id"] for path in files] == ids[-4:][::-1]
    assert not file.with_suffix(".jsonl.4").exists()

    def broken_disk(*args, **kwargs):
        raise OSError("private mount path")

    monkeypatch.setattr(trace, "append_rotating", broken_disk)
    assert client.get("/no-such-route").status_code == 404
    assert (
        client.post(
            trace.COLLECTOR_PATH,
            json={
                "events": [client_event(str(uuid4()))],
            },
        ).status_code
        == 503
    )
