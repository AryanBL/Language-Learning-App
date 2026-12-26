#!/usr/bin/env python3
"""Read Compose status and persisted reading-worker activity."""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "compose.yaml"
CONFIG_FAILURES = {
    "payment_required", "invalid_credentials", "configuration", "unsupported_model",
    "unsupported_parameters", "quota_exhausted", "promotion_quota_exhausted",
}


def compose(*args):
    try:
        result = subprocess.run(
            ["docker", "compose", "-f", str(CONFIG), "--profile", "reading-bank", *args],
            cwd=ROOT, capture_output=True, text=True, timeout=15, check=False,
        )
    except FileNotFoundError as exc:
        raise RuntimeError("Docker executable is unavailable") from exc
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError("Docker Compose command timed out") from exc
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or f"Compose exited with code {result.returncode}")
    return result.stdout


def containers(output):
    if not output.strip():
        return []
    try:
        rows = json.loads(output)
    except json.JSONDecodeError:
        rows = [json.loads(line) for line in output.splitlines() if line.strip()]
    if isinstance(rows, dict):
        rows = [rows]
    if not isinstance(rows, list) or not all(
        isinstance(row, dict) and row.get("Service") == "reading-worker"
        and isinstance(row.get("State"), str) for row in rows
    ):
        raise ValueError("Unexpected Compose container status")
    return rows


def operational_status(report):
    activity = report["recent_activity"]
    latest = activity[0] if activity and activity[0]["recent"] else {}
    cooling = [route for route in report["routes"] if route["cooling_down"]]
    if report["configuration_errors"] or any(
        route["failure_code"] in CONFIG_FAILURES for route in cooling
    ):
        return "provider_configuration_blocked"
    if cooling:
        return "provider_cooldown"
    if latest.get("status") in {"candidate", "validating"} and (
        latest.get("outcome") != "review_pending"
    ):
        return "recent_candidate_processing"
    if latest.get("status") == "accepted":
        return "recent_inventory_replenishment"
    if sum(
        row["recent"] and row["status"] == "rejected" and row["failure_category"] != "execution"
        for row in activity[:3]
    ) >= 2:
        return "repeated_candidate_rejections"
    if report["waiting_bands"] or report["pending_candidates"]:
        return "unknown"
    if report["waiting_only"]:
        return "no_compatible_inventory_demand"
    if report["inventory"] and all(
        row["compatible"] >= row["target"] for row in report["inventory"]
    ):
        return "idle"
    return "unknown"


def main() -> int:
    result = {"service": "reading-worker", "container": "unknown", "operation": "unknown"}
    try:
        if not CONFIG.is_file():
            raise RuntimeError(f"Compose configuration missing at {CONFIG}")
        rows = containers(compose("ps", "--all", "--format", "json", "reading-worker"))
        if any(row["State"] == "running" for row in rows):
            result["container"] = "running"
            report = json.loads(compose(
                "exec", "-T", "reading-worker", "python", "-m", "app.assessment.reading",
                "worker-health",
            ))
            result["operation"] = operational_status(report)
            result["details"] = report
        elif any(row["State"] in {"exited", "dead"} for row in rows):
            result["container"] = "exited"
            result["exit_codes"] = [row.get("ExitCode") for row in rows]
        elif not rows or all(row["State"] in {"created", "paused"} for row in rows):
            result["container"] = "stopped"
        else:
            result["container_states"] = [row["State"] for row in rows]
    except (RuntimeError, ValueError, TypeError, KeyError) as exc:
        result["error"] = str(exc)
    print(json.dumps(result, indent=2))
    if "error" in result or result["container"] == "unknown":
        return 2
    if result["container"] != "running" or result["operation"] in {
        "provider_configuration_blocked", "repeated_candidate_rejections",
    }:
        return 1
    return 0 if result["operation"] != "unknown" else 2


if __name__ == "__main__":
    raise SystemExit(main())
