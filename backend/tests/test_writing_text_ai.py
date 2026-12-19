import asyncio
import json
from copy import deepcopy

import httpx
import pytest
import yaml

from app.assessment.writing import ai
from app.assessment.writing.skill import ROOT, SkillError, bundle, resolve
from app.assessment.writing.text_ai import transport
from app.assessment.writing.text_ai.configuration import (
    ConfigurationError,
    Operation,
    bind,
    effective_operation,
    resolve_operation,
)
from app.config import get_settings


@pytest.fixture
def configure(monkeypatch):
    def apply(**values):
        for key, value in values.items():
            monkeypatch.setenv(key, str(value))
        get_settings.cache_clear()
        return get_settings()

    apply(
        APP_ENVIRONMENT="test",
        AI_DEFAULT_PROVIDER="openai",
        AI_DEFAULT_MODEL="gpt-4.1-mini",
        OPENAI_API_KEY="synthetic-key-one",
        OPENAI_BASE_URL="https://openai.test/v1",
        AI_CREDENTIALS="{}",
        AI_PRICING="{}",
        AI_MODEL_PROFILES="{}",
        AI_LOG_FULL_PROMPTS="false",
        AI_LOG_FULL_RESPONSES="false",
    )
    yield apply
    get_settings.cache_clear()


def test_offline_default_ignores_live_model_and_reasoning_settings(configure):
    settings = configure(
        AI_DEFAULT_PROVIDER="fixture",
        AI_DEFAULT_MODEL="meta/muse-ember-1.1:free",
        WRITING_EVALUATION_REASONING_EFFORT="low",
    )
    op = resolve_operation(settings, "evaluate")
    assert op.model == "writing-fixture-1"
    assert op.reasoning_effort is None and bind(settings, op) is None


def test_kilo_anonymous_access_is_limited_to_the_free_model_and_gateway(configure):
    settings = configure(
        AI_DEFAULT_PROVIDER="custom",
        AI_DEFAULT_MODEL="meta/muse-ember-1.1:free",
        CUSTOM_BASE_URL="https://api.kilo.ai/api/gateway",
        WRITING_GENERATION_REASONING_EFFORT="low",
    )
    op = resolve_operation(settings, "generate")
    assert op.output_mode == "json_schema"
    assert not bind(settings, op)[1]
    assert transport.request_body(op, [], "generate", {})["reasoning_effort"] == "low"
    other = configure(CUSTOM_BASE_URL="https://other.example.org/v1")
    with pytest.raises(ConfigurationError, match="endpoint"):
        bind(other, op)
    with pytest.raises(ConfigurationError, match="credential"):
        bind(other, resolve_operation(other, "review"))


def test_retired_kilo_pin_requires_same_gateway_and_configured_successor(configure):
    settings = configure(
        AI_DEFAULT_PROVIDER="custom",
        AI_DEFAULT_MODEL="meta/muse-ember-1.1:free",
        CUSTOM_BASE_URL="https://api.kilo.ai/api/gateway",
        WRITING_EVALUATION_REASONING_EFFORT="low",
        WRITING_EVALUATION_MAX_COMPLETION_TOKENS=12000,
    )
    old = resolve_operation(settings, "evaluate")
    assert effective_operation(settings, "evaluate", old) == old
    settings = configure(
        AI_DEFAULT_MODEL="nvidia/nemotron-3.5-super-vl:free",
        WRITING_EVALUATION_REASONING_EFFORT="none",
        WRITING_EVALUATION_MAX_COMPLETION_TOKENS=6000,
    )
    recovered = effective_operation(settings, "evaluate", old)
    assert recovered.model == settings.ai_default_model
    assert recovered.max_completion_tokens == 12000
    assert not bind(settings, recovered)[1]
    body = transport.request_body(recovered, [], "evaluate", {})
    assert body["reasoning_effort"] == "none"
    assert body["response_format"]["type"] == "json_schema"
    other = configure(CUSTOM_BASE_URL="https://ai-gateway.kilo.ai/api/v1")
    assert effective_operation(other, "evaluate", old) == old
    with pytest.raises(ConfigurationError, match="endpoint"):
        bind(other, old)


