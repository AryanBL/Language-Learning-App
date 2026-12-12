"""Owner-scoped writing diagnostics and optimistic draft writes."""

from typing import Annotated
from uuid import UUID

from fastapi import APIRouter
from pydantic import AfterValidator, Field, model_validator

from app.assessment.contracts import Contract
from app.assessment.writing import repository as repo
from app.assessment.writing import service, views
from app.db import get_pool
from app.profiles.router import DB, Learner

router = APIRouter(prefix="/api", tags=["writing-diagnostics-v2"])


class Start(Contract):
    request_id: UUID = Field(strict=False)


def postgres_text(value: str) -> str:
    if "\x00" in value or any(0xD800 <= ord(c) <= 0xDFFF for c in value):
        raise ValueError("Invalid text encoding")
    return value


Original = Annotated[str, Field(max_length=12000), AfterValidator(postgres_text)]


class Revision(Contract):
    revision: int = Field(ge=0, le=2**53 - 1, strict=True)


class DraftInput(Revision):
    original: Original


class Submission(Revision):
    original: Original | None
    request_id: UUID = Field(strict=False)
    skipped: bool

    @model_validator(mode="after")
    def skip_event(self):
        if self.skipped != (self.original is None):
            raise ValueError("Invalid skip event")
        return self


@router.get("/profiles/{profile}/writing-v2", response_model=views.ProfileWriting)
def availability(profile: UUID, account: Learner, db: DB):
    return repo.availability(db, account.id, profile)


@router.post("/profiles/{profile}/writing-v2", response_model=views.Attempt)
def start(profile: UUID, body: Start, account: Learner, db: DB):
    attempt = repo.start(db, account.id, profile, body.request_id)
    return repo.public_attempt(db, account.id, attempt)


@router.get("/writing-v2/{attempt}", response_model=views.Attempt)
def detail(attempt: UUID, account: Learner, db: DB):
    return repo.public_attempt(db, account.id, attempt)


@router.post("/writing-v2/{attempt}/next", response_model=views.Attempt)
def next_task(attempt: UUID, body: Contract, account: Learner, db: DB):
    service.deliver(db, account.id, attempt)
    return repo.public_attempt(db, account.id, attempt)


@router.put("/writing-v2/{attempt}/tasks/{task}/draft", response_model=views.Draft)
def save(attempt: UUID, task: UUID, body: DraftInput, account: Learner, db: DB):
    return repo.save_draft(db, account.id, attempt, task, body)


@router.post("/writing-v2/{attempt}/tasks/{task}/submit", response_model=views.Attempt)
def submit(attempt: UUID, task: UUID, body: Submission, account: Learner, db: DB):
    repo.submit(db, account.id, attempt, task, body)
    return repo.public_attempt(db, account.id, attempt)


@router.post("/writing-v2/{attempt}/retry", response_model=views.Attempt)
def retry(attempt: UUID, body: Contract, account: Learner, db: DB):
    service.retry(db, account.id, attempt)
    return repo.public_attempt(db, account.id, attempt)


@router.post("/writing-v2/{attempt}/finish", response_model=views.Attempt)
def finish(attempt: UUID, body: Contract, account: Learner):
    service.close(account.id, attempt)
    with get_pool().connection() as db:
        return repo.public_attempt(db, account.id, attempt)


@router.post("/writing-v2/{attempt}/archive", response_model=views.Attempt)
def archive(attempt: UUID, body: Contract, account: Learner, db: DB):
    repo.archive(db, account.id, attempt)
    return repo.public_attempt(db, account.id, attempt)
