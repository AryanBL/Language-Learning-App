"""One-call Muse Ember experiments for the English screening blueprint.

Run from the repository root in an environment that can import the backend:
    python test_muse_experiments.py --test T1

Each invocation sends exactly one inference request. No retry, validation,
review, refinement, or repair is performed.
"""

import argparse
import asyncio
import base64
import copy
import json
import re
import sys
from datetime import UTC, datetime
from pathlib import Path
from time import monotonic

ROOT = Path(__file__).resolve().parent
if ROOT.name == "backend" and (ROOT.parent / "backend" / "app").is_dir():
    ROOT = ROOT.parent
BACKEND = ROOT / "backend"
sys.path.insert(0, str(BACKEND))

MODEL = "meta/muse-ember-1.1:free"
ENDPOINT = "https://openrouter.ai/api/v1/chat/completions"
LANGUAGE = "en"
BLUEPRINT = "screening"
FAMILY_DEFS = {
    "MULTIPLE_CHOICE": "DraftMultipleChoice",
    "TRUE_FALSE_NOT_GIVEN": "DraftTFNG",
    "MATCHING_HEADINGS": "DraftMatching",
    "SENTENCE_COMPLETION": "DraftExtractive",
    "SHORT_ANSWER": "DraftExtractive",
    "REFERENCE_IDENTIFICATION": "DraftReference",
}


def _narrowed_question_schema(full_schema, slots):
    defs = full_schema["$defs"]
    prefix = []
    for row in slots:
        for question in row["questions"]:
            definition = copy.deepcopy(defs[FAMILY_DEFS[question["family"]]])
            definition["properties"]["slot"] = {"type": "string", "enum": [question["slot"]]}
            definition["properties"]["family"] = {"type": "string", "enum": [question["family"]]}
            prefix.append(definition)
    full_schema["properties"]["questions"] = {
        "type": "array",
        "prefixItems": prefix,
        "minItems": len(prefix),
        "maxItems": len(prefix),
    }
    full_schema["$defs"]["DraftPassage"]["properties"]["slot"] = {
        "type": "string",
        "enum": [row["slot"] for row in slots],
    }


def _strip_deterministic_fields(schema):
    """T2 removes slots/family labels/rationale already defined by the request."""
    schema["properties"].pop("rationale", None)
    schema["required"] = [name for name in schema["required"] if name != "rationale"]
    passage = schema["$defs"]["DraftPassage"]
    passage["properties"].pop("slot", None)
    passage["required"] = [name for name in passage["required"] if name != "slot"]
    question_array = schema["properties"]["questions"]
    for question in question_array.get("prefixItems", []):
        for key in ("slot", "family"):
            question["properties"].pop(key, None)
            question["required"] = [name for name in question["required"] if name != key]


def _short_skill(slots):
    lines = [
        "Create the requested English screening reading content. Return only the JSON object.",
        "Write two independent passages at the blueprint's specified band and word range.",
        "Use only the supplied slot allocations; keep every answer explicitly supported "
        "by its passage.",
        "For each question, follow its allocated family and competency. Use concise, "
        "unambiguous wording.",
        "Use exact paragraph references and evidence excerpts copied verbatim from the passage.",
        "Avoid outside knowledge, trick questions, stereotypes, and unsupported inferences.",
        "Passages and question slots:",
        json.dumps(slots, ensure_ascii=False, separators=(",", ":")),
    ]
    return "\n".join(lines)


def _arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test", required=True, choices=("T1", "T2", "T3", "T4", "T5", "T6"))
    parser.add_argument("--model", help="Alternative OpenRouter model; required for T6 only.")
    args = parser.parse_args()
    if args.test == "T6":
        if not args.model:
            parser.error("T6 requires --model with an explicitly selected model ID")
    elif args.model:
        parser.error("--model is available only with --test T6")
    return args


def _artifact_paths(test):
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    directory = ROOT / "artifacts" / "muse-experiments" / f"{stamp}-{test}"
    directory.mkdir(parents=True, exist_ok=False)
    return directory / "request.json", directory / "response.json"


