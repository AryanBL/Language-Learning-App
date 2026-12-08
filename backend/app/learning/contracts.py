"""Structured pedagogical text and persisted plan contracts."""

from typing import Literal

from pydantic import Field

from app.assessment.contracts import Band, Contract, Language, Skill


class MilestoneCopy(Contract):
    skill: Skill
    title: str = Field(min_length=8, max_length=130)
    reason: str = Field(min_length=12, max_length=280)
    objective: str = Field(min_length=15, max_length=330)
    activity: str = Field(min_length=8, max_length=150)
    completion: str = Field(min_length=12, max_length=260)


class PlanCopy(Contract):
    support_language: Language
    summary: str = Field(min_length=20, max_length=400)
    milestones: list[MilestoneCopy] = Field(min_length=3, max_length=3)


class Milestone(MilestoneCopy):
    band: Band
    minutes: int = Field(ge=1, le=45)
    source_status: str
    source_level: Band | None
    evidence_items: list[str]
    criterion: str | None
    theme: str


class Plan(Contract):
    policy_version: Literal["roadmap-1"]
    placement: Band | None
    language: Language
    support_language: Language
    purpose: str
    daily_minutes: int
    scheduled_minutes: int
    priorities: list[Skill]
    summary: str
    milestones: list[Milestone]
    speaking: Literal["pending"]
    limitations: list[str]
    correction: str
    changes: list[str]
    previous_version: int | None
    fixture: bool
