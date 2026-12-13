"""A single bounded HTTP request with redacted metadata and no transport retries."""

import asyncio
import json
import logging
from time import monotonic
from typing import Any

import httpx

from app.assessment.text_ai.adapters import ADAPTERS
from app.assessment.text_ai.configuration import (
    MODEL_ID,
    ProviderError,
    RequestConfig,
    redact_model,
)
from app.assessment.text_ai.usage import as_object, normalize

LOG = logging.getLogger(__name__)
MAX_RESPONSE_BYTES = 2 * 1024 * 1024


def _elapsed(start):
    return round((monotonic() - start) * 1000)


def _error_code(status, error):
    code = error.get("code")
    if status in (401, 403) or code in ("invalid_api_key", "authentication_error", 1002, 1004):
        return "invalid_credentials"
    if status == 429 or code in ("rate_limit_exceeded", 1302, 1305):
        return "rate_limit"
    if status in (408, 504):
        return "timeout"
    if status == 413:
        return "oversize"
    if code in ("model_not_found", "invalid_model", "unsupported_model", 1211):
        return "unsupported_model"
    if code in ("unsupported_parameter", "unsupported_value", "context_length_exceeded", 1210):
        return "unsupported_parameters"
    if status in (400, 402, 404, 422):
        return "configuration"
    return "provider_error"


def _decode(raw):
    def invalid_constant(_):
        raise ValueError("Non-JSON constant")

    try:
        return json.loads(raw, parse_constant=invalid_constant)
    except (ValueError, RecursionError, UnicodeError):
        raise ProviderError("invalid_json") from None


async def _exchange(config, body, metadata, max_bytes, deadline):
    timeout = httpx.Timeout(config.timeout_seconds, connect=min(5, config.timeout_seconds))
    headers = {"Accept": "application/json"}
    if config.credential:
        headers["Authorization"] = "Bearer " + config.credential.get_secret_value()
    started = monotonic()
    try:
        async with asyncio.timeout(deadline - monotonic()):
            async with httpx.AsyncClient(timeout=timeout, follow_redirects=False) as client:
                if monotonic() >= deadline:
                    raise ProviderError("timeout")
                metadata["request_attempted"] = True
                async with client.stream(
                    "POST", config.endpoint, headers=headers, json=body
                ) as res:
                    metadata["request_latency_ms"] = _elapsed(started)
                    metadata["http_status"] = res.status_code
                    raw = bytearray()
                    async for chunk in res.aiter_bytes():
                        if len(raw) + len(chunk) > max_bytes:
                            if not res.is_success:
                                raise ProviderError(_error_code(res.status_code, {}))
                            raise ProviderError("oversize")
                        raw.extend(chunk)
                    return res.status_code, raw
    except (TimeoutError, httpx.TimeoutException):
        raise ProviderError("timeout") from None
    except (httpx.InvalidURL, httpx.UnsupportedProtocol, httpx.LocalProtocolError):
        raise ProviderError("configuration") from None
    except httpx.HTTPError:
        raise ProviderError("connection") from None


