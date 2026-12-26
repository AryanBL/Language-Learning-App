#!/usr/bin/env python3
"""Run one isolated, automatically answered reading diagnostic."""

from __future__ import annotations

import signal
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from harness.app import main  # noqa: E402


def _interrupt(signum, frame):
    # Treat suspension/termination like Ctrl+C so the finally block always
    # collects artifacts and tears down the isolated Compose stack.
    raise KeyboardInterrupt


if __name__ == "__main__":
    for signal_name in ("SIGTERM", "SIGTSTP"):
        if hasattr(signal, signal_name):
            signal.signal(getattr(signal, signal_name), _interrupt)
    raise SystemExit(main())
