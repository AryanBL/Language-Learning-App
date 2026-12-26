import asyncio
import json
from dataclasses import replace
from unittest.mock import Mock, patch

import httpx
import psycopg
import pytest
from psycopg.rows import dict_row
from pydantic import BaseModel, ValidationError
from reading_fixtures import FakeProvider

from app.assessment import provider as legacy_provider
from app.assessment.reading import bank
from app.assessment.reading.__main__ import inspect_operations, main
from app.assessment.reading.draft_contracts import GenerationDraft, RefinementDraft, ReviewDraft
from app.assessment.text_ai import transport
from app.assessment.text_ai.capabilities import BASE_URLS
from app.assessment.text_ai.configuration import ProviderError, resolve_reading
from app.assessment.text_ai.usage import Pricing, normalize
from app.config import Settings
from app.migrate import migrate


class Example(BaseModel):
    answer: str


def test_stream_requires_complete_answer_and_keeps_final_usage():
    events = [
        {"model": "model", "choices": [{"delta": {"reasoning": "not the answer"}}]},
        {"choices": [{"delta": {"content": '{"answer":'}}]},
        {"choices": [{"delta": {"content": '"Zürich"}'}, "finish_reason": "stop"}]},
        {"choices": [], "usage": {"total_tokens": 123}},
    ]
    frames = b": keepalive\n\n" + b"".join(
        b"data: " + json.dumps(event).encode() + b"\n\n" for event in events
    )
    complete = frames + b"data: [DONE]\n\n"
    response = json.loads(transport._chat_events(complete, 1024))
    assert response["usage"]["total_tokens"] == 123
    assert response["choices"][0]["message"]["content"] == '{"answer":"Zürich"}'
    with pytest.raises(ProviderError, match="connection"):
        transport._chat_events(frames, 1024)
    with pytest.raises(ProviderError, match="oversize"):
        transport._chat_events(complete, 10)
    with pytest.raises(ProviderError, match="rate_limit"):
        transport._chat_events(frames + b'data: {"error":{"code":429}}\n\n', 1024)


def settings(**overrides):
    defaults = {
        "_env_file": None,
        "app_environment": "test",
        "openai_model": "gpt-4.1-mini",
        "openai_api_key": "test-openai-key",
    }
    return Settings(**{**defaults, **overrides})


def reply(model, *, text='{"answer":"ok"}', finish="stop", usage=None, **message):
    return {
        "model": model,
        "choices": [{"finish_reason": finish, "message": {"content": text, **message}}],
        "usage": usage,
    }


@pytest.fixture
def http_mock(monkeypatch):
    cls = httpx.AsyncClient

    def install(handler):
        mock = Mock(side_effect=handler)
        monkeypatch.setattr(
            httpx,
            "AsyncClient",
            lambda **kw: cls(**kw, transport=httpx.MockTransport(mock)),
        )
        return mock

    return install


def test_dotenv_inheritance_and_operation_credentials(tmp_path):
    env_file = tmp_path / "reading.env"
    env_file.write_text(
        "AI_PROVIDER=openai\nAI_DEFAULT_PROVIDER=deepseek\nAI_DEFAULT_MODEL=deepseek-flash\n"
        "DEEPSEEK_API_KEY=test-deepseek-key\nQWEN_API_KEY=test-qwen-key\n"
        "QWEN_MODEL=qwen3.5-plus\n"
        'AI_CREDENTIALS={"qwen":{"separate":"test-review-key"}}\n'
        "READING_CALL_TIMEOUT_SECONDS=45\nREADING_GENERATION_TEMPERATURE=\n"
        "READING_GENERATION_THINKING=\nREADING_GENERATION_TOP_K=\n"
        "READING_REVIEW_PROVIDER=qwen\nREADING_REVIEW_CREDENTIAL_ALIAS=separate\n"
        "READING_REVIEW_THINKING=false\nREADING_REVIEW_TIMEOUT_SECONDS=10.5\n"
        "READING_REVIEW_DEADLINE_SECONDS=12\nREADING_REVIEW_TOP_K=0\n"
        "READING_REFINEMENT_PROVIDER=openai\nREADING_REFINEMENT_MODEL=gpt-5-mini\n"
        "READING_REFINEMENT_REASONING_EFFORT=minimal\nREADING_REFINEMENT_MAX_COMPLETION_TOKENS=13000\n"
    )
    s = Settings(_env_file=env_file, openai_api_key="test-refine-key")
    gen, review, refine = (resolve_reading(s, op) for op in ("generate", "review", "refine"))
    assert (gen.provider, gen.model, gen.deadline_seconds) == ("deepseek", "deepseek-flash", 45)
    assert gen.thinking is True and gen.sampling == {}
    assert (
        review.model == "qwen3.5-plus" and review.credential.get_secret_value() == "test-review-key"
    )
    assert (review.timeout_seconds, review.deadline_seconds, review.sampling) == (
        10.5,
        12,
        {"top_k": 0},
    )
    assert refine.model == "gpt-5-mini" and refine.reasoning_effort == "minimal"
    assert refine.max_completion_tokens == 13000
    view, valid = inspect_operations(s)
    assert valid and view["review"]["credential_present"]
    assert "test-review-key" not in repr(view) + repr(review) and "separate" not in repr(view)
    operations, valid = inspect_operations(
        s.model_copy(update={"reading_review_credential_alias": "missing"})
    )
    assert not valid and operations["review"]["parameter"] == "credential"
    assert operations["review"]["requested_model"] == "qwen3.5-plus"


def test_legacy_defaults_and_named_profiles():
    s = settings(reading_generation_model="legacy-model")
    assert resolve_reading(s, "refine").model == "gpt-4.1-mini"
    assert resolve_reading(s, "review").model == "gpt-4.1-mini"
    assert resolve_reading(s, "generate").output_mode == "prompt_json"
    cfg = resolve_reading(settings(ai_default_model="unregistered"), "generate")
    assert cfg.model == "unregistered" and cfg.output_mode == "prompt_json"
    s = settings(
        ai_default_model="approved-snapshot",
        ai_model_profiles={
            "openai:approved-snapshot": "gpt-4.1-mini",
        },
    )
    cfg = resolve_reading(s, "generate")
    assert cfg.model == "approved-snapshot" and cfg.capability.max_output_tokens == 32768
    s = settings(
        ai_default_provider="deepseek",
        deepseek_model="deepseek-v4-flash",
        deepseek_api_key="test-deepseek-key",
    )
    assert resolve_reading(s, "generate").metadata()["model_alias_for"] == "deepseek-flash"


