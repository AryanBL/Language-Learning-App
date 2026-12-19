"""One bounded Chat Completions exchange, with no transport-level retries."""

import asyncio
import json
import logging
from dataclasses import dataclass
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from math import isfinite
from time import monotonic

import httpx
from pydantic import SecretStr

from app.assessment import llm_log
from app.assessment.text_ai.configuration import ProviderError as ProviderError
from app.assessment.writing.text_ai.capabilities import SAMPLING
from app.assessment.writing.text_ai.configuration import NAME, Operation, Price
from app.config import Settings

LOG = logging.getLogger(__name__)
MAX_RESPONSE_BYTES = 4 * 1024 * 1024


@dataclass
class Reply:
    value: dict | None
    actual_model: str | None
    usage: dict
    error: str | None
    latency_ms: int
    retry_after: float | None = None


def retry_seconds(header: str) -> float | None:
    try:
        seconds = float(header)
    except ValueError:
        try:
            seconds = (parsedate_to_datetime(header) - datetime.now(UTC)).total_seconds()
        except (ValueError, TypeError, OverflowError):
            return None
    return max(0, seconds) if isfinite(seconds) else None


def request_body(config: Operation, messages: list[dict], name: str, schema: dict) -> dict:
    cap = config.capabilities
    body = {
        "model": config.model,
        cap.token_field: config.max_completion_tokens,
        "messages": messages,
    }
    body.update(
        {field: value for field in SAMPLING if (value := getattr(config, field)) is not None}
    )
    thinking = config.thinking
    effort = config.reasoning_effort
    budget = config.thinking_budget
    if config.provider == "openai":
        body["store"] = False
        if cap.thinking == "effort" and thinking is False:
            effort = "none"
    if effort and cap.thinking != "router":
        body["reasoning_effort"] = effort
    if config.provider == "qwen":
        if thinking is not None:
            body["enable_thinking"] = thinking
        if budget is not None:
            body["thinking_budget"] = budget
    if (
        config.provider in ("deepseek", "zai", "moonshot")
        and thinking is not None
        and (config.provider != "moonshot" or cap.thinking == "toggle")
    ):
        body["thinking"] = {"type": "enabled" if thinking else "disabled"}
    if config.provider == "openrouter":
        # A free model can be served by multiple upstreams. Permit an alternate
        # endpoint for that exact model while retaining parameter and privacy checks.
        routing = {
            "require_parameters": True,
            "allow_fallbacks": config.model.endswith(":free"),
            "data_collection": "deny",
        }
        if config.router_zdr:
            routing["zdr"] = True
        body["provider"] = routing
        if effort:
            body["reasoning"] = {"effort": effort}
        elif budget is not None:
            body["reasoning"] = {"max_tokens": budget}
        elif thinking is not None:
            body["reasoning"] = {"enabled": thinking}

    if config.output_mode == "json_schema":
        body["response_format"] = {
            "type": "json_schema",
            "json_schema": {
                "name": name,
                "strict": True,
                "schema": schema,
            },
        }
    elif config.output_mode == "json_object":
        body["response_format"] = {"type": "json_object"}
    return body


USAGE_FIELDS = (
    "prompt_tokens",
    "completion_tokens",
    "total_tokens",
    "input_tokens",
    "output_tokens",
    "cached_input_tokens",
    "uncached_input_tokens",
    "cache_write_tokens",
    "reasoning_tokens",
    "non_reasoning_output_tokens",
    "cost",
    "provider_reported_cost",
    "estimated_cost",
)


def number(value):
    return value if type(value) in (float, int) and 0 <= value < float("inf") else None


def count(*candidates) -> int | None:
    return next((value for value in candidates if type(value) is int and value >= 0), None)


def difference(total, part) -> int | None:
    if total is not None and part is not None and part <= total:
        return total - part
    return None


def object_or_empty(raw) -> dict:
    return raw if isinstance(raw, dict) else {}


def estimate(price: Price | None, incoming, outgoing, cached, uncached, written) -> float | None:
    if price is None or incoming is None or outgoing is None:
        return None
    if price.cached_input is None and price.cache_write is None:
        input_cost = incoming * price.input
    else:
        if (
            cached is None
            or uncached is None
            or (price.cache_write is not None and written is None)
        ):
            return None
        # The reported uncached bucket includes cache writes unless explicitly separated upstream.
        writes = written or 0
        if writes > uncached or cached + uncached != incoming:
            return None
        input_cost = (
            (uncached - writes) * price.input
            + cached * (price.cached_input if price.cached_input is not None else price.input)
            + writes * (price.cache_write if price.cache_write is not None else price.input)
        )
    cost = (input_cost + outgoing * price.output) / 1_000_000
    return cost if isfinite(cost) else None


