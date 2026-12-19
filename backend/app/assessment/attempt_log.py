"""Readable per-run artifacts for reading diagnostics model calls.

The event stream in ``llm_log`` stays the compact operational index. This module
adds private, pretty-printed JSON files grouped by reading generation trace:
one folder per run, one file per API call attempt, and a summary with totals.
"""

import json
import os
import re
import shutil
import tempfile
import threading
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from time import monotonic

if os.name == "posix":
    import fcntl

SCHEMA_VERSION = 1
TOKEN_METRICS = (
    "input_tokens",
    "output_tokens",
    "total_tokens",
    "cached_input_tokens",
    "uncached_input_tokens",
    "cache_write_tokens",
    "reasoning_tokens",
    "non_reasoning_output_tokens",
    "cost",
    "provider_reported_cost",
    "estimated_cost",
)
STANDARD_EVENT_FIELDS = {
    "timestamp",
    "skill",
    "trace_id",
    "call_id",
    "event",
    "elapsed_ms",
    "failed",
    "timeout_seconds",
    "deadline_seconds",
    "request_bytes",
}
_ACTIVITY_EVENTS = {"request", "fixture", "response"}
TEXT_LIMIT = 32_768
_slug = re.compile(r"[^a-zA-Z0-9_.-]+")
_lock = threading.Lock()


class ReadingRun:
    def __init__(self, skill, trace_id, started_at, started):
        self.skill = skill
        self.trace_id = trace_id
        self.started_at = started_at
        self.started = started
        self.active = False
        self.attempts_root = None
        self.root = None
        self.keep = 50
        self.sequence = 0
        self.calls = {}
        self.order = []
        self.events = []
        self.finished_at = None
        self.duration_ms = None
        self.result = None
        self.error = None


def start_run(skill, trace_id, started_at, started):
    return ReadingRun(skill, trace_id, started_at, started)


def _timestamp():
    return datetime.now(UTC).isoformat(timespec="milliseconds")


def _mkdir(path):
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    try:
        os.chmod(path, 0o700)
    except OSError:
        pass


