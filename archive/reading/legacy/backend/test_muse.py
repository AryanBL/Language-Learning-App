r"""One OpenRouter reading-generation call; run inside the project's api container.

PowerShell (repository root):
    Get-Content -Raw .\test_muse.py | docker compose exec -T api python -
Bash (repository root):
    docker compose exec -T api python - < test_muse.py

Uses the running application's effective generation settings, including credentials,
proxy/CA environment, TLS verification, timeouts and the generation-only skill.
No database, review, refinement, output validation, preflight or retries.
"""

import asyncio
import json
import os
import re
import sys
from time import monotonic

import httpx
from pydantic import ValidationError

from app.assessment.reading.assembly import slot_table
from app.assessment.reading.bank import _config, _strict_schema
from app.assessment.reading.contracts import BLUEPRINT_VERSION
from app.assessment.reading.draft_contracts import GenerationDraft
from app.assessment.reading.skill import load_reading_skill, select_allocations
from app.assessment.text_ai.adapters import ADAPTERS
from app.assessment.text_ai.configuration import resolve_reading
from app.assessment.text_ai.transport import MAX_RESPONSE_BYTES
from app.config import get_settings

MODEL = "meta/muse-ember-1.1:free"
ENDPOINT = "https://openrouter.ai/api/v1/chat/completions"
LANGUAGE = "en"
BLUEPRINT = "screening"

# Keep the application's actual generation parameters. These are additional
# test-only safeguards: a free model, no fallback, and zero price caps.
# Leave the upstream unpinned, like the app; set MUSE_ROUTE=meta to pin Meta.


def print_body(raw):
    """Display model text verbatim, or the provider's error body."""
    text = bytes(raw).decode("utf-8", errors="replace")
    try:
        envelope = json.loads(text)
        choices = envelope.get("choices", [])
        if envelope.get("error") or not choices:
            print(text)
            return
        choice = choices[0]
        message = choice.get("message", {})
        if choice.get("finish_reason") is not None:
            print("Finish reason:", choice["finish_reason"])
        if choice.get("error") or message.get("refusal"):
            print(text)
            return
        content = message.get("content")
        if isinstance(content, str) and content.strip():
            print(content)
            return
        # Preserve the returned JSON arguments if the configured mode uses tools.
        for call in message.get("tool_calls") or []:
            arguments = call.get("function", {}).get("arguments")
            if isinstance(arguments, str):
                print(arguments)
                return
        print(text)
    except (ValueError, AttributeError, IndexError, TypeError):
        print(text)


async def run():
    started = monotonic()
    status = None
    key = ""
    try:
        config = resolve_reading(get_settings(), "generate")
        if config.provider != "openrouter" or config.model != MODEL:
            raise ValueError(
                "Set READING_GENERATION_PROVIDER=openrouter and "
                "READING_GENERATION_MODEL=" + MODEL + " in the app environment."
            )
        if config.endpoint != ENDPOINT:
            raise ValueError("This test requires the official OpenRouter HTTPS endpoint.")
        if config.credential is None:
            raise ValueError("OpenRouter generation credential is missing.")
        key = config.credential.get_secret_value()

        # Compile only the first LLM call's selected skill resources, as bank.generate does.
        ctx = load_reading_skill("generate", LANGUAGE, BLUEPRINT, BLUEPRINT_VERSION)
        allocations = select_allocations(ctx.blueprint, randomize=True)
        slots = slot_table(ctx, allocations)
        system = ctx.compile(families={f for row in allocations for f in row.families})
        data = {"operation": "generate", **_config(ctx), "slots": slots, "previous_content": []}
        messages = [
            {"role": "system", "content": system},
            {
                "role": "user",
                "content": json.dumps(data, ensure_ascii=False, separators=(",", ":")),
            },
        ]
        full_schema = GenerationDraft.model_json_schema()
        body = ADAPTERS["openrouter"].body(
            config, messages, GenerationDraft.__name__, full_schema, _strict_schema(full_schema)
        )
        body["provider"] = {
            **body["provider"],
            "allow_fallbacks": False,
            "max_price": {"prompt": 0, "completion": 0, "request": 0},
        }
        if route := os.environ.get("MUSE_ROUTE", "").strip():
            body["provider"]["only"] = [route]

        # Same network behavior as app.assessment.text_ai.transport._exchange:
        # HTTPX uses the container's existing HTTP(S)_PROXY, ALL_PROXY, NO_PROXY,
        # SSL_CERT_FILE and SSL_CERT_DIR; never disables certificate verification.
        timeout = httpx.Timeout(config.timeout_seconds, connect=min(5, config.timeout_seconds))
        headers = {"Accept": "application/json", "Authorization": "[redacted]" + key}
        remaining = config.deadline_seconds - (monotonic() - started)
        if remaining <= 0:
            raise TimeoutError("Request deadline exhausted before POST")
        async with asyncio.timeout(remaining):
            async with httpx.AsyncClient(
                timeout=timeout, follow_redirects=False, trust_env=True
            ) as client:
                async with client.stream(
                    "POST", config.endpoint, headers=headers, json=body
                ) as response:
                    status = response.status_code
                    print(f"HTTP {status} {response.reason_phrase}", flush=True)
                    raw = bytearray()
                    async for chunk in response.aiter_bytes():
                        if len(raw) + len(chunk) > MAX_RESPONSE_BYTES:
                            raise ValueError("Response exceeded the application's 2 MiB limit.")
                        raw.extend(chunk)
                    if not response.is_success:
                        print(
                            bytes(raw).decode("utf-8", errors="replace").replace(key, "[REDACTED]")
                        )
                        return 1
                    # No schema parsing or repair of the model's actual text.
                    print_body(bytes(raw).replace(key.encode(), b"[REDACTED]"))
                    return 0
    except Exception as exc:
        if status is None:
            print("HTTP: no response")
        # Avoid dumping configuration errors that could contain secret values.
        if isinstance(exc, httpx.HTTPError | TimeoutError | ValueError) and not isinstance(
            exc, ValidationError
        ):
            detail = re.sub(r"(https?://)[^/\s@]+@", r"\1[REDACTED]@", str(exc))
            if key:
                detail = detail.replace(key, "[REDACTED]")
            print(f"{type(exc).__name__}: {detail or 'Request timed out'}")
        else:
            print(f"{type(exc).__name__}: {getattr(exc, 'code', 'Generation setup failed')}")
        return 1


if __name__ == "__main__":
    sys.exit(asyncio.run(run()))
