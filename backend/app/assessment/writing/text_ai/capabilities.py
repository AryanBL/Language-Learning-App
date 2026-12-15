"""Versioned Chat Completions capabilities. Undeclared settings are rejected."""

import re
from typing import Literal

from pydantic import BaseModel, ConfigDict, PositiveInt, model_validator

PROVIDERS = ("openai", "deepseek", "qwen", "zai", "moonshot", "openrouter", "custom", "fixture")
ADAPTER_VERSION = 1
SAMPLING = ("temperature", "top_p", "top_k", "frequency_penalty", "presence_penalty")
OutputMode = Literal["json_schema", "json_object", "prompt_json", "fixture"]
Sampling = Literal["temperature", "top_p", "top_k", "frequency_penalty", "presence_penalty"]


class Capabilities(BaseModel):
    model_config = ConfigDict(
        frozen=True, extra="forbid", hide_input_in_errors=True, allow_inf_nan=False
    )

    transport: Literal["chat_completions", "fixture"] = "chat_completions"
    token_field: Literal["max_tokens", "max_completion_tokens"] = "max_tokens"
    temperature: tuple[float, float] | None = None
    top_p: tuple[float, float] | None = None
    top_k: tuple[int, int] | None = None
    frequency_penalty: tuple[float | None, float | None] | None = None
    presence_penalty: tuple[float, float] | None = None
    exclusive_minimum: tuple[Sampling, ...] = ()
    exclusive_maximum: tuple[Sampling, ...] = ()
    thinking: Literal["toggle", "always", "effort", "router"] | None = None
    thinking_default: bool | None = None
    can_disable_thinking: bool = False
    reasoning_efforts: tuple[str, ...] = ()
    thinking_budget: PositiveInt | None = None
    sampling_requires_non_thinking: tuple[Sampling, ...] = ()
    structured_requires_non_thinking: bool = False
    top_p_requires_thinking: bool = False
    fixed_temperature: tuple[float, float] | None = None  # disabled, enabled
    context_window: PositiveInt | None = None
    max_completion_tokens: PositiveInt | None = None
    output_modes: tuple[OutputMode, ...] = ("prompt_json",)
    function_calls: bool = False
    caching: Literal["automatic", "endpoint_dependent"] | None = None
    usage: tuple[str, ...] = ("input", "output", "total")

    @model_validator(mode="after")
    def consistent(self):
        for name in SAMPLING:
            limits = getattr(self, name)
            if limits is not None and None not in limits and limits[0] > limits[1]:
                raise ValueError("Invalid sampling interval")
        if not self.output_modes:
            raise ValueError("At least one output mode is required")
        return self


def variant(base: Capabilities, **fields) -> Capabilities:
    return Capabilities.model_validate({**base.model_dump(), **fields})


OPENAI_TEXT = Capabilities(
    token_field="max_completion_tokens",
    temperature=(0, 2),
    top_p=(0, 1),
    frequency_penalty=(-2, 2),
    presence_penalty=(-2, 2),
    output_modes=("json_schema", "json_object", "prompt_json"),
    function_calls=True,
    caching="automatic",
    usage=("input", "output", "total", "cached_input"),
)
GPT41 = variant(OPENAI_TEXT, context_window=1047576, max_completion_tokens=32768)
GPT5 = variant(
    OPENAI_TEXT,
    temperature=None,
    top_p=None,
    frequency_penalty=None,
    presence_penalty=None,
    thinking="always",
    thinking_default=True,
    reasoning_efforts=("minimal", "low", "medium", "high"),
    context_window=400000,
    max_completion_tokens=128000,
    usage=(*OPENAI_TEXT.usage, "reasoning"),
)
GPT52 = variant(
    GPT5,
    temperature=(0, 2),
    top_p=(0, 1),
    thinking="effort",
    thinking_default=False,
    can_disable_thinking=True,
    reasoning_efforts=("none", "low", "medium", "high", "xhigh"),
    sampling_requires_non_thinking=("temperature", "top_p"),
)
DEEPSEEK = Capabilities(
    temperature=(0, 2),
    top_p=(0, 1),
    exclusive_minimum=("top_p",),
    thinking="toggle",
    thinking_default=True,
    can_disable_thinking=True,
    reasoning_efforts=("none", "low", "high", "max"),
    sampling_requires_non_thinking=("temperature", "top_p"),
    context_window=1048576,
    max_completion_tokens=393216,
    output_modes=("json_object", "prompt_json"),
    function_calls=True,
    caching="automatic",
    usage=("input", "output", "total", "cached_input", "uncached_input", "reasoning"),
)
QWEN = Capabilities(
    token_field="max_completion_tokens",
    temperature=(0, 2),
    top_p=(0, 1),
    top_k=(0, 100),
    frequency_penalty=(None, None),
    presence_penalty=(-2, 2),
    exclusive_minimum=("top_p",),
    exclusive_maximum=("temperature",),
    thinking="toggle",
    thinking_default=True,
    can_disable_thinking=True,
    thinking_budget=81920,
    structured_requires_non_thinking=True,
    context_window=1000000,
    max_completion_tokens=65536,
    output_modes=("json_object", "prompt_json"),
    function_calls=True,
    caching="automatic",
    usage=("input", "output", "total", "cached_input", "cache_write", "reasoning"),
)
ZAI = Capabilities(
    temperature=(0, 1),
    top_p=(0.01, 1),
    thinking="toggle",
    thinking_default=True,
    can_disable_thinking=True,
    function_calls=True,
    caching="automatic",
    max_completion_tokens=131072,
    usage=("input", "output", "total", "cached_input"),
)
KIMI_K3 = Capabilities(
    token_field="max_completion_tokens",
    thinking="always",
    thinking_default=True,
    reasoning_efforts=("low", "high", "max"),
    context_window=1048576,
    max_completion_tokens=1048576,
    output_modes=("json_schema", "json_object", "prompt_json"),
    function_calls=True,
    caching="automatic",
    usage=("input", "output", "total", "cached_input", "cache_write", "reasoning"),
)
KIMI_K26 = variant(
    KIMI_K3,
    temperature=(0, 1),
    fixed_temperature=(0.6, 1.0),
    thinking="toggle",
    can_disable_thinking=True,
    reasoning_efforts=(),
    context_window=262144,
    max_completion_tokens=None,
    output_modes=("json_object", "prompt_json"),
)
ROUTER = Capabilities(
    temperature=(0, 2),
    top_p=(0, 1),
    top_k=(0, 100),
    frequency_penalty=(-2, 2),
    presence_penalty=(-2, 2),
    thinking="router",
    can_disable_thinking=True,
    reasoning_efforts=("none", "minimal", "low", "medium", "high", "xhigh", "max"),
    thinking_budget=128000,
    output_modes=("json_schema", "json_object", "prompt_json"),
    function_calls=True,
    caching="endpoint_dependent",
    usage=("input", "output", "total", "cached_input", "cache_write", "reasoning", "cost"),
)
FIXTURE = Capabilities(transport="fixture", output_modes=("fixture",), usage=())

