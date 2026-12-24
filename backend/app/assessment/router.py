from datetime import datetime
from typing import Annotated, Literal
from uuid import UUID

from fastapi import APIRouter, HTTPException, Path, Response
from pydantic import BaseModel, Field

from app.assessment import diagnostics, listening, repository, service
from app.assessment.contracts import Band, Contract, Start, Submission
from app.assessment.reading import phases, stages
from app.assessment.reading import sessions as timed
from app.assessment.reading.contracts import StageRequest, StageSubmission
from app.assessment.views import Attempt, CombinedSummary, Summary
from app.db import get_pool
from app.footprints import traced
from app.profiles.router import DB, Learner

router = APIRouter(prefix="/api", tags=["diagnostics"])


class Process(Contract):
    operation: Literal["generate", "evaluate"]
    ordinal: int = Field(ge=1, le=5)


@router.get("/profiles/{profile}/attempts", response_model=list[Summary])
@traced
def attempts(profile: UUID, account: Learner, db: DB):
    return repository.list_attempts(db, account.id, profile)


@router.post("/profiles/{profile}/attempts", response_model=Attempt)
@traced
def start(profile: UUID, body: Start, account: Learner, db: DB):
    attempt = service.start(db, account.id, profile, body)
    return repository.snapshot(db, account.id, attempt)


@router.get("/attempts/{attempt}", response_model=Attempt)
@traced
def detail(attempt: UUID, account: Learner, db: DB):
    timed.expire_due(db, attempt, account.id)
    return repository.snapshot(db, account.id, attempt)


@router.post("/attempts/{attempt}/process", response_model=Attempt)
def process(attempt: UUID, body: Process, account: Learner):
    service.process(account.id, attempt, body.operation, body.ordinal)
    with get_pool().connection() as db:
        return repository.snapshot(db, account.id, attempt)


@router.post("/attempts/{attempt}/items/{item}/response", response_model=Attempt)
def submit(attempt: UUID, item: UUID, body: Submission, account: Learner, db: DB):
    if service.submit(db, account.id, attempt, item, body.answer) is False:
        raise HTTPException(503, "Recording unavailable. Retry audio preparation")
    return repository.snapshot(db, account.id, attempt)


class RequestKey(Contract):
    request_id: str = Field(pattern=r"^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$")


class DiagnosticSummary(BaseModel):
    id: UUID
    created_at: datetime
    completed_at: datetime | None
    abandoned_at: datetime | None


class DiagnosticHistory(DiagnosticSummary):
    overall: Band | None
    result_status: str | None


class ReportRevision(BaseModel):
    revision: int
    policy_version: str
    report: diagnostics.Placement
    justification: str
    created_at: datetime


class DiagnosticDetail(DiagnosticSummary):
    attempts: list[CombinedSummary]
    result: diagnostics.Placement
    revisions: list[ReportRevision]


@router.get("/profiles/{profile}/diagnostics", response_model=list[DiagnosticHistory])
@traced
def sessions(profile: UUID, account: Learner, db: DB):
    return diagnostics.list_sessions(db, account.id, profile)


@router.post("/profiles/{profile}/diagnostics", response_model=DiagnosticDetail)
@traced
def start_session(profile: UUID, body: RequestKey, account: Learner, db: DB):
    diagnostic = diagnostics.start(db, account.id, profile, body.request_id)
    return diagnostics.detail(db, account.id, diagnostic)


@router.get("/diagnostics/{diagnostic}", response_model=DiagnosticDetail)
@traced
def session_detail(diagnostic: UUID, account: Learner, db: DB):
    return diagnostics.detail(db, account.id, diagnostic)


@router.post(
    "/attempts/{attempt}/items/{item}/audio",
    response_class=Response,
    responses={200: {"content": {"audio/wav": {}}}},
)
def play(attempt: UUID, item: UUID, body: RequestKey, account: Learner, db: DB):
    data = listening.play(db, account.id, attempt, item, body.request_id)
    return Response(data, media_type="audio/wav", headers={"X-Content-Type-Options": "nosniff"})


@router.post("/attempts/{attempt}/items/{item}/audio-error", response_model=Attempt)
def audio_error(attempt: UUID, item: UUID, body: RequestKey, account: Learner, db: DB):
    listening.playback_failed(db, account.id, attempt, item, body.request_id)
    return repository.snapshot(db, account.id, attempt)