@pytest.mark.parametrize("model", ["meta/muse-ember-1.1:free", "z-ai/glm-5.3:free"])
def test_openrouter_free_model_keeps_privacy_and_model_on_failover(configure, model):
    settings = configure(
        AI_DEFAULT_PROVIDER="openrouter",
        AI_DEFAULT_MODEL=model,
        WRITING_EVALUATION_REASONING_EFFORT="low",
    )
    op = resolve_operation(settings, "evaluate")
    body = transport.request_body(op, [], "evaluate", {})
    assert body["model"] == model
    assert body["provider"] == {
        "require_parameters": True,
        "allow_fallbacks": True,
        "data_collection": "deny",
    }
    with pytest.raises(ConfigurationError, match="explicit model"):
        resolve_operation(configure(AI_DEFAULT_MODEL="unknown/model:free"), "evaluate")


@pytest.mark.parametrize(
    ("name", "model", "overrides", "wire", "mode"),
    [
        (
            "openai",
            "gpt-4.1-mini",
            {"TEMPERATURE": 0.3, "FREQUENCY_PENALTY": 0},
            {
                "max_completion_tokens": 7200,
                "store": False,
                "temperature": 0.3,
                "frequency_penalty": 0,
            },
            "json_schema",
        ),
        (
            "openai",
            "gpt-5.2",
            {"THINKING": False, "TOP_P": 0.4},
            {"reasoning_effort": "none", "top_p": 0.4, "store": False},
            "json_schema",
        ),
        (
            "deepseek",
            "deepseek-v4-pro",
            {"REASONING_EFFORT": "high"},
            {"max_tokens": 7200, "reasoning_effort": "high"},
            "json_object",
        ),
        (
            "deepseek",
            "deepseek-flash",
            {"THINKING": True, "TOP_P": 0.96},
            {"thinking": {"type": "enabled"}, "top_p": 0.96},
            "json_object",
        ),
        (
            "qwen",
            "qwen3.5-plus",
            {"THINKING": False, "TOP_K": 10, "PRESENCE_PENALTY": -0.5},
            {
                "max_completion_tokens": 7200,
                "enable_thinking": False,
                "top_k": 10,
                "presence_penalty": -0.5,
            },
            "json_object",
        ),
        (
            "qwen",
            "qwen3.5-plus",
            {"THINKING": True, "THINKING_BUDGET": 3200},
            {"enable_thinking": True, "thinking_budget": 3200},
            "prompt_json",
        ),
        (
            "zai",
            "glm-5.3-flash",
            {"REASONING_EFFORT": "low"},
            {"max_tokens": 7200, "reasoning_effort": "low"},
            "json_object",
        ),
        (
            "moonshot",
            "kimi-k2.6",
            {"THINKING": False, "TEMPERATURE": 0.6},
            {"max_completion_tokens": 7200, "thinking": {"type": "disabled"}, "temperature": 0.6},
            "json_object",
        ),
        (
            "moonshot",
            "kimi-k3.1-pro",
            {"REASONING_EFFORT": "high"},
            {"max_completion_tokens": 7200, "reasoning_effort": "high"},
            "json_schema",
        ),
        (
            "openrouter",
            "openai/gpt-4.1-mini",
            {},
            {
                "max_tokens": 7200,
                "provider": {
                    "data_collection": "deny",
                    "require_parameters": True,
                    "allow_fallbacks": False,
                    "zdr": True,
                },
            },
            "json_schema",
        ),
        ("custom", "sandbox-model", {}, {"max_tokens": 7200}, "prompt_json"),
    ],
)
def test_adapter_serialization(configure, name, model, overrides, wire, mode):
    settings = configure(
        **{
            f"{name.upper()}_BASE_URL": "https://adapter.test/v1",
            "WRITING_EVALUATION_PROVIDER": name,
            "WRITING_EVALUATION_MODEL": model,
            "OPENROUTER_ZDR": "true",
            **{f"WRITING_EVALUATION_{key}": value for key, value in overrides.items()},
        }
    )
    config = resolve_operation(settings, "evaluate")
    payload = transport.request_body(config, [], "Writing_evaluate", {"type": "object"})
    assert config.output_mode == mode
    for key, value in wire.items():
        assert payload[key] == value
    if mode == "json_schema":
        assert payload["response_format"]["json_schema"]["strict"] is True
    elif mode == "json_object":
        assert payload["response_format"] == {"type": "json_object"}
    else:
        assert "response_format" not in payload
    if name != "openai":
        assert "store" not in payload