def test_kilo_lightning_prefers_prompt_json_with_schema():
    cfg = resolve_reading(settings(
        custom_base_url="https://api.kilo.ai/api/gateway",
        reading_generation_provider="custom",
        reading_generation_model="nvidia/nemotron-3.5-lightning:free",
        reading_generation_thinking=False,
    ), "generate")
    assert cfg.output_mode == "prompt_json"
    assert cfg.capability.output_modes == ("prompt_json", "json_object")


def test_kilo_presets_remain_available_for_anonymous_requests(http_mock):
    kilo_url = "https://api.kilo.ai/api/gateway"
    allowed = settings(
        custom_base_url=kilo_url,
        reading_generation_provider="custom",
        reading_generation_model="nvidia/nemotron-3.5-lightning:free",
        reading_generation_thinking=False,
        reading_generation_output_mode="prompt_json",
    )
    config = resolve_reading(allowed, "generate")
    assert config.endpoint == "https://api.kilo.ai/api/gateway/chat/completions"
    assert config.credential is None and not config.credential_required
    assert config.capability.max_output_tokens == 65536

    def exchange(request):
        body = json.loads(request.content)
        assert body["reasoning"] == {"effort": "none"}
        return httpx.Response(200, json=reply(body["model"]))

    http_mock(exchange)
    assert transport.complete(Example, "generate", {}, "skill", config, {})[0]["answer"] == "ok"

    review = settings(
        custom_base_url=kilo_url,
        reading_review_provider="custom",
        reading_review_model="nvidia/nemotron-3.5-super-vl:free",
        reading_review_output_mode="strict_json_schema",
    )
    assert resolve_reading(review, "review").output_mode == "strict_json_schema"

    ultra = settings(
        custom_base_url="https://ai-gateway.kilo.ai/api/v1/chat/completions",
        reading_review_provider="custom",
        reading_review_model="nvidia/nemotron-3-ultra-550b-a55b:free",
        reading_review_max_completion_tokens=12000,
    )
    config = resolve_reading(ultra, "review")
    assert config.output_mode == "prompt_json" and not config.credential_required

    def exchange_ultra(request):
        body = json.loads(request.content)
        assert "authorization" not in request.headers
        assert body["model"] == config.model and body["max_tokens"] == 12000
        assert "models" not in body and "response_format" not in body
        assert "reasoning" not in body
        return httpx.Response(200, json=reply(body["model"]))

    http_mock(exchange_ultra)
    assert transport.complete(Example, "review", {}, "skill", config, {})[0]["answer"] == "ok"

    for overrides, reasoning in (
        ({"reading_review_thinking": True}, {"enabled": True}),
        ({"reading_review_reasoning_effort": "high"}, {"effort": "high"}),
    ):
        configured = resolve_reading(ultra.model_copy(update=overrides), "review")
        messages = [{"role": "system", "content": "skill"}]
        body = transport.ADAPTERS[configured.adapter].body(configured, messages, "Example", {}, {})
        assert body["reasoning"] == reasoning

    for overrides, parameter in (
        ({"reading_review_output_mode": "strict_json_schema"}, "output_mode"),
        ({"reading_review_reasoning_effort": "low"}, "reasoning_effort"),
        ({"reading_review_thinking_budget": 1000}, "thinking_budget"),
    ):
        with pytest.raises(ProviderError, match="unsupported_parameters") as exc:
            resolve_reading(ultra.model_copy(update=overrides), "review")
        assert exc.value.parameter == parameter

    production = allowed.model_copy(update={"app_environment": "production"})
    assert not resolve_reading(production, "generate").credential_required


def test_blank_stages_inherit_anonymous_kilo_router(tmp_path, http_mock):
    env_file = tmp_path / "reading.env"
    env_file.write_text(
        "AI_DEFAULT_PROVIDER=custom\nAI_DEFAULT_MODEL=kilo-auto/free\n"
        "CUSTOM_BASE_URL=https://api.kilo.ai/api/gateway\nCUSTOM_API_KEY=\n"
        "READING_GENERATION_PROVIDER=\nREADING_GENERATION_MODEL=\n"
        "READING_REVIEW_PROVIDER=\nREADING_REVIEW_MODEL=\n"
        "READING_REFINEMENT_PROVIDER=\nREADING_REFINEMENT_MODEL=\n"
        "READING_GENERATION_REQUEST_PARAMETERS=\n"
        "READING_GENERATION_TEMPERATURE=\nREADING_GENERATION_THINKING=\n"
    )
    s = Settings(_env_file=env_file)
    operations, valid = inspect_operations(s)
    assert valid
    assert {row["requested_model"] for row in operations.values()} == {"kilo-auto/free"}
    assert {row["output_mode"] for row in operations.values()} == {"prompt_json"}

    def exchange(req):
        assert str(req.url) == "https://api.kilo.ai/api/gateway/chat/completions"
        assert "authorization" not in req.headers
        body = json.loads(req.content)
        assert set(body) == {"model", "max_tokens", "messages"}
        assert body["model"] == "kilo-auto/free"
        return httpx.Response(200, json=reply("example/actual", usage={"cost": 0}))

    mock = http_mock(exchange)
    for operation in ("generate", "review", "refine"):
        cfg = resolve_reading(s, operation)
        result, actual, usage = transport.complete(Example, operation, {}, "skill", cfg, {})
        assert result["answer"] == "ok" and actual == "example/actual"
        assert usage["provider_reported_cost"] == 0
    assert mock.call_count == 3


