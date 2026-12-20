"""Append private log records with bounded, process-safe rotation."""

import os
import threading
from pathlib import Path

if os.name == "posix":
    import fcntl

_lock = threading.Lock()


def append_rotating(path: Path, records: bytes, *, max_bytes: int, backups: int) -> None:
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with _lock, (path.parent / ".lock").open("a") as lock:
        if os.name == "posix":
            fcntl.flock(lock, fcntl.LOCK_EX)
        if path.exists() and path.stat().st_size + len(records) > max_bytes:
            for index in range(backups, 0, -1):
                previous = path if index == 1 else Path(f"{path}.{index - 1}")
                if previous.exists():
                    previous.replace(f"{path}.{index}")
        fd = os.open(path, os.O_CREAT | os.O_APPEND | os.O_WRONLY, 0o600)
        with os.fdopen(fd, "ab") as stream:
            stream.write(records)
