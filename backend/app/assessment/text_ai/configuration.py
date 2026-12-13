"""Resolve operation settings and validate capabilities before starting a request."""

import re
from dataclasses import dataclass, field, replace
from typing import Any, cast
from urllib.parse import urlsplit

from pydantic import SecretStr

from app.assessment.text_ai.capabilities import (
    BASE_URLS,
    CUSTOM_PROFILES,
    KILO_BASE_URLS,
    KILO_FREE_MODELS,
    MODELS,
    OPENAI_CHAT,
    Capability,
)
from app.assessment.text_ai.usage import Pricing, pricing_for
from app.config import PROVIDERS, Settings

MODEL_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_./:@+\-]{0,159}")
OPERATIONS = {"generate": "generation", "review": "review", "refine": "refinement"}
SAMPLERS = ("temperature", "top_p", "top_k", "frequency_penalty", "presence_penalty")
PERMANENT_ERRORS = frozenset(
    {
        "configuration",
        "invalid_credentials",
        "unsupported_model",
        "unsupported_parameters",
    }
)


class ProviderError(Exception):
    def __init__(
        self,
        code: str,
        parameter: str | None = None,
        *,
        metadata: dict[str, Any] | None = None,
    ):
        super().__init__(code)
        self.code = code
        self.parameter = parameter
        self.metadata = metadata or {}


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
    timeout_seconds: float
    deadline_seconds: float
    sampling: dict[str, float | int]
    thinking: bool | None
    explicit_thinking: bool | None
    reasoning_effort: str | None
    thinking_budget: int | None
    pricing: Pricing | None

    def metadata(self) -> dict[str, Any]:
        return {
            "configuration_version": 1,
            "provider": self.provider,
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
            "reasoning_effort": self.reasoning_effort
            or (self.capability.default_reasoning_effort if self.thinking else None),
            "thinking_budget": self.thinking_budget,
        }


def redact_model(settings: Settings, model: str) -> str:
    secrets = [
        *(getattr(settings, f"{provider}_api_key", None) for provider in MODELS),
        settings.openai_audio_api_key,
        *(key for aliases in settings.ai_credentials.values() for key in aliases.values()),
    ]
    if any(
        key in model for secret in secrets if secret if (key := secret.get_secret_value().strip())
    ):
        return "redacted"
    return model


def default_identity(settings: Settings) -> tuple[str, str]:
    provider = settings.ai_default_provider or settings.ai_provider
    return provider, (
        "synthetic-v1"
        if provider == "fixture"
        else settings.ai_default_model.strip()
        or getattr(settings, f"{provider}_model").strip()
        or "unconfigured"
    )


def reading_providers(settings: Settings) -> set[str]:
    default_provider, _ = default_identity(settings)
    return {
        getattr(settings, f"reading_{operation}_provider") or default_provider
        for operation in OPERATIONS.values()
    }


def model_capability(settings: Settings, provider: str, model: str, *, legacy_openai=False):
    key = f"{provider}:{model}"
    entries = MODELS[provider]
    if model in entries:
        return entries[model]
    if profile := settings.ai_model_profiles.get(key):
        if profile in entries:
            return entries[profile]
        if provider == "custom" and profile in CUSTOM_PROFILES:
            return CUSTOM_PROFILES[profile]
        raise ProviderError("configuration", "model_profile")
    if provider == "custom":
        return _kilo_capability(settings, model) or CUSTOM_PROFILES["chat"]
    if legacy_openai:
        # Legacy deployments supplied arbitrary OpenAI structured-output model IDs.
        return replace(
            OPENAI_CHAT,
            temperature=None,
            default_temperature=None,
            top_p=None,
            frequency_penalty=None,
            presence_penalty=None,
        )
    raise ProviderError("unsupported_model", "model")


def _endpoint(settings: Settings, provider: str) -> str:
    base = getattr(settings, f"{provider}_base_url").strip().rstrip("/") or BASE_URLS.get(provider)
    try:
        parts = urlsplit(base or "")
        valid = (
            (parts.scheme == "https" or (provider == "custom" and parts.scheme == "http"))
            and parts.hostname
            and not (parts.username or parts.password or parts.query or parts.fragment)
            and (parts.port is None or parts.port > 0)
            and base is not None
            and not parts.path.endswith("/chat/completions")
            and not any(c.isspace() for c in base)
        )
    except ValueError:
        valid = False
    if not valid or (base is not None and redact_model(settings, base) != base):
        raise ProviderError("configuration", "base_url")
    return f"{base}/chat/completions"


def _credential(settings: Settings, provider: str, alias: str) -> SecretStr | None:
    if alias:
        if not re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", alias):
            raise ProviderError("configuration", "credential_alias")
        return settings.ai_credentials.get(cast(PROVIDERS, provider), {}).get(alias)
    return getattr(settings, f"{provider}_api_key")


def _kilo_capability(settings: Settings, model: str) -> Capability | None:
    if settings.custom_base_url.strip().rstrip("/") in KILO_BASE_URLS:
        return KILO_FREE_MODELS.get(model)
    return None


def _anonymous_kilo_allowed(settings: Settings, model: str, alias: str) -> bool:
    return (
        not alias
        and settings.app_environment in ("development", "test")
        and _kilo_capability(settings, model) is not None
    )