def test_named_endpoint_parameters_and_shared_legacy_transport(tmp_path, http_mock, monkeypatch):
    env_file = tmp_path / "reading.env"
    env_file.write_text(
        "AI_DEFAULT_PROVIDER=example-edge\n"
        'AI_CUSTOM_PROVIDERS={"example-edge":{"base_url":"http://localhost:9000/v1/chat/completions",'
        '"model":"org/never-registered+v2","api_key":"secret-edge-key",'
        '"max_tokens_field":"max_completion_tokens"}}\n'
        'AI_REQUEST_PARAMETERS={"seed":100,"blank":" ","nested":{"vendor":true}}\n'
        'READING_REVIEW_REQUEST_PARAMETERS={"seed":9,"top_a":0.4,"nested":null}\n'
        "READING_REVIEW_TEMPERATURE=2.5\nREADING_REVIEW_TOP_P=0.8\n"
        "READING_REVIEW_TOP_K=12\nREADING_REVIEW_PRESENCE_PENALTY=-0.3\n"
        "READING_REVIEW_THINKING=false\nREADING_REVIEW_REASONING_EFFORT=VendorEffort\n"
        "READING_REVIEW_THINKING_BUDGET=12500\n"
        "READING_REVIEW_MAX_COMPLETION_TOKENS=25000\n"
        "READING_REVIEW_TIMEOUT_SECONDS=4.5\nREADING_REVIEW_DEADLINE_SECONDS=12\n"
        "READING_REVIEW_OUTPUT_MODE=json_object\n"
    )
    s = Settings(_env_file=env_file)
    cfg = resolve_reading(s, "review")
    assert cfg.adapter == "custom"
    assert (cfg.timeout_seconds, cfg.deadline_seconds) == (4.5, 12)
    assert "secret-edge-key" not in repr(cfg) + repr(cfg.metadata())
    monkeypatch.setattr(legacy_provider, "get_settings", lambda: s)
    seen = []

    def exchange(req):
        body = json.loads(req.content)
        seen.append(body)
        assert str(req.url) == "http://localhost:9000/v1/chat/completions"
        assert req.headers["authorization"] == "Bearer secret-edge-key"
        assert body["model"] == "org/never-registered+v2"
        return httpx.Response(200, json=reply(body["model"]))

    http_mock(exchange)
    transport.complete(Example, "review", {}, "skill", cfg, {})
    legacy_provider.completion(Example, "generate", {}, cfg.model)
    review, legacy = seen
    fields = {
        "seed": 9, "top_a": 0.4, "temperature": 2.5, "top_p": 0.8, "top_k": 12,
        "presence_penalty": -0.3, "thinking": False, "reasoning_effort": "VendorEffort",
        "thinking_budget": 12500, "max_completion_tokens": 25000,
        "response_format": {"type": "json_object"},
    }
    assert {key: review[key] for key in fields} == fields
    assert set(review) == {*fields, "model", "messages"}
    assert legacy["seed"] == 100 and legacy["nested"] == {"vendor": True}
    assert "response_format" not in legacy and "blank" not in legacy


def test_provider_override_requires_its_own_model():
    s = settings(
        ai_default_provider="openai", ai_default_model="unrelated-model",
        reading_review_provider="deepseek", deepseek_api_key="test-key",
    )
    operations, valid = inspect_operations(s)
    assert not valid and operations["review"]["parameter"] == "model"
    assert operations["review"]["requested_model"] is None
    s = s.model_copy(update={"deepseek_model": "new/deepseek-version"})
    assert resolve_reading(s, "review").model == "new/deepseek-version"
    assert resolve_reading(s, "refine").model == "unrelated-model"


def test_named_provider_can_reuse_a_dedicated_adapter():
    s = settings(
        ai_default_provider="openai",
        ai_custom_providers={
            "regional-qwen": {
                "adapter": "qwen", "base_url": "https://regional.example/compatible-mode/v1",
                "model": "qwen3.5-plus",
            },
        },
        ai_credentials={"regional-qwen": {"private": "named-test-key"}},
        reading_review_provider="regional-qwen",
        reading_review_credential_alias="private",
        reading_review_thinking=False,
    )
    cfg = resolve_reading(s, "review")
    assert cfg.adapter == "qwen" and cfg.model == "qwen3.5-plus"
    assert cfg.credential.get_secret_value() == "named-test-key"
    assert cfg.endpoint == "https://regional.example/compatible-mode/v1/chat/completions"
    assert cfg.output_mode == "json_object"


@pytest.mark.parametrize(
    "mode", ["auto", "prompt_json", "strict_json_schema", "json_schema", "json_object", "function"]
)
def test_unknown_model_accepts_explicit_output_modes(mode, http_mock):
    cfg = resolve_reading(settings(
        ai_default_model="new-provider/new-model/v7", reading_generation_output_mode=mode,
    ), "generate")

    def exchange(req):
        body = json.loads(req.content)
        if mode == "function":
            assert body["tools"][0]["function"]["name"] == "Example"
            return httpx.Response(200, json=reply(cfg.model, finish="tool_calls", tool_calls=[{
                "type": "function", "function": {"name": "Example", "arguments": '{"answer":"ok"}'},
            }]))
        if mode in {"auto", "prompt_json"}:
            assert "response_format" not in body
        else:
            assert body["response_format"]["type"] == (
                "json_schema" if mode == "strict_json_schema" else mode
            )
            if mode == "strict_json_schema":
                assert body["response_format"]["json_schema"]["strict"]
        return httpx.Response(200, json=reply(cfg.model))

    mock = http_mock(exchange)
    assert transport.complete(Example, "generate", {}, "skill", cfg, {})[0] == {"answer": "ok"}
    mock.assert_called_once()


def test_unknown_parameter_rejection_does_not_change_request_or_retry(http_mock):
    cfg = resolve_reading(settings(
        ai_default_model="new-router-v7", reading_generation_temperature=3,
        reading_generation_output_mode="json_object",
    ), "generate")

    def exchange(req):
        body = json.loads(req.content)
        assert body["temperature"] == 3 and body["response_format"]["type"] == "json_object"
        return httpx.Response(400, json={"error": {
            "message": "provider-specific explanation", "param": "temperature",
        }})

    mock = http_mock(exchange)
    with pytest.raises(ProviderError, match="unsupported_parameters") as caught:
        transport.complete(Example, "generate", {}, "skill", cfg, {})
    assert caught.value.parameter == "temperature"
    assert caught.value.metadata == {"http_status": 400, "request_attempted": True}
    mock.assert_called_once()


@pytest.mark.parametrize("extra", [{"model": "other-model"}, {"stream": True}, {"temperature": 1}])
def test_extra_parameters_cannot_override_a_managed_field(extra, http_mock):
    cfg = resolve_reading(settings(
        ai_default_model="new-router-v7", reading_generation_temperature=0.5,
        ai_request_parameters=extra,
    ), "generate")
    mock = http_mock(lambda _: pytest.fail("Conflicting requests must fail before HTTP"))
    with pytest.raises(ProviderError, match="configuration") as caught:
        transport.complete(Example, "generate", {}, "skill", cfg, {})
    assert caught.value.parameter == "request_parameters"
    mock.assert_not_called()


