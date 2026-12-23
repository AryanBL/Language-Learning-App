import json
import re

import httpx
import pytest

from app.assessment import llm_log, provider
from app.assessment.text_ai.configuration import ProviderError
from app.assessment.writing.text_ai import transport
from app.config import get_settings


@pytest.mark.parametrize("failure", ["timeout", "malformed", "rate_limit"])
def test_listening_failure_trace(monkeypatch, tmp_path, failure):
    for key, value in {
        "APP_ENVIRONMENT": "test",
        "OPENAI_API_KEY": "private-provider-key",
        "AI_DEFAULT_PROVIDER": "openai",
        "AI_DEFAULT_MODEL": "gpt-4.1-mini",
        "DIAGNOSTIC_LLM_LOG": "full",
        "DIAGNOSTIC_LLM_LOG_DIR": str(tmp_path),
    }.items():
        monkeypatch.setenv(key, value)

    def handle(request):
        assert (tmp_path / "listening/calls.jsonl").exists()
        if failure == "timeout":
            raise httpx.ReadTimeout("private-provider-key")
        if failure == "rate_limit":
            return httpx.Response(429, json={"error": {"message": "Bearer private-provider-key"}})
        return httpx.Response(200, content=b"malformed private-provider-key")

    client = httpx.AsyncClient
    monkeypatch.setattr(
        httpx, "AsyncClient", lambda **kw: client(**kw, transport=httpx.MockTransport(handle))
    )
    with pytest.raises(ProviderError):
        provider.request(
            "generate",
            dict(skill="listening", band="A1", language="en", descriptor="private learner text"),
        )
    content = (tmp_path / "listening/calls.jsonl").read_text()
    assert "private-provider-key" not in content and "private learner text" in content
    assert "private learner text" not in (tmp_path / "performance.jsonl").read_text()
    errors = [json.loads(s) for s in (tmp_path / "errors.jsonl").read_text().splitlines()]
    response = next(e for e in errors if e["event"] == "response")
    assert response["duration_ms"] >= 0
    assert response["error"] and response["failed"]
    if failure != "timeout":
        assert "[redacted]" in content


def test_metadata_rotation_and_unwritable_directory(tmp_path, monkeypatch):
    monkeypatch.setenv("DIAGNOSTIC_LLM_LOG", "metadata")
    monkeypatch.setenv("DIAGNOSTIC_LLM_LOG_DIR", str(tmp_path))
    monkeypatch.setenv("DIAGNOSTIC_LLM_LOG_BYTES", "1024")
    monkeypatch.setenv("DIAGNOSTIC_LLM_LOG_BACKUPS", "1")

    @llm_log.workflow("reading")
    def task():
        for i in range(12):
            llm_log.event("request", attempt=i, payload={"private": True})
        return "ok"

    assert task() == "ok"
    files = list(tmp_path.glob("performance.jsonl*"))
    assert len(files) == 2 and not (tmp_path / "reading").exists()
    assert all("private" not in f.read_text() for f in files)
    monkeypatch.setattr(llm_log, "_append", lambda *_: 1 / 0)
    assert task() == "ok"


def test_writing_rate_limit_body_and_retry_after(tmp_path, monkeypatch):
    monkeypatch.setenv("DIAGNOSTIC_LLM_LOG", "full")
    monkeypatch.setenv("DIAGNOSTIC_LLM_LOG_DIR", str(tmp_path))
    monkeypatch.setenv("OPENAI_API_KEY", "synthetic-secret")
    client = httpx.AsyncClient

    def handle(request):
        return httpx.Response(
            429, headers={"Retry-After": "9"}, json={"error": "quota for synthetic-secret"}
        )

    monkeypatch.setattr(
        httpx, "AsyncClient", lambda **kw: client(**kw, transport=httpx.MockTransport(handle))
    )

    @llm_log.workflow("writing")
    def rate_limited():
        return transport.send(
            "https://example.test",
            get_settings().openai_api_key,
            {"model": "gpt-4.1-mini"},
            2,
            2,
            "openai",
            name="evaluate",
        )

    reply = rate_limited()
    assert reply.error == "rate_limit" and reply.retry_after == 9
    content = (tmp_path / "writing/calls.jsonl").read_text()
    assert "synthetic-secret" not in content
    response = next(json.loads(s) for s in content.splitlines() if '"event": "response"' in s)
    assert response["http_status"] == 429
    assert "quota for [redacted]" in response["payload"]["raw"]