@pytest.mark.parametrize(
    ("provider", "model", "parameters", "explanation"),
    [
        ("openai", "gpt-4.1-mini", {"TOP_K": 20}, "top_k"),
        ("openai", "gpt-5-mini", {"TEMPERATURE": 0.1}, "temperature"),
        ("openai", "gpt-5.2", {"THINKING": False, "REASONING_EFFORT": "high"}, "reasoning"),
        ("deepseek", "deepseek-flash", {"TEMPERATURE": 0.1}, "temperature"),
        ("deepseek", "deepseek-flash", {"THINKING": False, "TOP_P": 0.95}, "top_p"),
        ("deepseek", "deepseek-v4-pro", {"PRESENCE_PENALTY": 1}, "presence_penalty"),
        ("deepseek", "deepseek-v4-pro", {"REASONING_EFFORT": "medium"}, "reasoning"),
        ("qwen", "qwen3.5-plus", {"OUTPUT_MODE": "json_object"}, "Structured output"),
        ("qwen", "qwen3.5-plus", {"TEMPERATURE": 2}, "temperature"),
        ("qwen", "qwen3.5-plus", {"THINKING": False, "THINKING_BUDGET": 100}, "Thinking budget"),
        ("zai", "glm-5.3-flash", {"THINKING": False}, "thinking mode"),
        ("moonshot", "kimi-k2.6", {"THINKING": False, "TEMPERATURE": 0.8}, "temperature"),
        ("openrouter", "openrouter/auto", {}, "explicit model"),
        ("custom", "model-one", {"OUTPUT_MODE": "json_schema"}, "Structured output"),
        ("openai", "gpt-4.1-mini", {"DEADLINE_SECONDS": 0}, "DEADLINE_SECONDS"),
        ("openai", "gpt-4.1-mini", {"MAX_ATTEMPTS": 4}, "MAX_ATTEMPTS"),
        ("openai", "gpt-4.1-mini", {"MAX_COMPLETION_TOKENS": 33000}, "model limit"),
    ],
)
def test_invalid_config_is_rejected_offline(configure, provider, model, parameters, explanation):
    settings = configure(
        **{
            f"{provider.upper()}_BASE_URL": "https://adapter.test/v1",
            "WRITING_EVALUATION_PROVIDER": provider,
            "WRITING_EVALUATION_MODEL": model,
            **{f"WRITING_EVALUATION_{key}": value for key, value in parameters.items()},
        }
    )
    with pytest.raises(ConfigurationError, match=explanation):
        resolve_operation(settings, "evaluate")