@pytest.mark.parametrize(
    ("provider", "model", "extra", "mode", "token_field", "wire"),
    [
        (
            "openai",
            "gpt-4.1-mini",
            {"temperature": 2, "frequency_penalty": -2, "presence_penalty": 2},
            "strict_json_schema",
            "max_completion_tokens",
            {"store": False, "temperature": 2},
        ),
        (
            "openai",
            "gpt-5-mini",
            {"reasoning_effort": "minimal"},
            "strict_json_schema",
            "max_completion_tokens",
            {"reasoning_effort": "minimal"},
        ),
        (
            "deepseek",
            "deepseek-flash",
            {"thinking": True, "reasoning_effort": "low", "top_p": 0.95},
            "json_object",
            "max_tokens",
            {"thinking": {"type": "enabled"}, "reasoning_effort": "low"},
        ),
        (
            "deepseek",
            "deepseek-v4-pro",
            {"thinking": False, "top_p": 0.9},
            "json_object",
            "max_tokens",
            {"thinking": {"type": "disabled"}, "top_p": 0.9},
        ),
        (
            "qwen",
            "qwen3.5-plus",
            {"thinking": True, "thinking_budget": 2048, "top_k": 40},
            "prompt_json",
            "max_completion_tokens",
            {"enable_thinking": True, "thinking_budget": 2048, "top_k": 40},
        ),
        (
            "qwen",
            "qwen3.5-plus",
            {"thinking": False},
            "json_object",
            "max_completion_tokens",
            {"enable_thinking": False},
        ),
        (
            "zai",
            "glm-5.3",
            {"reasoning_effort": "low", "temperature": 1},
            "json_object",
            "max_tokens",
            {"reasoning_effort": "low", "temperature": 1},
        ),
        (
            "moonshot",
            "kimi-k3.1-pro",
            {"reasoning_effort": "high"},
            "strict_json_schema",
            "max_completion_tokens",
            {"reasoning_effort": "high"},
        ),
        (
            "openrouter",
            "openai/gpt-4.1-mini",
            {},
            "strict_json_schema",
            "max_tokens",
            {"provider": {"require_parameters": True, "allow_fallbacks": False}},
        ),
        (
            "openrouter",
            "openai/gpt-5-mini",
            {"reasoning_effort": "low"},
            "strict_json_schema",
            "max_tokens",
            {"reasoning": {"effort": "low"}},
        ),
        (
            "openrouter",
            "meta/muse-ember-1.1:free",
            {"temperature": 0.7, "reasoning_effort": "low"},
            "strict_json_schema",
            "max_tokens",
            {
                "provider": {"require_parameters": True, "allow_fallbacks": False},
                "temperature": 0.7,
                "reasoning": {"effort": "low"},
            },
        ),
        (
            "openrouter",
            "recursive/flint-v1.1:free",
            {"reasoning_effort": "high"},
            "strict_json_schema",
            "max_tokens",
            {
                "provider": {"require_parameters": False, "allow_fallbacks": False},
                "reasoning": {"effort": "high"},
            },
        ),
        (
            "openrouter",
            "z-ai/glm-5.3:free",
            {"temperature": 0.1, "reasoning_effort": "low", "thinking": True},
            "strict_json_schema",
            "max_tokens",
            {"temperature": 0.1, "reasoning": {"enabled": True, "effort": "low"}},
        ),
        ("custom", "test-model", {}, "prompt_json", "max_tokens", {}),
    ],
)
def test_provider_serialization(http_mock, provider, model, extra, mode, token_field, wire):
    s = settings(
        ai_default_provider=provider,
        ai_default_model=model,
        custom_base_url="https://endpoint.test/version/",
        **{
            f"{provider}_api_key": "test-key",
            **{f"reading_generation_{key}": val for key, val in extra.items()},
        },
    )
    cfg = resolve_reading(s, "generate")

    def exchange(req):
        body = json.loads(req.content)
        base = BASE_URLS.get(provider, "https://endpoint.test/version")
        assert str(req.url) == base + "/chat/completions"
        assert req.headers["authorization"] == "Bearer test-key"
        assert all(body[k] == value for k, value in wire.items())
        assert body[token_field] == 9000 and "stream" not in body
        assert ("store" in body) == (provider == "openai")
        assert ("max_tokens" in body) != ("max_completion_tokens" in body)
        assert "presence_penalty" not in body if "presence_penalty" not in extra else True
        assert "temperature" not in body if "temperature" not in extra else True
        assert "reasoning_content" not in json.dumps(body)
        if mode in ("json_object", "prompt_json"):
            system = body["messages"][0]["content"]
            assert system.startswith("compiled instructions\n")
            assert '"required":["answer"]' in system
        if mode == "strict_json_schema":
            assert body["response_format"]["json_schema"]["strict"] is True
        if mode == "prompt_json":
            assert "response_format" not in body
        return httpx.Response(200, json=reply(model))

    mock = http_mock(exchange)
    metadata = {}
    value, actual, _ = transport.complete(
        Example, "generate", {}, "compiled instructions", cfg, metadata
    )
    assert Example.model_validate(value).answer == "ok" and actual == model
    assert metadata["output_mode"] == mode and metadata["request_attempted"]
    assert metadata["request_latency_ms"] <= metadata["time_to_complete_ms"]
    mock.assert_called_once()


@pytest.mark.parametrize(
    ("provider", "model", "options", "parameter"),
    [
        ("openai", "gpt-4.1-mini", {"temperature": 2.01}, "temperature"),
        ("openai", "gpt-4.1-mini", {"temperature": -0.01}, "temperature"),
        ("openai", "gpt-4.1-mini", {"top_k": 5}, "top_k"),
        ("openai", "gpt-4.1-mini", {"max_completion_tokens": 32769}, "max_completion_tokens"),
        ("openai", "gpt-5-mini", {"thinking": False}, "thinking"),
        ("openai", "gpt-5-mini", {"temperature": 1}, "temperature"),
        ("deepseek", "deepseek-flash", {"reasoning_effort": "medium"}, "reasoning_effort"),
        (
            "deepseek",
            "deepseek-flash",
            {"thinking": False, "reasoning_effort": "low"},
            "reasoning_effort",
        ),
        ("deepseek", "deepseek-flash", {"top_p": 0.90}, "top_p"),
        ("deepseek", "deepseek-flash", {"thinking": False, "top_p": 1}, "top_p"),
        ("deepseek", "deepseek-flash", {"temperature": 0.5}, "temperature"),
        (
            "deepseek",
            "deepseek-flash",
            {"thinking": False, "presence_penalty": 0.5},
            "presence_penalty",
        ),
        ("qwen", "qwen3.5-plus", {"temperature": 2}, "temperature"),
        ("qwen", "qwen3.5-plus", {"thinking": False, "thinking_budget": 100}, "thinking_budget"),
        ("qwen", "qwen3.5-plus", {"thinking_budget": 9000}, "thinking_budget"),
        ("qwen", "qwen3.5-plus", {"output_mode": "json_object"}, "output_mode"),
        ("qwen", "qwen3.5-plus", {"top_k": 101}, "top_k"),
        ("zai", "glm-5.3", {"temperature": 1.01}, "temperature"),
        ("zai", "glm-5.3", {"thinking": False}, "thinking"),
        ("moonshot", "kimi-k3.1-pro", {"temperature": 1}, "temperature"),
        ("moonshot", "kimi-k3.1-pro", {"reasoning_effort": "medium"}, "reasoning_effort"),
        ("openrouter", "recursive/flint-v1.1:free", {"thinking": False}, "thinking"),
        (
            "openrouter",
            "recursive/flint-v1.1:free",
            {"reasoning_effort": "medium"},
            "reasoning_effort",
        ),
        ("openrouter", "recursive/flint-v1.1:free", {"temperature": 2.01}, "temperature"),
    ],
)
def test_reject_unsupported_before_any_http(provider, model, options, parameter, monkeypatch):
    s = settings(
        ai_default_provider=provider,
        ai_default_model=model,
        **{f"reading_generation_{key}": val for key, val in options.items()},
    )
    monkeypatch.setattr(bank, "get_settings", lambda: s)
    with patch.object(httpx, "AsyncClient") as client, pytest.raises(ProviderError) as err:
        bank.ConfiguredContent().complete(Example, "generate", {}, "instructions")
    assert err.value.code == "unsupported_parameters" and err.value.parameter == parameter
    assert err.value.metadata["request_attempted"] is False
    client.assert_not_called()


