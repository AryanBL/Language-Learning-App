"""A small registry of documented Chat Completions model profiles."""

from dataclasses import dataclass, replace
from typing import get_args

from app.config import PROVIDERS


@dataclass(frozen=True)
class Bounds:
    low: float
    high: float
    include_low: bool = True
    include_high: bool = True

    def accepts(self, value: float) -> bool:
        lower = self.low <= value if self.include_low else self.low < value
        upper = value <= self.high if self.include_high else value < self.high
        return lower and upper


@dataclass(frozen=True)
class Capability:
    transport: str = "chat_completions"
    context_window: int | None = None
    max_output_tokens: int | None = None
    temperature: Bounds | None = None
    default_temperature: float | None = None
    top_p: Bounds | None = None
    top_k: Bounds | None = None
    frequency_penalty: Bounds | None = None
    presence_penalty: Bounds | None = None
    thinking_default: bool | None = None
    accepts_thinking_toggle: bool = False
    can_disable_thinking: bool = False
    reasoning_efforts: tuple[str, ...] = ()
    default_reasoning_effort: str | None = None
    thinking_budget_max: int | None = None
    sampling_unavailable_in_thinking: tuple[str, ...] = ()
    top_p_in_thinking: Bounds | None = None
    output_modes: tuple[str, ...] = ("prompt_json",)
    thinking_output_modes: tuple[str, ...] | None = None
    prompt_caching: str = "unknown"
    usage_fields: tuple[str, ...] = ("tokens",)
    model_alias_for: str | None = None
    function_strict: bool = False
    provider_require_parameters: bool = True


STRICT = ("strict_json_schema", "json_schema", "json_object", "function", "prompt_json")
SAMPLING = Bounds(0, 2)
PROBABILITY = Bounds(0, 1)
PENALTY = Bounds(-2, 2)
OPENAI_USAGE = ("tokens", "cache_read", "reasoning")
ROUTER_USAGE = (*OPENAI_USAGE, "cache_write", "cost")
GENERIC_CHAT = Capability(usage_fields=(*ROUTER_USAGE, "cache_miss", "legacy_cached_tokens"))
OPENAI_CHAT = Capability(
    temperature=SAMPLING,
    default_temperature=1.0,
    top_p=PROBABILITY,
    frequency_penalty=PENALTY,
    presence_penalty=PENALTY,
    output_modes=STRICT,
    prompt_caching="automatic",
    usage_fields=OPENAI_USAGE,
    function_strict=True,
)
GPT41 = replace(OPENAI_CHAT, context_window=1047576, max_output_tokens=32768)
GPT4O = replace(OPENAI_CHAT, context_window=128000, max_output_tokens=16384)
GPT5_MINI = Capability(
    context_window=400000,
    max_output_tokens=128000,
    thinking_default=True,
    reasoning_efforts=("minimal", "low", "medium", "high"),
    default_reasoning_effort="medium",
    output_modes=STRICT,
    prompt_caching="automatic",
    usage_fields=OPENAI_USAGE,
    function_strict=True,
)
DEEPSEEK_FLASH = Capability(
    context_window=1000000,
    max_output_tokens=393216,
    temperature=SAMPLING,
    thinking_default=True,
    accepts_thinking_toggle=True,
    can_disable_thinking=True,
    reasoning_efforts=("low", "high", "max"),
    default_reasoning_effort="high",
    sampling_unavailable_in_thinking=("temperature",),
    top_p_in_thinking=Bounds(0.95, 1),
    output_modes=("json_object", "function", "prompt_json"),
    prompt_caching="automatic",
    usage_fields=("tokens", "cache_read", "cache_miss", "reasoning"),
)
QWEN_35 = Capability(
    context_window=1000000,
    max_output_tokens=65536,
    temperature=Bounds(0, 2, include_high=False),
    top_p=Bounds(0, 1, include_low=False),
    top_k=Bounds(0, 100),
    frequency_penalty=PENALTY,
    presence_penalty=PENALTY,
    thinking_default=True,
    accepts_thinking_toggle=True,
    can_disable_thinking=True,
    thinking_budget_max=81920,
    output_modes=("json_object", "prompt_json"),
    thinking_output_modes=("prompt_json",),
    prompt_caching="automatic",
    usage_fields=("tokens", "cache_read", "cache_write", "reasoning"),
)
KIMI = Capability(
    context_window=1000000,
    thinking_default=True,
    reasoning_efforts=("low", "high", "max"),
    default_reasoning_effort="max",
    output_modes=("strict_json_schema", "json_object", "prompt_json"),
    prompt_caching="automatic",
    usage_fields=("tokens", "cache_read", "cache_write", "legacy_cached_tokens", "reasoning"),
)
GLM53 = Capability(
    context_window=1000000,
    max_output_tokens=131072,
    temperature=Bounds(0, 1),
    default_temperature=1.0,
    top_p=Bounds(0.01, 1),
    thinking_default=True,
    accepts_thinking_toggle=True,
    reasoning_efforts=("low", "high", "max"),
    default_reasoning_effort="max",
    output_modes=("json_object", "prompt_json"),
    prompt_caching="automatic",
    usage_fields=("tokens", "cache_read"),
)

