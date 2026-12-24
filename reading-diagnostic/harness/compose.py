"""Run-specific Compose project and artifact collection."""

from __future__ import annotations

import json
import os
import shutil
import socket
import subprocess
import tarfile
import tempfile
from collections import Counter
from pathlib import Path
from typing import Any

from .records import RunDirectory, private_dir, utc_now


class ComposeError(RuntimeError):
    pass


def free_loopback_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind(("127.0.0.1", 0))
        return int(server.getsockname()[1])


def require_docker() -> None:
    if not shutil.which("docker"):
        raise ComposeError("docker is not installed or not on PATH")
    check = subprocess.run(
        ["docker", "compose", "version"], capture_output=True, text=True, timeout=30
    )
    if check.returncode != 0:
        raise ComposeError(
            "Docker Compose v2 is required: " + (check.stderr or check.stdout).strip()
        )


class ComposeStack:
    def __init__(
        self, settings_root: Path, run: RunDirectory, env: dict[str, str] | None = None
    ):
        self.root = settings_root
        self.run = run
        self.env = env or {}
        self.project = "readingdiag-" + run.id.lower().replace("_", "-")
        self.api_port = free_loopback_port()
        self.mailpit_port = free_loopback_port()
        while self.mailpit_port == self.api_port:
            self.mailpit_port = free_loopback_port()
        self.base_file = self.root / "compose.yaml"
        self.override_file = self.run.path / "compose.override.yaml"
        self.compose_commands = 0

    def write_override(self) -> None:
        version = self.env.get("READING_TIMED_SKILL", "2.3.0")
        if version not in {"2.2.0", "2.3.0", "2.5.0"}:
            raise ComposeError("Choose timed skill 2.2.0, 2.3.0, or 2.5.0")
        text = f"""# Generated for this harness run. The repository compose.yaml is unchanged.
services:
  db:
    ports: !override []
  mailpit:
    ports: !override
      - "127.0.0.1:{self.mailpit_port}:8025"
  api:
    ports: !override
      - "127.0.0.1:{self.api_port}:8000"
    environment:
      DIAGNOSTIC_LLM_LOG: full
      DIAGNOSTIC_LLM_LOG_DIR: /srv/logs/diagnostics
      DIAGNOSTIC_LLM_LOG_BYTES: "100000000"
      DIAGNOSTIC_LLM_LOG_BACKUPS: "20"
      DIAGNOSTIC_LLM_LOG_ATTEMPTS: "1000"
      READING_DIAGNOSTIC_V3_ENABLED: "true"
      READING_TIMED_SKILL: "{version}"
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health/ready', timeout=2)"]
      interval: 3s
      timeout: 3s
      retries: 60
      start_period: 5s
  reading-worker:
    depends_on:
      api:
        condition: service_healthy
    environment:
      DIAGNOSTIC_LLM_LOG: full
      DIAGNOSTIC_LLM_LOG_DIR: /srv/logs/diagnostics
      DIAGNOSTIC_LLM_LOG_BYTES: "100000000"
      DIAGNOSTIC_LLM_LOG_BACKUPS: "20"
      DIAGNOSTIC_LLM_LOG_ATTEMPTS: "1000"
      RUN_LIVE_AI_TESTS: "1"
      READING_DIAGNOSTIC_V3_ENABLED: "true"
      READING_TIMED_SKILL: "{version}"
      READING_WAITING_ONLY: "1"
      READING_SEGMENTED_GENERATION: "${{READING_SEGMENTED_GENERATION:-false}}"
      READING_WORKER_LANGUAGE: en
"""
        self.run.write_text("compose.override.yaml", text)

    def _command(self, *args: str) -> list[str]:
        return [
            "docker",
            "compose",
            "--ansi",
            "never",
            "--project-name",
            self.project,
            "--project-directory",
            str(self.root),
            "--file",
            str(self.base_file),
            "--file",
            str(self.override_file),
            "--profile",
            "reading-bank",
            *args,
        ]

    def run_command(
        self,
        *args: str,
        timeout: int | None = None,
        check: bool = True,
        echo: bool = False,
    ) -> subprocess.CompletedProcess[str]:
        self.compose_commands += 1
        number = self.compose_commands
        command = self._command(*args)
        started = utc_now()
        result = subprocess.run(
            command,
            cwd=self.root,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
        )
        self.run.append_jsonl(
            "compose/commands.jsonl",
            {
                "at": started,
                "number": number,
                "command": ["docker", "compose", *command[3:]],
                "exit_code": result.returncode,
                "stdout": result.stdout,
                "stderr": result.stderr,
            },
        )
        if echo and result.stdout.strip():
            print(result.stdout.strip(), flush=True)
        if check and result.returncode != 0:
            detail = (result.stderr or result.stdout).strip()
            raise ComposeError(
                f"docker compose {' '.join(args)} failed ({result.returncode}): {detail[-1500:]}"
            )
        return result

    def up(self) -> None:
        self.write_override()
        self.run.write_json(
            "compose/project.json",
            {
                "project": self.project,
                "api_port": self.api_port,
                "mailpit_port": self.mailpit_port,
                "base_file": str(self.base_file),
                "override_file": "compose.override.yaml",
            },
        )
        self.run_command(
            "up",
            "--detach",
            "--build",
            "db",
            "mailpit",
            "api",
            "reading-worker",
            timeout=2700,
        )

    @property
    def api_url(self) -> str:
        return f"http://127.0.0.1:{self.api_port}"

    @property
    def mailpit_url(self) -> str:
        return f"http://127.0.0.1:{self.mailpit_port}"

    def collect_logs(self) -> None:
        result = self.run_command(
            "logs", "--no-color", "--timestamps", check=False, timeout=180
        )
        self.run.write_text("services/compose.log", result.stdout + result.stderr)
        status = self.run_command("ps", "--format", "json", check=False, timeout=60)
        rows = []
        for line in status.stdout.splitlines():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue
        self.run.write_json("services/containers.json", rows)

    def extract_application_logs(self) -> None:
        probe = self.run_command(
            "exec",
            "-T",
            "api",
            "sh",
            "-c",
            "test -d /srv/logs/diagnostics",
            check=False,
            timeout=30,
        )
        if probe.returncode != 0:
            self.run.event("application_logs", present=False)
            return
        command = self._command(
            "exec",
            "-T",
            "api",
            "python",
            "-c",
            "import sys,tarfile; a=tarfile.open(fileobj=sys.stdout.buffer,mode='w|'); "
            "a.add('/srv/logs/diagnostics',arcname='.'); a.close()",
        )
        self.compose_commands += 1
        number = self.compose_commands
        destination = private_dir(self.run.path / "llm" / "application")
        stderr_file = tempfile.TemporaryFile(mode="w+")
        process = subprocess.Popen(
            command, cwd=self.root, stdout=subprocess.PIPE, stderr=stderr_file
        )
        files = 0
        code: int | None = None
        try:
            assert process.stdout is not None
            with tarfile.open(fileobj=process.stdout, mode="r|*") as archive:
                for member in archive:
                    name = member.name.removeprefix("./")
                    if not name or not member.isfile():
                        continue
                    relative = Path(name)
                    if relative.is_absolute() or ".." in relative.parts:
                        continue
                    target = destination / relative
                    private_dir(target.parent)
                    source = archive.extractfile(member)
                    if source is None:
                        continue
                    with target.open("wb") as stream:
                        shutil.copyfileobj(source, stream)
                    try:
                        target.chmod(0o600)
                    except OSError:
                        pass
                    files += 1
            code = process.wait(timeout=120)
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()
            stderr_file.seek(0)
            stderr = stderr_file.read()
            stderr_file.close()
        self.run.append_jsonl(
            "compose/commands.jsonl",
            {
                "at": utc_now(),
                "number": number,
                "command": [
                    "docker",
                    "compose",
                    *command[3:],
                    "> <run>/llm/application",
                ],
                "exit_code": code,
                "stdout": f"extracted {files} application log files",
                "stderr": stderr,
            },
        )
        if code != 0:
            raise ComposeError(
                f"Could not extract application diagnostic logs ({code}): {stderr[-500:]}"
            )
        self.run.event("application_logs", present=True, files=files)

    def module_traces(self, attempt_id: str) -> list[dict[str, Any]]:
        """Read correlation metadata only; never select public content or answer keys."""
        from uuid import UUID

        identifier = str(UUID(attempt_id))
        query = (
            "SELECT d.stage, d.id, d.module_id, coalesce(m.provenance->>'trace_id','') "
            "FROM reading_deliveries d JOIN reading_modules m ON m.id=d.module_id "
            f"WHERE d.attempt_id='{identifier}' UNION ALL "
            "SELECT p.stage,p.phase_id,p.module_id,coalesce(m.provenance->>'trace_id','') "
            "FROM reading_phase_modules p JOIN reading_modules m ON m.id=p.module_id "
            f"WHERE p.attempt_id='{identifier}' ORDER BY 1"
        )
        result = self.run_command(
            "exec",
            "-T",
            "db",
            "psql",
            "-U",
            "language",
            "-d",
            "language",
            "-At",
            "-F",
            "|",
            "-c",
            query,
            check=False,
            timeout=30,
        )
        rows = []
        if result.returncode != 0:
            return rows
        for line in result.stdout.splitlines():
            parts = line.strip().split("|")
            if len(parts) != 4:
                continue
            stage, delivery, module, trace = parts
            rows.append(
                {
                    "stage": int(stage),
                    "delivery_id": delivery,
                    "module_id": module,
                    "generation_trace_id": trace,
                }
            )
        return rows

    def generation_status(self) -> dict[str, dict[str, Any]]:
        """Read content-free progress from the isolated harness database."""
        query = """
            SELECT json_build_object(
                'band', blueprint_id, 'status', status,
                'last_rejection', provenance->>'last_rejection',
                'call_counts', provenance->'call_counts',
                'latency_ms', provenance->'trace_time_to_complete_ms'
            ) FROM reading_modules ORDER BY generated_at, id
        """
        result = self.run_command(
            "exec",
            "-T",
            "db",
            "psql",
            "-U",
            "language",
            "-d",
            "language",
            "-At",
            "-c",
            query,
            check=False,
            timeout=5,
        )
        bands: dict[str, dict[str, Any]] = {}
        if result.returncode:
            return bands
        for line in result.stdout.splitlines():
            row = json.loads(line)
            band = bands.setdefault(
                row["band"],
                dict(
                    attempts=0,
                    last_rejection=None,
                    accepted_latency_ms=None,
                    call_counts=Counter(),
                ),
            )
            band["attempts"] += 1
            if row["last_rejection"]:
                band["last_rejection"] = row["last_rejection"]
            if row["status"] == "accepted":
                band["accepted_latency_ms"] = row["latency_ms"]
            band["call_counts"].update(row["call_counts"] or {})
        return bands

    def down(self) -> None:
        try:
            self.run_command(
                "down", "--volumes", "--remove-orphans", "--timeout", "30", timeout=180
            )
        except Exception as exc:
            self.run.event("compose_down_failed", error=str(exc))