REGISTRY = {
    "openai": {
        **dict.fromkeys(("gpt-4.1", "gpt-4.1-mini", "gpt-4.1-nano"), GPT41),
        "gpt-4o": variant(OPENAI_TEXT, context_window=128000, max_completion_tokens=16384),
        "gpt-4o-mini": variant(OPENAI_TEXT, context_window=128000, max_completion_tokens=16384),
        **dict.fromkeys(("gpt-5", "gpt-5-mini", "gpt-5-nano"), GPT5),
        "gpt-5.2": GPT52,
    },
    "deepseek": {
        "deepseek-flash": variant(
            DEEPSEEK,
            top_p=(0.95, 1),
            exclusive_minimum=(),
            sampling_requires_non_thinking=("temperature",),
            top_p_requires_thinking=True,
        ),
        "deepseek-v4-pro": DEEPSEEK,
    },
    "qwen": {"qwen3.5-plus": QWEN, "qwen3.5-flash": QWEN},
    "zai": {
        "glm-4.7": ZAI,
        "glm-5": variant(ZAI, context_window=202752, max_completion_tokens=131072),
        "glm-5.3-flash": variant(
            ZAI,
            thinking="always",
            can_disable_thinking=False,
            output_modes=("json_object", "prompt_json"),
            reasoning_efforts=("low", "high", "max"),
        ),
    },
    "moonshot": {
        "kimi-k2.6": KIMI_K26,
        "kimi-k3": KIMI_K3,
        "kimi-k3.1-pro": KIMI_K3,
        "kimi-k3.1-pro-highspeed": KIMI_K3,
    },
    "openrouter": {
        "z-ai/glm-5.3:free": variant(
            ROUTER,
            context_window=1048576,
            max_completion_tokens=943718,
            can_disable_thinking=False,
            reasoning_efforts=("low", "high", "max"),
            thinking_budget=None,
        ),
        "meta/muse-ember-1.1:free": variant(
            ROUTER,
            context_window=1048576,
            max_completion_tokens=524288,
            can_disable_thinking=False,
            reasoning_efforts=("minimal", "low", "medium", "high", "xhigh", "max"),
            thinking_budget=None,
            frequency_penalty=None,
            presence_penalty=None,
        ),
        "openai/gpt-4.1-mini": variant(
            GPT41,
            token_field="max_tokens",
            caching="endpoint_dependent",
            usage=ROUTER.usage,
        ),
    },
    "custom": {},
    "fixture": {"writing-fixture-1": FIXTURE},
}


def registered(provider: str, model: str) -> Capabilities | None:
    models = REGISTRY[provider]
    if model in models:
        return models[model]
    if provider in ("openai", "qwen"):
        return models.get(re.sub(r"-20\d\d-\d\d-\d\d$", "", model))
    return None