MODELS = {
    "openai": {
        "gpt-4.1": GPT41,
        "gpt-4.1-mini": GPT41,
        "gpt-4.1-nano": GPT41,
        "gpt-4.1-mini-2025-04-14": GPT41,
        "gpt-4o": GPT4O,
        "gpt-4o-mini": GPT4O,
        "gpt-5-mini": GPT5_MINI,
        "gpt-5-mini-2025-08-07": GPT5_MINI,
    },
    "deepseek": {
        "deepseek-flash": DEEPSEEK_FLASH,
        "deepseek-v4-flash": replace(DEEPSEEK_FLASH, model_alias_for="deepseek-flash"),
        "deepseek-v4.1-flash": DEEPSEEK_FLASH,
        "deepseek-v4-flash-vision-exp": replace(DEEPSEEK_FLASH, model_alias_for="deepseek-flash"),
        "deepseek-v4-pro": replace(
            DEEPSEEK_FLASH,
            top_p=PROBABILITY,
            top_p_in_thinking=None,
            sampling_unavailable_in_thinking=("temperature", "top_p"),
        ),
    },
    "qwen": {"qwen3.5-plus": QWEN_35},
    "zai": {"glm-5.3": GLM53},
    "moonshot": {"kimi-k3.1-pro": KIMI, "kimi-k3.1-pro-highspeed": KIMI, "kimi-k3": KIMI},
    "openrouter": {
        "z-ai/glm-5.3:free": Capability(
            temperature=Bounds(0, 1),
            default_temperature=1.0,
            top_p=Bounds(0.01, 1),
            thinking_default=True,
            accepts_thinking_toggle=True,
            reasoning_efforts=("low", "high", "max"),
            output_modes=("strict_json_schema", "json_schema", "json_object", "prompt_json"),
            usage_fields=ROUTER_USAGE,
        ),
        "meta/muse-ember-1.1:free": Capability(
            context_window=1048576,
            max_output_tokens=524288,
            temperature=SAMPLING,
            default_temperature=1.0,
            thinking_default=True,
            reasoning_efforts=("minimal", "low", "medium", "high", "xhigh", "max"),
            default_reasoning_effort="max",
            output_modes=(
                "strict_json_schema",
                "json_schema",
                "json_object",
                "function",
                "prompt_json",
            ),
            prompt_caching="unknown",
            usage_fields=ROUTER_USAGE,
            function_strict=True,
        ),
        "nvidia/nemotron-3-ultra-550b-a55b:free": Capability(
            context_window=262144,
            max_output_tokens=235929,
            temperature=SAMPLING,
            default_temperature=1.0,
            thinking_default=True,
            reasoning_efforts=("none", "medium", "high"),
            default_reasoning_effort="high",
            output_modes=("prompt_json",),
            usage_fields=ROUTER_USAGE,
        ),
        "nvidia/nemotron-3.5-super-vl:free": Capability(
            context_window=1000000,
            max_output_tokens=131072,
            accepts_thinking_toggle=True,
            can_disable_thinking=True,
            temperature=SAMPLING,
            output_modes=STRICT,
            prompt_caching="unknown",
            usage_fields=ROUTER_USAGE,
            function_strict=True,
        ),
        "nvidia/nemotron-3.5-lightning:free": Capability(
            context_window=1000000,
            max_output_tokens=65536,
            temperature=SAMPLING,
            accepts_thinking_toggle=True,
            can_disable_thinking=True,
            output_modes=("prompt_json", "json_object"),
            prompt_caching="unknown",
            usage_fields=ROUTER_USAGE,
        ),
        "recursive/flint-v1.1:free": Capability(
            context_window=262144,
            max_output_tokens=235929,
            temperature=SAMPLING,
            thinking_default=True,
            accepts_thinking_toggle=True,
            reasoning_efforts=("low", "high"),
            default_reasoning_effort="low",
            output_modes=STRICT,
            prompt_caching="unknown",
            usage_fields=ROUTER_USAGE,
            function_strict=True,
            provider_require_parameters=False,
        ),
        "openai/gpt-4.1-mini": replace(
            GPT41,
            usage_fields=ROUTER_USAGE,
            prompt_caching="routed",
            default_temperature=None,
            output_modes=("strict_json_schema", "function", "prompt_json"),
        ),
        "openai/gpt-5-mini": replace(
            GPT5_MINI,
            usage_fields=ROUTER_USAGE,
            prompt_caching="routed",
            output_modes=("strict_json_schema", "function", "prompt_json"),
        ),
    },
    "custom": {},
    "fixture": {
        "synthetic-v1": Capability(
            transport="fixture", output_modes=("fixture",), usage_fields=(), prompt_caching="none"
        )
    },
}

