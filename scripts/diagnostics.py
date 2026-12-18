"""Read-only local Compose diagnostics. Does not contact model providers."""

import argparse
import json
import subprocess
import sys
from collections import Counter, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def compose(*args):
    return subprocess.check_output(
        ["docker", "compose", "--profile", "reading-bank", *args], cwd=ROOT, text=True
    )


def status():
    services = compose("ps", "--status", "running", "--services").splitlines()
    worker = "reading-worker" in services
    print("Reading worker:", "running" if worker else "stopped")
    if "api" not in services:
        print("API stopped; inventory unavailable.")
        return False
    rows = json.loads(
        compose("exec", "-T", "api", "python", "-m", "app.assessment.reading", "inventory")
    )
    for language in sorted({r["language"] for r in rows}):
        bands = [r for r in rows if r["language"] == language]
        print(
            language,
            "compatible/target:",
            " ".join(f"{r['blueprint']}={r['compatible']}/{r['target']}" for r in bands),
        )
        waiting = [r["blueprint"] for r in bands if r["waiting"]]
        if waiting:
            print("  Waiting for new content:", ", ".join(waiting))
        if not worker and any(not r["compatible"] for r in bands):
            print("  Missing stock will not replenish automatically.")
    return True


def records(path):
    backups = [p for p in path.parent.glob(path.name + ".*") if p.suffix[1:].isdigit()]
    for part in [*sorted(backups, key=lambda p: -int(p.suffix[1:])), path]:
        if part.exists():
            with part.open(encoding="utf-8") as stream:
                for line in stream:
                    try:
                        yield json.loads(line)
                    except json.JSONDecodeError:
                        continue  # interrupted or in-progress write


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--log-dir", type=Path, help="Read host-run logs instead of Compose")
    parser.add_argument("--skill", choices=["reading", "listening", "writing"], default="reading")
    parser.add_argument("--trace", help="Exact trace UUID, including rotated logs")
    parser.add_argument(
        "--payloads", action="store_true", help="Print private payloads for a trace"
    )
    args = parser.parse_args()
    if args.payloads and not args.trace:
        parser.error("--payloads requires --trace")
    if not args.log_dir:
        if not args.trace and not status():
            return
        sys.stdout.flush()
        # Filter inside the API container so private files stay in the named volume.
        with Path(__file__).open("rb") as source:
            subprocess.run(
                [
                    "docker",
                    "compose",
                    "exec",
                    "-T",
                    "api",
                    "python",
                    "-",
                    "--log-dir",
                    "/srv/logs/diagnostics",
                    *sys.argv[1:],
                ],
                stdin=source,
                cwd=ROOT,
                check=True,
            )
        return
    path = (
        args.log_dir / args.skill / "calls.jsonl"
        if args.payloads
        else args.log_dir / "performance.jsonl"
    )
    events = (r for r in records(path) if r["skill"] == args.skill)
    if args.trace:
        events = (r for r in events if r["trace_id"] == args.trace)
    else:
        events = iter(deque(events, maxlen=15))
    totals = Counter()
    found = False
    for r in events:
        found = True
        name = r["event"]
        if name in (
            "response",
            "retry_wait_end",
            "provider_cooldown_end",
            "bank_lookup_end",
            "bank_acceptance_end",
        ):
            totals[name] += r["duration_ms"]
        info = " ".join(
            f"{k}={r[k]}"
            for k in (
                "blueprint",
                "operation",
                "provider",
                "model",
                "probe",
                "attempt",
                "http_status",
                "duration_ms",
                "seconds",
                "error",
                "reason",
                "outcome",
                "request_bytes",
                "response_bytes",
            )
            if r.get(k) is not None
        )
        print(r["timestamp"], r["trace_id"], f"+{r['elapsed_ms']}ms", name, info)
        if args.payloads and "payload" in r:
            print(json.dumps(r["payload"], ensure_ascii=False, indent=2))
    if not found:
        print("No matching events recorded.")
    if totals and args.trace:
        print("Recorded timings (ms):", dict(totals))


if __name__ == "__main__":
    main()
