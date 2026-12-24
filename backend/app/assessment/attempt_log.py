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

SCHEMA_VERSION = 2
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
    "local_timestamp",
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
EVENT_ONLY_FIELDS = {
    "message_count",
    "message_roles",
    "prompt_chars",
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
    "tools",
    "tool_choice",
    "response_format_type",
    "response_format_name",
    "response_format_strict",
    "raw_chars",
    "parsed_keys",
    "parsed_type",
}
_ACTIVITY_EVENTS = {"request", "fixture", "response", "attempt_end"}
_MODULE_EVENTS = {
    "attempt_end",
    "rejection",
    "candidate_verdict",
    "review_warning",
    "passage_verdict",
    "passage_draft_verdict",
}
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
        self.module_logs = {}
        self.finished_at = None
        self.duration_ms = None
        self.result = None
        self.error = None
        self.verdict = None
        self.passages = {}
        self.rejections = []


def start_run(skill, trace_id, started_at, started):
    return ReadingRun(skill, trace_id, started_at, started)


def _timestamp():
    return datetime.now(UTC).isoformat(timespec="milliseconds")


def _local_timestamp():
    return datetime.now().astimezone().isoformat(timespec="milliseconds")


def _to_local(value):
    if not value:
        return None
    try:
        return datetime.fromisoformat(str(value)).astimezone().isoformat(timespec="milliseconds")
    except ValueError:
        return None


def _mkdir(path):
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    try:
        os.chmod(path, 0o700)
    except OSError:
        pass


def _write_json(path, value):
    text = json.dumps(value, ensure_ascii=False, indent=2, default=str) + "\n"
    _write_text(path, text)


def _write_text(path, text):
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
    excluded = STANDARD_EVENT_FIELDS | EVENT_ONLY_FIELDS
    return {key: value for key, value in data.items() if key not in excluded}


def _request_summary(payload):
    if not isinstance(payload, dict):
        return None
    summary: dict = {}
    messages = payload.get("messages")
    if isinstance(messages, list):
        summary["message_count"] = len(messages)
        summary["messages"] = [
            {
                "role": message.get("role") if isinstance(message, dict) else None,
                "chars": len(message.get("content"))
                if isinstance(message, dict) and isinstance(message.get("content"), str)
                else 0,
            }
            for message in messages
        ]
        summary["prompt_chars"] = sum(item["chars"] for item in summary["messages"])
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
        if payload.get(key) is not None:
            summary[key] = payload[key]
    response_format = payload.get("response_format")
    if isinstance(response_format, dict):
        summary["response_format"] = {"type": response_format.get("type")}
        schema = response_format.get("json_schema")
        if isinstance(schema, dict):
            summary["response_format"].update(
                name=schema.get("name"), strict=schema.get("strict")
            )
    return summary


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
        "started_at_local": data.get("local_timestamp") or _to_local(data.get("timestamp")),
        "workflow_elapsed_ms": data.get("elapsed_ms"),
        "context": _context_fields(data),
        "request": {
            "timeout_seconds": data.get("timeout_seconds"),
            "deadline_seconds": data.get("deadline_seconds"),
            "size_bytes": data.get("request_bytes"),
            "summary": _request_summary(payload),
            "json": payload,
        },
        "response": None,
        "timing": {
            "started_at": data.get("timestamp"),
            "started_at_local": data.get("local_timestamp"),
            "workflow_elapsed_ms": data.get("elapsed_ms"),
        },
        "provider": {
            name: data.get(name)
            for name in ("provider", "model", "actual_model", "upstream_provider")
            if data.get(name) is not None
        },
        "outcome": None,
        "validation": None,
        "rejection": None,
        "passage_metrics": {
            "paragraph_words": data.get("paragraph_words"),
            "passage_words": data.get("passage_words"),
        }
        if data.get("passage_words") is not None or data.get("paragraph_words") is not None
        else None,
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
        **{
            key: value
            for key, value in data.items()
            if key not in STANDARD_EVENT_FIELDS and key != "payload"
        },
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
        "received_at": data.get("timestamp"),
        "received_at_local": data.get("local_timestamp")
        or _to_local(data.get("timestamp")),
    }
    if isinstance(payload, dict):
        parsed = payload.get("parsed")
        if parsed is not None:
            response["output"] = parsed
        response.update(_parse_wire(payload.get("raw")))
    record = entry["record"]
    record["ended_at"] = data.get("timestamp")
    record["ended_at_local"] = data.get("local_timestamp")
    record["workflow_elapsed_ms"] = data.get("elapsed_ms")
    record["response"] = response
    timing = record.setdefault("timing", {})
    timing.update(
        {
            "ended_at": data.get("timestamp"),
            "ended_at_local": data.get("local_timestamp"),
            "duration_ms": data.get("duration_ms"),
            "request_latency_ms": data.get("request_latency_ms"),
            "workflow_elapsed_ms": data.get("elapsed_ms"),
        }
    )
    provider = record.setdefault("provider", {})
    for name in ("actual_model", "upstream_provider", "finish_reason", "fallback"):
        if data.get(name) is not None:
            provider[name] = data.get(name)
    if data.get("failed"):
        record["outcome"] = data.get("error") or "provider_error"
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
            if isinstance(usage.get(name), int | float) and not isinstance(usage.get(name), bool)
        ]
        if values:
            totals[name] = {"sum": sum(values), "observations": len(values)}
    return totals


