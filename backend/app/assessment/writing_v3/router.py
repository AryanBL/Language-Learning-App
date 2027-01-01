"""Owner-scoped Writing V3 API."""

from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.assessment.writing_v3 import contracts, store
from app.profiles.router import DB, Learner

router = APIRouter(prefix="/api", tags=["writing-diagnostics-v3"])


def validate_originals(originals):
    # PostgreSQL text and UTF-8 cannot represent these code points.
    if any("\x00" in text or any(0xD800 <= ord(char) <= 0xDFFF for char in text)
           for text in originals):
        raise HTTPException(422, "Invalid writing text encoding")


@router.get("/profiles/{profile}/writing-v3")
def availability(profile: UUID, account: Learner, db: DB):
    return store.availability(db, account.id, profile)


@router.post("/profiles/{profile}/writing-v3")
def start(profile: UUID, body: contracts.Start, account: Learner, db: DB):
    attempt = store.start(db, account.id, profile, body.request_id)
    return store.public_attempt(db, account.id, attempt)


@router.get("/writing-v3/{attempt}")
def detail(attempt: UUID, account: Learner, db: DB):
    return store.public_attempt(db, account.id, attempt)


@router.put("/writing-v3/{attempt}/draft")
def save(attempt: UUID, body: contracts.DraftInput, account: Learner, db: DB):
    validate_originals(body.originals)
    return {"revision": store.save(db, account.id, attempt, body)}


@router.post("/writing-v3/{attempt}/submit")
def submit(attempt: UUID, body: contracts.Submit, account: Learner, db: DB):
    validate_originals(body.originals)
    store.submit(db, account.id, attempt, body)
    return store.public_attempt(db, account.id, attempt)


@router.post("/writing-v3/{attempt}/retry")
def retry(attempt: UUID, account: Learner, db: DB):
    store.retry(db, account.id, attempt)
    return store.public_attempt(db, account.id, attempt)


@router.post("/writing-v3/{attempt}/archive")
def archive(attempt: UUID, account: Learner, db: DB):
    store.archive(db, account.id, attempt)
    return store.public_attempt(db, account.id, attempt)
