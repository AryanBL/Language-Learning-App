"""Serialized delivery mutations. Only the database may stamp or freeze a submission."""

import asyncio
import logging
from hashlib import sha256
from typing import Annotated, Literal
from uuid import UUID

from fastapi import HTTPException
from psycopg import DatabaseError
from psycopg.types.json import Jsonb
from pydantic import Field

from app.assessment.contracts import Contract
from app.config import get_settings
from app.db import get_pool

from . import stages
from .contracts import Id, PublicModule, ReadingView
from .text import options_for

logger = logging.getLogger(__name__)


class Delivery(Contract):
    delivery_id: UUID = Field(strict=False)


class Start(Delivery):
    confirmed: Literal[True]


class Submit(Start):
    expected_revision: int = Field(ge=0)


class Patch(Delivery):
    request_id: UUID = Field(strict=False)
    base_revision: int = Field(ge=0)
    changes: dict[Id, Annotated[str, Field(max_length=300)] | None] = Field(max_length=14)
    flags: list[Id] | None = Field(default=None, max_length=14)


def session_view(db, row, scored, *, adaptive=False):
    data = dict(
        stage=row["stage"],
        delivery_id=row["id"],
        version=3,
        max_units=24 if adaptive else 50,
        max_stages=3 if adaptive else 4,
        completed_units=scored,
        passage_count=len(row["passage_ids"]),
        question_count=len(row["unit_ids"]),
        duration_seconds=row["duration_seconds"],
    )
    if not row["started_at"]:
        return ReadingView(**data, state="ready_to_start")
    draft = db.execute(
        """SELECT d.*,clock_timestamp() AS stamp,s.reason FROM reading_drafts d
        LEFT JOIN reading_submissions s USING(delivery_id) WHERE d.delivery_id=%s""",
        (row["id"],),
    ).fetchone()
    if draft["reason"] or draft["stamp"] >= row["deadline_at"]:
        return ReadingView(
            **data, state="evaluating", submission_reason=draft["reason"] or "timeout"
        )
    public = PublicModule.model_validate(row["public_module"])
    projection = public.model_dump(
        include={
            "language": True,
            "groups": True,
            "passages": {
                "__all__": {"id", "title", "paragraphs", "target_band"}
                if adaptive
                else {"id", "title", "paragraphs"}
            },
            "scoring_units": {
                "__all__": {
                    "id",
                    "passage_id",
                    "prompt",
                    "family",
                    "response",
                    "task_id",
                    "difficulty",
                }
            },
        }
    )
    return ReadingView(
        **data,
        state="in_progress",
        module=projection,
        server_now=draft["stamp"],
        started_at=row["started_at"],
        deadline_at=row["deadline_at"],
        revision=draft["revision"],
        responses=draft["responses"],
        flagged_unit_ids=draft["flags"],
    )


def save(db, row, body: Patch):
    def ack(rev):
        return dict(revision=rev, deadline_at=row["deadline_at"], server_now=row["stamp"])

    digest = sha256(body.model_dump_json().encode()).hexdigest()
    receipt = db.execute(
        "SELECT digest,revision FROM reading_save_receipts WHERE delivery_id=%s AND request_id=%s",
        (row["id"], body.request_id),
    ).fetchone()
    if receipt and receipt["digest"] == digest:
        return ack(receipt["revision"])
    if receipt or body.base_revision != row["revision"]:
        raise HTTPException(409, "reading_revision_conflict")
    module = PublicModule.model_validate(row["public_module"])
    units = {u.id: u for u in module.scoring_units}
    groups = {g.id: g for g in module.groups}
    answers = row["draft_responses"]
    flags = body.flags if body.flags is not None else row["flags"]
    if (set(body.changes) | set(flags)) - units.keys():
        raise HTTPException(422, "Unknown reading unit")
    for key, value in body.changes.items():
        if not value or not value.strip():
            answers.pop(key, None)
            continue
        opts = options_for(units[key], groups)
        if opts and value not in {o.id for o in opts}:
            raise HTTPException(422, "Invalid reading option")
        answers[key] = value
    for group in module.groups:
        if group.options and not group.reuse_headings:
            selected = [
                answers[u.id] for u in units.values() if u.task_id == group.id and u.id in answers
            ]
            if len(set(selected)) != len(selected):
                raise HTTPException(422, "Repeated matching option")
    rev = body.base_revision + 1
    db.execute(
        "UPDATE reading_drafts SET revision=%s,responses=%s,flags=%s WHERE delivery_id=%s",
        (rev, Jsonb(answers), flags, row["id"]),
    )
    db.execute(
        "INSERT INTO reading_save_receipts VALUES (%s,%s,%s,%s)",
        (row["id"], body.request_id, digest, rev),
    )
    return ack(rev)


