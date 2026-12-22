"""Wire conventions for the supported Chat Completions endpoints."""

import json
from dataclasses import dataclass
from typing import Any

from app.assessment.text_ai.configuration import ProviderError, RequestConfig


@dataclass(frozen=True)
class ChatAdapter:
    token_field: str
    fixed_fields: dict[str, Any]
    thinking_field: str | None = None
    reasoning_field: str | None = None
    budget_field: str | None = None

    def body(self, config: RequestConfig, messages, name, full_schema, strict_schema):
        token_field = config.token_field or self.token_field
        body = {
            "model": config.model,
            token_field: config.max_completion_tokens,
            "messages": messages,
            **self.fixed_fields,
            **config.sampling,
        }
        thinking_field = self.thinking_field or "thinking"
        reasoning_field = self.reasoning_field or "reasoning_effort"
        if thinking_field == "reasoning":
            if config.explicit_thinking is False:
                body["reasoning"] = (
                    {"enabled": False} if config.reasoning_effort else {"effort": "none"}
                )
            elif config.explicit_thinking is True:
                body["reasoning"] = {"enabled": True}
        elif config.explicit_thinking is not None:
            body[thinking_field] = (
                {"type": "enabled" if config.explicit_thinking else "disabled"}
                if self.thinking_field == "thinking"
                else config.explicit_thinking
            )
        if config.reasoning_effort:
            if reasoning_field == "reasoning":
                body.setdefault("reasoning", {})["effort"] = config.reasoning_effort
            else:
                body[reasoning_field] = config.reasoning_effort
        if config.thinking_budget is not None:
            body[self.budget_field or "thinking_budget"] = config.thinking_budget
        if config.output_mode in ("strict_json_schema", "json_schema"):
            strict = config.output_mode == "strict_json_schema"
            spec = {"name": name, "schema": strict_schema if strict else full_schema}
            if strict:
                spec["strict"] = True
            body["response_format"] = {"type": "json_schema", "json_schema": spec}
        elif config.output_mode == "function":
            strict = config.capability.function_strict
            function = {
                "name": name,
                "description": "Submit the completed assessment object.",
                "parameters": strict_schema if strict else full_schema,
            }
            if strict:
                function["strict"] = True
            body["tools"] = [{"type": "function", "function": function}]
            body["tool_choice"] = {"type": "function", "function": {"name": name}}
            if config.adapter in ("openai", "openrouter"):
                body["parallel_tool_calls"] = False
        else:
            if config.output_mode == "json_object":
                body["response_format"] = {"type": "json_object"}
            # Keep compiled instructions intact and keep the schema ahead of changing input data.
            schema_text = json.dumps(full_schema, ensure_ascii=False, separators=(",", ":"))
            body["messages"] = [
                {
                    **messages[0],
                    "content": (
                        messages[0]["content"] + "\n\nReturn only one JSON object conforming "
                        "to this JSON Schema. Do not wrap it in Markdown.\n" + schema_text
                    ),
                },
                *messages[1:],
            ]
        if config.web_search:
            body["plugins"] = [{"id": "web"}]
        extras = config.extra_parameters.copy()
        if config.adapter == "openrouter":
            body["provider"] = {
                **body.get("provider", {}),
                "require_parameters": config.capability.provider_require_parameters,
            }
        if config.adapter == "openrouter" and "provider" in extras:
            routing = extras.pop("provider")
            routing_defaults = body["provider"]
            if not isinstance(routing, dict) or routing_defaults.keys() & routing.keys():
                raise ProviderError("configuration", "request_parameters")
            body["provider"] = {**routing, **routing_defaults}
        reserved = {
            "model", "models", "messages", "stream", "n", "fallbacks", "route",
            "max_tokens", "max_completion_tokens", "response_format", "tools", "tool_choice",
            "parallel_tool_calls", "functions", "function_call",
        }
        if (body.keys() | reserved) & extras.keys():
            raise ProviderError("configuration", "request_parameters")
        return {**body, **extras}


ADAPTERS = {
    "openai": ChatAdapter(
        "max_completion_tokens", {"store": False}, reasoning_field="reasoning_effort"
    ),
    "deepseek": ChatAdapter(
        "max_tokens", {}, thinking_field="thinking", reasoning_field="reasoning_effort"
    ),
    "qwen": ChatAdapter(
        "max_completion_tokens",
        {},
        thinking_field="enable_thinking",
        budget_field="thinking_budget",
    ),
    "zai": ChatAdapter(
        "max_tokens", {}, thinking_field="thinking", reasoning_field="reasoning_effort"
    ),
    "moonshot": ChatAdapter("max_completion_tokens", {}, reasoning_field="reasoning_effort"),
    "openrouter": ChatAdapter(
        "max_tokens",
        {
            "provider": {"require_parameters": True, "allow_fallbacks": False},
        },
        thinking_field="reasoning",
        reasoning_field="reasoning",
    ),
    "custom": ChatAdapter("max_tokens", {}),
    "kilo": ChatAdapter("max_tokens", {}, thinking_field="reasoning", reasoning_field="reasoning"),
}
