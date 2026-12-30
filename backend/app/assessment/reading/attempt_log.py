"""Durable, private journal for the Reading bank lifecycle."""

import fcntl
import json
import os
import re
import socket
import tempfile
from collections.abc import Mapping
from contextlib import contextmanager
from contextvars import ContextVar
from datetime import UTC, datetime
from pathlib import Path
from time import monotonic
from uuid import UUID, uuid4
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from app.assessment.text_ai.usage import summarize

from . import ledger

SECRETS = re.compile(
    r"authorization|cookie|api[-_ ]?key|access[-_ ]?token|secret|password|credential|headers",
    re.I,
)
INLINE_SECRET = re.compile(
    r'(?i)\bBearer\s+[^\s",;]+|\b(?:sk|gsk|nvapi|kilo|AIza)[-_][\w-]{8,}'
    r"|(?:api[-_ ]?key|access[-_ ]?token|authorization|password|secret|credential|cookie)"
    r'["\x27]?\s*[:=]\s*["\x27]?[^"\x27\s,;}]+'
)
QUOTED_SECRET = re.compile(
    r'(?i)("(?:authorization|api[-_ ]?key|access[-_ ]?token|password|secret|credential|cookie)"'
    r'\s*:\s*)"(?:\\.|[^"\\])*"'
)
URL = re.compile(r'(?:https?|postgres(?:ql)?|redis)://[^\s<>"\x27]+', re.I)
SECTIONS = (
    "Generation configuration",
    "Passage generation",
    "Passage revisions",
    "Question generation",
    "Independent answers",
    "Reviews",
    "Rejection reasons",
    "Refinement",
)
CURRENT: ContextVar["AttemptLog | None"] = ContextVar("reading_attempt_log", default=None)
WIRE_STAGE: ContextVar[str | None] = ContextVar("reading_wire_stage", default=None)


def zone_name():
    candidates = [os.getenv("TZ", "").lstrip(":")]
    try:
        candidates.append(str(Path("/etc/localtime").resolve()).split("/zoneinfo/", 1)[1])
    except (OSError, IndexError):
        pass
    try:
        candidates.append(Path("/etc/timezone").read_text().strip())
    except OSError:
        pass
    for name in filter(None, candidates):
        try:
            ZoneInfo(name)
            return name
        except (ValueError, ZoneInfoNotFoundError):
            continue
    return None


def stamp(name, now=None):
    utc = (now or datetime.now(UTC)).astimezone(UTC)
    local = utc.astimezone(ZoneInfo(name) if name else None)
    return {
        "timestamp_utc": utc.isoformat().replace("+00:00", "Z"),
        "timestamp_local": local.isoformat(),
        "utc_offset": local.strftime("%z"),
        "timezone": name or local.tzname(),
        "display": local.strftime("%Y-%m-%d %H:%M:%S %Z"),
        "filename": local.strftime("%Y%m%d-%H%M%S%z"),
    }


