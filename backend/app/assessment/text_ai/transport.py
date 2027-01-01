"""A single bounded HTTP request with redacted metadata and no transport retries."""

import asyncio
import json
import logging
import re
from contextlib import nullcontext
from time import monotonic
from typing import Any

import httpx

from app.assessment import llm_log
from app.assessment.text_ai.adapters import ADAPTERS
from app.assessment.text_ai.configuration import (
    ProviderError,
    RequestConfig,
    redact_model,
    valid_model_id,
)
from app.assessment.text_ai.usage import as_object, normalize
from app.footprints import footprint, traced

LOG = logging.getLogger(__name__)
MAX_RESPONSE_BYTES = 2 * 1024 * 1024


def _elapsed(start):
    return round((monotonic() - start) * 1000)


def _request_incompatibility(config, status, error):
    """Only explicit request-format rejections qualify for a second dispatch."""
    message = str(error.get("message") or "").lower()
    param = error.get("param")
    if (
        config.adapter == "openrouter" and status == 404
        and message.startswith("no endpoints found that can handle the requested parameters")
    ):
        return "routing_parameters"
    if status not in (400, 422):
        return None
    if (
        error.get("code") not in ("unsupported_parameter", "unsupported_value", 1210)
        and not any(word in message for word in ("unsupported", "not supported", "unrecognized"))
    ):
        return None
    if isinstance(param, str):
        root = param.split(".", 1)[0]
        if root in {
            "response_format", "reasoning", "reasoning_effort", "thinking", "thinking_budget",
            "enable_thinking", "temperature",
        }:
            return root
    return None


def _error_code(status, error):
    code = error.get("code")
    if status == 402:
        return "payment_required"
    if code in ("context_length_exceeded", "context_window_exceeded"):
        return "context_window_exhausted"
    if status == 429 and code == "PROMOTION_MODEL_LIMIT_REACHED":
        return "promotion_quota_exhausted"
    if code == "FreeUsageLimitError":
        return "quota_exhausted"
    if code in (
        "pre_consume_token_quota_failed",
        "insufficient_user_quota",
        "insufficient_quota",
        "insufficient_balance",
        "billing_hard_limit_reached",
    ):
        return "quota_exhausted"
    message = str(error.get("message") or "").lower()
    if "insufficient balance" in message or "insufficient quota" in message:
        return "quota_exhausted"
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
    if (
        code in ("unsupported_parameter", "unsupported_value", 1210)
        or (status in (400, 422) and isinstance(error.get("param"), str) and error["param"])
    ):
        return "unsupported_parameters"
    if status in (400, 402, 404, 422):
        return "configuration"
    return "provider_error"


