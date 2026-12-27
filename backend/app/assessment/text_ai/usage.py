"""Normalize Chat Completions token accounting and optional flat USD estimates."""

from dataclasses import dataclass
from math import isfinite
from typing import Any


@dataclass(frozen=True)
class Pricing:
    input: float
    output: float
    cached_input: float | None = None
    cache_write: float | None = None


def pricing_for(prices, provider, model):
    row = prices.get(f"{provider}:{model}")
    if row is None:
        return None
    allowed = {"input", "output", "cached_input", "cache_write"}
    if (
        not {"input", "output"} <= row.keys()
        or row.keys() - allowed
        or any(not isfinite(price) or price < 0 for price in row.values())
    ):
        raise ValueError("Invalid USD per million token rates")
    return Pricing(**row)


def as_object(value: Any) -> dict[str, Any]:
    return value if isinstance(value, dict) else {}


def _token(value: Any) -> int | None:
    return value if type(value) is int and 0 <= value <= 2**53 - 1 else None


def normalize(data: Any, *, usage_fields: tuple[str, ...], pricing: Pricing | None) -> dict:
    usage = as_object(data)
    prompt = as_object(usage.get("prompt_tokens_details"))
    completion = as_object(usage.get("completion_tokens_details"))
    input_tokens = _token(usage.get("prompt_tokens"))
    output_tokens = _token(usage.get("completion_tokens"))
    total = _token(usage.get("total_tokens"))
    if total is None and input_tokens is not None and output_tokens is not None:
        total = input_tokens + output_tokens
    cached = _token(prompt.get("cached_tokens"))
    if cached is None and "cache_miss" in usage_fields:
        cached = _token(usage.get("prompt_cache_hit_tokens"))
    if cached is None and "legacy_cached_tokens" in usage_fields:
        cached = _token(usage.get("cached_tokens"))
    uncached = (
        _token(usage.get("prompt_cache_miss_tokens")) if "cache_miss" in usage_fields else None
    )
    cache_write = _token(prompt.get("cache_write_tokens"))
    if cache_write is None and "cache_write" in usage_fields:
        cache_write = _token(
            as_object(prompt.get("cache_creation")).get("cache_creation_input_tokens")
        )
    if uncached is None and input_tokens is not None and cached is not None:
        remainder = input_tokens - cached - (cache_write or 0)
        if remainder >= 0:
            uncached = remainder
    reasoning = _token(completion.get("reasoning_tokens"))
    non_reasoning = None
    if output_tokens is not None and reasoning is not None and reasoning <= output_tokens:
        non_reasoning = output_tokens - reasoning
    raw_cost = usage.get("cost")
    reported = (
        raw_cost
        if isinstance(raw_cost, int | float)
        and not isinstance(raw_cost, bool)
        and 0 <= raw_cost <= 2**53 - 1
        and isfinite(raw_cost)
        else None
    )
    result: dict[str, Any] = {
        "prompt_tokens": input_tokens,
        "input_tokens": input_tokens,
        "completion_tokens": output_tokens,
        "output_tokens": output_tokens,
        "total_tokens": total,
        "cached_input_tokens": cached,
        "uncached_input_tokens": uncached,
        "cache_write_tokens": cache_write,
        "reasoning_tokens": reasoning,
        "non_reasoning_output_tokens": non_reasoning,
        "cost": reported,
        "provider_reported_cost": reported if "cost" in usage_fields else None,
    }
    if pricing and input_tokens is not None and output_tokens is not None:
        # Flat input pricing needs no cache breakdown. Discounted pricing does.
        estimate = None
        if pricing.cached_input is None and pricing.cache_write is None:
            estimate = input_tokens * pricing.input + output_tokens * pricing.output
        elif (
            cached is not None
            and uncached is not None
            and (cached + uncached + (cache_write or 0) == input_tokens)
            and (pricing.cache_write is None or cache_write is not None)
        ):
            estimate = (
                uncached * pricing.input
                + cached
                * (pricing.cached_input if pricing.cached_input is not None else pricing.input)
                + (cache_write or 0)
                * (pricing.cache_write if pricing.cache_write is not None else pricing.input)
                + output_tokens * pricing.output
            )
        if estimate is not None:
            dollars = estimate / 1000000
            if isfinite(dollars):
                result.update(
                    estimated_cost=dollars,
                    estimated_cost_rates_usd_per_million={
                        "input": pricing.input,
                        "output": pricing.output,
                        "cached_input": pricing.cached_input,
                        "cache_write": pricing.cache_write,
                    },
                )
    if result["provider_reported_cost"] is not None or "estimated_cost" in result:
        result["cost_currency"] = "USD"
    return {name: value for name, value in result.items() if value is not None}


TRACE_METRICS = (
    "input_tokens",
    "output_tokens",
    "total_tokens",
    "reported_total_tokens",
    "content_tokens",
    "cached_input_tokens",
    "uncached_input_tokens",
    "cache_write_tokens",
    "reasoning_tokens",
    "non_reasoning_output_tokens",
    "provider_reported_cost",
    "estimated_cost",
)


def summarize(calls: list[dict]) -> dict:
    """Sum observed fields and include coverage so partial totals remain identifiable."""
    attempts = [
        attempt for call in calls
        for attempt in (call["inference_attempts"] if "inference_attempts" in call else [call])
    ]
    summary: dict[str, Any] = {
        "operations": len(calls),
        "requests_attempted": sum(
            len(call["inference_attempts"]) if "inference_attempts" in call else
            call.get("http_attempts", int(call.get("request_attempted") is True))
            for call in calls
        ),
        "responses_received": sum(type(attempt.get("http_status")) is int for attempt in attempts),
        "validation_failures": sum(bool(call.get("validation_failure")) for call in calls),
    }
    for name in TRACE_METRICS:
        values = [entry["usage"][name] for entry in attempts if name in entry.get("usage", {})]
        if values:
            summary[name] = {"sum": sum(values), "observations": len(values)}
    return summary
