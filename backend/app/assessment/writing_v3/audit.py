"""Rebuild private operator timelines from the durable, text-free event ledger."""

import json
import os
from datetime import UTC
from pathlib import Path
from uuid import uuid4

from app.config import get_settings
from app.db import get_pool


def _write(path: Path, text: str):
    temporary = path.with_name(f".{path.name}.{uuid4().hex}")
    fd = os.open(temporary, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as file:
            file.write(text)
            file.flush()
            os.fsync(file.fileno())
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def _json(value):
    return json.dumps(value, ensure_ascii=False, indent=2, default=str) + "\n"


def export_next():
    with get_pool().connection() as db, db.transaction():
        attempt = db.execute(
            """SELECT a.id,a.created_at,a.closed_at,a.state,a.journal_sequence
               FROM writing_v3_attempts a WHERE EXISTS (
                   SELECT 1 FROM writing_v3_events e
                   WHERE e.attempt_id=a.id AND e.sequence>a.journal_sequence)
               ORDER BY a.created_at LIMIT 1 FOR UPDATE OF a SKIP LOCKED"""
        ).fetchone()
        if not attempt:
            return False
        events = db.execute(
            """SELECT sequence,slot,stage,event,data,created_at FROM writing_v3_events
               WHERE attempt_id=%s ORDER BY sequence""", (attempt["id"],)
        ).fetchall()
        folder = Path(get_settings().writing_v3_attempt_log_directory).joinpath(
            *attempt["created_at"].astimezone().strftime("%Y/%m/%d").split("/"),
            f"attempt-{attempt['id']}",
        )
        event_folder = folder / "events"
        folder.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        folder.mkdir(mode=0o700, exist_ok=True)
        event_folder.mkdir(mode=0o700, exist_ok=True)
        summary = {k: v for k, v in attempt.items() if k != "journal_sequence"}
        end = attempt["closed_at"] or events[-1]["created_at"]
        summary["elapsed_ms"] = round((end - attempt["created_at"]).total_seconds() * 1000)
        summary["events"] = len(events)
        summary["provider_dispatches"] = sum(row["event"] == "call_dispatched" for row in events)
        summary["sessions"] = {
            row["data"]["session_id"]: {
                "slot": row["slot"], "state": row["data"]["state"],
                "outcome": row["data"]["outcome"],
            }
            for row in events if row["event"] == "settled"
        }
        timeline = [
            "# Writing V3 attempt", "", f"Attempt `{attempt['id']}` · {attempt['state']}", "",
        ]
        for row in events:
            stamp = row["created_at"]
            row["local_timestamp"] = stamp.astimezone().isoformat()
            row["utc_timestamp"] = stamp.astimezone(UTC).isoformat()
            row["attempt_id"] = attempt["id"]
            index = row["sequence"]
            target = event_folder / f"{index:09}.json"
            if index > attempt["journal_sequence"] or not target.exists():
                _write(target, _json(row))
            lane = f"Task {row['slot']}" if row["slot"] in (1, 2, 3) else "Attempt"
            state = (row["data"].get("status") or row["data"].get("outcome")
                     or row["data"].get("code") or "")
            timeline.append(
                f"- {row['local_timestamp']} · {lane} · "
                f"[{row['stage']} / {row['event']}](events/{index:09}.json) {state}"
            )
        _write(folder / "attempt.json", _json(summary))
        _write(folder / "timeline.md", "\n".join(timeline) + "\n")
        db.execute(
            "UPDATE writing_v3_attempts SET journal_sequence=%s WHERE id=%s",
            (events[-1]["sequence"], attempt["id"]),
        )
        return True


def expire_payloads():
    with get_pool().connection() as db:
        return db.execute(
            """DELETE FROM writing_v3_audit_payloads p USING writing_v3_events e,
               writing_v3_attempts a WHERE p.event_id=e.sequence AND e.attempt_id=a.id
               AND a.closed_at<=now()-interval '30 days'"""
        ).rowcount
