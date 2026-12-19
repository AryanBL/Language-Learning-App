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
        if not worker and (waiting or any(not r["compatible"] for r in bands)):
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


def attempt_runs(root):
    if not root.exists():
        return []
    rows = []
    for child in root.iterdir():
        if not child.is_dir():
            continue
        summary = child / "summary.json"
        if not summary.exists():
            continue
        try:
            data = json.loads(summary.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(data, dict):
            continue
        rows.append(data)
    rows.sort(
        key=lambda row: (
            row.get("finished_at") or row.get("started_at") or "",
            row.get("trace_id") or "",
        ),
        reverse=True,
    )
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--log-dir", type=Path, help="Read host-run logs instead of Compose")
    parser.add_argument("--skill", choices=["reading", "listening", "writing"], default="reading")
    parser.add_argument("--trace", help="Exact trace UUID, including rotated logs")
    parser.add_argument(
        "--payloads", action="store_true", help="Print private payloads for a trace"
    )
    parser.add_argument(
        "--attempts",
        action="store_true",
        help="List readable reading attempt runs, or print a trace's summary JSON",
    )
    parser.add_argument(
        "--call",
        type=int,
        metavar="N",
        help="Print the Nth pretty-printed reading API call JSON for --trace",
    )
    args = parser.parse_args()
    if args.payloads and not args.trace:
        parser.error("--payloads requires --trace")
    if args.call is not None and not args.trace:
        parser.error("--call requires --trace")
    if args.call is not None and args.call < 1:
        parser.error("--call uses a positive call number")
    if (args.attempts or args.call is not None) and args.skill != "reading":
        parser.error("--attempts and --call are available for reading logs only")
    if not args.log_dir:
        if not args.trace and not args.attempts and not status():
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
    attempts_root = args.log_dir / "reading" / "attempts"
    if args.call is not None or args.attempts:
        if args.call is not None:
            calls = sorted((attempts_root / args.trace / "calls").glob("*.json"))
            if not calls:
                print("No readable API call files recorded for this trace.")
                return
            if args.call > len(calls):
                raise SystemExit(f"Trace has {len(calls)} recorded API calls.")
            print(calls[args.call - 1].read_text(encoding="utf-8").rstrip())
            return
        if args.trace:
            summary = attempts_root / args.trace / "summary.json"
            if not summary.exists():
                print("No readable attempt summary recorded for this trace.")
                return
            print(summary.read_text(encoding="utf-8").rstrip())
            return
        runs = attempt_runs(attempts_root)
        if not runs:
            print("No readable reading attempt runs recorded.")
            return
        for row in runs[:15]:
            totals = row.get("totals", {})
            usage = totals.get("usage", {}).get("total_tokens", {})
            result = row.get("result") or {}
            print(
                row.get("finished_at") or row.get("started_at"),
                row.get("trace_id"),
                row.get("status"),
                f"calls={totals.get('api_calls', 0)}",
                f"tokens={usage.get('sum', '?')}",
                f"accepted={result.get('accepted')}",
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