def _apply_attempt_end(run, data, payload, settings):
    call_id = data.get("call_id")
    entry = run.calls.get(call_id) if call_id else None
    if entry is None:
        return
    record = entry["record"]
    outcome = data.get("outcome")
    record["outcome"] = outcome
    record["failed"] = bool(data.get("failed"))
    validation = record.get("validation") or {}
    validation.update(
        {
            "status": "passed" if outcome == "returned" else "failed",
            "outcome": outcome,
            "error": validation.get("error") or data.get("error"),
            "duration_ms": data.get("duration_ms"),
            "fallback": data.get("fallback"),
            "retry_after": data.get("retry_after"),
            "normalizations": data.get("normalizations") or [],
            "schema_error_paths": data.get("schema_error_paths") or [],
            "at": data.get("timestamp"),
            "at_local": data.get("local_timestamp"),
        }
    )
    if data.get("passage_words") is not None or data.get("paragraph_words") is not None:
        record["passage_metrics"] = {
            "paragraph_words": data.get("paragraph_words"),
            "passage_words": data.get("passage_words"),
        }
    if payload is not None and data.get("operation") in {"generate", "refine"}:
        validation["returned_output"] = payload
    record["validation"] = validation
    timing = record.setdefault("timing", {})
    timing["attempt_ended_at"] = data.get("timestamp")
    timing["attempt_ended_at_local"] = data.get("local_timestamp")
    if data.get("duration_ms") is not None:
        timing["duration_ms"] = data.get("duration_ms")
    timing["workflow_elapsed_ms"] = data.get("elapsed_ms")
    provider = record.setdefault("provider", {})
    if data.get("fallback") is not None:
        provider["fallback"] = data.get("fallback")
    _write_json(entry["path"], record)


def _apply_rejection(run, data, payload, settings):
    call_id = data.get("call_id")
    entry = run.calls.get(call_id) if call_id else None
    if entry is not None:
        record = entry["record"]
        defects = payload if isinstance(payload, list) else []
        rejection = {
            "stage": data.get("stage"),
            "reason": data.get("reason"),
            "code": data.get("code"),
            "entity": data.get("entity"),
            "attempt": _attempt_number(data),
            "segment": data.get("segment"),
            "at": data.get("timestamp"),
            "at_local": data.get("local_timestamp"),
            "defects": defects,
        }
        record["rejection"] = rejection
        record["outcome"] = "rejected"
        record["failed"] = True
        validation = record.get("validation") or {}
        validation.update(
            {
                "status": "failed",
                "outcome": "rejected",
                "failure_stage": data.get("stage"),
                "reason": data.get("reason"),
                "defects": defects,
                "at": data.get("timestamp"),
                "at_local": data.get("local_timestamp"),
            }
        )
        record["validation"] = validation
        _write_json(entry["path"], record)