def _response(config, raw, status, metadata, name, *, reading_metadata=False):
    try:
        data = _decode(raw)
    except ProviderError:
        if status != 200:
            raise ProviderError(_error_code(status, {})) from None
        raise
    if not isinstance(data, dict):
        raise ProviderError(_error_code(status, {}) if status != 200 else "invalid_output")
    if reading_metadata:
        upstream = data.get("provider")
        if isinstance(upstream, str) and valid_model_id(upstream.replace(" ", "-")):
            metadata["upstream_provider"] = redact_model(config.settings, upstream)
    usage = normalize(
        data.get("usage"),
        usage_fields=config.capability.usage_fields,
        pricing=config.pricing,
    )
    metadata["usage"] = usage
    if status != 200 or data.get("error"):
        raise ProviderError(_error_code(status, as_object(data.get("error")) or data))
    actual_model = data.get("model")
    if not valid_model_id(actual_model):
        raise ProviderError("invalid_output")
    metadata["actual_model"] = redact_model(config.settings, actual_model)
    try:
        choice = data["choices"][0]
        message = choice["message"]
        reason = choice["finish_reason"]
        if (
            reading_metadata
            and isinstance(reason, str)
            and reason
            in {
                "stop",
                "length",
                "tool_calls",
                "content_filter",
                "sensitive",
                "refusal",
                "error",
                "network_error",
                "insufficient_system_resource",
                "aborted",
            }
        ):
            metadata["finish_reason"] = reason
        if message.get("refusal") or reason in ("content_filter", "sensitive", "refusal"):
            raise ProviderError("model_refusal")
        if reason == "length":
            raise ProviderError("truncated")
        if reason in ("error", "network_error", "insufficient_system_resource", "aborted"):
            raise ProviderError("provider_error")
        if config.output_mode == "function" and reason in ("tool_calls", "stop"):
            (call,) = message["tool_calls"]
            function = call["function"]
            if function["name"] != name or call.get("type") != "function":
                raise ProviderError("invalid_output")
            content = function["arguments"]
        elif reason == "stop" and config.output_mode != "function":
            if message.get("tool_calls"):
                raise ProviderError("invalid_output")
            content = message["content"]
        else:
            raise ProviderError("invalid_output")
    except (AttributeError, IndexError, KeyError, TypeError, ValueError):
        raise ProviderError("invalid_output") from None
    if not isinstance(content, str):
        raise ProviderError("invalid_output")
    value = _decode(content)
    if reading_metadata:
        metadata["response_json_decoded"] = True
    if not isinstance(value, dict):
        raise ProviderError("invalid_output")
    return value, metadata["actual_model"], usage


def valid_model_id(value):
    return isinstance(value, str) and MODEL_ID.fullmatch(value) is not None


def complete(
    schema,
    operation,
    context,
    system,
    config: RequestConfig,
    metadata,
    *,
    strict_schema=None,
    adapt_schema=None,
    max_bytes=MAX_RESPONSE_BYTES,
    reading_metadata=False,
):
    started = monotonic()
    metadata.update(config.metadata(), request_attempted=False)
    outcome = "returned"
    try:
        full_schema = schema.model_json_schema()
        messages = [
            {"role": "system", "content": system},
            {
                "role": "user",
                "content": json.dumps(
                    {"operation": operation, **context},
                    ensure_ascii=False,
                    separators=(",", ":"),
                ),
            },
        ]
        needs_strict = config.output_mode == "strict_json_schema" or (
            config.output_mode == "function" and config.capability.function_strict
        )
        if needs_strict and adapt_schema is not None and strict_schema is None:
            strict_schema = adapt_schema(full_schema)
        body = ADAPTERS[config.provider].body(
            config,
            messages,
            schema.__name__,
            full_schema,
            strict_schema or full_schema,
        )
        if reading_metadata:
            metadata["wire_reasoning"] = {
                key: body[key]
                for key in (
                    "reasoning",
                    "reasoning_effort",
                    "thinking",
                    "thinking_budget",
                    "enable_thinking",
                )
                if key in body
            }
        deadline = started + config.deadline_seconds
        if monotonic() >= deadline:
            raise ProviderError("timeout")
        status, raw = asyncio.run(_exchange(config, body, metadata, max_bytes, deadline))
        result = _response(
            config, raw, status, metadata, schema.__name__, reading_metadata=reading_metadata
        )
        if monotonic() >= deadline:
            raise ProviderError("timeout")
        return result
    except ProviderError as exc:
        outcome = exc.code
        raise
    finally:
        metadata["time_to_complete_ms"] = _elapsed(started)
        settings = config.settings
        report: dict[str, Any] = {}
        if settings.ai_log_request_metadata:
            report.update(config.metadata(), operation=operation, outcome=outcome)
            report.update(
                {
                    name: metadata[name]
                    for name in (
                        "actual_model",
                        "http_status",
                        "request_latency_ms",
                        "time_to_complete_ms",
                    )
                    if name in metadata
                }
            )
        if settings.ai_log_usage or settings.ai_log_cost:
            report.update(
                {
                    key: value
                    for key, value in metadata.get("usage", {}).items()
                    if (settings.ai_log_cost if "cost" in key else settings.ai_log_usage)
                }
            )
        if report:
            LOG.info("Text AI request %s", report)