async def run(args):
    started = monotonic()
    status = None
    key = ""
    try:
        # Delay application imports until after argparse so --help works without
        # loading the network stack. The inference path still uses app settings.
        import httpx

        from app.assessment.reading.assembly import slot_table
        from app.assessment.reading.bank import _config, _strict_schema
        from app.assessment.reading.contracts import BLUEPRINT_VERSION
        from app.assessment.reading.draft_contracts import GenerationDraft
        from app.assessment.reading.skill import load_reading_skill, select_allocations
        from app.assessment.text_ai.adapters import ADAPTERS
        from app.assessment.text_ai.configuration import resolve_reading
        from app.assessment.text_ai.transport import MAX_RESPONSE_BYTES
        from app.config import get_settings

        request_path, response_path = _artifact_paths(args.test)
        config = resolve_reading(get_settings(), "generate")
        if config.provider != "openrouter" or config.model != MODEL:
            raise ValueError(f"Set reading generation to OpenRouter and {MODEL}.")
        if config.endpoint != ENDPOINT:
            raise ValueError("This experiment requires the official OpenRouter HTTPS endpoint.")
        if config.credential is None:
            raise ValueError("OpenRouter generation credential is missing.")
        if config.output_mode != "strict_json_schema" or config.max_completion_tokens != 12000:
            raise ValueError("Generation must use strict JSON Schema and 12000 max tokens.")
        if config.sampling.get("temperature") != 0.25 or config.reasoning_effort != "low":
            raise ValueError("Generation must use temperature 0.25 and low reasoning effort.")
        key = config.credential.get_secret_value()

        ctx = load_reading_skill("generate", LANGUAGE, BLUEPRINT, BLUEPRINT_VERSION)
        # Stable selection ensures every run uses identical allocation slots.
        allocations = select_allocations(ctx.blueprint, randomize=False)
        slots = slot_table(ctx, allocations)
        if args.test == "T5":
            slots = slots[:1]
            slots[0]["questions"] = slots[0]["questions"][:4]

        schema = copy.deepcopy(GenerationDraft.model_json_schema())
        if args.test in {"T1", "T2", "T3", "T4", "T5", "T6"}:
            _narrowed_question_schema(schema, slots)
        if args.test in {"T2", "T3", "T4", "T5", "T6"}:
            _strip_deterministic_fields(schema)
        if args.test == "T5":
            schema["properties"]["passages"]["minItems"] = 1
            schema["properties"]["passages"]["maxItems"] = 1
            schema["properties"]["questions"]["minItems"] = 4
            schema["properties"]["questions"]["maxItems"] = 4

        default_system = ctx.compile(
            families={q["family"] for row in slots for q in row["questions"]}
        )
        system = default_system if args.test == "T1" else _short_skill(slots)
        payload_slots = slots
        data = {
            "operation": "generate",
            **_config(ctx),
            "slots": payload_slots,
            "previous_content": [],
        }
        messages = [
            {"role": "system", "content": system},
            {
                "role": "user",
                "content": json.dumps(data, ensure_ascii=False, separators=(",", ":")),
            },
        ]

        request_config = config
        if args.test == "T4":
            from dataclasses import replace

            request_config = replace(config, reasoning_effort="medium")
        body = ADAPTERS["openrouter"].body(
            request_config, messages, GenerationDraft.__name__, schema, _strict_schema(schema)
        )
        if args.test == "T6":
            body["model"] = args.model
        body["provider"] = {
            **body["provider"],
            "allow_fallbacks": False,
            "max_price": {"prompt": 0, "completion": 0, "request": 0},
            "only": ["meta"],
        }

        # Save the request body and non-secret headers before the single POST.
        request_path.write_text(
            json.dumps(
                {
                    "method": "POST",
                    "url": config.endpoint,
                    "headers": {"Accept": "application/json", "Authorization": "Bearer [REDACTED]"},
                    "body": body,
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        timeout = httpx.Timeout(config.timeout_seconds, connect=min(5, config.timeout_seconds))
        headers = {"Accept": "application/json", "Authorization": "Bearer " + key}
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
                    raw = bytearray()
                    async for chunk in response.aiter_bytes():
                        if len(raw) + len(chunk) > MAX_RESPONSE_BYTES:
                            raise ValueError("Response exceeded the application's 2 MiB limit.")
                        raw.extend(chunk)
        raw_response = bytes(raw)
        response_path.write_text(
            json.dumps(
                {
                    "http_status": status,
                    "raw_body": raw_response.decode("utf-8", errors="replace"),
                    "raw_body_base64": base64.b64encode(raw_response).decode("ascii"),
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        print(f"HTTP {status} {response.reason_phrase}")
        try:
            envelope = json.loads(raw_response)
            choice = (envelope.get("choices") or [None])[0]
            finish = choice.get("finish_reason") if choice else None
            print("Finish reason:", finish)
            if not response.is_success:
                print(raw_response.decode("utf-8", errors="replace").replace(key, "[REDACTED]"))
            elif choice:
                message = choice.get("message", {})
                content = message.get("content")
                if isinstance(content, str):
                    print(content)
                else:
                    print(raw_response.decode("utf-8", errors="replace").replace(key, "[REDACTED]"))
            else:
                print(raw_response.decode("utf-8", errors="replace").replace(key, "[REDACTED]"))
        except (ValueError, AttributeError, IndexError, TypeError):
            print("Finish reason: unavailable")
            print(raw_response.decode("utf-8", errors="replace").replace(key, "[REDACTED]"))
        return 0 if response.is_success else 1
    except Exception as exc:
        if status is None:
            print("HTTP: no response")
        detail = re.sub(r"(https?://)[^/\s@]+@", r"\1[REDACTED]@", str(exc))
        if key:
            detail = detail.replace(key, "[REDACTED]")
        print(f"{type(exc).__name__}: {detail or 'Request failed'}")
        return 1


if __name__ == "__main__":
    args = _arguments()
    project_python = BACKEND / ".venv" / "bin" / "python"
    if project_python.is_file() and Path(sys.executable).resolve() != project_python.resolve():
        import subprocess

        sys.exit(
            subprocess.call([str(project_python), str(Path(__file__).resolve()), *sys.argv[1:]])
        )
    sys.exit(asyncio.run(run(args)))
