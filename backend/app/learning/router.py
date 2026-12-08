from datetime import date, datetime
from typing import Any
from uuid import UUID

from fastapi import APIRouter, HTTPException, Response
from pydantic import BaseModel

from app.assessment.contracts import Band, Contract, Language, Skill, Submission
from app.db import get_pool
from app.learning import practice, roadmaps
from app.learning.contracts import Plan
from app.profiles.router import DB, Learner

router = APIRouter(prefix="/api", tags=["roadmaps and practice"])


class PracticeStart(Contract):
    skill: Skill


class RoadmapVersion(BaseModel):
    id: UUID
    diagnostic_id: UUID
    version: int
    plan: Plan
    accepted_at: datetime | None
    retired_at: datetime | None
    completed: int


class PracticeSummary(BaseModel):
    id: UUID
    roadmap_id: UUID
    skill: Skill
    state: str
    study_day: date


class PracticeTask(BaseModel):
    band: Band
    prompt: str
    choices: list[str] | None = None
    passage: str | None = None


class PracticeDetail(PracticeSummary):
    language: Language
    support_language: Language
    answer: str | None
    feedback: dict[str, Any] | None
    task: PracticeTask | None
    has_audio: bool
    operations: list[dict[str, Any]]


class RoadmapWorkspace(BaseModel):
    versions: list[RoadmapVersion]
    practice: list[PracticeSummary]


@router.get("/profiles/{profile}/roadmaps", response_model=RoadmapWorkspace)
def list_roadmaps(profile: UUID, account: Learner, db: DB):
    return roadmaps.workspace(db, account.id, profile)


@router.post("/profiles/{profile}/roadmaps", response_model=RoadmapWorkspace)
def generate_roadmap(profile: UUID, body: Contract, account: Learner):
    return roadmaps.generate(account.id, profile)


@router.post("/profiles/{profile}/roadmaps/{roadmap}/accept", response_model=RoadmapWorkspace)
def accept_roadmap(profile: UUID, roadmap: UUID, body: Contract, account: Learner, db: DB):
    return roadmaps.accept(db, account.id, profile, roadmap)


@router.post(
    "/profiles/{profile}/roadmaps/{roadmap}/practice",
    response_model=PracticeDetail,
    response_model_exclude_unset=True,
)
def start_practice(profile: UUID, roadmap: UUID, body: PracticeStart, account: Learner, db: DB):
    activity = practice.start(db, account.id, profile, roadmap, body.skill)
    return practice.detail(db, account.id, activity)


@router.get(
    "/practice/{activity}", response_model=PracticeDetail, response_model_exclude_unset=True
)
def practice_detail(activity: UUID, account: Learner, db: DB):
    return practice.detail(db, account.id, activity)


@router.post(
    "/practice/{activity}/process", response_model=PracticeDetail, response_model_exclude_unset=True
)
def process_practice(activity: UUID, body: Contract, account: Learner):
    practice.process(account.id, activity)
    with get_pool().connection() as db:
        return practice.detail(db, account.id, activity)


@router.post(
    "/practice/{activity}/response",
    response_model=PracticeDetail,
    response_model_exclude_unset=True,
)
def submit_practice(activity: UUID, body: Submission, account: Learner, db: DB):
    if practice.submit(db, account.id, activity, body.answer) is False:
        raise HTTPException(503, "Practice recording unavailable. Retry preparation")
    return practice.detail(db, account.id, activity)


@router.get(
    "/practice/{activity}/audio",
    response_class=Response,
    responses={200: {"content": {"audio/wav": {}}}},
)
def practice_audio(activity: UUID, account: Learner, db: DB):
    return Response(
        practice.media(db, account.id, activity),
        media_type="audio/wav",
        headers={"X-Content-Type-Options": "nosniff"},
    )
