import json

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
