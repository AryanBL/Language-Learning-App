"""Resolve operation settings and validate capabilities before starting a request."""

import json
import re
from dataclasses import dataclass, field
from math import isfinite
from typing import Any
from urllib.parse import urlsplit

from pydantic import SecretStr

from app.assessment.text_ai.capabilities import (
    BASE_URLS,
    CUSTOM_PROFILES,
    GENERIC_CHAT,
    KILO_BASE_URLS,
    KILO_FREE_MODELS,
    MODELS,
    Capability,
)
from app.assessment.text_ai.usage import Pricing, pricing_for
from app.config import Settings
from app.footprints import traced

OPERATIONS = {"generate": "generation", "review": "review", "refine": "refinement"}
SAMPLERS = ("temperature", "top_p", "top_k", "frequency_penalty", "presence_penalty")
PERMANENT_ERRORS = frozenset(
    {
        "configuration",
        "invalid_credentials",
        "payment_required",
        "quota_exhausted",
        "promotion_quota_exhausted",
        "unsupported_model",
        "unsupported_parameters",
        "routing_parameters_unsupported",
        "response_format_unsupported",
    }
)


class ProviderError(Exception):
    def __init__(
        self,
        code: str,
        parameter: str | None = None,
        *,
        metadata: dict[str, Any] | None = None,
        provenance: dict[str, Any] | None = None,
    ):
        super().__init__(code)
        self.code = code
        self.parameter = parameter
        self.metadata = metadata or {}
        self.provenance = provenance or {}


@dataclass(frozen=True)
class RequestConfig:
    provider: str
    model: str
    capability: Capability
    endpoint: str = field(repr=False)
    credential: SecretStr | None = field(repr=False)
    credential_required: bool
    settings: Settings = field(repr=False)
    output_mode: str
    max_completion_tokens: int
    adapter: str
    token_field: str | None
    extra_parameters: dict[str, Any] = field(repr=False)
    timeout_seconds: float
    deadline_seconds: float
    sampling: dict[str, float | int]
    thinking: bool | None
    explicit_thinking: bool | None
    reasoning_effort: str | None = field(repr=False)
    thinking_budget: int | None
    pricing: Pricing | None
    web_search: bool = False

    def metadata(self) -> dict[str, Any]:
        effort = self.reasoning_effort or (
            self.capability.default_reasoning_effort if self.thinking else None
        )
        return {
            "configuration_version": 1,
            "provider": redact_model(self.settings, self.provider),
            "adapter": self.adapter,
            "transport": self.capability.transport,
            "requested_model": redact_model(self.settings, self.model),
            "model_alias_for": self.capability.model_alias_for,
            "output_mode": self.output_mode,
            "max_completion_tokens": self.max_completion_tokens,
            "timeout_seconds": self.timeout_seconds,
            "deadline_seconds": self.deadline_seconds,
            **dict.fromkeys(SAMPLERS),
            "temperature": self.capability.default_temperature,
            **self.sampling,
            "thinking": self.thinking,
            "reasoning_effort": redact_model(self.settings, effort) if effort else None,
            "thinking_budget": self.thinking_budget,
        }


def credential_secrets(settings: Settings) -> tuple[str, ...]:
    keys = (
        *(getattr(settings, f"{provider}_api_key") for provider in (*BASE_URLS, "custom")),
        settings.openai_audio_api_key,
        *(provider.api_key for provider in settings.ai_custom_providers.values()),
        *(key for aliases in settings.ai_credentials.values() for key in aliases.values()),
    )
    return tuple(value for key in keys if key and (value := key.get_secret_value().strip()))


def redact_model(settings: Settings, model: str) -> str:
    return "redacted" if any(key in model for key in credential_secrets(settings)) else model


def valid_model_id(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip()) and value.isprintable()


