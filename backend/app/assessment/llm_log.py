"""Private diagnostic traces. No HTTP headers or payloads in application logs."""

import json
import logging
import re
from contextlib import contextmanager
from contextvars import ContextVar
from datetime import UTC, datetime
from functools import wraps
from pathlib import Path
from time import monotonic
from uuid import uuid4

from app.assessment import attempt_log
from app.assessment.text_ai.configuration import credential_secrets
from app.config import get_settings
from app.rotating_log import append_rotating

_context: ContextVar[dict | None] = ContextVar("diagnostic_trace", default=None)
_auth = re.compile(r"(?i)\bbearer\s+[^\s\"\\,]+")
_sensitive = re.compile(r"(?i)(authorization|api[-_]?key|password|access_token|secret|cookie)$")
_embedded = re.compile(
    r'(?i)("(?:authorization|api[-_]?key|password|access_token|secret|cookie)"\s*:\s*")'
    r'(?:\\.|[^"\\])*"'
)


def _clean(value, secrets):
    if isinstance(value, dict):
        return {
            _clean(k, secrets): "[redacted]" if _sensitive.search(str(k)) else _clean(v, secrets)
            for k, v in value.items()
        }
    if isinstance(value, list | tuple):
        return [_clean(v, secrets) for v in value]
    if isinstance(value, str):
        for secret in secrets:
            value = value.replace(secret, "[redacted]")
            value = value.replace(json.dumps(secret, ensure_ascii=False)[1:-1], "[redacted]")
        return _embedded.sub(r'\1[redacted]"', _auth.sub("Bearer [redacted]", value))
    return value


def local_timestamp():
    """Local system wall clock, with the host timezone offset, to milliseconds."""
    return datetime.now().astimezone().isoformat(timespec="milliseconds")


def new_trace_id():
    """A readable, sortable correlation ID stamped with the local system time."""
    stamp = datetime.now().astimezone().strftime("%Y%m%dT%H%M%S%z")
    return f"{stamp}-{uuid4().hex}"


def _request_details(body):
    """Small, safe request summary for metadata logs and call artifacts."""
    if not isinstance(body, dict):
        return {}
    details = {}
    messages = body.get("messages")
    if isinstance(messages, list):
        details["message_count"] = len(messages)
        details["message_roles"] = [
            item.get("role") for item in messages if isinstance(item, dict)
        ]
        details["prompt_chars"] = sum(
            len(item.get("content"))
            for item in messages
            if isinstance(item, dict) and isinstance(item.get("content"), str)
        )
    for key in (
        "model",
        "stream",
        "max_tokens",
        "max_completion_tokens",
        "temperature",
        "top_p",
        "stop",
        "seed",
        "reasoning",
        "reasoning_effort",
        "thinking",
        "thinking_budget",
        "enable_thinking",
    ):
        if body.get(key) is not None:
            details[key] = body[key]
    for key in ("tools", "tool_choice"):
        if body.get(key) is not None:
            details[key] = body[key] if key == "tool_choice" else len(body[key])
    response_format = body.get("response_format")
    if isinstance(response_format, dict):
        details["response_format_type"] = response_format.get("type")
        schema = response_format.get("json_schema")
        if isinstance(schema, dict):
            details["response_format_name"] = schema.get("name")
            details["response_format_strict"] = schema.get("strict")
    return details


def _append(path, record, settings):
    # The API and bank worker share a mount; lock across rotations as well as writes.
    append_rotating(
        path,
        record,
        max_bytes=settings.diagnostic_llm_log_bytes,
        backups=settings.diagnostic_llm_log_backups,
    )


def event(name, *, payload=None, failed=False, **fields):
    ctx = _context.get()
    if not ctx:
        return
    try:
        settings = get_settings()
        mode = settings.diagnostic_llm_log
        if mode == "off":
            return
        root = Path(settings.diagnostic_llm_log_dir)
        secrets = credential_secrets(settings) + ctx.get("_extra", ())
        data = {
            "timestamp": datetime.now(UTC).isoformat(timespec="milliseconds"),
            "local_timestamp": local_timestamp(),
            **{k: v for k, v in ctx.items() if not k.startswith("_")},
            "event": name,
            "elapsed_ms": round((monotonic() - ctx["_start"]) * 1000),
            "failed": failed,
            **fields,
        }

        def encode(row):
            return (
                json.dumps(_clean(row, secrets), ensure_ascii=False, default=str) + "\n"
            ).encode()

        summary = encode(data)
        _append(root / "performance.jsonl", summary, settings)
        if failed:
            _append(root / "errors.jsonl", summary, settings)
        if mode == "full":
            run = ctx.get("_reading_run")
            if run is not None:
                try:
                    attempt_log.handle_event(
                        run,
                        data,
                        payload,
                        settings,
                        lambda value: _clean(value, secrets),
                    )
                except Exception as exc:
                    logging.getLogger(__name__).warning(
                        "Diagnostic attempt log write failed: %s", type(exc).__name__
                    )
            if payload is not None:
                data["payload"] = payload
            _append(root / ctx["skill"] / "calls.jsonl", encode(data), settings)
    except Exception as exc:
        # A broken mount must never change scoring, retry logic or provider results.
        logging.getLogger(__name__).warning("Diagnostic trace write failed: %s", type(exc).__name__)


