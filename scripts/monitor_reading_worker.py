#!/usr/bin/env python3
"""Check whether the reading-worker Compose service is running.

Exit code: 0 when running, 1 otherwise. Intended for cron / health checks.
"""
import subprocess
import sys

ROOT = "/mnt/f/Software Engineering/Project/Language-Learning-App"


def compose(*args):
    return subprocess.run(
        ["docker", "compose", "--profile", "reading-bank", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )


def main() -> int:
    result = compose("ps", "--services", "--filter", "status=running")
    services = [line.strip() for line in result.stdout.splitlines() if line.strip()]
    running = "reading-worker" in services
    print("reading-worker:", "running" if running else "stopped")
    if not running:
        stopped = compose("ps", "--services", "--filter", "status=exited").stdout.splitlines()
        if "reading-worker" in stopped:
            print("  Container exists but exited; inspect with:")
            print("    docker compose --profile reading-bank logs reading-worker")
    return 0 if running else 1


if __name__ == "__main__":
    sys.exit(main())