@router.post("/diagnostics/{diagnostic}/archive", response_model=DiagnosticDetail)
@traced
def archive_session(diagnostic: UUID, body: Contract, account: Learner, db: DB):
    return diagnostics.abandon(db, account.id, diagnostic)


@router.post("/attempts/{attempt}/reading/v4/phases", response_model=Attempt)
@router.post("/attempts/{attempt}/reading/stage", response_model=Attempt)
@traced
def assign_reading_stage(
    attempt: UUID, body: StageRequest, account: Learner, db: DB, response: Response
):
    outcome = stages.assign(db, account.id, attempt, body.stage)
    current = repository.snapshot(db, account.id, attempt)
    if outcome == "waiting_for_content" and current["reading"].state == "ready_to_assign":
        response.status_code = 202
        response.headers["Retry-After"] = "3" if current["reading"].version in (4, 5) else "15"
        current["reading"].waiting_for_content = True
    return current


@router.post("/attempts/{attempt}/reading/stages/{stage}/submit", response_model=Attempt)
@traced
def submit_reading_stage(
    attempt: UUID,
    stage: Annotated[int, Path(ge=1, le=4)],
    body: StageSubmission | timed.Submit,
    account: Learner,
    db: DB,
):
    if isinstance(body, timed.Submit):
        timed.mutate(db, account.id, attempt, stage, body)
    else:
        stages.submit(db, account.id, attempt, stage, body)
    return repository.snapshot(db, account.id, attempt)


@router.post("/attempts/{attempt}/reading/stages/{stage}/start", response_model=Attempt)
def begin_reading(attempt: UUID, stage: int, body: timed.Start, account: Learner, db: DB):
    timed.mutate(db, account.id, attempt, stage, body)
    return repository.snapshot(db, account.id, attempt)


@router.patch("/attempts/{attempt}/reading/stages/{stage}/draft")
def save_reading(attempt: UUID, stage: int, body: timed.Patch, account: Learner, db: DB):
    return timed.mutate(db, account.id, attempt, stage, body)


@router.post("/attempts/{attempt}/reading/stages/{stage}/expire", response_model=Attempt)
def expire_reading(attempt: UUID, stage: int, body: timed.Delivery, account: Learner, db: DB):
    timed.mutate(db, account.id, attempt, stage, body)
    return repository.snapshot(db, account.id, attempt)


@router.post("/attempts/{attempt}/reading/archive", response_model=Attempt)
@traced
def archive_reading(attempt: UUID, body: Contract, account: Learner, db: DB):
    stages.archived(db, account.id, attempt)
    return repository.snapshot(db, account.id, attempt)


@router.post("/attempts/{attempt}/reading/v4/phases/{stage}/start", response_model=Attempt)
def start_phase(attempt: UUID, stage: int, body: timed.Start, account: Learner, db: DB):
    phases.mutate(db, account.id, attempt, stage, body)
    return repository.snapshot(db, account.id, attempt)


@router.patch("/attempts/{attempt}/reading/v4/phases/{stage}/draft")
def save_phase(attempt: UUID, stage: int, body: phases.Patch, account: Learner, db: DB):
    return phases.mutate(db, account.id, attempt, stage, body)


@router.post("/attempts/{attempt}/reading/v4/phases/{stage}/submit", response_model=Attempt)
def submit_phase(attempt: UUID, stage: int, body: timed.Submit, account: Learner, db: DB):
    phases.mutate(db, account.id, attempt, stage, body)
    return repository.snapshot(db, account.id, attempt)


@router.post("/attempts/{attempt}/reading/v4/phases/{stage}/expire", response_model=Attempt)
def expire_phase(attempt: UUID, stage: int, body: timed.Delivery, account: Learner, db: DB):
    phases.mutate(db, account.id, attempt, stage, body)
    return repository.snapshot(db, account.id, attempt)


@router.post("/attempts/{attempt}/reading/v4/decision", response_model=Attempt)
def decide_phase(attempt: UUID, body: phases.Decision, account: Learner, db: DB):
    phases.decide(db, account.id, attempt, body.decision)
    return repository.snapshot(db, account.id, attempt)