def test_function_and_custom_json_schema(http_mock):
    def exchange(req):
        body = json.loads(req.content)
        if "tools" in body:
            function = body["tools"][0]["function"]
            assert function["name"] == "Example" and function["strict"] is True
            return httpx.Response(
                200,
                json=reply(
                    body["model"],
                    text=None,
                    finish="tool_calls",
                    tool_calls=[
                        {
                            "type": "function",
                            "function": {
                                "name": "Example",
                                "arguments": '{"answer":"from tool"}',
                            },
                        }
                    ],
                ),
            )
        spec = body["response_format"]["json_schema"]
        assert spec["name"] == "Example" and "strict" not in spec
        return httpx.Response(200, json=reply(body["model"]))

    http_mock(exchange)
    s = settings(reading_generation_output_mode="function")
    cfg = resolve_reading(s, "generate")
    assert transport.complete(Example, "generate", {}, "skill", cfg, {})[0]["answer"] == "from tool"
    s = settings(
        ai_default_provider="custom",
        ai_default_model="local",
        custom_base_url="http://localhost:9000/v1",
        custom_api_key="test-custom-key",
        ai_model_profiles={"custom:local": "json_schema"},
    )
    cfg = resolve_reading(s, "generate")
    assert transport.complete(Example, "generate", {}, "skill", cfg, {})[0]["answer"] == "ok"


def test_usage_cache_and_reasoning_and_cost():
    report = {
        "prompt_tokens": 1000,
        "completion_tokens": 500,
        "prompt_tokens_details": {"cached_tokens": 600, "cache_write_tokens": 100},
        "completion_tokens_details": {"reasoning_tokens": 300},
        "cost": 0,
    }
    normalized = normalize(report, usage_fields=("cost",), pricing=Pricing(2, 4, 0.5, 3))
    assert normalized["total_tokens"] == 1500
    assert normalized["uncached_input_tokens"] == 300
    assert normalized["non_reasoning_output_tokens"] == 200
    assert normalized["provider_reported_cost"] == 0
    assert normalized["estimated_cost"] == pytest.approx(
        (300 * 2 + 600 * 0.5 + 100 * 3 + 500 * 4) / 1e6
    )
    result = normalize(
        {
            "prompt_cache_miss_tokens": 0,
            "prompt_cache_hit_tokens": 9,
            "prompt_tokens": 9,
            "completion_tokens": 0,
        },
        usage_fields=("cache_miss",),
        pricing=None,
    )
    assert result["total_tokens"] == 9 and result["cached_input_tokens"] == 9
    assert result["uncached_input_tokens"] == 0 and result["output_tokens"] == 0
    assert "reasoning_tokens" not in result and "provider_reported_cost" not in result
    assert normalize(None, usage_fields=(), pricing=Pricing(1, 2)) == {}


@pytest.mark.parametrize(
    ("status", "data", "code"),
    [
        (403, {"error": {"code": "pre_consume_token_quota_failed"}}, "quota_exhausted"),
        (403, {"error": {"code": "insufficient_user_quota"}}, "quota_exhausted"),
        (403, {"error": {"message": "Insufficient balance: top up"}}, "quota_exhausted"),
        (429, {"error": {"code": "FreeUsageLimitError"}}, "quota_exhausted"),
        (401, {"error": {"message": "test-openai-key"}}, "invalid_credentials"),
        (400, {"error": {"code": "model_not_found"}}, "unsupported_model"),
        (400, {"error": {"code": "unsupported_parameter"}}, "unsupported_parameters"),
        (400, {"error": {"code": "invalid_request_error"}}, "configuration"),
        (429, {}, "rate_limit"),
        (429, {"error": {"code": "PROMOTION_MODEL_LIMIT_REACHED"}}, "promotion_quota_exhausted"),
        (503, {}, "provider_error"),
        (200, reply("gpt-4.1-mini", finish="content_filter"), "model_refusal"),
        (200, reply("gpt-4.1-mini", refusal="policy"), "model_refusal"),
        (200, reply("gpt-4.1-mini", finish="length", usage={"total_tokens": 111}), "truncated"),
        (200, ["invalid provider envelope"], "invalid_response"),
        (200, reply("gpt-4.1-mini", text="{}oops"), "invalid_json"),
        (200, reply("gpt-4.1-mini", text="[]"), "invalid_output"),
    ],
)
def test_error_normalization(http_mock, status, data, code, caplog):
    mock = http_mock(lambda _: httpx.Response(status, json=data))
    cfg = resolve_reading(settings(), "generate")
    metadata = {}
    with caplog.at_level("INFO"), pytest.raises(ProviderError, match=f"^{code}$"):
        transport.complete(Example, "generate", {}, "skill", cfg, metadata)
    assert metadata["http_status"] == status and metadata["request_attempted"]
    assert "test-openai-key" not in caplog.text
    if code == "truncated":
        assert metadata["usage"]["total_tokens"] == 111
    mock.assert_called_once()


def test_transport_caps_deadline_and_connection(http_mock):
    cfg = resolve_reading(settings(), "generate")

    class SlowBody(httpx.AsyncByteStream):
        async def __aiter__(self):
            for _ in range(50):
                await asyncio.sleep(0.01)
                yield b" "

    for callback, code, changes in (
        (lambda _: httpx.Response(200, stream=SlowBody()), "timeout", {"deadline_seconds": 0.04}),
        (lambda _: httpx.Response(200, content=b" " * 201), "oversize", {}),
    ):
        mock = http_mock(callback)
        with pytest.raises(ProviderError, match=code):
            transport.complete(
                Example, "generate", {}, "skill", replace(cfg, **changes), {}, max_bytes=200
            )
        mock.assert_called_once()

    for exception, code in ((httpx.ConnectError, "connection"), (httpx.ReadTimeout, "timeout")):

        def fail(_):
            raise exception("do not log this")

        mock = http_mock(fail)
        with pytest.raises(ProviderError, match=code):
            transport.complete(Example, "generate", {}, "skill", cfg, {})
        mock.assert_called_once()