def test_independent_configuration_and_pinned_credential_rotation(configure):
    settings = configure(
        WRITING_V2_REVIEW_MODEL="gpt-4o-mini",
        WRITING_V2_SECOND_MODEL="gpt-4.1",
        WRITING_GENERATION_TEMPERATURE="",
        WRITING_GENERATION_MAX_COMPLETION_TOKENS=5100,
        WRITING_EVALUATION_PROVIDER="deepseek",
        DEEPSEEK_BASE_URL="https://deepseek.test",
        DEEPSEEK_MODEL="deepseek-v4-pro",
        WRITING_EVALUATION_CREDENTIAL_ALIAS="ratings",
        WRITING_EVALUATION_DEADLINE_SECONDS=65,
        WRITING_EVALUATION_TIMEOUT_SECONDS=44,
        WRITING_EVALUATION_MAX_ATTEMPTS=1,
        WRITING_FEEDBACK_MODEL="gpt-4.1-nano",
        AI_CREDENTIALS='{"ratings":{"provider":"deepseek","key":"synthetic-key-ratings"}}',
    )
    skill = bundle()
    snapshot = ai.snapshot(skill)
    assert resolve(snapshot) is skill
    ops = snapshot["operations"]
    assert len(ops) == 7
    assert ops["generate"]["temperature"] is None
    assert ops["generate"]["max_completion_tokens"] == 5100
    assert ops["review"]["model"] == "gpt-4o-mini"
    assert ops["refine"]["model"] == "gpt-4.1-mini"
    assert ops["evaluate"]["model"] == "deepseek-v4-pro"
    assert ops["evaluate"]["deadline_seconds"] == 65
    assert ops["evaluate"]["timeout_seconds"] == 44
    assert ops["evaluate"]["max_attempts"] == 1
    assert ops["independent_evaluation"]["model"] == "gpt-4.1"
    assert ops["adjudicate"]["model"] == "gpt-4.1-mini"
    assert ops["feedback"]["model"] == "gpt-4.1-nano"
    assert "synthetic-key" not in json.dumps(snapshot)
    pinned = Operation.model_validate(ops["evaluate"])
    assert bind(settings, pinned)[1].get_secret_value() == "synthetic-key-ratings"
    settings = configure(
        WRITING_EVALUATION_MODEL="deepseek-flash",
        AI_CREDENTIALS='{"ratings":{"provider":"deepseek","key":"synthetic-key-rotated"}}',
    )
    assert ai.snapshot(skill)["operations"]["evaluate"]["model"] == "deepseek-flash"
    assert resolve(snapshot) is skill
    assert bind(settings, pinned)[1].get_secret_value() == "synthetic-key-rotated"
    with pytest.raises(ConfigurationError, match="endpoint unavailable"):
        bind(configure(DEEPSEEK_BASE_URL="https://different.test"), pinned)
    bad = deepcopy(snapshot)
    bad["operations"]["evaluate"]["adapter_version"] = 37
    with pytest.raises(SkillError, match="Unavailable pinned"):
        resolve(bad)


def test_declared_custom_profile_and_price(configure):
    settings = configure(
        WRITING_FEEDBACK_PROVIDER="custom",
        CUSTOM_MODEL="local-writing",
        CUSTOM_BASE_URL="http://127.0.0.1:8800/v1",
        CUSTOM_MAX_TOKENS_FIELD="max_completion_tokens",
        CUSTOM_API_KEY="synthetic-local",
        WRITING_FEEDBACK_TEMPERATURE=0.2,
        WRITING_FEEDBACK_OUTPUT_MODE="json_object",
        AI_MODEL_PROFILES='{"custom/local-writing":{"temperature":[0,1],'
        '"output_modes":["json_object","prompt_json"]}}',
        AI_PRICING='{"custom/local-writing":{"input":2,"cached_input":1,"output":6}}',
    )
    config = resolve_operation(settings, "feedback")
    assert bind(settings, config) is not None
    payload = transport.request_body(config, [], "Writing_feedback", {})
    assert payload["max_completion_tokens"] == 7200 and payload["temperature"] == 0.2
    usage = transport.normalize_usage(
        {
            "prompt_tokens": 100,
            "completion_tokens": 30,
            "prompt_cache_hit_tokens": 20,
            "reasoning_tokens": 10,
        },
        "custom",
        config.price,
    )
    assert usage["estimated_cost"] == pytest.approx((80 * 2 + 20 + 30 * 6) / 1e6)
    assert usage["total_tokens"] == 130 and usage["non_reasoning_output_tokens"] == 20
    assert usage["provider_reported_cost"] is None