def _provider_model(settings: Settings, provider: str) -> str:
    if provider == "fixture":
        return "synthetic-v1"
    if provider in BASE_URLS or provider == "custom":
        return getattr(settings, f"{provider}_model").strip()
    custom = settings.ai_custom_providers.get(provider)
    return custom.model.strip() if custom else ""


def default_identity(settings: Settings) -> tuple[str, str]:
    provider = settings.ai_default_provider or settings.ai_provider
    model = _provider_model(settings, provider)
    if provider != "fixture":
        model = settings.ai_default_model.strip() or model
    return provider, model


def reading_providers(settings: Settings) -> set[str]:
    reviewer = (
        settings.reading_review_provider if settings.reading_independent_review_enabled else None
    )
    return {provider for provider in (settings.reading_provider, reviewer) if provider}


def _base_url(settings: Settings, provider: str) -> str:
    if provider in BASE_URLS:
        return BASE_URLS[provider]
    if provider == "custom":
        base = settings.custom_base_url
    elif custom := settings.ai_custom_providers.get(provider):
        base = custom.base_url
    else:
        return ""
    return base.strip().rstrip("/").removesuffix("/chat/completions")


def model_capability(settings: Settings, provider: str, model: str) -> Capability:
    custom = settings.ai_custom_providers.get(provider) if provider not in MODELS else None
    adapter = custom.adapter if custom else provider
    entries = MODELS.get(adapter, {})
    if profile := settings.ai_model_profiles.get(f"{provider}:{model}"):
        if not isinstance(profile, str):
            raise ProviderError("configuration", "model_profile")
        preset = entries.get(profile) or CUSTOM_PROFILES.get(profile)
        if preset is None or preset.transport != "chat_completions":
            raise ProviderError("configuration", "model_profile")
        return preset
    if model in entries:
        return entries[model]
    if _base_url(settings, provider) in KILO_BASE_URLS:
        return KILO_FREE_MODELS.get(model, GENERIC_CHAT)
    return GENERIC_CHAT


def _endpoint(settings: Settings, provider: str) -> str:
    base = _base_url(settings, provider)
    try:
        parts = urlsplit(base)
        valid = (
            parts.scheme in {"http", "https"}
            and parts.hostname
            and parts.username is None
            and parts.password is None
            and not (parts.query or parts.fragment or "?" in base or "#" in base)
            and (parts.port is None or parts.port > 0)
            and not any(c.isspace() or not c.isprintable() for c in base)
            and "\\" not in base
        )
    except ValueError:
        valid = False
    if not valid or redact_model(settings, base) != base:
        raise ProviderError("configuration", "base_url")
    return f"{base}/chat/completions"


def _credential(settings: Settings, provider: str, alias: str) -> SecretStr | None:
    if alias:
        if not re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", alias):
            raise ProviderError("configuration", "credential_alias")
        key = settings.ai_credentials.get(provider, {}).get(alias)
    elif provider in BASE_URLS or provider == "custom":
        key = getattr(settings, f"{provider}_api_key")
    else:
        custom = settings.ai_custom_providers.get(provider)
        key = custom.api_key if custom else None
    return SecretStr(value) if key and (value := key.get_secret_value().strip()) else None


def credential_status(settings: Settings, provider: str, alias: str) -> dict[str, bool]:
    alias = alias.strip()
    required = provider in BASE_URLS or bool(alias)
    try:
        present = provider != "fixture" and bool(_credential(settings, provider, alias))
    except ProviderError:
        present = False
    return {"credential_required": required, "credential_present": present}


def _request_parameters(settings: Settings, overrides) -> dict[str, Any]:
    params = {
        key: value
        for key, value in (settings.ai_request_parameters | (overrides or {})).items()
        if value is not None and not (isinstance(value, str) and not value.strip())
    }
    try:
        json.dumps(params, allow_nan=False)
    except (ValueError, TypeError, RecursionError):
        raise ProviderError("configuration", "request_parameters") from None
    return params