def bind(**fields):
    ctx = _context.get()
    if ctx is not None:
        ctx.update(fields)


def trace_id():
    return (_context.get() or {})["trace_id"]


@contextmanager
def capture(skill, *, trace_id=None, **fields):
    """Trace a model workflow that is not a generated reading attempt.

    The feedback report runs after scoring in its own worker and still needs a
    correlation ID when full diagnostic logging is enabled. No run folder is
    created; calls are retained in ``<skill>/calls.jsonl`` and performance logs.
    """
    token = _context.set(
        {
            "skill": skill,
            "trace_id": trace_id or new_trace_id(),
            "_start": monotonic(),
            **fields,
        }
    )
    try:
        yield
    finally:
        _context.reset(token)


def _finish_attempt(run, **fields):
    if run is None:
        return
    try:
        attempt_log.finish(run, **fields)
    except Exception as exc:
        logging.getLogger(__name__).warning(
            "Diagnostic attempt log write failed: %s", type(exc).__name__
        )


def workflow(skill):
    def decorate(fn):
        @wraps(fn)
        def wrapped(*args, **kwargs):
            label = skill
            if label is None:
                context = kwargs["ctx"] if "ctx" in kwargs else args[1]
                if context.get("purpose") == "practice":
                    return fn(*args, **kwargs)
                label = context["skill"]
            if label not in ("reading", "listening", "writing"):
                return fn(*args, **kwargs)
            trace_id = new_trace_id()
            started = monotonic()
            run = (
                attempt_log.start_run(
                    label,
                    trace_id,
                    datetime.now(UTC).isoformat(timespec="milliseconds"),
                    started,
                )
                if label == "reading"
                else None
            )
            context = {"skill": label, "trace_id": trace_id, "_start": started}
            if run is not None:
                context["_reading_run"] = run
            token = _context.set(context)
            try:
                result = fn(*args, **kwargs)
                failed = getattr(result, "module_id", True) is None
                event("finished", failed=failed, reasons=getattr(result, "reasons", ()))
                _finish_attempt(run, result=result)
                return result
            except Exception as exc:
                event("failed", failed=True, error=getattr(exc, "code", type(exc).__name__))
                _finish_attempt(run, error=exc)
                raise
            finally:
                _context.reset(token)

        return wrapped

    return decorate


@contextmanager
def phase(name, **fields):
    start = monotonic()
    event(name + "_start", **fields)
    failed = False
    try:
        yield
    except Exception:
        failed = True
        raise
    finally:
        event(
            name + "_end", failed=failed, duration_ms=round((monotonic() - start) * 1000), **fields
        )


@contextmanager
def exchange(operation, provider, body, key, timeout, deadline):
    if _context.get() is None or get_settings().diagnostic_llm_log == "off":
        yield {}
        return
    bind(
        call_id=str(uuid4()),
        operation=operation,
        provider=provider,
        model=body.get("model"),
        _extra=(key.get_secret_value(),) if key else (),
    )
    request_details = _request_details(body)
    event(
        "request",
        payload=body,
        timeout_seconds=timeout,
        deadline_seconds=deadline,
        request_bytes=len(
            json.dumps(body, ensure_ascii=False, default=str).encode(errors="replace")
        ),
        **request_details,
    )
    start = monotonic()
    result = {}
    bind(_response=result)
    try:
        yield result
    except Exception as exc:
        result["error"] = getattr(exc, "code", type(exc).__name__)
        raise
    finally:
        bind(_response=None)
        raw = result.pop("raw", b"")
        parsed = result.pop("parsed", None)
        response_details = {"raw_chars": len(raw)}
        if isinstance(parsed, dict):
            response_details["parsed_keys"] = sorted(str(key) for key in parsed)[:32]
        elif parsed is not None:
            response_details["parsed_type"] = type(parsed).__name__
        event(
            "response",
            duration_ms=round((monotonic() - start) * 1000),
            failed=bool(result.get("error")),
            response_bytes=len(raw),
            payload={"raw": raw.decode(errors="replace"), "parsed": parsed},
            **response_details,
            **result,
        )


def receiving(status, buffer):
    """Keep the bounded prefix even if a streamed reply times out mid-body."""
    ctx = _context.get()
    result = ctx.get("_response") if ctx else None
    if result is None:
        return False
    result.update(http_status=status, raw=buffer)
    return get_settings().diagnostic_llm_log == "full"