def test_usage_and_error_normalization(configure):
    config = resolve_operation(configure(), "evaluate")
    data = {
        "model": config.model,
        "usage": {
            "prompt_tokens": 500,
            "completion_tokens": 100,
            "cost": 0.001,
            "prompt_tokens_details": {"cached_tokens": 100, "cache_write_tokens": 20},
            "completion_tokens_details": {"reasoning_tokens": 40},
        },
        "choices": [{"finish_reason": "length", "message": {"content": ""}}],
    }
    reply = transport.parsed_reply(200, json.dumps(data).encode(), config, 2)
    assert reply.error == "truncated"
    assert reply.usage["uncached_input_tokens"] == 400
    assert reply.usage["cache_write_tokens"] == 20
    assert reply.usage["reasoning_tokens"] == 40
    assert reply.usage["non_reasoning_output_tokens"] == 60
    assert reply.usage["provider_reported_cost"] == 0.001
    assert reply.usage["estimated_cost"] is None
    quota = b'{"error":{"code":"pre_consume_token_quota_failed"}}'
    assert transport.parsed_reply(403, quota, config, 2).error == "quota_exhausted"
    for status, error in (
        (401, "invalid_credentials"),
        (404, "unsupported_model"),
        (429, "rate_limit"),
        (400, "unsupported_parameter"),
        (503, "provider_error"),
        (504, "timeout"),
    ):
        assert transport.parsed_reply(status, b"{}", config, 2).error == error
    data["choices"][0]["message"]["refusal"] = "filtered"
    assert transport.parsed_reply(200, json.dumps(data).encode(), config, 2).error == "refusal"


@pytest.mark.parametrize("mode", ["json_schema", "json_object"])
def test_full_contract_rejects_strict_subset_violation_and_records_failure(
    monkeypatch,
    configure,
    caplog,
    mode,
    tmp_path,
):
    configure(DIAGNOSTIC_LLM_LOG="full", DIAGNOSTIC_LLM_LOG_DIR=tmp_path)
    configure(WRITING_GENERATION_OUTPUT_MODE=mode, WRITING_GENERATION_MAX_ATTEMPTS=2)
    skill = bundle()
    snapshot = ai.snapshot(skill)
    projection = skill.project("generate", "en", key="A1", family="functional_message")
    task = yaml.safe_load((ROOT / "fixtures/tasks.yaml").read_text())["examples"]["a1-en"]["task"]
    invalid = deepcopy(task)
    invalid["public"]["title"] = ""
    responses = iter((invalid, task))
    messages = []

    async def exchange(url, key, payload, timeout, deadline):
        messages.append(payload["messages"])
        assert key.get_secret_value() == "synthetic-key-one"
        if mode == "json_schema":
            title = payload["response_format"]["json_schema"]["schema"]["properties"]["public"]
            assert "minLength" not in json.dumps(title)
        else:
            assert "minLength" in payload["messages"][0]["content"]
        return 200, json.dumps(
            {
                "model": payload["model"],
                "usage": {"prompt_tokens": 5, "completion_tokens": 3},
                "choices": [
                    {"finish_reason": "stop", "message": {"content": json.dumps(next(responses))}}
                ],
            }
        ).encode()

    monkeypatch.setattr(transport, "exchange", exchange)
    result = ai.run(
        skill, snapshot, "generate", projection, {"topic": "privacy_marker"}, lambda _: None
    )
    assert result.value == task
    assert messages[0][0] == messages[1][0]
    assert "title/minLength" in messages[1][-1]["content"]
    assert "validation_rule" not in result.provenance
    assert [a["validation_outcome"] for a in result.provenance["attempts"]] == [
        "schema_failure",
        "accepted",
    ]
    assert result.provenance["usage"]["total_tokens"] == 16
    assert result.provenance["output_mode"] == mode
    assert "privacy_marker" not in caplog.text
    assert "synthetic-key-one" not in json.dumps(result.provenance)
    raw_log = (tmp_path / "writing/calls.jsonl").read_text()
    assert "synthetic-key-one" not in raw_log and "privacy_marker" in raw_log
    assert "privacy_marker" not in (tmp_path / "errors.jsonl").read_text()
    events = [json.loads(line) for line in raw_log.splitlines()]
    assert [e["failed"] for e in events if e["event"] == "validation"] == [True, False]
    assert [e["payload"]["messages"] for e in events if e["event"] == "request"] == messages