def test_fixture_and_cli_output(monkeypatch, capsys):
    with pytest.raises(ValidationError):
        settings(app_environment="production", reading_review_provider="fixture")
    s = settings(ai_default_provider="fixture")
    monkeypatch.setattr("app.assessment.reading.__main__.get_settings", lambda: s)
    monkeypatch.setattr("sys.argv", ["reading", "validate"])
    assert main() == 0
    output = json.loads(capsys.readouterr().out)
    assert all(value["output_mode"] == "fixture" for value in output.values())
    assert all(not value["credential_required"] for value in output.values())
    mixed = s.model_copy(update={"reading_review_provider": "openai"})
    assert inspect_operations(mixed)[0]["error"] == "mixed_fixture_operations"
    assert not inspect_operations(mixed)[1]


def test_openrouter_outage_does_not_change_configured_provider(database, http_mock, monkeypatch):
    migrate(database)
    primary = settings(
        ai_default_provider="openrouter",
        ai_default_model="meta/muse-ember-1.1:free",
        openrouter_api_key="secret-openrouter-key",
        reading_kilo_fallback=True,
        reading_free_spacing_seconds=0,
        reading_module_deadline_seconds=30,
    )
    monkeypatch.setattr(bank, "get_settings", lambda: primary)

    def exchange(req):
        assert req.url.host == "openrouter.ai"
        return httpx.Response(429, headers={"Retry-After": "86400"}, json={})

    mock = http_mock(exchange)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        result = bank.generate(db, "en", "B2", bank.ConfiguredContent())
        assert not result.module_id and result.reasons == ("rate_limit",)
    mock.assert_called_once()


@pytest.mark.parametrize("band", ["C2", "A1", "A2"])
@pytest.mark.parametrize(
    ("version", "router", "review_model"),
    [
        ("2.0.0", False, None),
        ("2.1.0", False, None),
        ("2.1.0", True, None),
        ("2.1.0", False, "nvidia/nemotron-3.5-super-vl"),
    ],
)
def test_timed_reading_wire_roundtrip(
    database, http_mock, monkeypatch, tmp_path, band, version, router, review_model
):
    """Run strict slot schemas including a real merge/re-review, without network I/O."""
    from jsonschema import validate
    from pydantic import SecretStr

    from app.assessment.reading.fixtures import blind_draft, timed_draft
    from app.config import get_settings

    migrate(database)
    monkeypatch.setenv("READING_DIAGNOSTIC_V3_ENABLED", "true")
    monkeypatch.setenv("READING_TIMED_SKILL", version)
    monkeypatch.setenv("DIAGNOSTIC_LLM_LOG", "full")
    monkeypatch.setenv("DIAGNOSTIC_LLM_LOG_DIR", str(tmp_path))
    get_settings.cache_clear()
    s = settings(
        ai_default_provider="custom",
        ai_default_model="nvidia/nemotron-3.5-super-vl:free",
        custom_base_url="https://api.kilo.ai/api/gateway",
        ai_output_mode="strict_json_schema",
        reading_free_spacing_seconds=0,
    )
    operations = []
    draft = None
    if router:
        s = s.model_copy(update={
            "openrouter_api_key": SecretStr("test-router-secret"),
            **{
                f"reading_{op}_{key}": value
                for op in ("generation", "refinement")
                for key, value in {
                    "provider": "openrouter",
                    "model": "z-ai/glm-5.3:free",
                    "thinking": True,
                    "reasoning_effort": "low",
                }.items()
            },
        })
    if review_model:
        s = s.model_copy(update={
            "openrouter_api_key": SecretStr("test-router-secret"),
            "reading_review_provider": "openrouter",
            "reading_review_model": review_model,
            "reading_refinement_provider": "openrouter",
            "reading_refinement_model": "deepseek/deepseek-v4.1-flash",
            "reading_refinement_output_mode": "json_object",
        })

    def exchange(req):
        nonlocal draft
        body = json.loads(req.content)
        system, user = body["messages"]
        data = json.loads(user["content"])
        op = data["operation"]
        if router and op != "review":
            assert req.url.host == "openrouter.ai"
            assert body["reasoning"] == {"enabled": True, "effort": "low"}
            assert req.headers["authorization"] == "Bearer test-router-secret"
        elif router:
            assert req.url.host == "api.kilo.ai"
            assert "test-router-secret" not in req.headers.get("authorization", "")
        operations.append(op)
        if review_model and op == "refine":
            assert req.url.host == "openrouter.ai"
            assert body["response_format"] == {"type": "json_object"}
            schema = json.loads(system["content"].rsplit("\n", 1)[-1])
        else:
            schema = body["response_format"]["json_schema"]["schema"]
        assert "_candidate_id" not in data
        assert data["skill_version"] == version
        if version == "2.1.0":
            assert "MANDATORY for" not in system["content"]
            assert "words EACH" not in system["content"]
            if op == "review":
                assert "Independently solve" in system["content"]
                assert "previous_content" not in data
                assert "blind_findings" not in data
        if op == "generate":
            draft = timed_draft(dict(data, _candidate_id="demonstration"))
            value = draft.model_dump()
            if band != "C2":
                paragraph = value["passages"][1]["paragraphs"][1]
                # Keep both occurrences away from the resolvable second-sentence start.
                paragraph["text"] = "Note. " + paragraph["text"] + " It is useful."
            for name in ("passages", "questions"):
                value[name] = {q["slot"]: q for q in value[name]}
        elif op == "refine":
            assert "only replacements" in system["content"]
            if band == "C2":
                assert len(data["repair_scope"]) == 1
                slot = data["repair_scope"][0]
                q = next(q for q in draft.questions if q.slot == slot)
                q.justification = "Rechecked the two independent excerpts."
                value = {"questions": {slot: q.model_dump()}}
            else:
                assert data["defects"][0]["code"] == "reference_context"
                affected = {
                    q.slot: q.model_dump() for q in draft.questions if q.slot.startswith("q-b-")
                }
                assert set(data["repair_scope"]) == {"passage-b", *affected}
                value = {
                    "passages": {"passage-b": draft.passages[1].model_dump()},
                    "questions": affected,
                }
        else:
            assert "public" in data and "previous_draft" not in data
            for key in ("answer", "anchors", "justification", "normalization", "evidence"):
                assert f'"{key}":' not in user["content"]
            if review_model:
                assert req.url.host == "openrouter.ai"
                assert body["model"] == review_model
                affected = schema["$defs"]["DraftFinding"]["properties"]["affected"]
                assert set(affected["items"]["enum"]) == {
                    item["slot"]
                    for kind in ("questions", "passages")
                    for item in data["public"][kind]
                }
            value = blind_draft(draft, disagreement=len(operations) == 2)
            value["units"] = {u["question"]: u for u in value["units"]}
        if op != "review":
            for passage in value.get("passages", {}).values():
                if passage["groups"]:
                    passage["groups"] = {g["ref"]: g for g in passage["groups"]}
        def omit_empty_sentence_ids(node):
            if isinstance(node, dict):
                if node.get("sentence_ids") == []:
                    del node["sentence_ids"]
                for child in node.values():
                    omit_empty_sentence_ids(child)
            elif isinstance(node, list):
                for child in node:
                    omit_empty_sentence_ids(child)

        omit_empty_sentence_ids(value)
        validate(value, schema)
        return httpx.Response(200, json=reply(body["model"], text=json.dumps(value)))

    http_mock(exchange)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        provider = bank.ConfiguredContent()
        provider.settings = s
        result = bank.generate(db, "en", band, provider)
        assert result.module_id, result.reasons
    expected = ["generate", "review"] if band == "C2" else ["generate"]
    assert operations == [*expected, "refine", "review"]
    path = tmp_path / "reading/calls.jsonl"
    assert "test-router-secret" not in path.read_text()
    events = [json.loads(line) for line in path.read_text().splitlines()]
    assert {e["trace_id"] for e in events} == {result.trace_id}
    requests = [e for e in events if e["event"] == "request"]
    replies = [e for e in events if e["event"] == "response"]
    assert [r["operation"] for r in requests] == operations
    assert [r["call_id"] for r in requests] == [r["call_id"] for r in replies]
    assert all(r["payload"]["response_format"] for r in requests)
    assert all(r["payload"]["raw"] and r["payload"]["parsed"] for r in replies)
    assert any(e["event"] == "rejection" for e in events)
    assert "payload" not in (tmp_path / "performance.jsonl").read_text()