def _sampling(cap, options, thinking):
    result = {}
    for name in SAMPLERS:
        value = options(name)
        if value is None:
            continue
        if cap is GENERIC_CHAT:
            if (
                not isfinite(value)
                or (name in {"temperature", "top_p", "top_k"} and value < 0)
                or (name == "top_p" and value > 1)
            ):
                raise ProviderError("unsupported_parameters", name)
            result[name] = value
            continue
        limits = getattr(cap, name)
        if thinking and name == "top_p" and cap.top_p_in_thinking is not None:
            limits = cap.top_p_in_thinking
        if (
            limits is None
            or not limits.accepts(value)
            or (thinking and name in cap.sampling_unavailable_in_thinking)
        ):
            raise ProviderError("unsupported_parameters", name)
        result[name] = value
    return result


def _resolve(
    settings: Settings,
    provider: str,
    model: str,
    options,
    *,
    max_tokens: int,
    timeout: float,
    deadline: float,
    require_credentials: bool,
) -> RequestConfig:
    token_field = None
    if provider == "custom":
        adapter, token_field = provider, settings.custom_max_tokens_field
    elif provider in MODELS:
        adapter = provider
    elif named := settings.ai_custom_providers.get(provider):
        adapter, token_field = named.adapter, named.max_tokens_field
        if adapter not in {*BASE_URLS, "custom"}:
            raise ProviderError("configuration", "adapter")
    else:
        raise ProviderError("configuration", "provider")
    if not valid_model_id(model):
        raise ProviderError("configuration", "model")
    if redact_model(settings, model) != model:
        raise ProviderError("configuration", "model")
    cap = model_capability(settings, provider, model)
    known = cap is not GENERIC_CHAT
    if adapter == "custom" and _base_url(settings, provider) in KILO_BASE_URLS:
        adapter = "kilo"

    explicit_thinking = options("thinking")
    thinking = cap.thinking_default if explicit_thinking is None else explicit_thinking
    if known and explicit_thinking is not None and (
        not cap.accepts_thinking_toggle or (not explicit_thinking and not cap.can_disable_thinking)
    ):
        raise ProviderError("unsupported_parameters", "thinking")
    effort = (options("reasoning_effort") or "").strip() or None
    if known and effort is not None:
        effort = effort.lower()
        if not thinking or effort not in cap.reasoning_efforts:
            raise ProviderError("unsupported_parameters", "reasoning_effort")
    budget = options("thinking_budget")
    if known and budget is not None and (
        not thinking
        or cap.thinking_budget_max is None
        or budget > cap.thinking_budget_max
        or budget >= max_tokens
    ):
        raise ProviderError("unsupported_parameters", "thinking_budget")
    if (
        max_tokens <= 0
        or (cap.max_output_tokens is not None and max_tokens > cap.max_output_tokens)
        or (cap.context_window is not None and max_tokens >= cap.context_window)
    ):
        raise ProviderError("unsupported_parameters", "max_completion_tokens")
    mode = options("output_mode") or (settings.ai_output_mode if provider != "fixture" else None)
    modes = (cap.thinking_output_modes if thinking else None) or cap.output_modes
    if mode is None or mode == "auto":
        mode = modes[0]
    if known and mode not in modes:
        raise ProviderError("unsupported_parameters", "output_mode")
    sampling = _sampling(cap, options, thinking)
    params = _request_parameters(settings, options("request_parameters"))
    alias = (options("credential_alias") or "").strip()
    credential_required = provider in BASE_URLS or bool(alias)
    if provider == "fixture":
        if alias or model != "synthetic-v1" or settings.app_environment == "production":
            raise ProviderError("configuration", "fixture")
        endpoint, credential = "", None
    else:
        endpoint, credential = _endpoint(settings, provider), _credential(settings, provider, alias)
        if require_credentials and credential_required and not credential:
            raise ProviderError("configuration", "credential")
    try:
        pricing = pricing_for(settings.ai_pricing, provider, model)
    except ValueError:
        raise ProviderError("configuration", "pricing") from None
    return RequestConfig(
        provider,
        model,
        cap,
        endpoint,
        credential,
        credential_required,
        settings,
        mode,
        max_tokens,
        adapter,
        token_field,
        params,
        timeout,
        deadline,
        sampling,
        thinking,
        explicit_thinking,
        effort,
        budget,
        pricing,
    )