def test_rate_limit_respects_retry_after_without_exceeding_budget(monkeypatch, configure):
    configure(WRITING_GENERATION_MAX_ATTEMPTS=2, WRITING_GENERATION_DEADLINE_SECONDS=30)
    skill = bundle()
    snapshot = ai.snapshot(skill)
    project = skill.project("generate", "en", key="A1", family="functional_message")
    delays = []
    monkeypatch.setattr(ai, "sleep", delays.append)
    replies = iter(
        [
            transport.Reply(None, None, {}, "rate_limit", 0, 7),
            transport.Reply(None, None, {}, "rate_limit", 0, 60),
        ]
    )
    monkeypatch.setattr(transport, "complete", lambda *args, **kwargs: next(replies))
    with pytest.raises(transport.ProviderError, match="rate_limit"):
        ai.run(skill, snapshot, "generate", project, {}, lambda _: None)
    assert delays == [7]
    assert transport.retry_seconds("7") == 7
    assert transport.retry_seconds("invalid") is None


def test_exchange_total_deadline_cancels_stream(monkeypatch):
    class Response(httpx.AsyncByteStream):
        async def __aiter__(self):
            yield b"{"
            await asyncio.sleep(0.2)
            yield b"}"

    def handler(request):
        assert request.url == httpx.URL("https://adapter.test/chat/completions")
        assert request.headers["Authorization"] == "Bearer synthetic-key-stream"
        return httpx.Response(200, stream=Response())

    client = httpx.AsyncClient
    monkeypatch.setattr(
        httpx,
        "AsyncClient",
        lambda **options: client(**options, transport=httpx.MockTransport(handler)),
    )
    from pydantic import SecretStr

    with pytest.raises(TimeoutError):
        asyncio.run(
            transport.exchange(
                "https://adapter.test", SecretStr("synthetic-key-stream"), {}, 1, 0.05
            )
        )


def test_opt_in_payload_logs_redact_credentials(monkeypatch, configure, caplog):
    settings = configure(AI_LOG_FULL_PROMPTS="true", AI_LOG_FULL_RESPONSES="true")
    operation = resolve_operation(settings, "evaluate")

    async def exchange(url, key, payload, timeout, deadline):
        return 200, json.dumps(
            {
                "model": payload["model"],
                "choices": [
                    {
                        "finish_reason": "stop",
                        "message": {"content": json.dumps({"echo": "synthetic-key-one"})},
                    }
                ],
            }
        ).encode()

    monkeypatch.setattr(transport, "exchange", exchange)
    reply = transport.complete(
        settings,
        operation,
        bind(settings, operation),
        [{"role": "user", "content": "synthetic-key-one"}],
        "Writing_evaluate",
        {},
        deadline=1,
    )
    assert reply.error is None
    assert "synthetic-key-one" not in caplog.text
    assert caplog.text.count("[redacted]") == 2


def test_transport_rejects_duplicate_keys_and_network_failure(monkeypatch, configure):
    settings = configure()
    operation = resolve_operation(settings, "evaluate")
    envelope = {
        "model": operation.model,
        "usage": {"total_tokens": 15},
        "choices": [{"finish_reason": "stop", "message": {"content": '{"a":1,"a":2}'}}],
    }
    reply = transport.parsed_reply(200, json.dumps(envelope).encode(), operation, 1)
    assert reply.error == "invalid_json" and reply.usage["total_tokens"] == 15

    async def drop(*args):
        raise httpx.ConnectError("synthetic transport detail")

    monkeypatch.setattr(transport, "exchange", drop)
    failed = transport.complete(
        settings,
        operation,
        bind(settings, operation),
        [],
        "Writing_evaluate",
        {},
        deadline=1,
    )
    assert failed.error == "network" and failed.usage["total_tokens"] is None
    assert "synthetic transport detail" not in str(failed)
