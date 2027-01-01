"""Public inputs and private structured outputs for Writing V3."""

from typing import Annotated, Literal
from uuid import UUID

from pydantic import Field, StringConstraints

from app.assessment.contracts import Band, Contract

Nonempty = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
RequestId = Annotated[UUID, Field(strict=False)]
Originals = Annotated[list[str], Field(min_length=3, max_length=3)]
DimensionLevel = Band | Literal["NOT_OBSERVED"]


class Start(Contract):
    request_id: RequestId


class DraftInput(Contract):
    revision: int = Field(ge=0)
    originals: Originals


class Submit(DraftInput):
    request_id: RequestId


class Task(Contract):
    position: Literal[1, 2, 3]
    title: Nonempty
    scenario: Nonempty
    audience: Nonempty
    purpose: Nonempty
    genre: Nonempty
    instructions: list[Nonempty] = Field(min_length=1)


class TaskSet(Contract):
    tasks: list[Task] = Field(min_length=3, max_length=3)


class Review(Contract):
    accepted: bool
    affected_paths: list[str]
    explanation: Nonempty


class Span(Contract):
    quote: str = Field(min_length=1)
    start: int | None = Field(ge=0)


class Language(Contract):
    status: Literal["PREDOMINANTLY_ENGLISH", "MIXED_LANGUAGE", "PREDOMINANTLY_NON_ENGLISH"]
    english: list[Span]
    other_language: list[Span]
    rationale: Nonempty


class Sufficiency(Contract):
    status: Literal["SUFFICIENT", "INSUFFICIENT_CONTENT"]
    rationale: Nonempty
    padding: list[Span]


class Relevance(Contract):
    relevant: bool
    rationale: Nonempty
    evidence: list[Span]


class Judgment(Contract):
    level: DimensionLevel
    rationale: Nonempty
    evidence: list[Span]
    limitations: list[Nonempty]


class Profile(Contract):
    grammar: Judgment
    vocabulary: Judgment
    coherence: Judgment
    style_register: Judgment
    orthography: Judgment
    flexibility: Judgment


class Readability(Contract):
    serious_impairment: bool
    rationale: Nonempty
    evidence: list[Span]


class Rating(Contract):
    dimensions: Profile
    basic_communication: bool
    fulfillment: Nonempty
    readability: Readability


class ReportExample(Contract):
    task_position: Literal[1, 2, 3]
    evidence: Span
    kind: Literal["ERROR", "OPTIONAL_IMPROVEMENT", "STRENGTH"]
    explanation: Nonempty
    suggested_revision: str | None


class Feedback(Contract):
    summary: Nonempty
    strengths: list[Nonempty]
    weaknesses: list[Nonempty]
    priorities: list[Nonempty]
    examples: list[ReportExample]
