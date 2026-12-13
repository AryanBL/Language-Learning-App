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

from app.assessment.reading import bank
from app.assessment.reading.__main__ import inspect_operations, main
from app.assessment.reading.draft_contracts import GenerationDraft, RefinementDraft, ReviewDraft
from app.assessment.text_ai import transport
from app.assessment.text_ai.configuration import ProviderError, resolve_reading
from app.assessment.text_ai.usage import Pricing, normalize
from app.config import Settings
from app.migrate import migrate


class Example(BaseModel):
    answer: str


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
        "QWEN_BASE_URL=https://qwen.test/compatible-mode/v1\nQWEN_MODEL=qwen3.5-plus\n"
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
    assert resolve_reading(s, "refine").model == "legacy-model"
    assert resolve_reading(s, "review").model == "gpt-4.1-mini"
    assert resolve_reading(s, "generate").output_mode == "strict_json_schema"
    with pytest.raises(ProviderError, match="unsupported_model"):
        resolve_reading(settings(ai_default_model="unregistered"), "generate")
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


def test_anonymous_kilo_is_limited_to_verified_free_models_and_development(http_mock):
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
        custom_base_url="https://ai-gateway.kilo.ai/api/v1",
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
        body = transport.ADAPTERS["custom"].body(configured, messages, "Example", {}, {})
        assert body["reasoning"] == reasoning

    for overrides, parameter in (
        ({"reading_review_output_mode": "strict_json_schema"}, "output_mode"),
        ({"reading_review_reasoning_effort": "low"}, "reasoning_effort"),
        ({"reading_review_thinking_budget": 1000}, "thinking_budget"),
        ({"custom_max_tokens_field": "max_completion_tokens"}, "custom_max_tokens_field"),
    ):
        with pytest.raises(ProviderError, match="unsupported_parameters") as exc:
            resolve_reading(ultra.model_copy(update=overrides), "review")
        assert exc.value.parameter == parameter

    for denied in (
        allowed.model_copy(update={"app_environment": "production"}),
        allowed.model_copy(
            update={
                "custom_base_url": "https://custom.example/api",
                "reading_generation_thinking": None,
            }
        ),
        allowed.model_copy(
            update={
                "reading_generation_model": "nvidia/nemotron-unregistered:free",
                "reading_generation_thinking": None,
            }
        ),
    ):
        with pytest.raises(ProviderError, match="configuration"):
            resolve_reading(denied, "generate")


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
        ("custom", "test-model", {}, "prompt_json", "max_tokens", {}),
    ],
)
def test_provider_serialization(http_mock, provider, model, extra, mode, token_field, wire):
    s = settings(
        ai_default_provider=provider,
        ai_default_model=model,
        **{
            f"{provider}_api_key": "test-key",
            f"{provider}_base_url": "https://endpoint.test/version/",
            **{f"reading_generation_{key}": val for key, val in extra.items()},
        },
    )
    cfg = resolve_reading(s, "generate")

    def exchange(req):
        body = json.loads(req.content)
        assert str(req.url) == "https://endpoint.test/version/chat/completions"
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
        ("custom", "test-model", {"output_mode": "strict_json_schema"}, "output_mode"),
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
        (401, {"error": {"message": "test-openai-key"}}, "invalid_credentials"),
        (400, {"error": {"code": "model_not_found"}}, "unsupported_model"),
        (400, {"error": {"code": "unsupported_parameter"}}, "unsupported_parameters"),
        (400, {"error": {"code": "invalid_request_error"}}, "configuration"),
        (429, {}, "rate_limit"),
        (503, {}, "provider_error"),
        (200, reply("gpt-4.1-mini", finish="content_filter"), "model_refusal"),
        (200, reply("gpt-4.1-mini", refusal="policy"), "model_refusal"),
        (200, reply("gpt-4.1-mini", finish="length", usage={"total_tokens": 111}), "truncated"),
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
        qwen_base_url="https://qwen.test/v1",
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
    ("kind", "attempts", "reason"),
    [
        ("contract", 2, "schema_validation"),
        ("permanent", 1, "invalid_credentials"),
        ("transient", 2, "rate_limit"),
    ],
)
def test_bank_failed_call_provenance_and_budget(
    database, http_mock, monkeypatch, kind, attempts, reason
):
    migrate(database)
    # Reserve room for a review, even when generation has failed on every attempt.
    s = settings(reading_max_calls_per_module=3)
    monkeypatch.setattr(bank, "get_settings", lambda: s)
    if kind == "contract":
        s = s.model_copy(update={"reading_generation_output_mode": "json_object"})
        mock = http_mock(
            lambda _: httpx.Response(
                200, json=reply("gpt-4.1-mini", text='{"untrusted_field":"untrusted_value"}')
            )
        )
    else:
        status = 401 if kind == "permanent" else 429
        mock = http_mock(lambda _: httpx.Response(status, json={"error": {"message": "private"}}))
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        result = bank.generate(db, "en", "B1", bank.ConfiguredContent())
        assert result.module_id is None and result.reasons == (reason,) * attempts
        last = db.execute(
            "SELECT provenance FROM reading_modules "
            "ORDER BY (provenance->>'retry_count')::int DESC LIMIT 1"
        ).fetchone()["provenance"]
    assert mock.call_count == attempts
    call = last["calls"][0]
    assert call["requested_model"] == "gpt-4.1-mini" and call["outcome"] == reason
    assert last["trace_usage"]["requests_attempted"] == attempts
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