def mutate(db, owner, attempt, stage, body: Delivery):
    late = False
    try:
        with db.transaction():
            a = stages._owned(db, owner, attempt, writable=True)
            row = db.execute(
                """SELECT d.*,m.public_module, s.reason, r.revision,r.flags,
                    r.responses AS draft_responses,clock_timestamp() stamp FROM reading_deliveries d
                    JOIN reading_modules m ON m.id=d.module_id
                    LEFT JOIN reading_drafts r ON r.delivery_id=d.id
                    LEFT JOIN reading_submissions s ON s.delivery_id=d.id
                    WHERE d.attempt_id=%s AND d.id=%s AND d.stage=%s AND d.voided_at IS NULL
                    AND d.timing_policy IS NOT NULL AND m.invalidated_at IS NULL
                    FOR UPDATE OF d FOR SHARE OF m""",
                (attempt, body.delivery_id, stage),
            ).fetchone()
            if not row:
                raise HTTPException(409, "reading_delivery_changed")
            if row["submitted_at"]:
                if isinstance(body, Submit) or type(body) is Delivery:
                    return
                raise HTTPException(409, "reading_delivery_closed")
            if a["state"] != "awaiting_answer":
                raise HTTPException(409, "reading_delivery_closed")
            if not row["started_at"]:
                if type(body) is not Start:
                    raise HTTPException(409, "reading_not_started")
                stages._runtime(a, stages._active(db, attempt))
                db.execute(
                    "UPDATE reading_deliveries SET started_at=clock_timestamp() WHERE id=%s",
                    (row["id"],),
                )
                db.execute("INSERT INTO reading_drafts(delivery_id) VALUES (%s)", (row["id"],))
                return
            late = row["stamp"] >= row["deadline_at"]
            if not row["reason"]:
                if not late:
                    if isinstance(body, Patch):
                        return save(db, row, body)
                    if type(body) is Start:
                        return
                    if not isinstance(body, Submit):
                        raise HTTPException(409, "reading_not_expired")
                    if body.expected_revision != row["revision"]:
                        raise HTTPException(409, "reading_revision_conflict")
                db.execute("INSERT INTO reading_submissions(delivery_id) VALUES (%s)", (row["id"],))
    except DatabaseError as exc:
        if exc.sqlstate != "P1401":
            raise
        raise HTTPException(409, "reading_deadline_expired") from None
    # Separate committed transaction: an evaluation outage cannot reopen answers.
    try:
        stages.submit(db, owner, attempt, stage, None)
    except Exception:
        logger.exception("Frozen reading delivery awaiting evaluation: %s", body.delivery_id)
    if isinstance(body, Patch) or type(body) is Start:
        raise HTTPException(409, "reading_deadline_expired" if late else "reading_delivery_closed")


def pending(db, attempt=None, owner=None):
    return db.execute(
        """SELECT d.id,d.attempt_id,d.stage,p.owner_id FROM reading_deliveries d
        JOIN assessment_attempts a ON a.id=d.attempt_id
        JOIN language_profiles p ON p.id=a.profile_id
        JOIN reading_modules m ON m.id=d.module_id
        LEFT JOIN diagnostics g ON g.id=a.diagnostic_id
        LEFT JOIN reading_submissions s ON s.delivery_id=d.id
        WHERE d.deadline_at IS NOT NULL AND d.submitted_at IS NULL AND d.voided_at IS NULL
        AND (d.deadline_at<=statement_timestamp() OR s.delivery_id IS NOT NULL)
        AND a.reading_abandoned_at IS NULL AND g.abandoned_at IS NULL AND m.invalidated_at IS NULL
        AND p.archived_at IS NULL AND (%s::uuid IS NULL OR (a.id=%s AND p.owner_id=%s))
        ORDER BY d.deadline_at LIMIT 32""",
        (attempt, attempt, owner),
    ).fetchall()


def expire_due(db, attempt=None, owner=None):
    from . import phases
    phases.expire_due(db,attempt,owner)
    for row in pending(db, attempt, owner):
        try:
            mutate(
                db,
                row["owner_id"],
                row["attempt_id"],
                row["stage"],
                Delivery(delivery_id=row["id"]),
            )
        except HTTPException as exc:
            if exc.status_code not in (404, 409):
                raise


def sweep():
    with get_pool().connection() as db:
        expire_due(db)


async def worker(stop):
    interval = get_settings().reading_expiration_interval
    while not stop.is_set():
        try:
            await asyncio.to_thread(sweep)
        except Exception:
            logger.exception("Reading expiration sweep failed")
        try:
            await asyncio.wait_for(stop.wait(), interval)
        except TimeoutError:
            pass