CUSTOM_PROFILES = {
    "chat": GENERIC_CHAT,
    "json_object": Capability(output_modes=("json_object", "prompt_json")),
    "json_schema": Capability(output_modes=("json_schema", "json_object", "prompt_json")),
    "strict": replace(
        OPENAI_CHAT, default_temperature=None, prompt_caching="unknown", usage_fields=("tokens",)
    ),
    "vllm": Capability(
        temperature=SAMPLING,
        top_p=Bounds(0, 1, include_low=False),
        top_k=Bounds(1, 2147483647),
        frequency_penalty=PENALTY,
        presence_penalty=PENALTY,
        output_modes=("json_schema", "json_object", "prompt_json"),
    ),
    # Kilo's free Lightning route does not advertise structured response formats.
    "kilo-nemotron-lightning-free": Capability(
        context_window=1000000,
        max_output_tokens=65536,
        temperature=SAMPLING,
        thinking_default=True,
        accepts_thinking_toggle=True,
        can_disable_thinking=True,
        output_modes=("prompt_json", "json_object"),
        usage_fields=("tokens",),
    ),
    "kilo-nemotron-super-vl-free": Capability(
        context_window=1000000,
        max_output_tokens=131072,
        temperature=SAMPLING,
        accepts_thinking_toggle=True,
        can_disable_thinking=True,
        output_modes=("strict_json_schema", "json_schema", "json_object", "prompt_json"),
        function_strict=True,
        usage_fields=("tokens",),
    ),
}

# Kilo profiles are specific to its gateway, since "custom" can use other endpoints.
KILO_BASE_URLS = frozenset({"https://api.kilo.ai/api/gateway", "https://ai-gateway.kilo.ai/api/v1"})
KILO_FREE_MODELS = {
    "z-ai/glm-5.3:free": Capability(
        context_window=1048576,
        max_output_tokens=943718,
        temperature=Bounds(0, 1),
        default_temperature=1.0,
        top_p=Bounds(0.01, 1),
        thinking_default=True,
        accepts_thinking_toggle=True,
        reasoning_efforts=("low", "high", "max"),
        output_modes=("strict_json_schema", "json_schema", "json_object", "prompt_json"),
        usage_fields=ROUTER_USAGE,
    ),
    "meta/muse-ember-1.1:free": MODELS["openrouter"]["meta/muse-ember-1.1:free"],
    "nvidia/nemotron-3.5-lightning:free": CUSTOM_PROFILES["kilo-nemotron-lightning-free"],
    "nvidia/nemotron-3.5-super-vl:free": CUSTOM_PROFILES["kilo-nemotron-super-vl-free"],
    "nvidia/nemotron-3-ultra-550b-a55b:free": Capability(
        context_window=1000000,
        max_output_tokens=65536,
        temperature=SAMPLING,
        top_p=PROBABILITY,
        thinking_default=True,
        accepts_thinking_toggle=True,
        can_disable_thinking=True,
        reasoning_efforts=("medium", "high"),
        output_modes=("prompt_json",),
    ),
}

BASE_URLS: dict[str, str] = {
    "openai": "https://api.openai.com/v1",
    "deepseek": "https://api.deepseek.com",
    "qwen": "https://dashscope-intl.aliyuncs.com/compatible-mode/v1",
    "zai": "https://api.z.ai/api/paas/v4",
    "moonshot": "https://api.moonshot.ai/v1",
    "openrouter": "https://openrouter.ai/api/v1",
}
PROVIDER_NAMES: tuple[str, ...] = get_args(PROVIDERS)