def _apply_validated(run, data, payload, settings):
    entry = run.calls.get(data.get("call_id")) if data.get("call_id") else None
    if entry is None:
        return
    record = entry["record"]
    validation = record.get("validation") or {}
    validation.update(
        {
            "schema_validated": True,
            "validated_at": data.get("timestamp"),
            "validated_at_local": data.get("local_timestamp"),
        }
    )
    record["validation"] = validation
    _write_json(entry["path"], record)


def _call_summary(entry):
    record = entry["record"]
    response = record.get("response") or {}
    context = record.get("context") or {}
    provider = record.get("provider") or {}
    validation = record.get("validation") or {}
    rejection = record.get("rejection") or {}
    return {
        "sequence": record.get("sequence"),
        "file": f"calls/{entry['filename']}",
        "call_id": record.get("call_id"),
        "operation": context.get("operation"),
        "segment": context.get("segment"),
        "attempt": context.get("attempt") or context.get("retry_count"),
        "module_id": context.get("module_id"),
        "candidate": context.get("candidate"),
        "language": context.get("language"),
        "blueprint": context.get("blueprint"),
        "provider": provider.get("provider") or context.get("provider"),
        "model": provider.get("model") or context.get("model"),
        "actual_model": response.get("actual_model") or provider.get("actual_model"),
        "http_status": response.get("http_status"),
        "failed": response.get("failed"),
        "error": response.get("error"),
        "finish_reason": response.get("finish_reason"),
        "outcome": record.get("outcome"),
        "validation_failure": validation.get("failure_stage") or validation.get("outcome")
        if validation.get("status") == "failed"
        else None,
        "rejection": rejection or None,
        "normalizations": validation.get("normalizations") or None,
        "schema_error_paths": validation.get("schema_error_paths") or None,
        "passage_metrics": record.get("passage_metrics"),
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
    operations = Counter(
        str(entry["record"].get("context", {}).get("operation") or "unknown")
        for entry in entries
    )
    return {
        "schema_version": SCHEMA_VERSION,
        "trace_id": run.trace_id,
        "skill": run.skill,
        "started_at": run.started_at,
        "started_at_local": _to_local(run.started_at),
        "finished_at": run.finished_at,
        "finished_at_local": _to_local(run.finished_at),
        "duration_ms": run.duration_ms
        if run.duration_ms is not None
        else round((monotonic() - run.started) * 1000),
        "status": "finished" if run.finished_at else "running",
        "result": run.result,
        "verdict": run.verdict,
        "passages": list(run.passages.values()),
        "rejections": run.rejections,
        "error": run.error,
        "calls": [_call_summary(entry) for entry in entries],
        "totals": {
            "api_calls": len(entries),
            "completed_calls": sum(
                1 for entry in entries if entry["record"].get("response") is not None
            ),
            "failed_calls": sum(bool(response.get("failed")) for response in responses),
            "rejected_calls": sum(
                1 for entry in entries if entry["record"].get("rejection") is not None
            ),
            "calls_by_operation": dict(sorted(operations.items())),
            "http_statuses": dict(sorted(statuses.items())),
            "usage": _usage_totals(entries),
        },
        "events": run.events,
    }


def _write_summary(run):
    if run.active and run.root is not None:
        _write_json(run.root / "summary.json", _summary(run))


def _markdown_block(value):
    text = (
        value
        if isinstance(value, str)
        else json.dumps(value, ensure_ascii=False, indent=2, default=str)
    )
    fence = "~" * max(3, max((len(m) + 1 for m in re.findall(r"~+", text)), default=0))
    return f"{fence}\n{text}\n{fence}"


def _response_content(run, call_id):
    entry = run.calls.get(call_id)
    if not entry:
        return None
    response = entry["record"].get("response") or {}
    if response.get("output") is not None:
        return response["output"]
    wire = response.get("json") or response.get("stream_completion")
    if isinstance(wire, dict):
        for choice in wire.get("choices") or ():
            message = choice.get("message") if isinstance(choice, dict) else None
            if isinstance(message, dict) and message.get("content"):
                return message["content"]
    return None


def _defect_lines(defects):
    lines = []
    for defect in defects or ():
        if not isinstance(defect, dict):
            continue
        entity = defect.get("entity") or "module"
        stage = defect.get("stage") or "validation"
        code = defect.get("code") or "defect"
        line = f"- `{entity}` · stage `{stage}` · code `{code}`"
        if defect.get("observed"):
            line += f" · observed `{defect['observed']}`"
        if defect.get("path"):
            line += f" · path `{'.'.join(str(part) for part in defect['path'])}`"
        if defect.get("expected"):
            line += f" — {defect['expected']}"
        lines.append(line)
    return lines


def _module_passages_markdown(log):
    passages = log.get("passages") or {}
    if not passages:
        return []
    lines = ["## Passage verdicts"]
    for entry in passages.values():
        if not isinstance(entry, dict):
            continue
        slot = entry.get("passage_slot") or entry.get("slot") or entry.get("entity") or "passage"
        outcome = entry.get("outcome") or "unknown"
        lines.append(f"### `{slot}` — {outcome}")
        details = []
        for key in ("passage_id", "title", "word_count", "word_range", "genre", "topic", "band"):
            if entry.get(key) is not None:
                value = entry[key]
                if isinstance(value, dict):
                    value = f"{value.get('min')}-{value.get('max')}"
                details.append(f"{key}: `{value}`")
        if details:
            lines.append(" · ".join(details))
        reasons = entry.get("reasons") or []
        if reasons:
            lines.extend(["Reasons:", *_defect_lines(reasons)])
        else:
            lines.append("No passage-specific rejection reason.")
    return lines


def _write_module_log(run, data, payload):
    module_id = data.get("module_id")
    if not module_id or not re.fullmatch(r"[a-f0-9-]{36}", module_id):
        return
    event = data["event"]
    if event not in _MODULE_EVENTS:
        return
    log = run.module_logs.setdefault(
        module_id,
        {"status": "pending", "entries": [], "passages": {}, "draft_verdicts": []},
    )
    segment = data.get("segment") or data.get("operation") or "call"
    if event == "candidate_verdict":
        log["status"] = data["outcome"]
        log["reason"] = data.get("reason")
        log["stages"] = data.get("stages", {})
    elif event == "review_warning":
        log["entries"].extend(["## Advisory review", _markdown_block(data["warnings"])])
    elif event == "passage_verdict":
        slot = data.get("passage_slot") or data.get("slot") or data.get("entity") or "passage"
        log["passages"][slot] = data
    elif event == "passage_draft_verdict":
        log["draft_verdicts"].append(data)
    elif event == "rejection":
        lines = [
            f"## {segment} attempt {_attempt_number(data)} rejected",
            f"Stage `{data.get('stage')}`. Reason `{data.get('reason')}`."
            + (f" Code `{data.get('code')}`." if data.get("code") else "")
            + (f" Entity `{data.get('entity')}`." if data.get("entity") else ""),
        ]
        if isinstance(payload, list) and payload:
            lines.extend(_defect_lines(payload))
        log["entries"].extend([*lines, _markdown_block(payload)])
    else:
        outcome = data.get("outcome")
        status = "Draft schema passed" if outcome == "returned" else f"Failed · {outcome}"
        lines = [
            f"## {segment} attempt {_attempt_number(data)}",
            f"Validation status **{status}**. Model `{data.get('model') or 'unknown'}`"
            + (f" → `{data.get('actual_model')}`" if data.get("actual_model") else "")
            + f". Duration `{data.get('duration_ms')} ms`.",
        ]
        if data.get("error"):
            lines.append(f"Error `{data['error']}`.")
        if data.get("validation_failure"):
            lines.append(f"Failure stage `{data['validation_failure']}`.")
        if data.get("fallback"):
            lines.append(f"Fallback `{data['fallback']}`.")
        if data.get("schema_error_paths"):
            lines.append(_markdown_block(data["schema_error_paths"]))
        if data.get("normalizations"):
            lines.append(f"Normalizations `{', '.join(data['normalizations'])}`.")
        lines.append(
            f"Usage `{json.dumps(data.get('usage'), ensure_ascii=False, default=str)}`."
        )
        log["entries"].extend(lines)
        if data.get("operation") in {"generate", "refine"}:
            content = (
                payload if payload is not None else _response_content(run, data.get("call_id"))
            )
            if content is not None:
                log["entries"].append(_markdown_block(content))
    directory = run.root / "modules" / module_id
    _mkdir(directory)
    header = [
        f"# {data.get('blueprint', 'Reading')} candidate `{module_id}`",
        f"Module validation **{log['status']}**.",
    ]
    if log.get("reason"):
        header.append(f"Final rejection `{log['reason']}`.")
    if log.get("stages"):
        header.append("\n".join(f"- {stage}: {status}" for stage, status in log["stages"].items()))
    draft_verdicts = []
    for entry in log.get("draft_verdicts") or ():
        slot = entry.get("passage_slot") or entry.get("slot") or "passage"
        outcome = entry.get("outcome") or "unknown"
        draft_verdicts.append(f"- `{slot}` draft {outcome}")
        if entry.get("reason"):
            draft_verdicts.append(f"  - reason `{entry['reason']}`")
        if entry.get("passage_words") is not None:
            draft_verdicts.append(
                f"  - words `{entry['passage_words']}`"
                + (
                    f" (required range `{entry['word_range']}`)"
                    if entry.get("word_range")
                    else ""
                )
            )
    if draft_verdicts:
        header.append("## Passage draft attempts\n\n" + "\n".join(draft_verdicts))
    body = [
        *header,
        *_module_passages_markdown(log),
        *log["entries"],
    ]
    _write_text(directory / "validation.md", "\n\n".join(body) + "\n")


def handle_event(run, data, payload, settings, clean):
    with _lock:
        clean_data = clean(data)
        name = clean_data.get("event")
        event_record = clean_data
        if name in {"fixture", "rejection", "passage_verdict"} and payload is not None:
            event_record = {**clean_data, "payload": clean(payload)}
        run.events.append(event_record)
        clean_payload = clean(payload)
        if name == "passage_verdict" and isinstance(clean_payload, dict):
            clean_data = {**clean_data, **clean_payload}
        if name in _ACTIVITY_EVENTS:
            _activate(run, settings)
        if not run.active:
            return
        if name == "request":
            _on_request(run, clean_data, clean_payload, settings)
            _write_summary(run)
        elif name == "response":
            _on_response(run, clean_data, clean_payload, settings)
            _write_summary(run)
        elif name == "fixture":
            _write_summary(run)
        elif name == "attempt_end":
            _apply_attempt_end(run, clean_data, clean_payload, settings)
            _write_summary(run)
        elif name == "rejection":
            _apply_rejection(run, clean_data, clean_payload, settings)
            run.rejections.append(
                {
                    "at": clean_data.get("timestamp"),
                    "at_local": clean_data.get("local_timestamp"),
                    "call_id": clean_data.get("call_id"),
                    "module_id": clean_data.get("module_id"),
                    "candidate": clean_data.get("candidate"),
                    "segment": clean_data.get("segment") or clean_data.get("operation"),
                    "attempt": _attempt_number(clean_data),
                    "stage": clean_data.get("stage"),
                    "reason": clean_data.get("reason"),
                    "code": clean_data.get("code"),
                    "entity": clean_data.get("entity"),
                    "defects": clean_payload if isinstance(clean_payload, list) else [],
                }
            )
            _write_summary(run)
        elif name == "validated":
            _apply_validated(run, clean_data, clean_payload, settings)
            _write_summary(run)
        elif name == "passage_verdict":
            slot = (
                clean_data.get("passage_slot")
                or clean_data.get("slot")
                or clean_data.get("entity")
                or "passage"
            )
            run.passages[slot] = {
                key: value
                for key, value in clean_data.items()
                if key
                not in {
                    "timestamp",
                    "local_timestamp",
                    "skill",
                    "trace_id",
                    "call_id",
                    "event",
                    "elapsed_ms",
                    "failed",
                }
            }
            _write_summary(run)
        elif name == "candidate_verdict":
            run.verdict = {
                key: value
                for key, value in clean_data.items()
                if key
                not in {
                    "timestamp",
                    "local_timestamp",
                    "skill",
                    "trace_id",
                    "call_id",
                    "event",
                    "elapsed_ms",
                    "failed",
                }
            }
            _write_summary(run)
        if name in _MODULE_EVENTS:
            _write_module_log(run, clean_data, clean_payload)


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
