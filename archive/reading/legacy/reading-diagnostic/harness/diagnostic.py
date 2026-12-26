"""Drive one standalone reading diagnostic through the public HTTP API."""

from __future__ import annotations

import re
import secrets
import subprocess
import time
import urllib.parse
from datetime import UTC, datetime
from typing import Any

from .compose import ComposeStack
from .config import Settings
from .http import ApiFailure, HttpClient
from .records import RunDirectory, utc_now
from .render import combine_passages, render_module
from .solver import Solver, SolverFailure


class DiagnosticFailure(RuntimeError):
    pass


def _phase_route(version: int) -> str:
    return "v4/phases" if version in {4, 5} else "stages"


def _parse_time(value: str) -> datetime:
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=UTC)
    return parsed.astimezone(UTC)


def _mail_log_value(value: Any) -> Any:
    if isinstance(value, dict):
        return {key: _mail_log_value(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_mail_log_value(item) for item in value]
    if isinstance(value, str):
        return re.sub(r"(#token=)[^&\s\"'<>]+", r"\1[redacted]", value)
    return value


def _question_map(module: dict[str, Any]) -> dict[str, dict[str, Any]]:
    result = {}
    groups = {str(group["id"]): group for group in module.get("groups") or []}
    for unit in module.get("scoring_units") or []:
        response = unit.get("response") or {}
        options = response.get("options")
        if not options and response.get("group_id"):
            options = (groups.get(str(response["group_id"])) or {}).get("options") or []
        result[str(unit["id"])] = {
            "prompt": unit.get("prompt"),
            "family": unit.get("family"),
            "options": {str(option["id"]): option["text"] for option in options or []},
        }
    return result


class ReadingDiagnostic:
    def __init__(self, settings: Settings, run: RunDirectory, stack: ComposeStack):
        self.settings = settings
        self.records = run
        self.stack = stack
        frontend_origin = settings.env.get(
            "FRONTEND_ORIGIN", "http://localhost:3000"
        ).strip()
        self.api = HttpClient(
            stack.api_url,
            run,
            service="api",
            timeout=45,
            default_headers={"Origin": frontend_origin},
        )
        self.mail = HttpClient(stack.mailpit_url, run, service="mailpit", timeout=20)
        self.solver = Solver(settings.solver, run)
        self.stage_records: list[dict[str, Any]] = []
        self.passages: dict[int, str] = {}
        self.attempt_id: str | None = None
        self.profile_id: str | None = None
        self.final_attempt: dict[str, Any] | None = None
        self.solver_error: str | None = None

    def _write_passages(self) -> None:
        ordered = [(stage, self.passages[stage]) for stage in sorted(self.passages)]
        self.records.write_text("passages.md", combine_passages(ordered))

    def _wait_ready(self, timeout: int = 180) -> None:
        deadline = time.monotonic() + timeout
        last = "API did not respond"
        while time.monotonic() < deadline:
            try:
                response = self.api.request("GET", "/health/ready", timeout=5)
                if response.status == 200:
                    self.records.event("api_ready")
                    return
                last = f"HTTP {response.status}"
            except ApiFailure as exc:
                last = str(exc)
            time.sleep(1)
        raise DiagnosticFailure(f"API did not become ready within {timeout}s: {last}")

    def _find_verification(self, email: str, timeout: int = 60) -> str:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            response = self.mail.request(
                "GET", "/api/v1/messages?limit=100", log_transform=_mail_log_value
            )
            if response.status == 200 and isinstance(response.body, dict):
                for message in response.body.get("messages") or []:
                    recipients = message.get("To") or []
                    if not any(
                        str(recipient.get("Address", "")).lower() == email.lower()
                        for recipient in recipients
                        if isinstance(recipient, dict)
                    ):
                        continue
                    detail = self.mail.request(
                        "GET",
                        f"/api/v1/message/{message.get('ID')}",
                        log_transform=_mail_log_value,
                    )
                    if detail.status != 200 or not isinstance(detail.body, dict):
                        continue
                    content = "\n".join(
                        str(detail.body.get(key) or "") for key in ("Text", "HTML")
                    )
                    match = re.search(r"#token=([^&\s\"'<>]+)", content)
                    if match:
                        token = urllib.parse.unquote(match.group(1))
                        if len(token) >= 32:
                            self.records.event("verification_email_received")
                            return token
            time.sleep(1)
        raise DiagnosticFailure("Verification email did not arrive in Mailpit")

    def _bootstrap_learner(self) -> None:
        suffix = secrets.token_hex(8)
        email = f"reading.diagnostic.{suffix}@example.com"
        password = secrets.token_urlsafe(24)
        self.records.event("register_learner", email=email)
        self.api.request(
            "POST", "/api/auth/register", body={"email": email, "password": password}
        ).require(201)
        token = self._find_verification(email)
        self.api.request(
            "POST",
            "/api/auth/verify",
            body={"token": token},
            record_redactions=(token,),
        ).require(200)
        self.api.request(
            "POST", "/api/auth/login", body={"email": email, "password": password}
        ).require(200)
        response = self.api.request(
            "POST",
            "/api/profiles",
            body={
                "learning_language": "en",
                "support_language": "en",
                "preferences": None,
            },
        ).require(201)
        self.profile_id = str(response.body["id"])
        self.records.write_json(
            "diagnostic/learner.json",
            {"email": email, "profile_id": self.profile_id, "language": "en"},
        )
        self.records.event("profile_created", profile_id=self.profile_id)

    def _start_attempt(self) -> dict[str, Any]:
        assert self.profile_id
        response = self.api.request(
            "POST",
            f"/api/profiles/{self.profile_id}/attempts",
            body={"skill": "reading", "request_id": str(__import__("uuid").uuid4())},
        ).require(200)
        attempt = response.body
        self.attempt_id = str(attempt["id"])
        self.records.write_json("diagnostic/attempt.json", attempt)
        self.records.event("diagnostic_started", attempt_id=self.attempt_id)
        return attempt

    def _attempt(self) -> dict[str, Any]:
        assert self.attempt_id
        response = self.api.request("GET", f"/api/attempts/{self.attempt_id}").require(
            200
        )
        return response.body

    def _assign_stage(self, attempt: dict[str, Any], stage: int) -> dict[str, Any]:
        requested_at = None
        deadline = time.monotonic() + self.settings.content_wait_seconds
        checks = 0
        while time.monotonic() < deadline:
            reading = attempt.get("reading") or {}
            state = reading.get("state")
            # Unstarted deliveries expose their ID but intentionally not their
            # passages. The module appears only when the timed stage starts.
            if state == "ready_to_start" and reading.get("delivery_id"):
                return attempt
            if state == "complete" or reading.get("result"):
                return attempt
            if state not in {"ready_to_assign", "technically_missing", "evaluating"}:
                raise DiagnosticFailure(
                    f"Cannot assign reading stage {stage} while state is {state!r}"
                )
            if state == "evaluating":
                time.sleep(2)
                attempt = self._attempt()
                continue
            checks += 1
            assignment = "v4/phases" if reading.get("version") in {4, 5} else "stage"
            if requested_at is None:
                requested_at = time.monotonic()
            response = self.api.request(
                "POST",
                f"/api/attempts/{self.attempt_id}/reading/{assignment}",
                body={"stage": stage},
            )
            if response.status not in {200, 202}:
                raise ApiFailure(response.status, response.body)
            attempt = response.body
            reading = attempt.get("reading") or {}
            if reading.get("state") == "ready_to_start" and reading.get("delivery_id"):
                self.records.event(
                    "stage_assigned",
                    stage=stage,
                    checks=checks,
                    assignment_seconds=round(time.monotonic() - requested_at, 3),
                )
                return attempt
            if response.status == 202 or reading.get("waiting_for_content"):
                if checks == 1 or checks % 4 == 0:
                    try:
                        progress = self.stack.generation_status()
                    except (
                        OSError,
                        ValueError,
                        TimeoutError,
                        subprocess.SubprocessError,
                    ):
                        progress = {}
                    bands = ", ".join(
                        f"{band} attempt {row['attempts']}, "
                        f"last rejection {row['last_rejection'] or '—'}"
                        for band, row in sorted(progress.items())
                    )
                    self.records.event(
                        "stage_waiting_for_content",
                        stage=stage,
                        checks=checks,
                        generation=progress,
                    )
                    print(
                        f"Stage {stage}: waiting… {bands or 'attempt —, last rejection —'}",
                        flush=True,
                    )
                wait = 3.0 if reading.get("version") in {4, 5} else 15.0
                retry_after = response.header("retry-after")
                if retry_after:
                    try:
                        wait = max(1.0, min(30.0, float(retry_after)))
                    except ValueError:
                        pass
                time.sleep(min(wait, max(0.0, deadline - time.monotonic())))
                attempt = self._attempt()
                continue
            if reading.get("state") in {"complete"} or reading.get("result"):
                return attempt
            # A 200 response can still describe a transient assignment state.
            time.sleep(min(2.0, max(0.0, deadline - time.monotonic())))
            attempt = self._attempt()
        raise DiagnosticFailure(
            f"Reading stage {stage} was not generated within {self.settings.content_wait_seconds}s"
        )

    def _wait_evaluation(self, attempt: dict[str, Any]) -> dict[str, Any]:
        deadline = time.monotonic() + self.settings.evaluation_wait_seconds
        while time.monotonic() < deadline:
            reading = attempt.get("reading") or {}
            if reading.get("state") != "evaluating":
                return attempt
            time.sleep(2)
            attempt = self._attempt()
        raise DiagnosticFailure(
            f"Reading evaluation did not finish within {self.settings.evaluation_wait_seconds}s"
        )

    def _wait_report(self, attempt: dict[str, Any]) -> dict[str, Any]:
        deadline = time.monotonic() + self.settings.report_wait_seconds
        while time.monotonic() < deadline:
            reading = attempt.get("reading") or {}
            status = reading.get("report_status")
            if status != "pending":
                return attempt
            time.sleep(3)
            attempt = self._attempt()
        return attempt

    def _answer_stage(self, attempt: dict[str, Any]) -> dict[str, Any]:
        assert self.attempt_id
        reading = attempt["reading"]
        stage = int(reading["stage"])
        delivery_id = reading["delivery_id"]
        route = _phase_route(int(reading.get("version") or 0))
        stage_dir = f"diagnostic/stages/stage-{stage:02d}"
        self.records.write_json(f"{stage_dir}/assigned.json", attempt)
        self.records.event("stage_starting", stage=stage, delivery_id=delivery_id)

        started = (
            attempt
            if reading.get("state") == "in_progress"
            else (
                self.api.request(
                    "POST",
                    f"/api/attempts/{self.attempt_id}/reading/{route}/{stage}/start",
                    body={"delivery_id": delivery_id, "confirmed": True},
                )
                .require(200)
                .body
            )
        )
        self.records.write_json(f"{stage_dir}/started.json", started)
        active = started.get("reading") or {}
        module = active.get("module")
        if not isinstance(module, dict) or not module.get("scoring_units"):
            raise DiagnosticFailure(
                f"Stage {stage} did not expose its learner-visible module"
            )
        markdown = render_module(module, stage=stage)
        self.passages[stage] = markdown
        self.records.write_text(f"{stage_dir}/passages.md", markdown)
        if reading.get("version") in {4, 5} and stage == 1:
            self.records.write_text("phase-1.md", markdown)
        self._write_passages()
        if not active.get("deadline_at") or not active.get("server_now"):
            raise DiagnosticFailure(f"Stage {stage} did not expose a server deadline")
        remaining = (
            _parse_time(active["deadline_at"]) - _parse_time(active["server_now"])
        ).total_seconds()
        if remaining <= 1:
            raise DiagnosticFailure(f"Stage {stage} had no time left when it started")
        # Keep six seconds for the draft and final submission commits.
        solve_deadline = time.monotonic() + max(0.0, remaining - 6.0)
        self.records.event(
            "stage_started", stage=stage, remaining_seconds=round(remaining, 1)
        )

        stage_record: dict[str, Any] = {
            "stage": stage,
            "delivery_id": delivery_id,
            "module_id": module.get("id"),
            "target_band": module.get("target_band"),
            "passage_count": len(module.get("passages") or []),
            "question_count": len(module.get("scoring_units") or []),
            "questions": _question_map(module),
            "timing": {
                "remaining_at_start_seconds": round(remaining, 1),
                "deadline_at": active.get("deadline_at"),
            },
        }
        self.stage_records.append(stage_record)
        try:
            solved = self.solver.solve(module, stage=stage, deadline=solve_deadline)
        except SolverFailure as exc:
            self.solver_error = str(exc)
            stage_record["error"] = f"solver: {exc}"
            self.records.write_json(f"{stage_dir}/stage.json", stage_record)
            raise DiagnosticFailure(
                f"Answerer failed for stage {stage}: {exc}"
            ) from exc
        stage_record.update(
            {
                "answers": solved.answers,
                "rationales": solved.rationales,
                "solver_attempts": solved.attempts,
            }
        )
        self.records.write_json(
            f"{stage_dir}/answers.json",
            {"answers": solved.answers, "rationales": solved.rationales},
        )

        draft = (
            self.api.request(
                "PATCH",
                f"/api/attempts/{self.attempt_id}/reading/{route}/{stage}/draft",
                body={
                    "delivery_id": delivery_id,
                    "request_id": str(__import__("uuid").uuid4()),
                    "base_revision": int(active.get("revision") or 0),
                    "changes": solved.answers,
                    "flags": [],
                },
            )
            .require(200)
            .body
        )
        revision = int(draft["revision"])
        self.records.write_json(f"{stage_dir}/draft.json", draft)
        self.records.event("answers_saved", stage=stage, revision=revision)

        submitted_response = (
            self.api.request(
                "POST",
                f"/api/attempts/{self.attempt_id}/reading/{route}/{stage}/submit",
                body={
                    "delivery_id": delivery_id,
                    "expected_revision": revision,
                    "confirmed": True,
                },
            )
            .require(200)
            .body
        )
        submitted_at = utc_now()
        self.records.write_json(f"{stage_dir}/submitted.json", submitted_response)
        stage_record["submitted_at"] = submitted_at
        stage_record["submitted"] = True
        self.records.event("stage_submitted", stage=stage)
        evaluated = self._wait_evaluation(submitted_response)
        self.records.write_json(f"{stage_dir}/evaluated.json", evaluated)
        stage_record["post_submit_state"] = (evaluated.get("reading") or {}).get(
            "state"
        )
        evaluation = (evaluated.get("reading") or {}).get("result")
        if evaluation:
            stage_record["result"] = evaluation
        self.records.write_json(f"{stage_dir}/stage.json", stage_record)
        self.records.event(
            "stage_evaluated",
            stage=stage,
            state=(evaluated.get("reading") or {}).get("state"),
        )
        return evaluated

    def run(self) -> dict[str, Any]:
        self._wait_ready()
        self._bootstrap_learner()
        attempt = self._start_attempt()
        for _ in range(12):
            reading = attempt.get("reading") or {}
            state = reading.get("state")
            if state == "complete" or reading.get("result"):
                break
            if state == "evaluating":
                attempt = self._wait_evaluation(attempt)
                continue
            if state == "challenge_choice":
                attempt = (
                    self.api.request(
                        "POST",
                        f"/api/attempts/{self.attempt_id}/reading/v4/decision",
                        body={"decision": "start"},
                    )
                    .require(200)
                    .body
                )
                continue
            if state == "archived":
                raise DiagnosticFailure("The reading attempt was archived")
            if state == "configuration_unavailable":
                raise DiagnosticFailure("Reading configuration is unavailable")
            if state in {"ready_to_assign", "technically_missing"}:
                stage = int(reading["stage"])
                attempt = self._assign_stage(attempt, stage)
                state = (attempt.get("reading") or {}).get("state")
                if state == "complete" or (attempt.get("reading") or {}).get("result"):
                    break
            current = attempt.get("reading") or {}
            if current.get("state") in {
                "ready_to_start",
                "in_progress",
            } and current.get("delivery_id"):
                attempt = self._answer_stage(attempt)
                continue
            if current.get("state") == "evaluating":
                attempt = self._wait_evaluation(attempt)
                continue
            raise DiagnosticFailure(
                f"Unexpected reading state: {current.get('state')!r}"
            )
        else:
            raise DiagnosticFailure(
                "The reading diagnostic exceeded the stage-loop guard"
            )

        attempt = self._wait_report(attempt)
        self.final_attempt = attempt
        self.records.write_json("diagnostic/final.json", attempt)
        reading = attempt.get("reading") or {}
        result = reading.get("result")
        if not result:
            raise DiagnosticFailure(
                "The reading attempt ended without a placement result"
            )
        self.records.event(
            "diagnostic_complete",
            level=result.get("level"),
            status=result.get("status"),
            report_status=reading.get("report_status"),
        )
        self._write_answers()
        return {
            "attempt_id": self.attempt_id,
            "state": reading.get("state"),
            "result": result,
            "report_status": reading.get("report_status"),
            "report": reading.get("report"),
            "report_error": reading.get("report_error"),
            "stages": self.stage_records,
        }

    def _write_answers(self) -> None:
        lines = ["# Answers given by the independent solver", ""]
        if not self.stage_records:
            lines += ["No answers were submitted.", ""]
        for record in self.stage_records:
            stage = record["stage"]
            lines += [
                f"## Stage {stage}",
                "",
                f"Target: {record.get('target_band') or 'unknown'} · "
                f"{record.get('question_count', 0)} questions · "
                f"{record.get('solver_attempts', 0)} solver request(s)",
                "",
            ]
            questions = record.get("questions") or {}
            answers = record.get("answers") or {}
            rationales = record.get("rationales") or {}
            for index, (identifier, question) in enumerate(questions.items(), start=1):
                if identifier not in answers:
                    continue
                answer = answers[identifier]
                options = question.get("options") or {}
                rendered = (
                    f"{answer} — {options[answer]}" if answer in options else answer
                )
                lines += [
                    f"### Question {index}",
                    "",
                    str(question.get("prompt") or "").strip(),
                    "",
                    f"**Answer:** {rendered}",
                    "",
                ]
                rationale = rationales.get(identifier)
                if rationale:
                    lines += [f"**Why:** {rationale}", ""]
            if record.get("error"):
                lines += [f"**Failure:** {record['error']}", ""]
        self.records.write_text("answers.md", "\n".join(lines).rstrip() + "\n")