def normalize_usage(raw, provider: str, price: Price | None) -> dict:
    raw = object_or_empty(raw)
    prompt = object_or_empty(raw.get("prompt_tokens_details") or raw.get("input_tokens_details"))
    completion = object_or_empty(
        raw.get("completion_tokens_details") or raw.get("output_tokens_details")
    )
    incoming = count(raw.get("prompt_tokens"), raw.get("input_tokens"))
    outgoing = count(raw.get("completion_tokens"), raw.get("output_tokens"))
    cached = count(prompt.get("cached_tokens"), raw.get("prompt_cache_hit_tokens"))
    uncached = count(raw.get("prompt_cache_miss_tokens"), difference(incoming, cached))
    written = count(
        prompt.get("cache_write_tokens"),
        prompt.get("cache_creation_input_tokens"),
        raw.get("cache_write_tokens"),
        raw.get("cache_creation_input_tokens"),
    )
    reasoning = count(completion.get("reasoning_tokens"), raw.get("reasoning_tokens"))
    reported = number(raw.get("cost")) if provider in ("openrouter", "custom", "openai") else None
    return dict(
        prompt_tokens=incoming,
        completion_tokens=outgoing,
        total_tokens=count(
            raw.get("total_tokens"),
            incoming + outgoing if incoming is not None and outgoing is not None else None,
        ),
        input_tokens=incoming,
        output_tokens=outgoing,
        cached_input_tokens=cached,
        uncached_input_tokens=uncached,
        cache_write_tokens=written,
        reasoning_tokens=reasoning,
        non_reasoning_output_tokens=difference(outgoing, reasoning),
        cost=reported,
        provider_reported_cost=reported,
        estimated_cost=estimate(price, incoming, outgoing, cached, uncached, written)
        if reported is None
        else None,
    )


def http_error(status: int, code) -> str:
    if code == "pre_consume_token_quota_failed":
        return "quota_exhausted"
    if status in (401, 403):
        return "invalid_credentials"
    if status in (402, 412):
        return "configuration"
    if status == 404 or code in ("model_not_found", "invalid_model", "model_not_available"):
        return "unsupported_model"
    if code in ("insufficient_quota", "insufficient_balance"):
        return "configuration"
    if status == 429:
        return "rate_limit"
    if status in (408, 504):
        return "timeout"
    if status >= 500 or status == 409:
        return "provider_error"
    if status in (400, 422):
        return "unsupported_parameter"
    return "provider_error"


def reject_constant(_):
    raise ValueError("Non-finite JSON number")


def unique_keys(items):
    result = dict(items)
    if len(result) != len(items):
        raise ValueError("Duplicate JSON key")
    return result


def decode(raw) -> dict:
    data = json.loads(raw, parse_constant=reject_constant, object_pairs_hook=unique_keys)
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    return data


def parsed_reply(status: int, raw: bytes, config: Operation, latency: int) -> Reply:
    return parse_chat_reply(status, raw, config.provider, config.model, config.price, latency)


def parse_chat_reply(
    status: int, raw: bytes, provider: str, model: str, price: Price | None, latency: int
) -> Reply:
    try:
        data = decode(raw)
    except (ValueError, RecursionError):
        return Reply(
            None,
            None,
            normalize_usage(None, provider, None),
            "invalid_json" if status == 200 else http_error(status, None),
            latency,
        )
    actual = data.get("model")
    if not isinstance(actual, str) or not NAME.fullmatch(actual):
        actual = None
    # A gateway may report a canonical model/version; only price known matching identifiers.
    price = price if actual == model else None
    usage = normalize_usage(data.get("usage"), provider, price)
    error = object_or_empty(data.get("error"))
    if status != 200 or error:
        code = error.get("code", data.get("code"))
        error_status = code if status == 200 and type(code) is int else status
        if (
            provider == "openrouter" and error_status == 429
            and "free-models-per-day" in str(error.get("message"))
        ):
            # A daily quota cannot recover within this evaluation's retry window.
            return Reply(None, actual, usage, "daily_quota_exhausted", latency)
        if (
            provider == "openrouter" and error_status == 404
            and "no endpoints found matching your data policy" in str(error.get("message")).lower()
        ):
            # Keep the privacy requirement and report the routing issue without
            # storing the upstream message or retrying with weaker constraints.
            return Reply(None, actual, usage, "data_policy_unavailable", latency)
        return Reply(None, actual, usage, http_error(error_status, code), latency)
    try:
        choice = data["choices"][0]
        message = choice["message"]
        reason = choice["finish_reason"]
        if message.get("refusal") or reason in ("content_filter", "sensitive"):
            return Reply(None, actual, usage, "refusal", latency)
        if reason == "length":
            return Reply(None, actual, usage, "truncated", latency)
        if choice.get("error") or reason in ("insufficient_system_resource", "aborted"):
            return Reply(None, actual, usage, "provider_error", latency)
        if reason != "stop":
            return Reply(None, actual, usage, "incomplete_output", latency)
        return Reply(decode(message["content"]), actual, usage, None, latency)
    except (KeyError, IndexError, TypeError, AttributeError):
        return Reply(None, actual, usage, "invalid_output", latency)
    except (ValueError, RecursionError):
        return Reply(None, actual, usage, "invalid_json", latency)


