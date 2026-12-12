from datetime import datetime
from typing import Literal
from uuid import UUID

from fastapi import APIRouter, HTTPException, Response
from pydantic import BaseModel, Field

from app.assessment import diagnostics, listening, repository, service
from app.assessment.contracts import Band, Contract, Start, Submission
from app.assessment.views import Attempt, CombinedSummary, Summary
from app.db import get_pool
from app.profiles.router import DB, Learner

router = APIRouter(prefix="/api", tags=["diagnostics"])


class Process(Contract):
    operation: Literal["generate", "evaluate"]
    ordinal: int = Field(ge=1, le=5)


@router.get("/profiles/{profile}/attempts", response_model=list[Summary])
def attempts(profile: UUID, account: Learner, db: DB):
    return repository.list_attempts(db, account.id, profile)


@router.post("/profiles/{profile}/attempts", response_model=Attempt)
def start(profile: UUID, body: Start, account: Learner, db: DB):
    attempt = service.start(db, account.id, profile, body)
    return repository.snapshot(db, account.id, attempt)


@router.get("/attempts/{attempt}", response_model=Attempt)
def detail(attempt: UUID, account: Learner, db: DB):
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
def sessions(profile: UUID, account: Learner, db: DB):
    return diagnostics.list_sessions(db, account.id, profile)


@router.post("/profiles/{profile}/diagnostics", response_model=DiagnosticDetail)
def start_session(profile: UUID, body: RequestKey, account: Learner, db: DB):
    diagnostic = diagnostics.start(db, account.id, profile, body.request_id)
    return diagnostics.detail(db, account.id, diagnostic)


@router.get("/diagnostics/{diagnostic}", response_model=DiagnosticDetail)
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
def archive_session(diagnostic: UUID, body: Contract, account: Learner, db: DB):
    return diagnostics.abandon(db, account.id, diagnostic)
