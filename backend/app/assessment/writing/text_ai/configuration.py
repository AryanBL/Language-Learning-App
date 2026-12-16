"""Resolve operator settings and bind credentials at call time without pinning keys."""

import re
from hashlib import sha256
from typing import Annotated, Literal
from urllib.parse import urlsplit

from pydantic import BaseModel, ConfigDict, Field, PositiveInt, SecretStr, ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict

from app.assessment.writing.text_ai.capabilities import (
    ADAPTER_VERSION,
    FIXTURE,
    OPENAI_TEXT,
    PROVIDERS,
    ROUTER,
    SAMPLING,
    Capabilities,
    OutputMode,
    registered,
    variant,
)
from app.config import ROOT_ENV, Settings

Seconds = Annotated[float, Field(gt=0, le=600)]
Attempts = Annotated[int, Field(ge=1, le=3)]
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.:/@-]{0,159}")
ALIAS = re.compile(r"[A-Za-z][A-Za-z0-9_-]{0,63}")
OPERATION_PREFIX = {
    "generate": "GENERATION",
    "review": "REVIEW",
    "refine": "REFINEMENT",
    "evaluate": "EVALUATION",
    "independent_evaluation": "INDEPENDENT_EVALUATION",
    "adjudicate": "ADJUDICATION",
    "feedback": "FEEDBACK",
}
LEGACY_MODEL = {
    "review": "writing_v2_review_model",
    "independent_evaluation": "writing_v2_second_model",
}


class ConfigurationError(ValueError):
    """A safe, content-free configuration diagnostic."""


class Inference(BaseModel):
    model_config = ConfigDict(
        frozen=True, extra="forbid", hide_input_in_errors=True, allow_inf_nan=False
    )
    temperature: float | None = None
    top_p: float | None = None
    top_k: int | None = None
    frequency_penalty: float | None = None
    presence_penalty: float | None = None
    thinking: bool | None = None
    reasoning_effort: str | None = None
    thinking_budget: PositiveInt | None = None


class Overrides(BaseSettings, Inference):
    model_config = SettingsConfigDict(
        env_file=ROOT_ENV,
        extra="ignore",
        env_ignore_empty=True,
        str_strip_whitespace=True,
        frozen=True,
        hide_input_in_errors=True,
        allow_inf_nan=False,
    )
    provider: str = ""
    model: str = ""
    credential_alias: str = ""
    max_completion_tokens: PositiveInt | None = None
    timeout_seconds: Seconds | None = None
    deadline_seconds: Seconds | None = None
    output_mode: Literal["auto", "json_schema", "json_object", "prompt_json", "fixture"] = "auto"
    max_attempts: Attempts | None = None


class Price(BaseModel):
    model_config = Inference.model_config

    input: Annotated[float, Field(ge=0)]
    output: Annotated[float, Field(ge=0)]
    cached_input: Annotated[float, Field(ge=0)] | None = None
    cache_write: Annotated[float, Field(ge=0)] | None = None


class Operation(Inference):
    provider: str
    model: str
    credential_alias: str | None
    endpoint_hash: str | None
    adapter_version: int = ADAPTER_VERSION
    capabilities: Capabilities
    max_completion_tokens: PositiveInt
    timeout_seconds: Seconds
    deadline_seconds: Seconds
    output_mode: OutputMode
    max_attempts: Attempts
    price: Price | None = None
    router_zdr: bool = False


KILO_ENDPOINTS = {"https://api.kilo.ai/api/gateway", "https://ai-gateway.kilo.ai/api/v1"}
KILO_MUSE = "meta/muse-ember-1.1:free"
KILO_NEMOTRON = "nvidia/nemotron-3.5-super-vl:free"