def _write_json(path, value):
    text = json.dumps(value, ensure_ascii=False, indent=2, default=str) + "\n"
    fd, temporary = tempfile.mkstemp(prefix=".tmp-", dir=path.parent)
    try:
        os.fchmod(fd, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(text)
        os.replace(temporary, path)
    except Exception:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def _activate(run, settings):
    if run.active:
        return
    root = Path(settings.diagnostic_llm_log_dir)
    attempts_root = root / "reading" / "attempts"
    run_dir = attempts_root / run.trace_id
    _mkdir(attempts_root)
    _mkdir(run_dir)
    _mkdir(run_dir / "calls")
    run.attempts_root = attempts_root
    run.root = run_dir
    run.keep = max(1, int(settings.diagnostic_llm_log_attempts))
    run.active = True


def _context_fields(data):
    return {key: value for key, value in data.items() if key not in STANDARD_EVENT_FIELDS}


def _operation_name(data):
    value = str(data.get("operation") or "call")
    value = _slug.sub("-", value).strip("-")
    return value[:48] or "call"


def _attempt_number(data):
    value = data.get("attempt")
    return value if isinstance(value, int) and value > 0 else 1


def _call_filename(sequence, data):
    return f"{sequence:03d}-{_operation_name(data)}-attempt-{_attempt_number(data)}.json"


def _reject_constant(_):
    raise ValueError("Non-JSON constant")


def _text_wire(raw):
    result = {"text": raw[:TEXT_LIMIT]}
    if len(raw) > TEXT_LIMIT:
        result["text_truncated"] = True
        result["text_total_chars"] = len(raw)
    return result


def _reconstruct_stream(frames):
    data = {}
    parts = []
    refusal = []
    reason = None
    choices_seen = False
    for frame in frames:
        if not isinstance(frame, dict):
            continue
        fields = ("id", "object", "created", "model", "provider", "system_fingerprint", "usage")
        for field in fields:
            if frame.get(field) is not None:
                data[field] = frame[field]
        choices = frame.get("choices")
        if not isinstance(choices, list):
            continue
        for choice in choices:
            if not isinstance(choice, dict) or choice.get("index", 0) != 0:
                continue
            choices_seen = True
            delta = choice.get("delta")
            if isinstance(delta, dict):
                if isinstance(delta.get("content"), str):
                    parts.append(delta["content"])
                if isinstance(delta.get("refusal"), str):
                    refusal.append(delta["refusal"])
            if choice.get("finish_reason"):
                reason = choice["finish_reason"]
    if not choices_seen and not data:
        return None
    message = {"role": "assistant", "content": "".join(parts)}
    if refusal:
        message["refusal"] = "".join(refusal)
    data["choices"] = [{"index": 0, "message": message, "finish_reason": reason}]
    return data


def _parse_wire(raw):
    if not isinstance(raw, str) or not raw.strip():
        return {}
    try:
        return {"json": json.loads(raw, parse_constant=_reject_constant)}
    except (ValueError, RecursionError):
        pass
    frames = []
    done = False
    saw_data = False
    for line in raw.splitlines():
        if not line or line.startswith(":"):
            continue
        if not line.startswith("data:"):
            if line.startswith(("event:", "id:", "retry:")):
                continue
            return _text_wire(raw)
        saw_data = True
        token = line[5:].strip()
        if token == "[DONE]":
            done = True
            continue
        try:
            frames.append(json.loads(token, parse_constant=_reject_constant))
        except (ValueError, RecursionError):
            return _text_wire(raw)
    if saw_data:
        result = {"stream_frames": frames}
        if done:
            result["stream_complete"] = True
        reconstructed = _reconstruct_stream(frames)
        if reconstructed is not None:
            result["stream_completion"] = reconstructed
        return result
    return _text_wire(raw)


def _on_request(run, data, payload, settings):
    call_id = data.get("call_id")
    if not call_id:
        return
    if call_id in run.calls:
        return
    run.sequence += 1
    sequence = run.sequence
    filename = _call_filename(sequence, data)
    record = {
        "schema_version": SCHEMA_VERSION,
        "trace_id": run.trace_id,
        "call_id": call_id,
        "sequence": sequence,
        "kind": "api_call",
        "started_at": data.get("timestamp"),
        "workflow_elapsed_ms": data.get("elapsed_ms"),
        "context": _context_fields(data),
        "request": {
            "timeout_seconds": data.get("timeout_seconds"),
            "deadline_seconds": data.get("deadline_seconds"),
            "size_bytes": data.get("request_bytes"),
            "json": payload,
        },
        "response": None,
    }
    entry = {
        "sequence": sequence,
        "filename": filename,
        "path": run.root / "calls" / filename,
        "record": record,
    }
    run.calls[call_id] = entry
    run.order.append(call_id)
    _write_json(entry["path"], record)


def _on_response(run, data, payload, settings):
    call_id = data.get("call_id")
    entry = run.calls.get(call_id) if call_id else None
    if entry is None:
        if not call_id:
            return
        run.sequence += 1
        sequence = run.sequence
        filename = _call_filename(sequence, data)
        record = {
            "schema_version": SCHEMA_VERSION,
            "trace_id": run.trace_id,
            "call_id": call_id,
            "sequence": sequence,
            "kind": "api_call",
            "started_at": None,
            "workflow_elapsed_ms": data.get("elapsed_ms"),
            "context": _context_fields(data),
            "request": None,
            "response": None,
        }
        entry = {
            "sequence": sequence,
            "filename": filename,
            "path": run.root / "calls" / filename,
            "record": record,
        }
        run.calls[call_id] = entry
        run.order.append(call_id)
    response = {
        "http_status": data.get("http_status"),
        "failed": bool(data.get("failed")),
        "error": data.get("error"),
        "duration_ms": data.get("duration_ms"),
        "request_latency_ms": data.get("request_latency_ms"),
        "retry_after": data.get("retry_after"),
        "size_bytes": data.get("response_bytes"),
        "actual_model": data.get("actual_model"),
        "finish_reason": data.get("finish_reason"),
        "usage": data.get("usage"),
    }
    if isinstance(payload, dict):
        parsed = payload.get("parsed")
        if parsed is not None:
            response["output"] = parsed
        response.update(_parse_wire(payload.get("raw")))
    record = entry["record"]
    record["ended_at"] = data.get("timestamp")
    record["workflow_elapsed_ms"] = data.get("elapsed_ms")
    record["response"] = response
    _write_json(entry["path"], record)


def _usage_totals(entries):
    usage_calls = [
        entry["record"]["response"].get("usage")
        for entry in entries
        if isinstance(entry["record"].get("response"), dict)
        and isinstance(entry["record"]["response"].get("usage"), dict)
    ]
    totals = {}
    for name in TOKEN_METRICS:
        values = [
            usage[name]
            for usage in usage_calls
            if isinstance(usage.get(name), int | float)
            and not isinstance(usage.get(name), bool)
        ]
        if values:
            totals[name] = {"sum": sum(values), "observations": len(values)}
    return totals


def _call_summary(entry):
    record = entry["record"]
    response = record.get("response") or {}
    context = record.get("context") or {}
    return {
        "sequence": record.get("sequence"),
        "file": f"calls/{entry['filename']}",
        "call_id": record.get("call_id"),
        "operation": context.get("operation"),
        "attempt": context.get("attempt") or context.get("retry_count"),
        "module_id": context.get("module_id"),
        "candidate": context.get("candidate"),
        "language": context.get("language"),
        "blueprint": context.get("blueprint"),
        "http_status": response.get("http_status"),
        "failed": response.get("failed"),
        "error": response.get("error"),
        "duration_ms": response.get("duration_ms") or record.get("workflow_elapsed_ms"),
        "usage": response.get("usage"),
    }


def _summary(run):
    entries = [run.calls[call_id] for call_id in run.order]
    responses = [entry["record"].get("response") or {} for entry in entries]
    statuses = Counter(
        str(response["http_status"])
        for response in responses
        if response.get("http_status") is not None
    )
    return {
        "schema_version": SCHEMA_VERSION,
        "trace_id": run.trace_id,
        "skill": run.skill,
        "started_at": run.started_at,
        "finished_at": run.finished_at,
        "duration_ms": run.duration_ms
        if run.duration_ms is not None
        else round((monotonic() - run.started) * 1000),
        "status": "finished" if run.finished_at else "running",
        "result": run.result,
        "error": run.error,
        "calls": [_call_summary(entry) for entry in entries],
        "totals": {
            "api_calls": len(entries),
            "completed_calls": sum(
                1 for entry in entries if entry["record"].get("response") is not None
            ),
            "failed_calls": sum(bool(response.get("failed")) for response in responses),
            "http_statuses": dict(sorted(statuses.items())),
            "usage": _usage_totals(entries),
        },
        "events": run.events,
    }


def _write_summary(run):
    if run.active and run.root is not None:
        _write_json(run.root / "summary.json", _summary(run))


def handle_event(run, data, payload, settings, clean):
    with _lock:
        clean_data = clean(data)
        name = clean_data.get("event")
        event_record = clean_data
        if name in {"fixture", "rejection"} and payload is not None:
            event_record = {**clean_data, "payload": clean(payload)}
        run.events.append(event_record)
        if name in _ACTIVITY_EVENTS:
            _activate(run, settings)
        if not run.active:
            return
        if name == "request":
            _on_request(run, clean_data, clean(payload), settings)
            _write_summary(run)
        elif name == "response":
            _on_response(run, clean_data, clean(payload), settings)
            _write_summary(run)
        elif name == "fixture":
            _write_summary(run)


def _prune(run):
    keep = run.keep
    attempts_root = run.attempts_root
    if attempts_root is None or not attempts_root.exists():
        return
    lock_path = attempts_root / ".lock"
    with _lock:
        with lock_path.open("a") as lock:
            try:
                os.chmod(lock_path, 0o600)
            except OSError:
                pass
            if os.name == "posix":
                fcntl.flock(lock, fcntl.LOCK_EX)
            completed = []
            for child in attempts_root.iterdir():
                if not child.is_dir():
                    continue
                summary_path = child / "summary.json"
                if not summary_path.exists():
                    continue
                try:
                    summary = json.loads(summary_path.read_text(encoding="utf-8"))
                except (OSError, ValueError):
                    continue
                finished = summary.get("finished_at")
                if not finished:
                    continue
                completed.append((str(finished), child.name, child))
            completed.sort(key=lambda item: (item[0], item[1]))
            excess = len(completed) - keep
            if excess <= 0:
                return
            for _, name, child in completed[:excess]:
                if name == run.trace_id:
                    continue
                try:
                    shutil.rmtree(child)
                except OSError:
                    continue


def finish(run, *, result=None, error=None):
    if not run.active:
        return
    with _lock:
        run.finished_at = _timestamp()
        run.duration_ms = round((monotonic() - run.started) * 1000)
        if error is not None:
            run.error = {
                "type": type(error).__name__,
                "code": getattr(error, "code", None),
            }
        if result is not None:
            if hasattr(result, "module_id") or hasattr(result, "reasons"):
                module_id = getattr(result, "module_id", None)
                reasons = getattr(result, "reasons", ()) or ()
                run.result = {
                    "module_id": module_id,
                    "accepted": bool(module_id),
                    "reasons": list(reasons),
                }
            else:
                run.result = {"value": str(result)[:500]}
        _write_summary(run)
    _prune(run)