async def exchange(
    url: str,
    key: SecretStr,
    body: dict,
    timeout: float | httpx.Timeout,
    deadline: float,
) -> tuple[int, bytes]:
    async with (
        asyncio.timeout(deadline),
        httpx.AsyncClient(
            timeout=timeout,
            follow_redirects=False,
            trust_env=False,
        ) as client,
        client.stream(
            "POST",
            url + "/chat/completions",
            headers={"Authorization": "Bearer " + key.get_secret_value()} if key else {},
            json=body,
        ) as response,
    ):
        raw = bytearray()
        capture = llm_log.receiving(response.status_code, raw)
        limited = response.status_code == 429 and "retry-after" in response.headers
        if not limited or capture:
            async for part in response.aiter_bytes(chunk_size=8192):
                if len(raw) + len(part) > MAX_RESPONSE_BYTES:
                    raw.extend(part[:MAX_RESPONSE_BYTES - len(raw)])
                    if limited:
                        break
                    raise ProviderError("oversize")
                raw.extend(part)
        if limited:
            raise ProviderError(
                "rate_limit",
                provenance={"retry_after": retry_seconds(response.headers["retry-after"])},
            )
        return response.status_code, bytes(raw)


def redact(value: str, secret: str) -> str:
    if not secret:
        return value
    return value.replace(secret, "[redacted]").replace(json.dumps(secret)[1:-1], "[redacted]")


def complete(
    settings: Settings,
    config: Operation,
    binding: tuple[str, SecretStr],
    messages: list[dict],
    name: str,
    schema: dict,
    *,
    deadline: float,
) -> Reply:
    body = request_body(config, messages, name, schema)
    url, key = binding
    secret = key.get_secret_value()
    if settings.ai_log_full_prompts:
        LOG.warning(
            "Writing AI prompt operation=%s messages=%s",
            name,
            redact(json.dumps(messages, ensure_ascii=False), secret),
        )
    return send(
        url,
        key,
        body,
        config.timeout_seconds,
        deadline,
        config.provider,
        price=config.price,
        log_response=settings.ai_log_full_responses,
        name=name,
    )


def send(
    url: str,
    key: SecretStr,
    body: dict,
    timeout: float | httpx.Timeout,
    deadline: float,
    provider: str,
    *,
    price: Price | None = None,
    log_response: bool = False,
    name: str = "",
) -> Reply:
    with llm_log.exchange(name, provider, body, key, timeout, deadline) as log:
        reply = _send(url, key, body, timeout, deadline, provider, price, log_response, name, log)
        log.update(parsed=reply.value, error=reply.error, actual_model=reply.actual_model,
                   usage=reply.usage, retry_after=reply.retry_after)
        return reply


def _send(url, key, body, timeout, deadline, provider, price, log_response, name, log):
    started = monotonic()
    retry_after = None
    try:
        status, raw = asyncio.run(exchange(url, key, body, timeout, deadline))
        log.update(http_status=status, raw=raw)
    except (TimeoutError, httpx.TimeoutException):
        code = "timeout"
    except httpx.HTTPError:
        code = "network"
    except ProviderError as exc:
        code = exc.code
        retry_after = exc.provenance.get("retry_after")
    else:
        if log_response and status == 200:
            LOG.warning(
                "Writing AI response operation=%s body=%s",
                name,
                redact(raw.decode(errors="replace"), key.get_secret_value()),
            )
        return parse_chat_reply(
            status, raw, provider, body["model"], price, round((monotonic() - started) * 1000)
        )
    return Reply(
        None,
        None,
        normalize_usage(None, provider, None),
        code,
        round((monotonic() - started) * 1000),
        retry_after,
    )