def _reading_result(module_id="module-1", reasons=()):
    from types import SimpleNamespace

    return SimpleNamespace(module_id=module_id, reasons=reasons)


def _full_settings(monkeypatch, tmp_path, **extra):
    values = {
        "APP_ENVIRONMENT": "test",
        "DIAGNOSTIC_LLM_LOG": "full",
        "DIAGNOSTIC_LLM_LOG_DIR": str(tmp_path),
        "CUSTOM_API_KEY": "reading-secret-token",
    }
    values.update(extra)
    for key, value in values.items():
        monkeypatch.setenv(key, value)
    get_settings.cache_clear()


def test_reading_attempt_artifacts_are_grouped_structured_and_private(monkeypatch, tmp_path):
    from pydantic import SecretStr

    _full_settings(monkeypatch, tmp_path)
    seen = {}
    secret = "reading-secret-token"

    @llm_log.workflow("reading")
    def generate():
        seen["trace_id"] = llm_log.trace_id()
        llm_log.bind(language="en", blueprint="A1", module_id="module-1", candidate=2)
        llm_log.event("started")
        llm_log.bind(operation="generate", attempt=1, call_id=None)
        llm_log.event("attempt")
        with llm_log.exchange(
            "generate",
            "custom",
            {
                "model": "fixture-model",
                "messages": [{"role": "user", "content": f"credential {secret}"}],
            },
            SecretStr(secret),
            10,
            20,
        ) as log:
            log.update(
                http_status=200,
                raw=b'{"id":"r1","model":"fixture-model","choices":[{"message":{"content":"ok"}}],"usage":{"prompt_tokens":10,"completion_tokens":5,"total_tokens":15}}',
                parsed={"ok": True},
                usage={"input_tokens":10, "output_tokens":5, "total_tokens":15, "cost": 0.001},
                actual_model="fixture-model",
                finish_reason="stop",
                request_latency_ms=4,
            )
        llm_log.event("validated", payload={"ok": True})
        return _reading_result()

    assert generate().module_id == "module-1"
    trace_id = seen["trace_id"]
    run_dir = tmp_path / "reading" / "attempts" / trace_id
    summary_path = run_dir / "summary.json"
    calls = sorted((run_dir / "calls").glob("*.json"))
    assert summary_path.exists() and len(calls) == 1
    assert calls[0].name == "001-generate-attempt-1.json"
    summary_text = summary_path.read_text()
    call_text = calls[0].read_text()
    assert secret not in summary_text and secret not in call_text
    assert "\n  " in summary_text and "\n  " in call_text
    summary = json.loads(summary_text)
    assert summary["trace_id"] == trace_id
    assert summary["status"] == "finished"
    assert summary["result"] == {
        "module_id": "module-1",
        "accepted": True,
        "reasons": [],
    }
    assert summary["totals"]["api_calls"] == 1
    assert summary["totals"]["completed_calls"] == 1
    assert summary["totals"]["failed_calls"] == 0
    assert summary["totals"]["http_statuses"] == {"200": 1}
    assert summary["totals"]["usage"]["total_tokens"] == {"sum": 15, "observations": 1}
    assert any(event["event"] == "validated" for event in summary["events"])
    call = json.loads(call_text)
    assert call["kind"] == "api_call"
    assert call["trace_id"] == trace_id
    assert call["context"]["operation"] == "generate"
    assert call["context"]["attempt"] == 1
    assert call["context"]["module_id"] == "module-1"
    assert call["context"]["candidate"] == 2
    assert call["request"]["json"]["model"] == "fixture-model"
    assert call["request"]["json"]["messages"][0]["content"] == "credential [redacted]"
    assert call["response"]["http_status"] == 200
    assert call["response"]["json"]["choices"][0]["message"]["content"] == "ok"
    assert call["response"]["output"] == {"ok": True}
    assert call["response"]["usage"]["total_tokens"] == 15
    assert isinstance(call["response"]["duration_ms"], int)
    import stat

    assert stat.S_IMODE(run_dir.stat().st_mode) == 0o700
    assert stat.S_IMODE((run_dir / "calls").stat().st_mode) == 0o700
    assert stat.S_IMODE(summary_path.stat().st_mode) == 0o600
    assert stat.S_IMODE(calls[0].stat().st_mode) == 0o600
    assert stat.S_IMODE(run_dir.parent.stat().st_mode) == 0o700


