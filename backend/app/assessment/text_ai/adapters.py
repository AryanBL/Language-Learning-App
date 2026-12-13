"""Wire conventions for the supported Chat Completions endpoints."""

import json
from dataclasses import dataclass
from typing import Any

from app.assessment.text_ai.configuration import RequestConfig


@dataclass(frozen=True)
class ChatAdapter:
    token_field: str
    fixed_fields: dict[str, Any]
    thinking_field: str | None = None
    reasoning_field: str | None = None
    budget_field: str | None = None

    def body(self, config: RequestConfig, messages, name, full_schema, strict_schema):
        token_field = (
            config.settings.custom_max_tokens_field
            if config.provider == "custom"
            else self.token_field
        )
        body = {
            "model": config.model,
            token_field: config.max_completion_tokens,
            "messages": messages,
            **self.fixed_fields,
            **config.sampling,
        }
        if self.thinking_field == "reasoning":
            if config.explicit_thinking is False:
                body["reasoning"] = {"effort": "none"}
            elif config.explicit_thinking is True and not config.reasoning_effort:
                body["reasoning"] = {"enabled": True}
        elif self.thinking_field and config.explicit_thinking is not None:
            body[self.thinking_field] = (
                config.explicit_thinking
                if self.thinking_field == "enable_thinking"
                else {"type": "enabled" if config.explicit_thinking else "disabled"}
            )
        if self.reasoning_field and config.reasoning_effort:
            body[self.reasoning_field] = (
                {"effort": config.reasoning_effort}
                if self.reasoning_field == "reasoning"
                else config.reasoning_effort
            )
        if self.budget_field and config.thinking_budget is not None:
            body[self.budget_field] = config.thinking_budget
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
            if config.provider in ("openai", "openrouter"):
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
        return body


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
        reasoning_field="reasoning",
    ),
    "custom": ChatAdapter(
        "max_tokens", {}, thinking_field="reasoning", reasoning_field="reasoning"
    ),
}
