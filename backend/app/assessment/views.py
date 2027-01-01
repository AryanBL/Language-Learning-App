"""Public response contracts for the REST API."""

from datetime import datetime
from typing import Any, Literal
from uuid import UUID

from pydantic import BaseModel

from app.assessment.contracts import Band, Language, Skill, Verdict
from app.assessment.reading.contracts import ReadingView

AssessmentState = Literal[
    "generating",
    "awaiting_answer",
    "evaluating",
    "generation_failed",
    "evaluation_failed",
    "complete",
]


class AttemptIdentity(BaseModel):
    id: UUID
    skill: Skill
    result_level: Band | None
    created_at: datetime
    archived_at: datetime | None = None


class Summary(AttemptIdentity):
    state: AssessmentState


class CombinedSummary(AttemptIdentity):
    state: AssessmentState | Literal["draft", "reporting", "failed", "archived"]
    writing_v3: bool = False


class Task(BaseModel):
    id: UUID
    ordinal: int
    band: Band
    prompt: str
    passage: str | None
    choices: list[str] | None
    answer: str | None
    plays_remaining: int | None = None


class Evidence(Task):
    verdict: Verdict | None
    feedback: dict[str, Any]


class Operation(BaseModel):
    operation: Literal["generate", "evaluate"]
    ordinal: int
    status: Literal["running", "failed", "ok"]
    error_code: str | None
    provider: str
    model: str
    prompt_version: str
    started_at: datetime
    finished_at: datetime | None
    usage: dict | None


class Attempt(Summary):
    reading: ReadingView | None = None
    profile_id: UUID
    language: Language
    support_language: Language
    rubric_version: str
    history: list[Evidence]
    current: Task | None
    operations: list[Operation]
    max_tasks: int
    unassessed_skills: list[Literal["listening", "speaking"]]
