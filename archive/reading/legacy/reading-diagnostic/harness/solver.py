"""Independent, recorded answerer. It receives public content and never an answer key."""

from __future__ import annotations

import json
import re
import socket
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any

from .config import SolverSettings
from .http import sanitize
from .records import RunDirectory, utc_now


class SolverFailure(RuntimeError):
    pass


class SolverTimeout(SolverFailure):
    pass


@dataclass
class SolverAnswer:
    answers: dict[str, str]
    rationales: dict[str, str]
    attempts: int


def _words(text: str) -> int:
    return sum(
        any(character.isalnum() for character in token) for token in text.split()
    )


def solver_input(module: dict[str, Any]) -> dict[str, Any]:
    """Build the complete answerer input from public module content only."""
    groups = {str(group["id"]): group for group in module.get("groups") or []}
    questions = []
    for unit in module.get("scoring_units") or []:
        response = unit.get("response") or {}
        question: dict[str, Any] = {
            "id": str(unit["id"]),
            "passage_id": str(unit["passage_id"]),
            "family": str(unit["family"]),
            "prompt": str(unit["prompt"]),
        }
        if response.get("max_words"):
            question["answer_kind"] = "written"
            question["max_words"] = int(response["max_words"])
        else:
            options = response.get("options")
            if not options and response.get("group_id"):
                options = (groups.get(str(response["group_id"])) or {}).get(
                    "options"
                ) or []
            question["answer_kind"] = "option_id"
            # The transport contract stores the option ID, not its displayed label.
            question["allowed_answers"] = [
                {"id": str(option["id"]), "text": str(option["text"])}
                for option in options
            ]
        questions.append(question)
    return {
        "passages": [
            {
                "id": str(passage["id"]),
                "title": passage.get("title"),
                "target_band": passage.get("target_band"),
                "paragraphs": [
                    {"id": str(paragraph["id"]), "text": str(paragraph["text"])}
                    for paragraph in passage.get("paragraphs") or []
                ],
            }
            for passage in module.get("passages") or []
        ],
        "matching_groups": [
            {
                "id": str(group["id"]),
                "passage_id": str(group["passage_id"]),
                "instructions": group.get("instructions"),
                "headers": group.get("headers") or [],
                "options": [
                    {"id": str(option["id"]), "text": str(option["text"])}
                    for option in group.get("options") or []
                ],
            }
            for group in module.get("groups") or []
        ],
        "questions": questions,
    }


SYSTEM_PROMPT = """You are an independent candidate taking an English reading diagnostic.
Answer every question using only the supplied passages. You do not have an answer key.
For answer_kind "option_id", return exactly one id from allowed_answers, never its text or displayed letter.
For answer_kind "written", return the shortest correct answer and obey max_words exactly.
If unsure, still give your best answer. Give one short rationale for each answer.

Return only one JSON object with this shape:
{"answers":{"<question id>":"<answer>"},"rationales":{"<question id>":"<short reason>"}}
Do not use Markdown fences and do not add commentary outside the JSON object."""


def _extract_content(payload: Any) -> str:
    if not isinstance(payload, dict):
        raise ValueError("response JSON is not an object")
    try:
        message = payload["choices"][0]["message"]
    except (KeyError, IndexError, TypeError) as exc:
        raise ValueError("response has no choices[0].message") from exc
    content = message.get("content") if isinstance(message, dict) else None
    if isinstance(content, str):
        text = content
    elif isinstance(content, list):
        pieces = []
        for part in content:
            if isinstance(part, dict) and isinstance(part.get("text"), str):
                pieces.append(part["text"])
            elif isinstance(part, str):
                pieces.append(part)
        text = "".join(pieces)
    else:
        text = ""
    if not text.strip():
        raise ValueError("model returned no text content")
    return text


