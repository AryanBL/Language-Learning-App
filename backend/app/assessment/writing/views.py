"""Allowlisted writing projections for authenticated learner endpoints."""

from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel

from app.assessment.contracts import Band, Language


class Material(BaseModel):
    id: str
    label: str
    content: str


class WordGuidance(BaseModel):
    min_words: int
    max_words: int


class Task(BaseModel):
    id: UUID
    ordinal: int
    title: str
    scenario: str
    audience: str
    purpose: str
    instructions: list[str]
    materials: list[Material]
    response_length_guidance: WordGuidance


class Draft(BaseModel):
    original: str
    revision: int
    saved_at: datetime | None


class Submitted(BaseModel):
    id: UUID
    original: str | None
    skipped: bool
    submitted_at: datetime


class Finding(BaseModel):
    kind: Literal["strength", "priority"]
    competency: str
    text: str
    exercise: str | None = None
    examples: list[str]


class SampleReview(BaseModel):
    ordinal: int
    title: str
    original: str | None
    skipped: bool


class Report(BaseModel):
    status: Literal["supported", "provisional", "inconclusive", "below_a1"]
    level: Band | None
    reason: str
    fixture: bool
    findings: list[Finding]
    competencies: dict[
        str,
        Literal[
            "demonstrated", "not_demonstrated", "not_elicited", "insufficient", "contradictory"
        ],
    ]
    dimensions: dict[
        str, Literal["strong", "adequate", "weak", "mixed", "insufficient", "contradictory"]
    ]
    samples: list[SampleReview]


class Attempt(BaseModel):
    id: UUID
    state: Literal[
        "awaiting_task", "draft", "queued", "evaluating", "evaluation_failed", "complete"
    ]
    language: Language
    support_language: Language
    current: Task | None
    draft: Draft | None
    submission: Submitted | None
    completed_tasks: int
    preparing_task: bool = False
    retry_available: bool
    phase: Literal["primary", "additional_review", "report"] | None
    error: Literal["bank_unavailable", "configuration_unavailable", "evaluation_unavailable"] | None
    report: Report | None
    archived: bool


class HistoryItem(BaseModel):
    id: UUID
    created_at: datetime
    complete: bool
    archived: bool


class ProfileWriting(BaseModel):
    enabled: bool
    latest: UUID | None
    history: list[HistoryItem]
