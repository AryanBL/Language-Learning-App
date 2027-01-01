"""Transactional persistence and completion barrier for Writing V3."""

import json
from hashlib import sha256
from uuid import uuid4

from fastapi import HTTPException
from psycopg.types.json import Jsonb

from app.assessment.text_ai.configuration import (
    PERMANENT_ERRORS,
    ProviderError,
    resolve_writing_v3,
)
from app.assessment.writing_v3 import policy
from app.config import get_settings
from app.profiles.service import owned_profile

RUNNABLE = ("generating", "evaluating", "reporting")


class LostLease(Exception):
    pass


def identity(value) -> str:
    return sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def route_identity(config) -> str:
    return identity([config.metadata(), config.endpoint, config.extra_parameters])


def snapshot():
    settings = get_settings()
    review = settings.writing_independent_review_enabled
    reviewer = resolve_writing_v3(settings, reviewer=True) if review else None
    return {
        **assessment_versions(), "review": review,
        "primary_route": route_identity(resolve_writing_v3(settings, reviewer=False)),
        "review_route": route_identity(reviewer) if reviewer else None,
    }


def assessment_versions():
    return {
        "version": policy.VERSION, "tokenizer": policy.TOKENIZER,
        "rubric": identity(policy.RUBRIC),
    }


def event(db, attempt, slot, stage, kind, data=None, *, private=None):
    row = db.execute(
        """INSERT INTO writing_v3_events(attempt_id,slot,stage,event,data)
           VALUES (%s,%s,%s,%s,%s) RETURNING sequence""",
        (attempt, slot, stage, kind, Jsonb(data or {})),
    ).fetchone()
    sequence = row["sequence"]
    if private is not None:
        db.execute(
            "INSERT INTO writing_v3_audit_payloads(event_id,payload) VALUES (%s,%s)",
            (sequence, Jsonb(private)),
        )
    return sequence


def enqueue(db, attempt, slot):
    db.execute(
        """INSERT INTO writing_v3_jobs(attempt_id,slot,session_id)
           VALUES (%s,%s,%s) ON CONFLICT DO NOTHING""",
        (attempt, slot, uuid4()),
    )


def availability(db, owner, profile):
    owned_profile(db, owner, profile)
    return {
        "enabled": get_settings().writing_v3_available,
        "history": db.execute(
            """SELECT id, state, created_at FROM writing_v3_attempts
               WHERE profile_id=%s AND diagnostic_id IS NULL
               ORDER BY created_at DESC, id""", (profile,)
        ).fetchall(),
    }


def start(db, owner, profile, request_id):
    with db.transaction():
        db.execute(
            "SELECT id FROM language_profiles WHERE owner_id=%s AND id=%s FOR UPDATE",
            (owner, profile),
        )
        owned_profile(db, owner, profile)
        old = db.execute(
            """SELECT id FROM writing_v3_attempts WHERE profile_id=%s
               AND diagnostic_id IS NULL
               AND (request_id=%s OR state NOT IN ('complete','archived'))
               ORDER BY (request_id=%s) DESC LIMIT 1""", (profile, request_id, request_id)
        ).fetchone()
        if old:
            return old["id"]
        return create(db, profile, request_id)


def create(db, profile, request_id, diagnostic=None):
    if not get_settings().writing_v3_available:
        raise HTTPException(503, "Writing V3 unavailable")
    try:
        config = snapshot()
    except ProviderError as exc:
        raise HTTPException(503, "Writing V3 configuration unavailable") from exc
    attempt = uuid4()
    db.execute(
        """INSERT INTO writing_v3_attempts(id,profile_id,request_id,state,policy,diagnostic_id)
           VALUES (%s,%s,%s,'generating',%s,%s)""",
        (attempt, profile, request_id, Jsonb(config), diagnostic),
    )
    enqueue(db, attempt, 0)
    event(db, attempt, None, "attempt", "created", {
        "version": config["version"], "independent_review": config["review"],
    })
    return attempt


def owned(db, owner, attempt, *, locked=False):
    lock = " FOR UPDATE OF a" if locked else ""
    row = db.execute(
        """SELECT a.* FROM writing_v3_attempts a JOIN language_profiles p ON a.profile_id=p.id
           WHERE a.id=%s AND p.owner_id=%s AND p.archived_at IS NULL""" + lock,
        (attempt, owner),
    ).fetchone()
    if not row:
        raise HTTPException(404, "Writing V3 attempt not found")
    return row