def _json_object(text: str) -> dict[str, Any]:
    stripped = text.strip()
    candidates = [stripped]
    fenced = re.search(
        r"```(?:json)?\s*(.*?)```", stripped, flags=re.DOTALL | re.IGNORECASE
    )
    if fenced:
        candidates.insert(0, fenced.group(1).strip())
    for candidate in candidates:
        try:
            value = json.loads(candidate)
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            return value
    decoder = json.JSONDecoder()
    for index, character in enumerate(stripped):
        if character != "{":
            continue
        try:
            value, _ = decoder.raw_decode(stripped[index:])
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            return value
    raise ValueError("content does not contain a JSON object")


def parse_answer(
    content: str, module: dict[str, Any]
) -> tuple[dict[str, str], dict[str, str]]:
    value = _json_object(content)
    raw_answers = value.get("answers")
    if not isinstance(raw_answers, dict):
        raise ValueError('JSON object must contain an "answers" object')
    questions = {item["id"]: item for item in solver_input(module)["questions"]}
    keys = set(raw_answers)
    expected = set(questions)
    if keys != expected:
        missing = sorted(expected - keys)
        extra = sorted(keys - expected)
        raise ValueError(
            f"answers must contain every question id; missing={missing}, extra={extra}"
        )
    answers: dict[str, str] = {}
    for identifier, question in questions.items():
        answer = raw_answers[identifier]
        if not isinstance(answer, str):
            raise ValueError(f"answer for {identifier} must be a string")
        answer = answer.strip()
        if not answer or len(answer) > 300:
            raise ValueError(
                f"answer for {identifier} must contain 1 to 300 characters"
            )
        if question["answer_kind"] == "option_id":
            allowed = {item["id"] for item in question["allowed_answers"]}
            if answer not in allowed:
                raise ValueError(
                    f"answer for {identifier} must be one of {sorted(allowed)}, not {answer!r}"
                )
        elif _words(answer) > question["max_words"]:
            raise ValueError(
                f"answer for {identifier} has {_words(answer)} words; maximum is {question['max_words']}"
            )
        answers[identifier] = answer
    rationales: dict[str, str] = {}
    raw_rationales = value.get("rationales")
    if isinstance(raw_rationales, dict):
        rationales = {
            identifier: text[:1000]
            for identifier, text in raw_rationales.items()
            if identifier in expected and isinstance(text, str)
        }
    return answers, rationales


def _safe_headers(headers: Any) -> dict[str, str]:
    allowed = {"content-type", "x-request-id", "retry-after", "date"}
    return {
        str(key).lower(): str(value)
        for key, value in headers.items()
        if str(key).lower() in allowed
    }


