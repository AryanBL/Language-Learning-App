"""Top-level orchestration, cleanup and human-readable run summary."""

from __future__ import annotations

import hashlib
import platform
import sys
from typing import Any

from .compose import ComposeStack, require_docker
from .config import load_settings
from .diagnostic import ReadingDiagnostic
from .records import RunDirectory, utc_now


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _write_summary(
    run: RunDirectory,
    *,
    started_at: str,
    status: str,
    error: str | None,
    completed: dict[str, Any] | None,
    diagnostic: ReadingDiagnostic | None,
    generation: dict[str, dict[str, Any]],
    index: dict[str, Any] | None,
) -> None:
    finished_at = utc_now()
    result = (completed or {}).get("result") or {}
    stages = []
    for record in diagnostic.stage_records if diagnostic else []:
        stages.append(
            {
                "stage": record.get("stage"),
                "target_band": record.get("target_band"),
                "question_count": record.get("question_count"),
                "solver_attempts": record.get("solver_attempts"),
                "submitted": record.get("submitted", False),
                "post_submit_state": record.get("post_submit_state"),
                "error": record.get("error"),
            }
        )
    summary = {
        "run_id": run.id,
        "status": status,
        "started_at": started_at,
        "finished_at": finished_at,
        "error": error,
        "attempt_id": diagnostic.attempt_id if diagnostic else None,
        "placement": {
            "level": result.get("level"),
            "status": result.get("status"),
            "limitation": result.get("limitation"),
        }
        if result
        else None,
        "report_status": (completed or {}).get("report_status"),
        "report_error": (completed or {}).get("report_error"),
        "stages": stages,
        "generation": generation,
        "solver_error": diagnostic.solver_error if diagnostic else None,
        "llm_index": index,
    }
    run.write_json("summary.json", summary)

    lines = [
        f"# Reading diagnostic run `{run.id}`",
        "",
        f"**Status:** {status.replace('_', ' ')}",
        "",
    ]
    if result:
        lines += [
            "## Placement",
            "",
            f"- Level: **{result.get('level') or 'not established'}**",
            f"- Result status: {result.get('status')}",
            f"- Reading feedback: {(completed or {}).get('report_status') or 'not produced'}",
        ]
        if result.get("limitation"):
            lines += [f"- Limitation: {result['limitation']}"]
        lines += [""]
    if stages:
        lines += [
            "## Stages",
            "",
            "| Stage | Target | Questions | Solver requests | Submitted | Next state |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
        for stage in stages:
            lines.append(
                f"| {stage['stage']} | {stage['target_band'] or '—'} | "
                f"{stage['question_count'] or 0} | {stage['solver_attempts'] or 0} | "
                f"{'yes' if stage['submitted'] else 'no'} | {stage['post_submit_state'] or '—'} |"
            )
        lines += [""]
    if error:
        lines += ["## Failure", "", error, ""]
    lines += ["## Generation", ""]
    if generation:
        lines += [
            "| Band | Attempts | Last rejection | Accepted latency | Calls |",
            "| --- | ---: | --- | ---: | --- |",
        ]
        for band, row in sorted(generation.items()):
            latency = row["accepted_latency_ms"]
            accepted = f"{latency / 1000:.2f} s" if latency is not None else "—"
            counts = ", ".join(
                f"{key} {count}" for key, count in sorted(row["call_counts"].items())
            )
            lines.append(
                f"| {band} | {row['attempts']} | {row['last_rejection'] or '—'} | "
                f"{accepted} | {counts or '—'} |"
            )
    else:
        lines += ["No generation metrics recorded."]
    lines += [""]
    lines += [
        "## Records",
        "",
        "- `passages.md` — generated passages and questions as shown to the learner",
        "- `answers.md` — the independent solver's answers and rationales",
        "- `diagnostic/` — stage assignments, timing, drafts, submissions and results",
        "- `llm/application/` — every application provider call and attempt",
        "- `llm/solver/` — every answerer request, response and validation retry",
        "- `llm/index.json` — stage, module, generation trace and report correlation",
        "- `http/exchanges.jsonl` — API and Mailpit request/response transcript",
        "- `services/compose.log` — container logs",
        "",
    ]
    run.write_text("summary.md", "\n".join(lines))
    run.event("run_finished", status=status, error=error)


def main() -> int:
    try:
        settings = load_settings()
        require_docker()
    except Exception as exc:
        print(f"Cannot start the reading diagnostic: {exc}", file=sys.stderr)
        return 2
    run = RunDirectory(settings.runs_root)
    started_at = utc_now()
    run.write_json(
        "run.json",
        {
            "run_id": run.id,
            "started_at": started_at,
            "python": platform.python_version(),
            "platform": platform.platform(),
            "repository": str(settings.root),
            "solver": {
                "model": settings.solver.model,
                "endpoint": settings.solver.endpoint,
                "temperature": settings.solver.temperature,
                "max_tokens": settings.solver.max_tokens,
                "max_attempts": settings.solver.max_attempts,
            },
        },
    )
    base_compose = (settings.root / "compose.yaml").read_text(encoding="utf-8")
    run.write_text("compose/repository.yaml", base_compose)
    stack: ComposeStack | None = None
    diagnostic: ReadingDiagnostic | None = None
    completed: dict[str, Any] | None = None
    index: dict[str, Any] | None = None
    generation: dict[str, dict[str, Any]] = {}
    status = "failed"
    error: str | None = None
    try:
        stack = ComposeStack(settings.root, run, settings.env)
        diagnostic = ReadingDiagnostic(settings, run, stack)
        print(f"Run directory: {run.path}", flush=True)
        print("Building and starting the isolated backend stack…", flush=True)
        stack.up()
        print(f"Stack is starting at {stack.api_url}; waiting for the API.", flush=True)
        completed = diagnostic.run()
        status = "complete"
    except KeyboardInterrupt:
        error = "Interrupted by the operator"
        status = "interrupted"
    except Exception as exc:
        error = f"{type(exc).__name__}: {exc}"
        status = "failed"
        run.event("run_failed", error=error)
        print(f"Run failed: {error}", file=sys.stderr, flush=True)
    finally:
        if stack is not None:
            try:
                stack.run_command(
                    "stop", "--timeout", "30", "reading-worker", check=False, timeout=60
                )
                try:
                    generation = stack.generation_status()
                except Exception as exc:
                    run.event("generation_status_lookup_failed", error=str(exc))
                if diagnostic is not None and diagnostic.attempt_id:
                    try:
                        rows = stack.module_traces(diagnostic.attempt_id)
                    except Exception as exc:
                        rows = []
                        run.event("module_trace_lookup_failed", error=str(exc))
                    index = {
                        "description": (
                            "Application generation calls are grouped by trace_id under "
                            "llm/application/reading/attempts/<trace_id>/. Feedback calls use "
                            "reading/calls.jsonl with the attempt UUID as trace_id."
                        ),
                        "stages": rows,
                        "report": {
                            "trace_id": diagnostic.attempt_id,
                            "operation": "report",
                        },
                    }
                    run.write_json("llm/index.json", index)
                stack.collect_logs()
                stack.extract_application_logs()
            except Exception as exc:
                run.event("artifact_collection_failed", error=str(exc))
                if error is None:
                    status = "failed"
                    error = f"Artifact collection failed: {exc}"
            finally:
                stack.down()
        if diagnostic is not None:
            try:
                diagnostic._write_answers()
            except Exception as exc:
                run.event("answers_write_failed", error=str(exc))
        _write_summary(
            run,
            started_at=started_at,
            status=status,
            error=error,
            completed=completed,
            diagnostic=diagnostic,
            generation=generation,
            index=index,
        )
    if completed:
        result = completed.get("result") or {}
        print(
            f"Completed: reading level {result.get('level') or 'not established'} "
            f"({result.get('status')}); report {completed.get('report_status') or 'not produced'}.",
            flush=True,
        )
    print(f"Records: {run.path}", flush=True)
    if error:
        print(error, file=sys.stderr, flush=True)
    return 0 if status == "complete" else 1
