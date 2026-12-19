import json

import pytest

from app.assessment import provider
from app.assessment.fixtures import simulate
from app.assessment.writing.text_ai.transport import parse_chat_reply
from app.config import get_settings


@pytest.mark.parametrize("accept_replacement", [True, False])
def test_listening_replacement_requires_another_blind_review(monkeypatch, accept_replacement):
    context = dict(
        skill="listening", band="A2", language="en", support_language="fr",
        rubric_version="cefr-listening-2", ordinal=1, previous=[],
        descriptor="Follow short predictable announcements",
    )
    task = simulate("generate", context)
    calls = []

    def complete(schema, op, ctx, model, *args, **kwargs):
        calls.append(op)
        if op == "generate":
            return task, model, {"total_tokens": 40}
        assert "answer_index" not in ctx and "anchor" not in ctx
        return {
            "valid": len(calls) == 4 and accept_replacement,
            "answer_index": task["answer_index"], "anchor": task["anchor"],
        }, model, {"total_tokens": 20}

    monkeypatch.setattr(provider, "identity", lambda: ("custom", "test"))
    monkeypatch.setattr(provider, "completion", complete)
    if accept_replacement:
        _, _, usage = provider.request("generate", context)
        assert usage["rejected_generation"]["listening_review"]["total_tokens"] == 20
    else:
        with pytest.raises(provider.ProviderError, match="listening_review_failed"):
            provider.request("generate", context)
    assert calls == ["generate", "review_listening_task"] * 2


def test_daily_writing_quota_does_not_trigger_transient_retries():
    raw = b'{"error":{"message":"Rate limit exceeded: free-models-per-day"}}'
    assert parse_chat_reply(429, raw, "openrouter", "test/model", None, 100).error == (
        "daily_quota_exhausted"
    )
    assert parse_chat_reply(429, b"{}", "openrouter", "test/model", None, 100).error == (
        "rate_limit"
    )


def test_privacy_routing_failure_is_not_a_missing_model():
    raw = json.dumps({"error": {
        "message": "No endpoints found matching your data policy (Free model training)."
    }}).encode()
    result = parse_chat_reply(404, raw, "openrouter", "test/model", None, 100)
    assert result.error == "data_policy_unavailable"
    assert result.value is None
    assert parse_chat_reply(404, b"{}", "openrouter", "test/model", None, 100).error == (
        "unsupported_model"
    )


@pytest.mark.parametrize("upstream,delay", [(True, None), (False, None), (True, "60")])
def test_diagnostic_fallback_only_for_model_throttle(monkeypatch, upstream, delay):
    primary = "nvidia/nemotron-3.5-super-vl:free"
    fallback = "meta/muse-ember-1.1:free"
    monkeypatch.setenv("AI_DEFAULT_PROVIDER", "openrouter")
    monkeypatch.setenv("AI_DEFAULT_MODEL", primary)
    monkeypatch.setenv("DIAGNOSTIC_FALLBACK_MODEL", fallback)
    monkeypatch.setenv("OPENROUTER_API_KEY", "synthetic-only")
    get_settings.cache_clear()
    calls = []

    async def exchange(config, body, metadata, *_):
        calls.append((body["model"], body["reasoning"]["effort"]))
        if config.model == primary:
            if delay:
                metadata["retry_after"] = delay
            raw = "temporarily rate-limited upstream" if upstream else "daily quota exceeded"
            return 429, json.dumps({"error": {"metadata": {"raw": raw}}}).encode()
        return 200, json.dumps({
            "model": fallback,
            "choices": [{"finish_reason": "stop", "message": {"content": "{}"}}],
        }).encode()

    monkeypatch.setattr(provider.transport, "_exchange", exchange)
    if upstream and not delay:
        _, actual, _ = provider.completion(
            provider.Reading, "generate", {"language": "en"}, primary
        )
        assert actual == fallback
        assert calls == [(primary, "none"), (fallback, "low")]
    else:
        with pytest.raises(provider.ProviderError, match="rate_limit"):
            provider.completion(provider.Reading, "generate", {"language": "en"}, primary)
        assert calls == [(primary, "none")]


@pytest.mark.parametrize("language,support", [("en", "fr"), ("fr", "en")])
def test_listening_prompt_has_only_the_learning_language(monkeypatch, language, support):
    monkeypatch.setattr(provider, "identity", lambda: ("openrouter", "test"))
    sent = []

    def capture(schema, op, context, model):
        sent.append(context)
        raise provider.ProviderError("timeout")

    monkeypatch.setattr(provider, "completion", capture)
    ctx = dict(skill="listening", band="B1", language=language, support_language=support)
    with pytest.raises(provider.ProviderError, match="timeout"):
        provider.request("generate", ctx)
    assert sent[0]["language"] == language and "support_language" not in sent[0]
    assert ctx["support_language"] == support


@pytest.mark.parametrize("valid_second", [True, False])
def test_invalid_task_is_regenerated_once_and_still_validated(monkeypatch, valid_second):
    monkeypatch.setattr(provider, "identity", lambda: ("openrouter", "test"))
    calls = []

    def generate(schema, op, context, model, *args, **kwargs):
        calls.append(context)
        task = {
            "language": "en", "skill": "reading", "band": "A1", "rubric_version": "cefr-1",
            "criterion": "detail", "passage": "Please bring a pencil to school on Monday.",
            "prompt": "What do you need to bring?", "answer_index": 0,
            "choices": ["A pencil", "A book", "A pen", "A ruler"],
            "anchor": "a pencil" if valid_second and len(calls) == 2 else "missing",
        }
        return task, model, {"total_tokens": 42}

    monkeypatch.setattr(provider, "completion", generate)
    ctx = dict(skill="reading", language="en", band="A1", rubric_version="cefr-1", previous=[])
    if valid_second:
        item, _, usage = provider.request("generate", ctx)
        assert item.anchor == "a pencil"
        assert usage["rejected_generation"]["usage"]["total_tokens"] == 42
    else:
        with pytest.raises(provider.ProviderError, match="invalid_output"):
            provider.request("generate", ctx)
    assert len(calls) == 2