class Solver:
    def __init__(self, settings: SolverSettings, run: RunDirectory):
        self.settings = settings
        self.run = run

    def solve(
        self,
        module: dict[str, Any],
        *,
        stage: int,
        deadline: float,
    ) -> SolverAnswer:
        base_dir = f"llm/solver/stage-{stage:02d}"
        supplied = solver_input(module)
        user_prompt = json.dumps(supplied, ensure_ascii=False, indent=2)
        messages: list[dict[str, str]] = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ]
        self.run.write_json(f"{base_dir}/input.json", supplied)
        last_error = "answerer did not run"
        for attempt in range(1, self.settings.max_attempts + 1):
            remaining = deadline - time.monotonic()
            if remaining <= 1:
                raise SolverTimeout(
                    f"{last_error}; no time remained for answer attempt {attempt}"
                )
            timeout = max(0.5, min(float(self.settings.timeout_seconds), remaining))
            payload: dict[str, Any] = {
                "model": self.settings.model,
                "messages": messages,
                "stream": False,
            }
            if self.settings.temperature is not None:
                payload["temperature"] = self.settings.temperature
            if self.settings.max_tokens is not None:
                payload["max_tokens"] = self.settings.max_tokens
            if self.settings.reasoning_disabled:
                payload["thinking"] = {"type": "disabled"}
            directory = f"{base_dir}/attempt-{attempt:02d}"
            self.run.write_json(
                f"{directory}/request.json",
                {
                    "at": utc_now(),
                    "method": "POST",
                    "endpoint": self.settings.endpoint,
                    "headers_omitted": ["Authorization"]
                    if self.settings.api_key
                    else [],
                    "body": payload,
                    "timeout_seconds": round(timeout, 3),
                },
            )
            started = time.monotonic()
            status: int | None = None
            headers: dict[str, str] = {}
            raw = ""
            response_payload: Any = None
            error: str | None = None
            request_error = False
            headers_out = {
                "Content-Type": "application/json",
                "Accept": "application/json",
            }
            if self.settings.api_key:
                headers_out["Authorization"] = f"Bearer {self.settings.api_key}"
            request = urllib.request.Request(
                self.settings.endpoint,
                data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                headers=headers_out,
                method="POST",
            )
            try:
                with urllib.request.urlopen(request, timeout=timeout) as response:
                    status = response.status
                    headers = _safe_headers(response.headers)
                    raw = response.read().decode("utf-8", errors="replace")
            except urllib.error.HTTPError as exc:
                status = exc.code
                headers = _safe_headers(exc.headers)
                raw = exc.read().decode("utf-8", errors="replace")
            except urllib.error.URLError as exc:
                if isinstance(exc.reason, socket.timeout | TimeoutError):
                    error = "request timed out"
                else:
                    error = f"network error: {exc.reason}"
                request_error = True
            except (socket.timeout, TimeoutError, OSError) as exc:
                error = (
                    "request timed out"
                    if isinstance(exc, socket.timeout | TimeoutError)
                    else f"network error: {type(exc).__name__}"
                )
                request_error = True
            elapsed_ms = round((time.monotonic() - started) * 1000)
            validation_error: str | None = None
            content: str | None = None
            answers: dict[str, str] | None = None
            rationales: dict[str, str] | None = None
            if status is not None:
                try:
                    response_payload = json.loads(raw)
                except json.JSONDecodeError:
                    response_payload = None
                if status != 200:
                    validation_error = f"provider returned HTTP {status}"
                else:
                    try:
                        if response_payload is None:
                            raise ValueError("response body is not JSON")
                        content = _extract_content(response_payload)
                        answers, rationales = parse_answer(content, module)
                    except ValueError as exc:
                        validation_error = str(exc)
            secrets = (self.settings.api_key,) if self.settings.api_key else ()
            record = {
                "at": utc_now(),
                "status": status,
                "headers": headers,
                "raw_body": sanitize(raw, secrets),
                "json": sanitize(response_payload, secrets),
                "content": content,
                "parsed_answers": answers,
                "parsed_rationales": rationales,
                "duration_ms": elapsed_ms,
                "error": error,
                "validation_error": validation_error,
            }
            self.run.write_json(f"{directory}/response.json", record)
            if answers is not None and rationales is not None:
                self.run.write_json(
                    f"{directory}/parsed.json",
                    {"answers": answers, "rationales": rationales},
                )
                self.run.event(
                    "solver_answered",
                    stage=stage,
                    attempt=attempt,
                    questions=len(answers),
                )
                return SolverAnswer(answers, rationales, attempt)

            last_error = error or validation_error or "answer was not accepted"
            if attempt >= self.settings.max_attempts:
                break
            if validation_error and content is not None:
                self.run.event(
                    "solver_repair",
                    stage=stage,
                    attempt=attempt,
                    reason=validation_error,
                )
                messages = [
                    *messages,
                    {"role": "assistant", "content": content},
                    {
                        "role": "user",
                        "content": (
                            "Your previous response was rejected by local format validation: "
                            + validation_error
                            + "\nAnswer the same questions again. Return only a valid JSON object."
                        ),
                    },
                ]
                continue
            if (
                request_error
                or status is None
                or status == 429
                or (status is not None and status >= 500)
            ):
                self.run.event(
                    "solver_transport_retry",
                    stage=stage,
                    attempt=attempt,
                    reason=last_error,
                )
                wait = 1.0
                retry_after = headers.get("retry-after")
                if retry_after and retry_after.isdigit():
                    wait = min(5.0, float(retry_after))
                if deadline - time.monotonic() > wait + 1:
                    time.sleep(wait)
                    continue
            break
        raise SolverFailure(last_error)