def _decode(raw, *, unique_keys=False, duplicate_code="invalid_json", detect_truncation=False):
    def invalid_constant(_):
        raise ValueError("Non-JSON constant")

    def unique_object(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ProviderError(duplicate_code)
        return result

    try:
        return json.loads(
            raw, parse_constant=invalid_constant,
            object_pairs_hook=unique_object if unique_keys else None,
        )
    except json.JSONDecodeError as exc:
        incomplete = (
            detect_truncation and isinstance(raw, str) and raw.lstrip().startswith("{")
            and (exc.pos >= len(raw.rstrip()) or exc.msg.startswith("Unterminated string"))
        )
        raise ProviderError("truncated_json" if incomplete else "invalid_json") from None
    except (ValueError, RecursionError, UnicodeError):
        raise ProviderError("invalid_json") from None


def _chat_events(raw, max_bytes):
    """Reassemble one Kilo chat completion, requiring an explicit stream terminator."""
    data: dict[str, Any] = {}
    parts = []
    annotations = []
    reason = None
    reasoning_present = False
    for line in raw.splitlines():
        if not line or line.startswith(b":"):
            continue
        if not line.startswith(b"data:"):
            raise ProviderError("invalid_response")
        payload = line[5:].strip()
        if payload == b"[DONE]":
            break
        event = _decode(payload)
        if not isinstance(event, dict):
            raise ProviderError("invalid_response")
        if event.get("error"):
            error = as_object(event["error"]) or {}
            raise ProviderError(_error_code(error.get("code"), error))
        for field in ("model", "provider", "usage"):
            if event.get(field) is not None:
                data[field] = event[field]
        choices = event.get("choices", [])
        if not isinstance(choices, list):
            raise ProviderError("invalid_response")
        for choice in choices:
            if not isinstance(choice, dict) or choice.get("index", 0) != 0:
                raise ProviderError("invalid_response")
            delta = choice.get("delta", {})
            if not isinstance(delta, dict) or delta.get("tool_calls"):
                raise ProviderError("invalid_output")
            reasoning_present |= any(
                bool(delta.get(field)) for field in ("reasoning", "reasoning_content")
            )
            if isinstance(delta.get("annotations"), list):
                annotations.extend(delta["annotations"])
            if delta.get("refusal"):
                raise ProviderError("model_refusal")
            if delta.get("content") is not None:
                if not isinstance(delta["content"], str) or (reason and delta["content"]):
                    raise ProviderError("invalid_output")
                parts.append(delta["content"])
            if choice.get("finish_reason"):
                reason = choice["finish_reason"]
    else:
        raise ProviderError("connection")
    data["choices"] = [{"message": {"content": "".join(parts)}, "finish_reason": reason}]
    if reasoning_present:
        data["choices"][0]["message"]["reasoning_present"] = True
    if annotations:
        data["choices"][0]["message"]["annotations"] = annotations
    result = json.dumps(data, ensure_ascii=False).encode()
    if len(result) > max_bytes:
        raise ProviderError("oversize")
    return result


async def _exchange(config, body, metadata, max_bytes, deadline, *, session=None):
    timeout = httpx.Timeout(config.timeout_seconds, connect=min(5, config.timeout_seconds))
    headers = {"Accept": "text/event-stream" if body.get("stream") else "application/json"}
    if config.credential:
        headers["Authorization"] = "Bearer " + config.credential.get_secret_value()
    started = monotonic()
    raw: bytearray | None = None
    body_complete = False
    try:
        async with asyncio.timeout(deadline - monotonic()):
            connection = (
                nullcontext(session) if session is not None
                else httpx.AsyncClient(timeout=timeout, follow_redirects=False)
            )
            async with connection as client:
                if monotonic() >= deadline:
                    raise ProviderError("timeout")
                metadata["request_attempted"] = True
                metadata["http_attempts"] = 1
                if on_dispatch := metadata.get("_on_dispatch"):
                    on_dispatch(metadata)
                async with client.stream(
                    "POST", config.endpoint, headers=headers, json=body, timeout=timeout
                ) as res:
                    metadata["request_latency_ms"] = _elapsed(started)
                    metadata["http_status"] = res.status_code
                    if res.status_code in (429, 503) and (delay := res.headers.get("retry-after")):
                        metadata["retry_after"] = delay.strip()[:64]
                    if on_headers := metadata.get("_on_headers"):
                        on_headers(metadata)
                    raw = bytearray()
                    llm_log.receiving(res.status_code, raw)
                    if body.get("stream") and res.headers.get("content-type", "").startswith(
                        "text/event-stream"
                    ):
                        # Token frames carry much more metadata than the decoded answer.
                        max_bytes *= 8
                    async for chunk in res.aiter_bytes():
                        if len(raw) + len(chunk) > max_bytes:
                            raw.extend(chunk[:max_bytes - len(raw)])
                            if not res.is_success:
                                raise ProviderError(_error_code(res.status_code, {}))
                            raise ProviderError("oversize")
                        raw.extend(chunk)
                    body_complete = True
                    return res.status_code, raw
    except (TimeoutError, httpx.TimeoutException):
        raise ProviderError("timeout") from None
    except (httpx.InvalidURL, httpx.UnsupportedProtocol, httpx.LocalProtocolError):
        raise ProviderError("configuration") from None
    except httpx.HTTPError as exc:
        # httpcore wraps socket errors under the HTTPX transport error.
        from socket import gaierror

        cause: BaseException | None = exc
        while cause is not None:
            if isinstance(cause, gaierror):
                raise ProviderError("dns_failure") from None
            cause = cause.__cause__
        raise ProviderError("connection") from None
    finally:
        if raw is not None and "_on_body" in metadata:
            metadata.update(response_bytes=len(raw), response_body_complete=body_complete)
        if raw is not None and (raw or body_complete) and (capture := metadata.get("_on_body")):
            capture(raw, status=metadata["http_status"], complete=body_complete)
            metadata["_body_persisted"] = True
        if metadata["request_attempted"]:
            metadata.setdefault("request_latency_ms", _elapsed(started))


@traced
def _response(config, raw, status, metadata, name, *, reading_metadata=False):
    capture = metadata.get("_on_content")
    try:
        data = _decode(raw)
    except ProviderError:
        if status != 200:
            raise ProviderError(_error_code(status, {})) from None
        if capture is not None:
            capture(bytes(raw).decode("utf-8", "replace"))
        raise ProviderError("invalid_response") from None
    if reading_metadata and status != 200 and isinstance(data, list) and len(data) == 1:
        data = data[0]
    if not isinstance(data, dict):
        raise ProviderError(_error_code(status, {}) if status != 200 else "invalid_response")
    if reading_metadata:
        upstream = data.get("provider")
        if isinstance(upstream, str) and valid_model_id(upstream.replace(" ", "-")):
            metadata["upstream_provider"] = redact_model(config.settings, upstream)
    usage = normalize(
        data.get("usage"),
        usage_fields=config.capability.usage_fields,
        pricing=config.pricing,
    )
    if reading_metadata:
        usage_details = as_object(data.get("usage"))
        completion_details = as_object(usage_details.get("completion_tokens_details"))
        reported_total = usage_details.get("total_tokens")
        if type(reported_total) is int and 0 <= reported_total <= 2**53 - 1:
            usage["reported_total_tokens"] = reported_total
        if "reasoning" not in config.capability.usage_fields:
            usage.pop("non_reasoning_output_tokens", None)
        content_tokens = completion_details.get("content_tokens")
        if type(content_tokens) is int and 0 <= content_tokens <= 2**53 - 1:
            usage["content_tokens"] = content_tokens
    metadata["usage"] = usage
    if status != 200 or data.get("error"):
        error = as_object(data.get("error")) or data
        code = _error_code(status, error)
        # OpenRouter wraps upstream 429s. Never retry a shared account/quota
        # limit on another model, or retain provider-supplied error text.
        if status == 429 and config.provider == "openrouter":
            details = as_object(error.get("metadata")) or {}
            if "temporarily rate-limited upstream" in str(details.get("raw", "")):
                metadata["upstream_throttle"] = True
            if reading_metadata and "retry_after" not in metadata:
                delay = details.get("retry_after_seconds")
                if type(delay) in (float, int) and 0 < delay <= 2**31 - 1:
                    metadata["retry_after"] = delay
        if reading_metadata and config.adapter == "kilo" and status in (404, 503):
            if error.get("error_type") == "unavailable_model":
                code = "provider_error"
        if reading_metadata and code in {"configuration", "unsupported_parameters"}:
            effort_rejected = status == 400 and bool(re.match(
                r"^thinking level [a-z]+ is not supported for this model\b",
                str(error.get("message", "")).lower(),
            ))
            issue = "reasoning_effort" if effort_rejected else _request_incompatibility(
                config, status, error,
            )
            if issue:
                metadata["compatibility_issue"] = issue
                code = {
                    "routing_parameters": "routing_parameters_unsupported",
                    "response_format": "response_format_unsupported",
                }.get(issue, "unsupported_parameters")
        param = error.get("param")
        if reading_metadata and metadata.get("compatibility_issue") == "reasoning_effort":
            param = param or "reasoning_effort"
        safe_param = (
            param if code == "unsupported_parameters"
            and isinstance(param, str)
            and re.fullmatch(r"[a-zA-Z_][a-zA-Z0-9_.-]{0,79}", param)
            and redact_model(config.settings, param) == param
            else None
        )
        raise ProviderError(code, safe_param)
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
                "context_length_exceeded",
                "context_window_exceeded",
                "aborted",
            }
        ):
            metadata["finish_reason"] = reason
        if message.get("refusal") or reason in ("content_filter", "sensitive", "refusal"):
            raise ProviderError("model_refusal")
        content = message.get("content")
        if config.output_mode == "function" and message.get("tool_calls"):
            calls = message["tool_calls"]
            if isinstance(calls, list) and calls:
                content = as_object(as_object(calls[0]).get("function")).get("arguments")
        if capture is not None and content is not None:
            capture(content)
        reasoning = bool(usage.get("reasoning_tokens")) or any(
            bool(message.get(field))
            for field in ("reasoning", "reasoning_content", "reasoning_present")
        )
        if reading_metadata:
            metadata["response_content_present"] = bool(
                isinstance(content, str) and content.strip()
            )
            if isinstance(content, str):
                metadata["output_bytes"] = len(content.encode("utf-8", errors="replace"))
        if (
            reading_metadata and reasoning
            and metadata.get("reasoning_control") == "disable_requested"
        ):
            metadata["reasoning_control"] = "reasoning_observed_despite_disable"
        if reason in ("context_length_exceeded", "context_window_exceeded"):
            raise ProviderError("context_window_exhausted")
        if reason == "length":
            if not reading_metadata:
                raise ProviderError("truncated")
            if isinstance(content, str) and content.strip():
                try:
                    _decode(content)
                except ProviderError:
                    raise ProviderError("truncated_json") from None
                raise ProviderError("content_truncated")
            raise ProviderError("reasoning_only_truncated" if reasoning else "truncated")
        if reading_metadata and reason == "stop" and not message.get("tool_calls") and (
            content is None or isinstance(content, str) and not content.strip()
        ):
            raise ProviderError("empty_response")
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
    if config.web_search:
        metadata["citations"] = [
            item["url_citation"]["url"] for item in (message.get("annotations") or [])
            if isinstance(item, dict) and item.get("type") == "url_citation"
            and isinstance(item.get("url_citation"), dict)
            and isinstance(item["url_citation"].get("url"), str)
        ]
    value = _decode(
        content, unique_keys=reading_metadata, detect_truncation=reading_metadata,
        duplicate_code=(
            "duplicate_json_member" if reading_metadata and metadata.get("operation") == "review"
            else "invalid_json"
        ),
    )
    if reading_metadata:
        metadata["response_json_decoded"] = True
    if not isinstance(value, dict):
        raise ProviderError("invalid_output")
    return value, metadata["actual_model"], usage