def _sync_directory(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def _write(path, content, *, snapshot=False):
    # Publish only complete, fsynced files. A hard link makes journal events immutable.
    fd, temporary = tempfile.mkstemp(dir=path.parent, prefix=".writing-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        if snapshot:
            os.replace(temporary, path)
        else:
            os.link(temporary, path)
        _sync_directory(path.parent)
    finally:
        Path(temporary).unlink(missing_ok=True)


def _json(data):
    return json.dumps(data, ensure_ascii=False, indent=2, default=str) + "\n"


def _block(data):
    content = data if isinstance(data, str) else _json(data)
    fence = "`" * (max((len(run) for run in re.findall(r"`+", content)), default=2) + 1)
    fence = max(fence, "```", key=len)
    return f"{fence}\n{content.rstrip()}\n{fence}\n"


class AttemptLog:
    def __init__(self, path, secrets=()):
        self.path = path
        self.secrets = tuple(sorted({s for s in secrets if s}, key=len, reverse=True))
        self.events = []
        self._lock = None
        self._timer_started_at = None
        self._timer_monotonic = None

    @classmethod
    def create(cls, root, *, secrets=(), parent=None, retry=0, **identity):
        name = zone_name()
        created = stamp(name)
        day = created["timestamp_local"][:10].replace("-", "/")
        attempt_id = str(uuid4())
        path = Path(root) / day / f"attempt-{attempt_id}"
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        path.mkdir(mode=0o700)
        for directory in (path.parent, *path.parent.parents):
            _sync_directory(directory)
            if directory == Path(root).resolve() or directory == Path(root):
                break
        journal = cls(path, secrets)
        journal.acquire()
        try:
            (path / "events").mkdir(mode=0o700)
            journal.event(
                "attempt",
                "created",
                status="running",
                data={
                    "logging_schema_version": 1,
                    "attempt_id": attempt_id,
                    "parent_attempt_id": parent,
                    "retry_number": retry,
                    "timezone": name,
                    "source_host": socket.gethostname(),
                    **identity,
                },
                timestamp=created,
            )
        except BaseException:
            journal.close()
            raise
        return journal

    @classmethod
    def find(cls, root, attempt_id, secrets=()):
        identifier = str(UUID(str(attempt_id)))
        paths = list(Path(root).glob(f"*/*/*/attempt-{identifier}"))
        if len(paths) != 1:
            raise OSError(f"Reading attempt journal unavailable for {identifier}")
        return cls(paths[0], secrets)

    def acquire(self, *, blocking=True):
        self._lock = self.path.joinpath(".lock").open("a", encoding="utf-8")
        try:
            fcntl.flock(self._lock, fcntl.LOCK_EX | (0 if blocking else fcntl.LOCK_NB))
        except BlockingIOError:
            self.close()
            return False
        try:
            self.events = [
                json.loads(path.read_text(encoding="utf-8"))
                for path in sorted(self.path.glob("events/*.json"))
            ]
            self._load_timer()
            return True
        except BaseException:
            self.close()
            raise

    def close(self):
        if self._lock:
            self._lock.close()
            self._lock = None

    @property
    def id(self):
        return self.events[0]["data"]["attempt_id"]

    @property
    def status(self):
        return next(
            event["status"] for event in reversed(self.events) if event["stage"] == "attempt"
        )

    def _persisted_start_event(self):
        return next(
            (
                event
                for event in self.events
                if event["stage"] == "passage" and event["event"] == "operation-started"
            ),
            None,
        )

    def _load_timer(self):
        timer_path = self.path / "timer.json"
        if timer_path.exists():
            try:
                saved = json.loads(timer_path.read_text(encoding="utf-8"))
                self._timer_started_at = saved["generation_started_at"]
                self._timer_monotonic = float(saved["monotonic"])
                return
            except (KeyError, TypeError, ValueError, OSError):
                pass
        event = self._persisted_start_event()
        if event is None:
            return
        self._timer_started_at = event["timestamp_utc"]
        started = datetime.fromisoformat(self._timer_started_at)
        wall_elapsed = max(0.0, (datetime.now(UTC) - started).total_seconds())
        self._timer_monotonic = monotonic() - wall_elapsed

    def _start_timer(self, event):
        if self._timer_started_at is not None:
            return
        self._timer_started_at = event["timestamp_utc"]
        self._timer_monotonic = monotonic()
        _write(
            self.path / "timer.json",
            _json({
                "generation_started_at": self._timer_started_at,
                "monotonic": self._timer_monotonic,
            }),
            snapshot=True,
        )

    def _timing(self, completed_at):
        if self._timer_started_at is None:
            return {
                "generation_started_at": None,
                "generation_completed_at": None,
                "generation_duration_ms": None,
                "generation_duration_seconds": None,
            }
        if self._timer_monotonic is None:
            started = datetime.fromisoformat(self._timer_started_at)
            elapsed = max(
                0.0, (datetime.fromisoformat(completed_at) - started).total_seconds(),
            )
        else:
            elapsed = max(0.0, monotonic() - self._timer_monotonic)
        duration_ms = round(elapsed * 1000)
        return {
            "generation_started_at": self._timer_started_at,
            "generation_completed_at": completed_at,
            "generation_duration_ms": duration_ms,
            "generation_duration_seconds": round(duration_ms / 1000, 3),
        }

    def _recorded_timing(self):
        started = self._timer_started_at
        if started is None and (event := self._persisted_start_event()) is not None:
            started = event["timestamp_utc"]
        completed = next(
            (
                event
                for event in reversed(self.events)
                if event["stage"] == "attempt"
                and event["event"] == "status-changed"
                and isinstance(event.get("data"), Mapping)
                and "generation_started_at" in event["data"]
            ),
            None,
        )
        if completed is None:
            return {
                "generation_started_at": started,
                "generation_completed_at": None,
                "generation_duration_ms": None,
                "generation_duration_seconds": None,
            }
        data = completed["data"]
        return {
            "generation_started_at": started or data.get("generation_started_at"),
            "generation_completed_at": data.get("generation_completed_at"),
            "generation_duration_ms": data.get("generation_duration_ms"),
            "generation_duration_seconds": data.get("generation_duration_seconds"),
        }

    def scrub(self, value):
        if isinstance(value, Mapping):
            return {
                self.scrub(str(key)): "[redacted]" if SECRETS.search(str(key)) else self.scrub(item)
                for key, item in value.items()
            }
        if isinstance(value, tuple | list):
            return [self.scrub(item) for item in value]
        if hasattr(value, "model_dump"):
            return self.scrub(value.model_dump(mode="json"))
        if not isinstance(value, str | int | float | bool | type(None)):
            value = str(value)
        if isinstance(value, str):
            for secret in self.secrets:
                value = value.replace(secret, "[redacted]")
                value = value.replace(json.dumps(secret, ensure_ascii=False)[1:-1], "[redacted]")
            value = QUOTED_SECRET.sub(r'\1"[redacted]"', value)
            value = INLINE_SECRET.sub("[redacted]", value)
            value = URL.sub("[redacted URL]", value)
        return value

    def event(
        self, stage, kind, *, status=None, data=None, code=None, section=None, timestamp=None
    ):
        stage, kind = re.sub(r"[^a-z0-9_-]", "-", stage), re.sub(r"[^a-z0-9_-]", "-", kind)
        name = self.events[0]["data"]["timezone"] if self.events else None
        timestamp = timestamp or stamp(name)
        sequence = len(self.events) + 1
        stem = f"{sequence:06}-{timestamp['filename']}-{stage}-{kind}"
        event = {
            "sequence": sequence,
            **timestamp,
            "stage": stage,
            "event": kind,
            "status": status,
            "code": self.scrub(code),
            "section": section,
            "data": self.scrub(data),
            "artifact": f"events/{stem}.json",
        }
        _write(self.path / event["artifact"], _json(event))
        self.events.append(event)
        if stage == "passage" and kind == "operation-started":
            self._start_timer(event)
        self.refresh()

    def refresh(self):
        first = self.events[0]
        identity = first["data"]
        events = self.events
        last = next(event for event in reversed(events) if event["stage"] == "attempt")
        statuses = {event["stage"]: event["status"] for event in events if event["status"]}
        rejections = [event for event in events if event["section"] == "Rejection reasons"]
        operations = [event for event in events if event["event"] == "operation-started"]
        completed = last if last["status"] in {
            "approved", "rejected", "failed", "cancelled",
        } else None
        outcome = (completed["data"] or {}) if completed else {}
        routes = next(
            (row["data"] for row in events if row["event"] == "stage-routes"),
            None,
        ) or next(
            (
                row["data"]["stage_configuration"]
                for row in events
                if row["event"] == "assessment-contract"
            ),
            {"provider": "Unavailable"},
        )
        timing = self._recorded_timing()
        meta = {
            **identity,
            **timing,
            "created": {k: first[k] for k in _STAMP_FIELDS},
            "completed": {k: completed[k] for k in _STAMP_FIELDS} if completed else None,
            "final_status": last["status"],
            "last_event": events[-1]["artifact"],
            "stage_statuses": statuses,
            "operation_count": len(operations),
            "usage": outcome.get("usage"),
            "passage_word_counts": outcome.get("passage_word_counts"),
            "retry_counters": outcome.get("retry_counters"),
            "provider_and_model": routes,
            "validation_outcomes": [
                {"stage": row["stage"], "status": row["status"], "artifact": row["artifact"]}
                for row in events
                if row["status"] in {"passed", "failed", "rejected"}
            ],
            "recovery_count": sum(event["event"] == "recovery-started" for event in events),
            "rejections": [
                {k: row[k] for k in ("artifact", "stage", "code")} for row in rejections
            ],
            "artifacts": [event["artifact"] for event in events],
            "final_rejection_reason": outcome.get("reason"),
            "last_completed_stage": next(
                (
                    row["stage"]
                    for row in reversed(events)
                    if row["stage"] != "attempt" and row["status"] in {"passed", "completed"}
                ),
                None,
            ),
        }
        timeline = self.path / "timeline.md"
        expected = "# Timeline\n\n" + "".join(
            f"- {row['display']} ({row['timestamp_utc']}) · {row['stage']} · {row['event']}"
            f" · {row['status'] or 'recorded'}"
            f"{' · ' + row['code'] if row['code'] else ''}"
            f" · [Event]({row['artifact']})\n"
            for row in events
        )
        expected = expected.encode("utf-8")
        existing = timeline.read_bytes() if timeline.exists() else b""
        if not expected.startswith(existing):
            raise OSError("Reading attempt timeline diverged from its journal")
        if expected != existing:
            with timeline.open("ab") as stream:
                stream.write(expected[len(existing) :])
                stream.flush()
                os.fsync(stream.fileno())
        _write(self.path / "attempt.json", _json(meta), snapshot=True)
        report = [
            "# Reading attempt\n",
            "## Attempt overview\n",
            f"Created {first['display']} ({first['timezone']}). Noted status: {last['status']}.\n",
            _block({**identity, "provider_and_model": routes}),
            "[Timeline](timeline.md) · [Attempt metadata](attempt.json)\n",
        ]
        for section in SECTIONS:
            records = [row for row in events if row["section"] == section]
            if records:
                report.append(f"## {section}\n")
            for row in records:
                report.extend(
                    [
                        f"### {row['display']} · {row['stage']} · {row['event']}\n",
                        f"[Event {row['sequence']}]({row['artifact']})\n",
                        _block(row["data"]),
                    ]
                )
        report.extend(
            [
                "## Final result\n",
                _block(
                    {
                        "status": last["status"],
                        "blueprint_version": identity.get("blueprint_version"),
                        "blueprint_hash": identity.get("blueprint_hash"),
                        "completed": completed["display"] if completed else "Unknown",
                        "last_completed_stage": meta["last_completed_stage"] or "Unknown",
                        "final_rejection_reason": meta["final_rejection_reason"] or "Not available",
                        "retry_number": identity["retry_number"],
                        "recovery_count": meta["recovery_count"],
                        "inference_operations_started": len(operations),
                        "generation_started_at": meta["generation_started_at"],
                        "generation_completed_at": meta["generation_completed_at"],
                        "generation_duration_ms": meta["generation_duration_ms"],
                        "generation_duration_seconds": meta["generation_duration_seconds"],
                        **outcome,
                    }
                ),
            ]
        )
        _write(self.path / "README.md", "\n".join(report), snapshot=True)

    def finish(self, status, *, reason=None, provenance=None):
        info = provenance or {}
        calls = [row["data"] for row in self.events if row["event"] == "operation-finished"]
        usage = summarize(calls)
        total_cost = usage.get("provider_reported_cost")
        name = self.events[0]["data"]["timezone"] if self.events else None
        completed_stamp = stamp(name)
        completed_at = datetime.fromisoformat(completed_stamp["timestamp_utc"])
        created_at = datetime.fromisoformat(self.events[0]["timestamp_utc"])
        timing = self._timing(completed_stamp["timestamp_utc"])
        self.event(
            "attempt",
            "status-changed",
            status=status,
            timestamp=completed_stamp,
            data={
                "reason": reason,
                "chain_operations": info.get("content_operations", "Unknown"),
                "elapsed_ms": round((completed_at - created_at).total_seconds() * 1000),
                "usage": usage,
                "passage_word_counts": ledger.passage_word_counts(calls),
                "retry_counters": info.get("retry_counters") or ledger.retry_counters(
                    calls, 1,
                ),
                "stages": info.get("stages", {}),
                "adjudication_by_rule": info.get("adjudication_by_rule", {}),
                "adjudication_outcomes": {
                    key: entry["final_outcome"]
                    for key, entry in info.get("adjudications", {}).items()
                },
                "reported_cost": total_cost or "Not available",
                **timing,
            },
        )


_STAMP_FIELDS = ("timestamp_local", "timestamp_utc", "utc_offset", "timezone")


def record(stage, kind, **details):
    if (journal := CURRENT.get()) is not None:
        journal.event(stage, kind, **details)


def current() -> AttemptLog:
    journal = CURRENT.get()
    if journal is None:
        raise RuntimeError("Reading bank operation has no attempt journal")
    return journal


@contextmanager
def wire_stage(stage):
    token = WIRE_STAGE.set(stage)
    try:
        yield
    finally:
        WIRE_STAGE.reset(token)


def wire_body(raw, *, status, complete):
    if (stage := WIRE_STAGE.get()) is not None:
        record(
            stage, "wire-body", section=section_for(stage),
            data={"status": status, "complete": complete, "body": raw.decode("utf-8", "replace")},
        )


def wire_response(content):
    if (stage := WIRE_STAGE.get()) is not None:
        record(stage, "wire-response", data=content, section=section_for(stage))


def section_for(stage):
    return {
        "passage": "Passage generation",
        "length_repair": "Passage revisions",
        "passage_suitability": "Passage generation",
        "question_feasibility": "Question generation",
        "opportunity_review": "Question generation",
        "questions": "Question generation",
        "review": "Reviews",
        "answer_semantics": "Reviews",
        "passage_semantics": "Reviews",
        "rejection_adjudication": "Reviews",
        "refine": "Refinement",
    }.get(stage)


def mark_stale(root, accepted_candidate=None):
    for path in Path(root).glob("*/*/*/attempt-*"):
        journal = AttemptLog(path)
        if not journal.acquire(blocking=False):
            continue
        try:
            if journal.events and journal.status in {"running", "interrupted"}:
                approval = next(
                    (
                        event
                        for event in reversed(journal.events)
                        if event["stage"] == "approval" and event["event"] == "gates-passed"
                    ),
                    None,
                )
                approved = (
                    accepted_candidate(approval["data"]["module_id"])
                    if approval and accepted_candidate
                    else None
                )
                if approved is not None:
                    journal.finish("approved", provenance=approved)
                elif journal.status == "running":
                    journal.finish("interrupted")
            elif journal.events:
                journal.refresh()
        finally:
            journal.close()