def test_reading_attempt_streams_and_bounded_text_are_readable(monkeypatch, tmp_path):
    _full_settings(monkeypatch, tmp_path)
    seen = {}
    secret = "reading-secret-token"

    @llm_log.workflow("reading")
    def generate():
        seen["trace_id"] = llm_log.trace_id()
        llm_log.bind(operation="generate", attempt=1)
        request = {"model": "m", "stream": True}
        with llm_log.exchange("generate", "custom", request, None, 10, 20) as log:
            raw = (
                b'data: {"model":"m","choices":[{"index":0,"delta":{"content":"{\\"a\\":1}"}}]}\n\n'
                b'data: {"choices":[{"index":0,"delta":{},"finish_reason":"stop"}],'
                b'"usage":{"total_tokens":9}}\n\n'
                b"data: [DONE]\n\n"
            )
            log.update(
                http_status=200,
                raw=raw,
                parsed={"a": 1},
                usage={"total_tokens": 9},
                actual_model="m",
                finish_reason="stop",
            )
        llm_log.bind(operation="review", attempt=2)
        with llm_log.exchange("review", "custom", {"model": "m"}, None, 10, 20) as log:
            log.update(
                http_status=502,
                raw=(secret + " " + "x" * 40000).encode(),
                error="provider_error",
            )
        return _reading_result()

    generate()
    run_dir = tmp_path / "reading" / "attempts" / seen["trace_id"]
    files = sorted((run_dir / "calls").glob("*.json"))
    assert [path.name for path in files] == [
        "001-generate-attempt-1.json",
        "002-review-attempt-2.json",
    ]
    stream = json.loads(files[0].read_text())
    response = stream["response"]
    assert len(response["stream_frames"]) == 2
    assert response["stream_complete"] is True
    assert response["stream_completion"]["model"] == "m"
    assert response["stream_completion"]["usage"] == {"total_tokens": 9}
    choice = response["stream_completion"]["choices"][0]
    assert choice["message"]["content"] == '{"a":1}'
    assert choice["finish_reason"] == "stop"
    raw = json.loads(files[1].read_text())["response"]
    assert raw["http_status"] == 502 and raw["failed"] is True
    assert raw["error"] == "provider_error"
    assert raw["text"].startswith("[redacted] ")
    assert raw["text_truncated"] is True and raw["text_total_chars"] > len(raw["text"])
    assert len(raw["text"]) == 32768
    assert secret not in files[1].read_text()
    summary = json.loads((run_dir / "summary.json").read_text())
    assert summary["totals"]["http_statuses"] == {"200": 1, "502": 1}
    assert summary["totals"]["failed_calls"] == 1