def capabilities(settings: Settings, provider: str, model: str) -> Capabilities:
    if provider not in PROVIDERS:
        raise ConfigurationError("Unknown provider")
    known = registered(provider, model)
    profiles = settings.ai_model_profiles
    profile = profiles.get(f"{provider}/{model}")
    if known is not None:
        if profile is not None:
            raise ConfigurationError("AI_MODEL_PROFILES cannot override a registered model")
        return known
    base = Capabilities()
    if provider == "openai":
        # Preserve strict JSON for older or newer OpenAI models used through OPENAI_MODEL.
        base = variant(
            Capabilities(token_field="max_completion_tokens"),
            output_modes=OPENAI_TEXT.output_modes,
            caching="automatic",
            usage=OPENAI_TEXT.usage,
        )
    if provider == "moonshot":
        base = Capabilities(token_field="max_completion_tokens")
    if provider == "custom":
        base = variant(base, token_field=settings.custom_max_tokens_field)
        if (
            model == KILO_NEMOTRON
            and not profile
            and endpoint(settings, provider) in KILO_ENDPOINTS
        ):
            return variant(
                base,
                temperature=(0, 2),
                context_window=1_000_000,
                max_completion_tokens=131072,
                thinking="effort",
                thinking_default=False,
                can_disable_thinking=True,
                reasoning_efforts=("none",),
                output_modes=("json_schema", "json_object", "prompt_json"),
            )
        if model == KILO_MUSE and endpoint(settings, provider) in KILO_ENDPOINTS and not profile:
            return variant(
                base,
                temperature=(0, 2),
                context_window=1048576,
                max_completion_tokens=524288,
                thinking="always",
                thinking_default=True,
                reasoning_efforts=("minimal", "low", "medium", "high", "xhigh", "max"),
                output_modes=("json_schema", "json_object", "prompt_json"),
            )
    if provider == "openrouter":
        base = variant(base, caching="endpoint_dependent", usage=ROUTER.usage)
    if profile is None:
        return base
    if provider not in ("custom", "openrouter"):
        raise ConfigurationError(
            "Additional model profiles are supported for custom and openrouter"
        )
    allowed = {
        *SAMPLING,
        "context_window",
        "max_completion_tokens",
        "output_modes",
        "function_calls",
    }
    if provider == "openrouter":
        allowed |= {
            "thinking",
            "thinking_default",
            "can_disable_thinking",
            "thinking_budget",
            "reasoning_efforts",
            "sampling_requires_non_thinking",
        }
    if not isinstance(profile, dict) or set(profile) - allowed:
        raise ConfigurationError("AI_MODEL_PROFILES contains an unsupported capability")
    try:
        result = variant(base, **profile)
    except ValidationError:
        raise ConfigurationError("AI_MODEL_PROFILES contains an invalid capability value") from None
    if (
        "fixture" in result.output_modes
        or result.thinking not in (None, "router")
        or set(result.reasoning_efforts) - set(ROUTER.reasoning_efforts)
        or (result.thinking_budget or 0) > (ROUTER.thinking_budget or 0)
    ):
        raise ConfigurationError("AI_MODEL_PROFILES contains an unsupported capability value")
    return result


def endpoint(settings: Settings, provider: str) -> str:
    value = getattr(settings, f"{provider}_base_url").strip().rstrip("/")
    try:
        parts = urlsplit(value)
        valid = (
            parts.hostname
            and not (parts.username or parts.password or "@" in parts.netloc)
            and not (parts.query or parts.fragment or re.search(r"[?#\\\s]", value))
            and (
                parts.scheme == "https"
                or (
                    provider == "custom"
                    and parts.scheme == "http"
                    and settings.app_environment != "production"
                    and parts.hostname in ("localhost", "127.0.0.1", "::1")
                )
            )
        )
        _ = parts.port
    except ValueError:
        valid = False
    if not valid or value.endswith("/chat/completions"):
        raise ConfigurationError(f"Configure a valid {provider.upper()}_BASE_URL")
    return value


def endpoint_hash(value: str) -> str:
    return sha256(value.encode()).hexdigest()


def credential(settings: Settings, provider: str, alias: str) -> SecretStr | None:
    if alias == "default":
        key = getattr(settings, f"{provider}_api_key")
        return key if key and key.get_secret_value().strip() else None
    entry = settings.ai_credentials.get(alias)
    if entry is None:
        return None
    if "provider" not in entry or entry["provider"].get_secret_value() != provider:
        raise ConfigurationError("Credential alias is assigned to a different provider")
    key = entry.get("key")
    if key is None:
        raise ConfigurationError("Credential alias needs a string key")
    return key if key.get_secret_value().strip() else None


def output_modes(cap: Capabilities, thinking: bool | None) -> tuple[OutputMode, ...]:
    if cap.structured_requires_non_thinking and thinking is not False:
        return tuple(mode for mode in cap.output_modes if mode == "prompt_json")
    return cap.output_modes