def credential_status(
    settings: Settings, provider: str, alias: str, model: str = ""
) -> dict[str, bool]:
    required = provider != "fixture"
    try:
        key = _credential(settings, provider, alias.strip()) if provider != "fixture" else None
        present = bool(key and key.get_secret_value().strip())
    except ProviderError:
        present = False
    if (
        provider == "custom"
        and not present
        and _anonymous_kilo_allowed(settings, model, alias.strip())
    ):
        required = False
    return {"credential_required": required, "credential_present": present}


def _sampling(cap, options, thinking):
    result = {}
    for name in SAMPLERS:
        value = options(name)
        if value is None:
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
    legacy_openai: bool,
    max_tokens: int,
    timeout: float,
    deadline: float,
    require_credentials: bool,
) -> RequestConfig:
    if model == "unconfigured" or not MODEL_ID.fullmatch(model):
        raise ProviderError("configuration", "model")
    if redact_model(settings, model) != model:
        raise ProviderError("configuration", "model")
    cap = model_capability(settings, provider, model, legacy_openai=legacy_openai)
    if (
        provider == "custom"
        and _kilo_capability(settings, model) is not None
        and settings.custom_max_tokens_field != "max_tokens"
    ):
        raise ProviderError("unsupported_parameters", "custom_max_tokens_field")
    explicit_thinking = options("thinking")
    thinking = cap.thinking_default if explicit_thinking is None else explicit_thinking
    if explicit_thinking is not None and (
        not cap.accepts_thinking_toggle or (not explicit_thinking and not cap.can_disable_thinking)
    ):
        raise ProviderError("unsupported_parameters", "thinking")
    effort = (options("reasoning_effort") or "").strip().lower() or None
    if effort is not None and (not thinking or effort not in cap.reasoning_efforts):
        raise ProviderError("unsupported_parameters", "reasoning_effort")
    budget = options("thinking_budget")
    if budget is not None and (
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
    mode = options("output_mode")
    modes = (cap.thinking_output_modes if thinking else None) or cap.output_modes
    if mode in (None, "auto"):
        mode = modes[0]
    if mode not in modes:
        raise ProviderError("unsupported_parameters", "output_mode")
    sampling = _sampling(cap, options, thinking)
    alias = (options("credential_alias") or "").strip()
    credential_required = provider != "fixture"
    if provider == "fixture":
        if alias or settings.app_environment == "production":
            raise ProviderError("configuration", "fixture")
        endpoint, credential = "", None
    else:
        endpoint, credential = _endpoint(settings, provider), _credential(settings, provider, alias)
        credential = credential if credential and credential.get_secret_value().strip() else None
        if provider == "custom" and not credential:
            if _anonymous_kilo_allowed(settings, model, alias):
                credential_required = False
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
        timeout,
        deadline,
        sampling,
        thinking,
        explicit_thinking,
        effort,
        budget,
        pricing,
    )


def resolve_reading(
    settings: Settings, operation: str, *, require_credentials=True
) -> RequestConfig:
    prefix = f"reading_{OPERATIONS[operation]}_"

    def options(name):
        return getattr(settings, prefix + name)

    default_provider, default_model = default_identity(settings)
    provider = options("provider") or default_provider
    model = options("model").strip()
    if not model and provider == "fixture":
        model = "synthetic-v1"
    if (
        not model
        and provider == default_provider == "openai"
        and operation == "refine"
        and not options("provider")
        and not settings.ai_default_model.strip()
        and settings.reading_generation_provider in (None, "openai")
    ):
        model = settings.reading_generation_model.strip()
    model = model or (
        default_model
        if provider == default_provider
        else getattr(settings, f"{provider}_model").strip() or "unconfigured"
    )
    legacy = provider == "openai" and not any(
        (
            settings.ai_default_provider,
            settings.ai_default_model.strip(),
            options("provider"),
            settings.reading_refinement_model.strip() if operation == "refine" else False,
        )
    )
    safe = {
        "configuration_version": 1,
        "provider": provider,
        "requested_model": redact_model(settings, model) if MODEL_ID.fullmatch(model) else None,
    }
    try:
        timeout = options("timeout_seconds") or settings.reading_call_timeout_seconds
        # The inherited legacy ceiling stays in force unless the operation overrides its timeout.
        deadline = options("deadline_seconds") or timeout
        config = _resolve(
            settings,
            provider,
            model,
            options,
            legacy_openai=legacy,
            max_tokens=options("max_completion_tokens") or settings.reading_max_completion_tokens,
            timeout=timeout,
            deadline=deadline,
            require_credentials=False,
        )
        safe.update(config.metadata())
        if require_credentials and config.credential_required and not config.credential:
            raise ProviderError("configuration", "credential")
        return config
    except ProviderError as exc:
        exc.metadata.update(safe, request_attempted=False)
        raise


def resolve_legacy(
    settings: Settings,
    model: str,
    *,
    max_tokens: int,
    timeout: float,
    deadline: float,
) -> RequestConfig:
    provider, _ = default_identity(settings)
    return _resolve(
        settings,
        provider,
        model,
        lambda _: None,
        legacy_openai=provider == "openai" and not settings.ai_default_model.strip(),
        max_tokens=max_tokens,
        timeout=timeout,
        deadline=deadline,
        require_credentials=True,
    )