def test_bank_mixed_providers_refinement_and_blind_review(database, http_mock, monkeypatch):
    migrate(database)
    s = settings(
        reading_generation_provider="deepseek",
        reading_generation_model="deepseek-flash",
        deepseek_api_key="test-deepseek-key",
        reading_review_provider="qwen",
        reading_review_model="qwen3.5-plus",
        reading_review_thinking=False,
        qwen_api_key="test-qwen-key",
        reading_refinement_model="gpt-5-mini",
        reading_refinement_reasoning_effort="minimal",
        reading_max_calls_per_module=4,
    )
    monkeypatch.setattr(bank, "get_settings", lambda: s)
    fake = FakeProvider(defects=(None, "disagreement", None, None))
    requests = []

    def exchange(req):
        body = json.loads(req.content)
        system, user = body["messages"]
        data = json.loads(user["content"])
        op = data.pop("operation")
        requests.append((op, body["model"]))
        schema = {"generate": GenerationDraft, "refine": RefinementDraft, "review": ReviewDraft}[op]
        value, _, _ = fake.complete(schema, op, data, system["content"])
        return httpx.Response(
            200,
            json=reply(
                body["model"],
                text=json.dumps(value),
                usage={"prompt_tokens": 101, "completion_tokens": 90},
            ),
        )

    http_mock(exchange)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        result = bank.generate(db, "en", "B1", bank.ConfiguredContent())
        assert result.module_id, result.reasons
        rows = db.execute(
            "SELECT provenance FROM reading_modules ORDER BY (provenance->>'retry_count')::int"
        ).fetchall()
    assert requests == [
        ("generate", "deepseek-flash"),
        ("review", "qwen3.5-plus"),
        ("refine", "gpt-5-mini"),
        ("review", "qwen3.5-plus"),
    ]
    first, last = (r["provenance"] for r in rows)
    assert first["calls"][-1]["validation_failure"] and not last["fixture"]
    assert last["calls"][0]["output_mode"] == "strict_json_schema"
    assert last["trace_usage"]["total_tokens"] == {"observations": 4, "sum": 764}
    assert last["trace_usage"]["requests_attempted"] == 4


@pytest.mark.parametrize(
    ("kind", "attempts", "candidates", "reason"),
    [
        ("contract", 2, 2, "schema_validation"),
        ("permanent", 1, 1, "invalid_credentials"),
        ("quota", 1, 1, "promotion_quota_exhausted"),
        ("transient", 2, 1, "rate_limit"),
    ],
)
def test_bank_failed_call_provenance_and_budget(
    database, http_mock, monkeypatch, kind, attempts, candidates, reason
):
    migrate(database)
    # Reserve room for a review, even when generation has failed on every attempt.
    s = settings(reading_max_calls_per_module=3)
    monkeypatch.setattr(bank, "get_settings", lambda: s)
    delays = []
    monkeypatch.setattr(bank, "sleep", delays.append)
    if kind == "contract":
        s = s.model_copy(update={"reading_generation_output_mode": "json_object"})
        mock = http_mock(
            lambda _: httpx.Response(
                200, json=reply("gpt-4.1-mini", text='{"untrusted_field":"untrusted_value"}')
            )
        )
    else:
        status = 401 if kind == "permanent" else 429
        error = {"message": "private"}
        if kind == "quota":
            error["code"] = "PROMOTION_MODEL_LIMIT_REACHED"
        mock = http_mock(lambda _: httpx.Response(status, json={"error": error}))
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        result = bank.generate(db, "en", "B1", bank.ConfiguredContent())
        assert result.module_id is None and result.reasons == (reason,) * candidates
        last = db.execute(
            "SELECT provenance FROM reading_modules "
            "ORDER BY (provenance->>'retry_count')::int DESC LIMIT 1"
        ).fetchone()["provenance"]
    assert mock.call_count == attempts
    call = last["calls"][0]
    assert call["requested_model"] == "gpt-4.1-mini" and call["outcome"] == reason
    assert last["trace_usage"]["requests_attempted"] == attempts
    if kind == "quota":
        assert last["content_operations"] == 0 and not delays
    if kind == "transient":
        assert len(delays) == 1 and 15 <= delays[0] <= 16
        assert last["retry_count"] == 0
        assert [c["outcome"] for c in last["calls"]] == ["rate_limit", "rate_limit"]
        assert [c["retry_count"] for c in last["calls"]] == [0, 1]
        assert mock.call_args_list[0].args[0].content == mock.call_args_list[1].args[0].content
    if kind == "contract":
        assert call["validation_failure"] == "schema_validation"
        assert {"path": ["passages"], "type": "missing"} in call["schema_errors"]
        assert {"path": [], "type": "extra_forbidden"} in call["schema_errors"]
        first, retry = [
            json.loads(json.loads(request.args[0].content)["messages"][-1]["content"])
            for request in mock.call_args_list
        ]
        assert "defects" not in first
        assert [
            {"path": entry["path"], "type": entry["observed"]} for entry in retry["defects"]
        ] == call["schema_errors"]
        assert "untrusted_" not in json.dumps([last, retry])