def test_reading_attempt_folders_start_only_on_model_or_fixture_activity(monkeypatch, tmp_path):
    _full_settings(monkeypatch, tmp_path)
    seen = {}

    @llm_log.workflow("reading")
    def assignment_lookup():
        seen["lookup"] = llm_log.trace_id()
        llm_log.bind(operation="assignment", stage=1)
        llm_log.event("started")
        llm_log.event("bank_lookup_start")
        return _reading_result()

    @llm_log.workflow("reading")
    def fixture_generate():
        seen["fixture"] = llm_log.trace_id()
        llm_log.bind(operation="generate", attempt=1)
        llm_log.event("fixture", payload={"input": {"x": 1}, "output": {"y": 2}})
        return _reading_result()

    assignment_lookup()
    attempts = tmp_path / "reading" / "attempts"
    assert not attempts.exists()
    fixture_generate()
    run_dir = attempts / seen["fixture"]
    summary = json.loads((run_dir / "summary.json").read_text())
    assert summary["status"] == "finished"
    assert summary["totals"]["api_calls"] == 0
    fixture = next(event for event in summary["events"] if event["event"] == "fixture")
    assert fixture["payload"]["output"] == {"y": 2}
    assert not list((run_dir / "calls").glob("*.json"))


def test_reading_attempt_failure_and_retention(monkeypatch, tmp_path):
    _full_settings(monkeypatch, tmp_path, DIAGNOSTIC_LLM_LOG_ATTEMPTS="1")
    old = tmp_path / "reading" / "attempts" / "old-trace"
    (old / "calls").mkdir(parents=True)
    (old / "summary.json").write_text(
        json.dumps(
            {
                "trace_id": "old-trace",
                "finished_at": "2000-01-01T00:00:00.000+00:00",
            }
        )
    )
    active = tmp_path / "reading" / "attempts" / "active-trace"
    active.mkdir()
    (active / "summary.json").write_text(
        json.dumps({"trace_id": "active-trace", "finished_at": None, "status": "running"})
    )
    seen = {}

    class TimeoutFailure(Exception):
        code = "timeout"

    @llm_log.workflow("reading")
    def failing():
        seen["trace_id"] = llm_log.trace_id()
        llm_log.bind(operation="generate", attempt=1)
        with llm_log.exchange("generate", "custom", {"model": "m"}, None, 10, 20):
            raise TimeoutFailure("private-provider-detail")

    with pytest.raises(TimeoutFailure):
        failing()
    attempts = tmp_path / "reading" / "attempts"
    assert not old.exists() and active.exists()
    run_dir = attempts / seen["trace_id"]
    assert run_dir.exists()
    summary = json.loads((run_dir / "summary.json").read_text())
    assert summary["status"] == "finished"
    assert summary["error"] == {"type": "TimeoutFailure", "code": "timeout"}
    assert summary["totals"]["failed_calls"] == 1
    call_path = next((run_dir / "calls").glob("*.json"))
    assert "private-provider-detail" not in call_path.read_text()
    call = json.loads(call_path.read_text())
    assert call["response"]["failed"] is True
    assert call["response"]["error"] == "timeout"
    assert call["response"]["http_status"] is None


def test_reading_attempt_write_failure_does_not_affect_generation(monkeypatch, tmp_path):
    from app.assessment import attempt_log

    _full_settings(monkeypatch, tmp_path)

    @llm_log.workflow("reading")
    def generate():
        llm_log.bind(operation="generate", attempt=1)
        with llm_log.exchange("generate", "custom", {"model": "m"}, None, 10, 20) as log:
            log.update(
                http_status=200,
                raw=b'{"choices":[]}',
                parsed={"ok": True},
                usage={"total_tokens": 3},
            )
        return _reading_result()

    monkeypatch.setattr(attempt_log, "_write_json", lambda *args: 1 / 0)
    assert generate().module_id == "module-1"