def public_attempt(db, owner, attempt):
    with db.transaction():
        row = owned(db, owner, attempt, locked=True)
        jobs = db.execute(
            """SELECT slot,state,outcome FROM writing_v3_jobs
               WHERE attempt_id=%s AND slot BETWEEN 1 AND 3 ORDER BY slot""", (attempt,)
        ).fetchall()
        submission = db.execute(
            "SELECT originals FROM writing_v3_submissions WHERE attempt_id=%s", (attempt,)
        ).fetchone()
        return {
            "id": attempt, "state": row["state"], "tasks": row["tasks"] or [],
            "originals": submission["originals"] if submission else row["drafts"],
            "revision": row["draft_revision"],
            "progress": [{"position": job["slot"], "state": job["state"]} for job in jobs],
            "outcomes": [job["outcome"] for job in jobs] if row["classification"] else [],
            "classification": row["classification"], "feedback": row["feedback"],
            "status": (
                row["classification"]["status"] if row["classification"] else
                "EVALUATION_FAILED" if submission and row["state"] == "failed" else None
            ),
            "feedback_failed": row["feedback_failed"], "error": row["error_code"],
            "retry_available": (row["state"] == "failed" or row["feedback_failed"])
            and retryable(db, attempt),
        }


def require_revision(row, revision):
    if row["state"] != "draft" or row["draft_revision"] != revision:
        raise HTTPException(409, "Writing V3 draft has changed")


def save(db, owner, attempt, body):
    with db.transaction():
        row = owned(db, owner, attempt, locked=True)
        if row["state"] == "draft" and row["drafts"] == body.originals:
            return row["draft_revision"]
        require_revision(row, body.revision)
        return db.execute(
            """UPDATE writing_v3_attempts SET drafts=%s,draft_revision=draft_revision+1
               WHERE id=%s RETURNING draft_revision""", (Jsonb(body.originals), attempt)
        ).fetchone()["draft_revision"]


def submit(db, owner, attempt, body):
    with db.transaction():
        row = owned(db, owner, attempt, locked=True)
        old = db.execute(
            "SELECT request_id,originals FROM writing_v3_submissions WHERE attempt_id=%s",
            (attempt,),
        ).fetchone()
        if old:
            if old["request_id"] == body.request_id and old["originals"] == body.originals:
                return
            raise HTTPException(409, "Writing V3 responses are already submitted")
        require_revision(row, body.revision)
        db.execute(
            """INSERT INTO writing_v3_submissions(attempt_id,request_id,originals)
               VALUES (%s,%s,%s)""", (attempt, body.request_id, Jsonb(body.originals))
        )
        db.execute(
            """UPDATE writing_v3_attempts SET state='evaluating',drafts='["","",""]'
               WHERE id=%s""", (attempt,)
        )
        for slot in (1, 2, 3):
            enqueue(db, attempt, slot)
        event(db, attempt, None, "attempt", "submitted")


def retryable(db, attempt):
    slots = db.execute(
        """SELECT slot,error_code FROM writing_v3_jobs
           WHERE attempt_id=%s AND state='failed'""", (attempt,)
    ).fetchall()
    non_retryable = {
        "stage_budget_exhausted", "attempt_budget_exhausted", "repeated_defect",
        "recovery_exhausted", "response_context_limit", *PERMANENT_ERRORS,
    }
    return bool(slots) and all(
        row["error_code"] not in non_retryable for row in slots
    )


def retry(db, owner, attempt):
    with db.transaction():
        row = owned(db, owner, attempt, locked=True)
        if row["state"] != "failed" and not row["feedback_failed"]:
            return
        if not retryable(db, attempt):
            raise HTTPException(409, "Writing V3 evaluation cannot be retried")
        slots = db.execute(
            """UPDATE writing_v3_jobs SET state='queued',due_at=now(),error_code=NULL
               WHERE attempt_id=%s AND state='failed' RETURNING slot""", (attempt,)
        ).fetchall()
        slot = min(job["slot"] for job in slots)
        state = "generating" if slot == 0 else "reporting" if slot == 4 else "evaluating"
        db.execute(
            """UPDATE writing_v3_attempts SET state=%s,error_code=NULL,feedback_failed=false,
               closed_at=NULL WHERE id=%s""", (state, attempt)
        )
        event(db, attempt, None, "attempt", "retry_requested")


def archive(db, owner, attempt):
    with db.transaction():
        row = owned(db, owner, attempt, locked=True)
        if row["state"] == "archived":
            return
        if row["diagnostic_id"]:
            raise HTTPException(409, "Archive the combined diagnostic to close this attempt")
        archive_attempt(db, attempt)


def archive_attempt(db, attempt):
    db.execute(
        """UPDATE writing_v3_attempts SET state='archived',closed_at=coalesce(closed_at,now())
           WHERE id=%s AND state<>'complete'""", (attempt,)
    )
    db.execute(
        """UPDATE writing_v3_jobs SET state='failed',lease=NULL,lease_until=NULL,
           error_code='archived' WHERE attempt_id=%s AND state IN ('queued','running')""",
        (attempt,),
    )
    event(db, attempt, None, "attempt", "archived")