def thinking_mode(config: Inference, cap: Capabilities) -> bool | None:
    if config.reasoning_effort:
        return config.reasoning_effort != "none"
    return config.thinking if config.thinking is not None else cap.thinking_default


def validate(config: Operation) -> Operation:
    cap = config.capabilities
    thinking = thinking_mode(config, cap)
    if config.adapter_version != ADAPTER_VERSION:
        raise ConfigurationError("Pinned provider adapter unavailable")
    if config.provider not in PROVIDERS or not NAME.fullmatch(config.model):
        raise ConfigurationError("Invalid provider or model")
    if config.provider == "fixture":
        if (
            config.model != "writing-fixture-1"
            or cap != FIXTURE
            or (config.endpoint_hash is not None or config.credential_alias is not None)
        ):
            raise ConfigurationError("Invalid fixture settings")
    elif (
        cap.transport != "chat_completions"
        or not re.fullmatch(r"[a-f\d]{64}", config.endpoint_hash or "")
        or not ALIAS.fullmatch(config.credential_alias or "")
    ):
        raise ConfigurationError("Invalid credential reference or endpoint")
    if config.provider == "openrouter" and (
        "/" not in config.model
        or config.model.split("/", 1)[0] == "openrouter"
        or config.model.endswith(":auto")
        or (config.model.endswith(":free") and not registered("openrouter", config.model))
    ):
        raise ConfigurationError("OpenRouter requires an explicit model without a routing alias")
    if config.thinking is not None and (
        not cap.thinking or (not config.thinking and not cap.can_disable_thinking)
    ):
        raise ConfigurationError("Requested thinking mode is unsupported")
    if config.thinking is True and cap.thinking == "effort" and not config.reasoning_effort:
        raise ConfigurationError("Thinking enabled requires an explicit REASONING_EFFORT")
    effort = config.reasoning_effort
    if effort and (
        effort not in cap.reasoning_efforts
        or (effort == "none" and not cap.can_disable_thinking)
        or (config.thinking is not None and config.thinking != (effort != "none"))
    ):
        raise ConfigurationError(
            "Requested reasoning effort is unsupported or conflicts with thinking"
        )
    if config.thinking_budget is not None and (
        not cap.thinking_budget
        or config.thinking_budget > cap.thinking_budget
        or config.thinking_budget >= config.max_completion_tokens
        or thinking is False
        or effort
        or (cap.thinking == "toggle" and thinking is not True)
    ):
        raise ConfigurationError("Thinking budget is unsupported or conflicts with other settings")
    for field in SAMPLING:
        value = getattr(config, field)
        if value is None:
            continue
        limits = getattr(cap, field)
        fixed = cap.fixed_temperature if field == "temperature" else None
        if (
            limits is None
            or (limits[0] is not None and value < limits[0])
            or (limits[1] is not None and value > limits[1])
            or (field in cap.exclusive_minimum and value == limits[0])
            or (field in cap.exclusive_maximum and value == limits[1])
            or (field in cap.sampling_requires_non_thinking and thinking is not False)
            or (field == "top_p" and cap.top_p_requires_thinking and thinking is not True)
            or (fixed and (thinking is None or value != fixed[int(thinking)]))
        ):
            raise ConfigurationError(f"{field} is unsupported or out of range for this mode")
    if (cap.max_completion_tokens and config.max_completion_tokens > cap.max_completion_tokens) or (
        cap.context_window and config.max_completion_tokens >= cap.context_window
    ):
        raise ConfigurationError("Completion token limit exceeds the model limit")
    if config.output_mode not in output_modes(cap, thinking):
        raise ConfigurationError(
            "Structured output mode is unsupported for this model or thinking mode"
        )
    return config


