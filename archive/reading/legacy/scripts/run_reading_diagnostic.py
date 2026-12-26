#!/usr/bin/env python3
"""Run the isolated reading diagnostic and save its Phase 1 passages.

The existing harness builds and starts the backend, worker, database and mail
service through the repository Compose file on isolated loopback ports. This
wrapper adds a small amount of automation around that run:

* preflights Docker Compose before starting;
* selects the requested reading skill for both the API and worker;
* streams the harness output so long model calls remain visible;
* copies the learner-visible Phase 1 passages to a Markdown file as soon as
  they are written, even if a later stage fails; and
* always leaves the full private harness record directory available.

The run makes real provider calls. Pass --live (or set
READING_DIAGNOSTIC_AUTHORIZE_LIVE=1) to acknowledge that before it starts.
The script never starts a second host backend process: the Compose stack owns
the API and reading worker for the isolated project.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / "reading-diagnostic" / "run.py"
COMPOSE = ROOT / "compose.yaml"
RUNS = ROOT / "reading-diagnostic" / "runs"
DEFAULT_OUTPUT = ROOT / "reading-diagnostic" / "phase-1.md"
RUN_LINE = re.compile(r"^Run directory:\s*(.+?)\s*$")


def preflight() -> None:
    if not HARNESS.is_file():
        raise SystemExit(f"Reading diagnostic harness not found: {HARNESS}")
    if not COMPOSE.is_file():
        raise SystemExit(f"Compose file not found: {COMPOSE}")
    if not shutil.which("docker"):
        raise SystemExit("docker is not installed or not on PATH")
    result = subprocess.run(
        ["docker", "compose", "version"],
        capture_output=True,
        text=True,
        timeout=30,
    )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise SystemExit(f"Docker Compose v2 is required: {detail}")


def active_stacks() -> list[str]:
    """List isolated diagnostic Compose projects still running in the background."""
    result = subprocess.run(
        [
            "docker",
            "ps",
            "--filter",
            "label=com.docker.compose.project",
            "--format",
            '{{.Label "com.docker.compose.project"}}',
        ],
        capture_output=True,
        text=True,
        timeout=30,
    )
    if result.returncode != 0:
        return []
    return sorted(
        {
            line.strip()
            for line in result.stdout.splitlines()
            if line.strip().startswith("readingdiag-")
        }
    )


def phase_one_source(run_directory: Path) -> Path | None:
    """Return the harness record containing only the learner-visible Phase 1."""
    candidate = (
        run_directory / "diagnostic" / "stages" / "stage-01" / "passages.md"
    )
    if candidate.is_file() and candidate.stat().st_size > 0:
        return candidate
    return None


def write_private(path: Path, content: str) -> None:
    """Atomically replace the Markdown output with a private file mode."""
    path = path.expanduser().resolve()
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(prefix=".phase-1-", dir=path.parent)
    try:
        os.fchmod(descriptor, 0o600)
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
        os.replace(temporary, path)
    except Exception:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def newest_new_run(before: set[Path]) -> Path | None:
    if not RUNS.is_dir():
        return None
    created = [
        path
        for path in RUNS.iterdir()
        if path.is_dir() and path not in before
    ]
    if not created:
        return None
    return max(created, key=lambda path: path.stat().st_mtime)


def save_phase_one(run_directory: Path, output: Path) -> Path | None:
    source = phase_one_source(run_directory)
    if source is None:
        return None
    write_private(output, source.read_text(encoding="utf-8"))
    return source


def confirm_live(args: argparse.Namespace) -> bool:
    return bool(args.live or os.environ.get("READING_DIAGNOSTIC_AUTHORIZE_LIVE") == "1")


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Markdown file for Phase 1 passages (default: {DEFAULT_OUTPUT})",
    )
    parser.add_argument(
        "--skill",
        choices=("2.2.0", "2.3.0"),
        default=os.environ.get("READING_TIMED_SKILL", "2.3.0"),
        help="Timed reading skill used by the isolated API and worker (default: 2.3.0)",
    )
    parser.add_argument(
        "--live",
        action="store_true",
        help="Authorize real configured provider calls; the harness contacts the configured providers and may incur charges",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate prerequisites and print the run command without starting containers",
    )
    args = parser.parse_args()

    preflight()
    output = args.output.expanduser().resolve()
    if args.dry_run:
        print("Would run:")
        print(f"  READING_TIMED_SKILL={args.skill} {sys.executable} {HARNESS}")
        print(f"  Phase 1 Markdown: {output}")
        print("  Compose: isolated project from compose.yaml with API, db, mailpit and reading worker")
        return 0
    if not confirm_live(args):
        print(
            "This run sends synthetic passages, questions and prompts to the configured "
            "AI providers and may incur charges.",
            file=sys.stderr,
        )
        print(
            "Re-run with --live (or set READING_DIAGNOSTIC_AUTHORIZE_LIVE=1) to proceed; "
            "use --dry-run to check the setup first.",
            file=sys.stderr,
        )
        return 2

    running = active_stacks()
    if running:
        print(
            "Another isolated reading diagnostic stack is still running: "
            + ", ".join(running),
            file=sys.stderr,
        )
        print(
            "Stop it before starting another run (use Ctrl+C, not Ctrl+Z; if it is "
            "suspended, run 'docker compose -p <project> down -v'). Refusing to start "
            "a second stack that can spend provider credits in parallel.",
            file=sys.stderr,
        )
        return 1

    before = {path for path in RUNS.iterdir() if path.is_dir()} if RUNS.is_dir() else set()
    env = os.environ.copy()
    env["READING_TIMED_SKILL"] = args.skill

    print(f"Starting isolated reading diagnostic with skill {args.skill}…", flush=True)
    print(f"Phase 1 output will be saved to: {output}", flush=True)
    process = subprocess.Popen(
        [sys.executable, str(HARNESS)],
        cwd=ROOT,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        bufsize=1,
    )

    def handle_stop(signum, frame):
        # Do not suspend this wrapper or abort the child's cleanup with a second
        # interrupt. Forward the signal once and let the harness tear down Compose.
        if process.poll() is None:
            try:
                process.send_signal(signum)
                process.send_signal(signal.SIGCONT)
            except ProcessLookupError:
                pass

    for signal_name in ("SIGTERM", "SIGTSTP"):
        if hasattr(signal, signal_name):
            signal.signal(getattr(signal, signal_name), handle_stop)

    run_directory: Path | None = None
    saved_from: Path | None = None
    interrupted = False
    try:
        assert process.stdout is not None
        for line in process.stdout:
            sys.stdout.write(line)
            sys.stdout.flush()
            match = RUN_LINE.match(line.strip())
            if match:
                run_directory = Path(match.group(1)).resolve()
                saved_from = save_phase_one(run_directory, output)
                if saved_from is not None:
                    print(f"Phase 1 saved: {output}", flush=True)
            elif run_directory is not None and saved_from is None:
                # The directory was reported before the first stage finished;
                # copy the passage as soon as the harness publishes it.
                saved_from = save_phase_one(run_directory, output)
                if saved_from is not None:
                    print(f"Phase 1 saved: {output}", flush=True)
        return_code = process.wait()
    except KeyboardInterrupt:
        interrupted = True
        print(
            "Interrupted; waiting for the harness to clean up its Compose project.",
            file=sys.stderr,
        )
        if process.poll() is None:
            try:
                process.send_signal(signal.SIGCONT)
            except ProcessLookupError:
                pass
        try:
            return_code = process.wait(timeout=180)
        except subprocess.TimeoutExpired:
            process.terminate()
            return_code = process.wait()

    if run_directory is None:
        run_directory = newest_new_run(before)
    if run_directory is not None and saved_from is None:
        # Cover the case where the harness did not print a run-directory line
        # or exited before the path could be parsed from its output.
        saved_from = save_phase_one(run_directory, output)
        if saved_from is not None:
            print(f"Phase 1 saved: {output}", flush=True)

    if run_directory is not None:
        print(f"Full harness records: {run_directory}", flush=True)
    if saved_from is None:
        print("Phase 1 passages were not produced; no Markdown output was written.", file=sys.stderr)
        return return_code or 1
    print(f"Phase 1 source: {saved_from}", flush=True)
    if interrupted:
        return 130
    return return_code


if __name__ == "__main__":
    raise SystemExit(main())
