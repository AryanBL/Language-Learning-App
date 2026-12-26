#!/usr/bin/env python3
"""Run the v2.6.0 reading diagnostic from a repository checkout."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))

from app.assessment.reading.diagnostic import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