def resolve_operation(settings: Settings, operation: str) -> Operation:
    prefix = f"WRITING_{OPERATION_PREFIX[operation]}_"
    try:
        overrides = Overrides(_env_prefix=prefix)
    except ValidationError as exc:
        fields = ", ".join(
            prefix + item["loc"][0].upper()
            for item in exc.errors()
            if item["loc"] and isinstance(item["loc"][0], str)
        )
        raise ConfigurationError(f"Invalid operation settings: {fields}") from None
    default_provider = settings.ai_default_provider or settings.ai_provider or "openai"
    provider = overrides.provider or default_provider
    if provider not in PROVIDERS:
        raise ConfigurationError("Unknown provider")
    if provider == "fixture" and not overrides.provider:
        # A local fixture run can inherit live model and reasoning settings from
        # .env. They do not describe the synthetic scorer or its capabilities.
        overrides = Overrides.model_construct()
    legacy = getattr(settings, LEGACY_MODEL.get(operation, ""), "")
    model = (
        overrides.model
        or (legacy if provider == "openai" else "")
        or (settings.ai_default_model if provider == default_provider != "fixture" else "")
        or (
            "writing-fixture-1" if provider == "fixture" else getattr(settings, f"{provider}_model")
        )
    ).strip()
    if not model or not NAME.fullmatch(model):
        raise ConfigurationError("Set a valid model identifier")
    if provider == "fixture" and settings.app_environment == "production":
        raise ConfigurationError("Fixtures require a development or test environment")
    if provider == "fixture" and overrides.credential_alias:
        raise ConfigurationError("Fixture operations cannot use credentials")
    cap = capabilities(settings, provider, model)
    inference = overrides.model_dump(include=set(Inference.model_fields))
    # Keep documented mode defaults stable. Provider-managed parameters remain omitted.
    if (
        overrides.thinking is None
        and not overrides.reasoning_effort
        and not overrides.thinking_budget
    ):
        if cap.thinking in ("toggle", "effort"):
            inference["thinking"] = cap.thinking_default
    effective = Inference.model_validate(inference)
    modes = output_modes(cap, thinking_mode(effective, cap))
    price = settings.ai_pricing.get(f"{provider}/{model}")
    try:
        return validate(
            Operation(
                **inference,
                provider=provider,
                model=model,
                credential_alias=(overrides.credential_alias or "default")
                if provider != "fixture"
                else None,
                endpoint_hash=endpoint_hash(endpoint(settings, provider))
                if provider != "fixture"
                else None,
                capabilities=cap,
                max_completion_tokens=overrides.max_completion_tokens
                or settings.writing_max_completion_tokens,
                timeout_seconds=overrides.timeout_seconds or settings.writing_call_timeout_seconds,
                deadline_seconds=overrides.deadline_seconds
                or settings.writing_call_deadline_seconds,
                output_mode=(modes[0] if modes else "prompt_json")
                if overrides.output_mode == "auto"
                else overrides.output_mode,
                max_attempts=overrides.max_attempts or settings.writing_max_attempts_per_operation,
                price=Price.model_validate(price) if price is not None else None,
                router_zdr=provider == "openrouter" and settings.openrouter_zdr,
            )
        )
    except ValidationError:
        raise ConfigurationError("Invalid inference or pricing configuration") from None


def effective_operation(settings: Settings, operation: str, pinned: Operation) -> Operation:
    """Allow the configured successor only for retired Muse pins on the same Kilo gateway."""
    if (
        pinned.provider != "custom"
        or pinned.model != KILO_MUSE
        or endpoint(settings, "custom") not in KILO_ENDPOINTS
    ):
        return pinned
    replacement = resolve_operation(settings, operation)
    if (
        replacement.provider != pinned.provider
        or replacement.model != KILO_NEMOTRON
        or replacement.endpoint_hash != pinned.endpoint_hash
        or replacement.credential_alias != pinned.credential_alias
    ):
        return pinned
    return validate(
        pinned.model_copy(
            update={
                "model": replacement.model,
                "capabilities": replacement.capabilities,
                "thinking": None,
                "reasoning_effort": "none",
                "price": replacement.price,
            }
        )
    )


def bind(settings: Settings, config: Operation) -> tuple[str, SecretStr] | None:
    if config.provider == "fixture":
        if settings.app_environment == "production":
            raise ConfigurationError("Fixtures require a development or test environment")
        return None
    url = endpoint(settings, config.provider)
    if endpoint_hash(url) != config.endpoint_hash:
        raise ConfigurationError("Pinned provider endpoint unavailable")
    key = credential(settings, config.provider, config.credential_alias or "")
    if (
        key is None
        and config.provider == "custom"
        and config.model in (KILO_MUSE, KILO_NEMOTRON)
        and url in KILO_ENDPOINTS
        and config.credential_alias == "default"
    ):
        return url, SecretStr("")
    if key is None:
        raise ConfigurationError("Pinned provider credential unavailable")
    if not re.fullmatch(r"[!-~]+", key.get_secret_value()):
        raise ConfigurationError("Pinned provider credential has invalid characters")
    return url, key