def claim(db):
    """Claim the ready siblings together. Release the transaction before provider work."""
    with db.transaction():
        row = db.execute(
            """SELECT a.* FROM writing_v3_attempts a
               WHERE a.state=ANY(%s) AND EXISTS (
                   SELECT 1 FROM writing_v3_jobs j WHERE j.attempt_id=a.id AND
                   ((j.state='queued' AND j.due_at<=now()) OR
                    (j.state='running' AND j.lease_until<=now())))
               ORDER BY a.created_at LIMIT 1 FOR UPDATE OF a SKIP LOCKED""", (list(RUNNABLE),)
        ).fetchone()
        if row is None:
            return []
        interrupted = db.execute(
            """SELECT slot,session_id FROM writing_v3_jobs WHERE attempt_id=%s
               AND state='running' AND lease_until<=now()""", (row["id"],)
        ).fetchall()
        for job in interrupted:
            _record_interrupted_calls(db, row["id"], job["slot"], job["session_id"])
        jobs = db.execute(
            """UPDATE writing_v3_jobs SET state='running',lease=%s,
                   lease_until=now()+interval '10 min'
               WHERE attempt_id=%s AND ((state='queued' AND due_at<=now()) OR
               (state='running' AND lease_until<=now()))
               RETURNING *""", (uuid4(), row["id"])
        ).fetchall()
        for job in jobs:
            event(db, row["id"], job["slot"], "session", "claimed",
                  {"session_id": str(job["session_id"]), "lease": str(job["lease"])})
        return [(row, job) for job in jobs]


def _record_interrupted_calls(db, attempt, slot, session):
    hanging = db.execute(
        """SELECT sent.sequence,sent.stage FROM writing_v3_events sent
           WHERE sent.attempt_id=%s AND sent.slot=%s AND sent.event='call_dispatched'
           AND NOT EXISTS (
               SELECT 1 FROM writing_v3_events done WHERE done.attempt_id=sent.attempt_id
               AND done.slot=sent.slot AND done.event IN ('call_finished','call_interrupted')
               AND done.data->>'dispatch'=sent.sequence::text
           )""", (attempt, slot)
    ).fetchall()
    for call in hanging:
        event(db, attempt, slot, call["stage"], "call_interrupted", {
            "dispatch": call["sequence"], "session_id": str(session),
            "status": "LEASE_EXPIRED",
        })


def lock_job(db, job):
    """Acquire the attempt mutex before the job row, including when reserving dispatches."""
    attempt = db.execute(
        "SELECT * FROM writing_v3_attempts WHERE id=%s FOR UPDATE", (job["attempt_id"],)
    ).fetchone()
    current = db.execute(
        """SELECT 1 FROM writing_v3_jobs WHERE attempt_id=%s AND slot=%s
           AND state='running' AND lease=%s AND lease_until>now() FOR UPDATE""",
        (job["attempt_id"], job["slot"], job["lease"]),
    ).fetchone()
    if not current or not attempt or attempt["state"] not in RUNNABLE:
        raise LostLease
    return attempt


def settle(db, job, *, result=None, error=None):
    with db.transaction():
        row = lock_job(db, job)
        attempt, slot = row["id"], job["slot"]
        db.execute(
            """UPDATE writing_v3_jobs SET state=%s,outcome=%s,error_code=%s,
               lease=NULL,lease_until=NULL WHERE attempt_id=%s AND slot=%s""",
            ("failed" if error else "done", Jsonb(result) if result is not None else None,
             error, attempt, slot),
        )
        event(db, attempt, slot, "session", "settled", {
            "state": "failed" if error else "done", "code": error,
            "session_id": str(job["session_id"]),
            "outcome": (result or {}).get("status"),
        })
        if 1 <= slot <= 3:
            _barrier(db, attempt)
        elif slot == 0:
            db.execute(
                """UPDATE writing_v3_attempts SET state=%s,error_code=%s,tasks=%s,
                   closed_at=CASE WHEN %s THEN now() END WHERE id=%s""",
                ("failed" if error else "draft", error,
                 Jsonb(result["tasks"]) if result else None, bool(error), attempt),
            )
        else:
            db.execute(
                """UPDATE writing_v3_attempts SET state=%s,feedback=%s,feedback_failed=%s,
                   error_code=%s,closed_at=now() WHERE id=%s""",
                ("complete" if row["classification"] else "failed",
                 Jsonb(result) if result else None, bool(error and row["classification"]),
                 error, attempt),
            )
            if row["classification"] and row["diagnostic_id"]:
                from app.assessment.diagnostics import finalize

                finalize(db, row["diagnostic_id"])


def _barrier(db, attempt):
    jobs = db.execute(
        """SELECT slot,state,error_code FROM writing_v3_jobs
           WHERE attempt_id=%s AND slot BETWEEN 1 AND 3 ORDER BY slot""", (attempt,)
    ).fetchall()
    if len(jobs) != 3 or any(job["state"] not in {"done", "failed"} for job in jobs):
        return
    failed = next((job for job in jobs if job["state"] == "failed"), None)
    if failed:
        db.execute(
            """UPDATE writing_v3_attempts SET state='failed',error_code=%s,closed_at=now()
               WHERE id=%s""", (failed["error_code"], attempt)
        )
    else:
        db.execute(
            "UPDATE writing_v3_attempts SET state='reporting' WHERE id=%s", (attempt,)
        )
        enqueue(db, attempt, 4)
    event(db, attempt, None, "attempt", "evaluation_barrier", {"successful": failed is None})