@pytest.mark.parametrize("stream", [False, True])
def test_reading_report_preserves_only_url_citations(http_mock, stream):
    config = resolve_reading(settings(openrouter_api_key="test-key"), "report")
    url = "https://example.org/lesson"
    annotations = [
        {"type": "url_citation", "url_citation": {"url": url}},
        {"type": "unknown", "url_citation": {"url": "https://example.org/ignored"}},
    ]

    def exchange(request):
        body = json.loads(request.content)
        assert body["plugins"] == [{"id": "web"}]
        assert body["response_format"]["json_schema"]["strict"]
        if not stream:
            return httpx.Response(200, json=reply(config.model, annotations=annotations))
        frames = [
            {"model": config.model, "choices": [{"delta": {"content": '{"answer":"ok"}'}}]},
            {"choices": [{"delta": {"annotations": annotations}, "finish_reason": "stop"}]},
        ]
        data = "".join(f"data: {json.dumps(frame)}\n\n" for frame in frames) + "data: [DONE]\n"
        return httpx.Response(200, content=data.encode())

    http_mock(exchange)
    metadata = {}
    assert transport.complete(Example, "report", {}, "skill", config, metadata)[0]["answer"] == "ok"
    assert metadata["citations"] == [url]


@pytest.mark.parametrize(
    ("status", "text", "finish", "details", "expected"),
    [
        (200, None, "length", {"reasoning_tokens": 3000}, "reasoning_only_truncated"),
        (200, '{"answer":', "length", {"content_tokens": 3000}, "truncated_json"),
        (200, '{"answer":"ok"}', "length", {}, "content_truncated"),
        (200, None, "length", {}, "truncated"),
        (200, " ", "stop", {}, "empty_response"),
        (200, '{"answer":', "stop", {}, "invalid_json"),
        (400, None, None, {}, "context_window_exhausted"),
        (402, None, None, {}, "payment_required"),
        (503, None, None, {}, "provider_error"),
    ],
)
def test_reading_response_failure_attribution(http_mock, status, text, finish, details, expected):
    config = resolve_reading(settings(
        custom_base_url="https://api.kilo.ai/api/gateway",
        reading_generation_provider="custom", reading_generation_model="kilo-auto/free",
        reading_generation_thinking=False, reading_generation_max_completion_tokens=3000,
    ), "generate")
    actual = "fixture/actual-model"
    payload = reply(
        actual, text=text, finish=finish,
        usage={"completion_tokens": 3000, "completion_tokens_details": details},
    ) if status == 200 else {
        "error": {"code": "context_length_exceeded" if status == 400 else status}
    }
    mock = http_mock(lambda _: httpx.Response(status, json=payload))
    metadata = {}
    with pytest.raises(ProviderError, match=f"^{expected}$"):
        transport.complete(Example, "generate", {}, "fixture", config, metadata,
                           reading_metadata=True)
    mock.assert_called_once()
    assert metadata["requested_model"] == "kilo-auto/free"
    assert metadata["operation"] == "generate" and metadata["http_attempts"] == 1
    assert metadata["max_completion_tokens"] == 3000
    assert metadata["routed_reasoning_control"] == "unverified"
    assert metadata["wire_reasoning"] == {"reasoning": {"effort": "none"}}
    if status == 200:
        assert metadata["actual_model"] == actual
        assert metadata["finish_reason"] == finish
        assert metadata["usage"]["completion_tokens"] == 3000
        assert metadata["usage"].get("content_tokens") == details.get("content_tokens")
    if expected == "reasoning_only_truncated":
        assert metadata["reasoning_control"] == "reasoning_observed_despite_disable"


def test_reading_persistent_circuit_suppresses_requests(database, http_mock, monkeypatch):
    from time import monotonic

    from app.assessment.reading import reliability

    migrate(database)
    s = settings(reading_provider_failure_threshold=1, reading_provider_cooldown_seconds=8)
    monkeypatch.setattr(bank, "get_settings", lambda: s)
    outcome = {"status": 402, "payload": {}}

    def exchange(_):
        return httpx.Response(outcome["status"], json=outcome["payload"])

    mock = http_mock(exchange)

    def invoke(db, expected, model=None):
        provider = bank.ConfiguredContent()
        if model:
            provider.settings = s.model_copy(update={"reading_generation_model": model})
        provider.db, provider.deadline = db, monotonic() + 10
        if expected is None:
            return provider.complete(Example, "generate", {}, "fixture")
        with pytest.raises(ProviderError, match=f"^{expected}$"):
            provider.complete(Example, "generate", {}, "fixture")
        return provider.metadata

    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as first:
        config = resolve_reading(s, "generate")
        with reliability.route_claim(first, config):
            with psycopg.connect(database, autocommit=True, row_factory=dict_row) as worker:
                invoke(worker, "route_busy")
        assert mock.call_count == 0
        invoke(first, "payment_required")
        outcome.update(status=200, payload=reply("fixture/fallback-free"))
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as restarted:
        blocked = invoke(restarted, "circuit_open")
        assert 800 < blocked["retry_after"] <= 900
        assert blocked["circuit_reason"] == "payment_required"
        assert mock.call_count == 1
        invoke(restarted, None, "unrelated-model")
        restarted.execute("UPDATE reading_provider_cooldowns SET available_at=now()")
        invoke(restarted, None)
        assert restarted.execute(
            "SELECT max(failures) AS failures FROM reading_provider_cooldowns"
        ).fetchone()["failures"] == 0
    assert mock.call_count == 3


def test_reading_full_review_scoped_review_and_refine_budgets(monkeypatch):
    s = settings(
        reading_generation_max_completion_tokens=3200,
        reading_review_max_completion_tokens=4200,
        reading_scoped_review_max_completion_tokens=5200,
        reading_refinement_max_completion_tokens=6200,
    )
    monkeypatch.setattr(bank, "get_settings", lambda: s)
    observed = []

    def complete(schema, operation, packet, system, config, metadata, **kwargs):
        observed.append((operation, config.max_completion_tokens))
        return {}, config.model, {}

    monkeypatch.setattr(bank.transport, "complete", complete)
    content = bank.ConfiguredContent()
    for operation, packet in [
        ("generate", {}), ("review", {}),
        ("review", {"skill_version": "2.6.0", "solve_scope": ["q-a-1"]}),
        ("refine", {}),
    ]:
        content.complete(Example, operation, packet, "fixture")
    assert observed == [
        ("generate", 3200), ("review", 4200), ("review", 5200), ("refine", 6200),
    ]
