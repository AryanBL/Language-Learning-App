"""Private, append-only records for one harness run."""

from __future__ import annotations

import json
import os
import secrets
import threading
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


def utc_now() -> str:
    return datetime.now(UTC).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def private_dir(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True, mode=0o700)
    try:
        path.chmod(0o700)
    except OSError:
        pass
    return path


def _default(value: Any) -> Any:
    if hasattr(value, "value"):
        return value.value
    if hasattr(value, "isoformat"):
        return value.isoformat()
    raise TypeError(f"Cannot serialize {type(value).__name__}")


class RunDirectory:
    def __init__(self, root: Path, *, run_id: str | None = None):
        self.id = run_id or datetime.now(UTC).strftime(
            "%Y%m%dT%H%M%SZ"
        ) + "-" + secrets.token_hex(3)
        self.path = private_dir(root / self.id)
        self._lock = threading.Lock()
        self.append_jsonl(
            "timeline.jsonl",
            {"at": utc_now(), "event": "run_created", "run_id": self.id},
        )

    def _path(self, relative: str | Path) -> Path:
        relative = Path(relative)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError(
                f"Record path must stay inside the run directory: {relative}"
            )
        target = self.path / relative
        private_dir(target.parent)
        return target

    def write_text(self, relative: str | Path, text: str) -> Path:
        target = self._path(relative)
        temporary = target.with_name("." + target.name + ".tmp")
        fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        try:
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
                stream.write(text)
            os.chmod(temporary, 0o600)
            os.replace(temporary, target)
        except Exception:
            try:
                temporary.unlink()
            except OSError:
                pass
            raise
        return target

    def write_json(self, relative: str | Path, value: Any) -> Path:
        return self.write_text(
            relative,
            json.dumps(value, ensure_ascii=False, indent=2, default=_default) + "\n",
        )

    def append_jsonl(self, relative: str | Path, value: Any) -> Path:
        target = self._path(relative)
        encoded = json.dumps(value, ensure_ascii=False, default=_default) + "\n"
        with self._lock:
            fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
            with os.fdopen(fd, "a", encoding="utf-8", newline="\n") as stream:
                stream.write(encoded)
            try:
                os.chmod(target, 0o600)
            except OSError:
                pass
        return target

    def event(self, name: str, **fields: Any) -> None:
        self.append_jsonl("timeline.jsonl", {"at": utc_now(), "event": name, **fields})