@traced
def resolve_reading(
    settings: Settings, operation: str, *, require_credentials=True, reviewer=None,
) -> RequestConfig:
    prefix = "reading_report_" if operation == "report" else f"reading_{OPERATIONS[operation]}_"

    def options(name):
        if operation == "review" and reviewer is False and name == "credential_alias" and (
            not settings.reading_independent_review_enabled
            or settings.reading_review_provider != provider
        ):
            return settings.reading_generation_credential_alias
        return getattr(settings, prefix + name)

    independent = operation == "review" if reviewer is None else reviewer
    provider, model = (
        (settings.reading_review_provider, settings.reading_review_model.strip())
        if independent else (settings.reading_provider, settings.reading_model.strip())
    )
    route_prefix = "reading_review_" if independent else "reading_"
    if provider is None:
        raise ProviderError("configuration", route_prefix + "provider")
    if not model:
        raise ProviderError("configuration", route_prefix + "model")
    safe = {
        "configuration_version": 1,
        "provider": redact_model(settings, provider),
        "requested_model": redact_model(settings, model) if valid_model_id(model) else None,
    }
    try:
        timeout = options("timeout_seconds") or settings.reading_call_timeout_seconds
        # A stage can set a separate deadline or use its timeout for both limits.
        deadline = options("deadline_seconds") or timeout
        config = _resolve(
            settings,
            provider,
            model,
            options,
            max_tokens=options("max_completion_tokens") or settings.reading_max_completion_tokens,
            timeout=timeout,
            deadline=deadline,
            require_credentials=False,
        )
        if operation == "report":
            from dataclasses import replace
            if config.deadline_seconds >= 240:
                raise ProviderError("configuration", "reading_report")
            config = replace(config, web_search=config.adapter == "openrouter")
        safe.update(config.metadata())
        if require_credentials and config.credential_required and not config.credential:
            raise ProviderError("configuration", "credential")
        return config
    except ProviderError as exc:
        if exc.parameter == "model" and safe["requested_model"] is None:
            safe["hint"] = f"Set {prefix.upper()}MODEL to a valid model identifier."
        exc.metadata.update(safe, request_attempted=False)
        raise


def resolve_writing_v3(settings: Settings, *, reviewer: bool) -> RequestConfig:
    prefix = "writing_review_" if reviewer else "writing_"
    provider = getattr(settings, prefix + "provider")
    model = getattr(settings, prefix + "model").strip()
    if not provider or not model:
        raise ProviderError("configuration", prefix + ("provider" if not provider else "model"))

    def options(name):
        return getattr(settings, prefix + name) if name == "credential_alias" else None

    cap = model_capability(settings, provider, model)
    tokens = min(settings.writing_max_completion_tokens, cap.max_output_tokens or float("inf"))
    return _resolve(
        settings, provider, model, options, max_tokens=int(tokens),
        timeout=settings.writing_call_timeout_seconds,
        deadline=settings.writing_call_deadline_seconds, require_credentials=True,
    )


def resolve_legacy(
    settings: Settings,
    model: str,
    *,
    max_tokens: int,
    timeout: float,
    deadline: float,
    output_mode: str | None = None,
) -> RequestConfig:
    provider, default_model = default_identity(settings)
    if (
        model == "redacted" and model != default_model
        and redact_model(settings, default_model) == model
    ):
        raise ProviderError("configuration", "model")
    return _resolve(
        settings,
        provider,
        model,
        lambda name: output_mode if name == "output_mode" else None,
        max_tokens=max_tokens,
        timeout=timeout,
        deadline=deadline,
        require_credentials=True,
    )