@traced
def complete(*args, **kwargs):
    return asyncio.run(complete_async(*args, **kwargs))


async def complete_async(
    schema,
    operation,
    context,
    system,
    config: RequestConfig,
    metadata,
    *,
    strict_schema=None,
    adapt_schema=None,
    adapt_wire_schema=False,
    max_bytes=MAX_RESPONSE_BYTES,
    reading_metadata=False,
    exchange=None,
):
    started = monotonic()
    metadata.update(config.metadata(), request_attempted=False, http_attempts=0)
    if reading_metadata:
        metadata["operation"] = operation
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
        prompt_modes = ("json_object", "prompt_json")
        if (
            adapt_wire_schema or needs_strict or (
                reading_metadata and config.output_mode in prompt_modes
            )
        ) and adapt_schema is not None and strict_schema is None:
            strict_schema = adapt_schema(full_schema)
        prompt_schema = (
            strict_schema
            if strict_schema and (
                adapt_wire_schema or reading_metadata and config.output_mode in prompt_modes
            )
            else full_schema
        )
        body = ADAPTERS[config.adapter].body(
            config,
            messages,
            schema.__name__,
            prompt_schema,
            strict_schema or full_schema,
        )
        # Long free-route calls otherwise disconnect before the first response byte.
        if (
            reading_metadata
            and config.adapter == "kilo"
            and config.output_mode == "strict_json_schema"
        ):
            body.update(stream=True, stream_options={"include_usage": True})
        effort = config.reasoning_effort
        if reading_metadata and (effort is None or redact_model(config.settings, effort) == effort):
            metadata["wire_reasoning"] = {
                key: body[key]
                for key in (
                    "reasoning",
                    "reasoning_effort",
                    "thinking",
                    "thinking_budget",
                    "enable_thinking",
                )
                if key in body and key not in config.extra_parameters
            }
        if reading_metadata:
            metadata["request_bytes"] = len(json.dumps(
                body, ensure_ascii=False, separators=(",", ":"), default=str,
            ).encode("utf-8"))
            if config.adapter == "kilo" and config.model == "kilo-auto/free":
                metadata["routed_reasoning_control"] = "unverified"
            wire = metadata.get("wire_reasoning", {})
            if config.thinking is False or config.reasoning_effort == "none":
                metadata["reasoning_control"] = (
                    "disable_requested" if wire else "disable_unsupported"
                )
        deadline = started + config.deadline_seconds
        if monotonic() >= deadline:
            raise ProviderError("timeout")
        footprint("text_ai.transport.exchange")
        with llm_log.exchange(operation, config.provider, body, config.credential,
                              config.timeout_seconds, config.deadline_seconds) as log:
            try:
                status, raw = await (exchange or _exchange)(
                    config, body, metadata, max_bytes, deadline
                )
                if reading_metadata:
                    metadata.update(response_bytes=len(raw), response_body_complete=True)
                if not metadata.get("_body_persisted") and (capture := metadata.get("_on_body")):
                    capture(raw, status=status, complete=True)
                log.update(raw=raw, http_status=status)
                if (
                    status == 200
                    and (body.get("stream") or config.web_search)
                    and raw.lstrip().startswith((b":", b"data:"))
                ):
                    raw = _chat_events(raw, max_bytes)
                result = _response(
                    config, raw, status, metadata, schema.__name__,
                    reading_metadata=reading_metadata,
                )
                log.update(parsed=result[0])
                if monotonic() >= deadline:
                    raise ProviderError("timeout")
                return result
            finally:
                for field in ("http_status", "request_latency_ms", "retry_after", "usage",
                              "actual_model", "finish_reason", "wire_reasoning",
                              "reasoning_control", "routed_reasoning_control", "http_attempts"):
                    if field in metadata:
                        log[field] = metadata[field]
    except ProviderError as exc:
        outcome = exc.code
        exc.metadata.update({
            name: metadata[name]
            for name in (
                "request_attempted", "http_status", "retry_after", "upstream_throttle",
                *((
                    "http_attempts", "actual_model", "finish_reason", "usage",
                    "reasoning_control", "routed_reasoning_control", "compatibility_issue",
                ) if reading_metadata else ()),
            )
            if name in metadata
        })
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