def test_diagnostics_warns_when_compatible_stock_is_exhausted_for_a_learner(capsys, monkeypatch):
    import runpy
    import subprocess
    from pathlib import Path

    script = Path(__file__).resolve().parents[2] / "scripts" / "diagnostics.py"
    status = runpy.run_path(str(script))["status"]
    row = dict(language="en", blueprint="screening", compatible=4, target=5, waiting=True)

    def compose(command, **kwargs):
        return "api\ndb\n" if "ps" in command else json.dumps([row])

    monkeypatch.setattr(subprocess, "check_output", compose)
    assert status()
    output = capsys.readouterr().out
    assert "Waiting for new content: screening" in output
    assert "will not replenish automatically" in output


def test_diagnostics_lists_and_prints_attempt_artifacts(tmp_path):
    import subprocess
    import sys
    from pathlib import Path

    log_dir = tmp_path / "logs"
    run_dir = log_dir / "reading" / "attempts" / "trace-123"
    (run_dir / "calls").mkdir(parents=True)
    summary = {
        "trace_id": "trace-123",
        "status": "finished",
        "finished_at": "2026-01-01T00:00:00.000+00:00",
        "result": {"accepted": True},
        "calls": [{"sequence": 1, "file": "calls/001-generate-attempt-1.json"}],
        "totals": {"api_calls": 1, "usage": {"total_tokens": {"sum": 12}}},
    }
    (run_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    call_path = run_dir / "calls" / "001-generate-attempt-1.json"
    call_path.write_text(json.dumps({"sequence": 1, "ok": True}, indent=2) + "\n")
    script = Path(__file__).resolve().parents[2] / "scripts" / "diagnostics.py"

    def browse(*args):
        return subprocess.run(
            [sys.executable, str(script), "--log-dir", str(log_dir), *args],
            check=True,
            capture_output=True,
            text=True,
        ).stdout

    listing = browse("--attempts")
    assert "trace-123" in listing and "calls=1" in listing and "tokens=12" in listing
    assert '"result"' in browse("--attempts", "--trace", "trace-123")
    assert '"ok": true' in browse("--trace", "trace-123", "--call", "1")


def test_trace_id_and_events_include_local_system_timestamp(monkeypatch, tmp_path):
    _full_settings(monkeypatch, tmp_path)
    seen = {}

    @llm_log.workflow("reading")
    def generate():
        seen["trace_id"] = llm_log.trace_id()
        llm_log.bind(operation="generate", attempt=1)
        llm_log.event("started")
        llm_log.event("fixture", payload={"input": {}, "output": {}})
        return _reading_result()

    generate()
    trace_id = seen["trace_id"]
    assert re.fullmatch(r"\d{8}T\d{6}[+-]\d{4}-[0-9a-f]{32}", trace_id)
    run_dir = tmp_path / "reading" / "attempts" / trace_id
    summary = json.loads((run_dir / "summary.json").read_text())
    assert summary["trace_id"] == trace_id
    assert summary["started_at_local"]
    assert summary["finished_at_local"]
    assert summary["events"][0]["local_timestamp"]


def test_llm_call_validation_and_passage_verdicts_are_recorded(monkeypatch, tmp_path):
    _full_settings(monkeypatch, tmp_path)
    module_id = "11111111-1111-4111-8111-111111111111"
    defect = {
        "stage": "draft_schema",
        "code": "schema_validation",
        "entity": "passage-a",
        "path": ["passages", 0, "title"],
        "observed": "missing",
        "expected": "Provide a title.",
    }

    @llm_log.workflow("reading")
    def generate():
        llm_log.bind(
            language="en",
            blueprint="C1",
            module_id=module_id,
            candidate=1,
            operation="generate",
            segment="passage",
            attempt=1,
            call_id=None,
        )
        llm_log.event("started")
        llm_log.event("attempt", call_counts={"passage": 1}, schema="Passage230")
        with llm_log.exchange(
            "generate",
            "custom",
            {
                "model": "fixture-model",
                "temperature": 0.2,
                "max_tokens": 900,
                "messages": [
                    {"role": "system", "content": "rules"},
                    {"role": "user", "content": "write"},
                ],
                "response_format": {"type": "json_schema", "json_schema": {"name": "draft"}},
            },
            None,
            10,
            20,
        ) as log:
            log.update(
                http_status=200,
                raw=b'{"choices":[{"message":{"content":"{}"},"finish_reason":"stop"}]}',
                parsed={"passages": []},
                usage={"total_tokens": 20},
                actual_model="fixture-model",
                finish_reason="stop",
            )
        llm_log.event(
            "attempt_end",
            payload={"passages": []},
            duration_ms=12,
            outcome="schema_validation",
            failed=True,
            error="schema_validation",
            validation_failure="draft_schema",
            schema_error_paths=[["passages", 0, "title"]],
            normalizations=[],
            paragraph_words=[10],
            passage_words=10,
            call_counts={"passage": 1},
            model="fixture-model",
            actual_model="fixture-model",
            usage={"total_tokens": 20},
        )
        llm_log.event(
            "rejection",
            failed=True,
            stage="draft_schema",
            reason="schema_validation",
            code="schema_validation",
            entity="passage-a",
            attempt=1,
            segment="passage",
            payload=[defect],
        )
        llm_log.event(
            "passage_verdict",
            payload={"title": "Private passage title"},
            failed=True,
            passage_slot="passage-a",
            passage_id="passage-abc",
            outcome="rejected",
            module_outcome="rejected",
            reasons=[{**defect, "scope": "passage"}],
            word_count=10,
            word_range={"min": 200, "max": 300},
            paragraph_count=1,
            question_slots=["q-a-1"],
            question_count=1,
            band="C1",
            genre="article",
            topic="science",
            warnings=[],
            stages={"draft_schema": "failed"},
        )
        llm_log.event(
            "candidate_verdict",
            outcome="rejected",
            reason="schema_validation",
            code="schema_validation",
            stage="draft_schema",
            stages={"draft_schema": "failed"},
            defects=[defect],
            passage_verdicts=[{"passage_slot": "passage-a", "outcome": "rejected"}],
        )
        return _reading_result(module_id=None, reasons=("schema_validation",))

    generate()
    attempts = tmp_path / "reading" / "attempts"
    run_dir = next(path for path in attempts.iterdir() if path.is_dir())
    call = json.loads(next((run_dir / "calls").glob("*.json")).read_text())
    assert call["outcome"] == "rejected"
    assert call["validation"]["status"] == "failed"
    assert call["validation"]["failure_stage"] == "draft_schema"
    assert call["validation"]["defects"] == [defect]
    assert call["rejection"]["stage"] == "draft_schema"
    assert call["rejection"]["code"] == "schema_validation"
    assert call["request"]["summary"]["model"] == "fixture-model"
    assert call["request"]["summary"]["message_count"] == 2
    assert call["request"]["summary"]["response_format"]["name"] == "draft"
    assert call["timing"]["ended_at_local"]
    summary = json.loads((run_dir / "summary.json").read_text())
    assert summary["verdict"]["outcome"] == "rejected"
    assert summary["passages"][0]["title"] == "Private passage title"
    assert summary["passages"][0]["outcome"] == "rejected"
    assert summary["passages"][0]["reasons"][0]["code"] == "schema_validation"
    assert summary["rejections"][0]["code"] == "schema_validation"
    assert summary["calls"][0]["outcome"] == "rejected"
    assert summary["calls"][0]["rejection"]["stage"] == "draft_schema"
    assert summary["totals"]["rejected_calls"] == 1
    module_log = (run_dir / "modules" / module_id / "validation.md").read_text()
    assert "## Passage verdicts" in module_log
    assert "Private passage title" in module_log
    assert "`passage-a` — rejected" in module_log
    assert "schema_validation" in module_log
    performance = (tmp_path / "performance.jsonl").read_text()
    assert "Private passage title" not in performance
    assert "untitled private" not in performance
