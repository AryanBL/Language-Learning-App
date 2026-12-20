"""Transactional ownership, draft comparison and public writing reads."""

from uuid import uuid4

from fastapi import HTTPException
from psycopg.types.json import Jsonb

from app.assessment.writing import ai, views
from app.assessment.writing.skill import SkillError, bundle, resolve
from app.config import get_settings
from app.profiles.service import owned_profile

ERRORS = {
    "writing_bank_unavailable": "bank_unavailable",
    "writing_configuration_unavailable": "configuration_unavailable",
    "writing_evaluation_unavailable": "evaluation_unavailable",
}


def pinned(attempt):
    try:
        return resolve(attempt["config"])
    except (SkillError, KeyError, TypeError) as exc:
        raise HTTPException(503, "Writing configuration unavailable") from exc


def enabled():
    return get_settings().writing_diagnostic_v2_enabled


def lock_profile(db, profile):
    db.execute("SELECT id FROM language_profiles WHERE id=%s FOR UPDATE", (profile,))


def create(db, profile, request, language, support_language, diagnostic=None):
    try:
        config = ai.snapshot(bundle())
    except SkillError as exc:
        raise HTTPException(503, "Writing configuration unavailable") from exc
    attempt = uuid4()
    db.execute(
        """INSERT INTO writing_v2_attempts
           (id,profile_id,diagnostic_id,request_id,language,support_language,config)
           VALUES (%s,%s,%s,%s,%s,%s,%s)""",
        (attempt, profile, diagnostic, request, language, support_language, Jsonb(config)),
    )
    return attempt


def start(db, owner, profile, request):
    with db.transaction():
        lock_profile(db, profile)
        p = owned_profile(db, owner, profile)
        existing = db.execute(
            """SELECT id FROM writing_v2_attempts WHERE profile_id=%s AND diagnostic_id IS NULL
               AND (request_id=%s OR (state<>'complete' AND abandoned_at IS NULL))
               ORDER BY (request_id=%s) DESC LIMIT 1""",
            (profile, request, request),
        ).fetchone()
        if existing:
            return existing["id"]
        if not enabled():
            raise HTTPException(404, "Writing diagnostic unavailable")
        if legacy_open(db, profile):
            raise HTTPException(409, "Resume the open writing diagnostic")
        return create(db, profile, request, p.learning_language, p.support_language)


def legacy_open(db, profile):
    return db.execute(
        """SELECT 1 FROM assessment_attempts WHERE profile_id=%s
           AND diagnostic_id IS NULL AND skill='writing' AND state<>'complete'""",
        (profile,),
    ).fetchone()


def availability(db, owner, profile):
    owned_profile(db, owner, profile)
    history = db.execute(
        """SELECT id,created_at,state='complete' AS complete,abandoned_at IS NOT NULL AS archived
           FROM writing_v2_attempts WHERE profile_id=%s AND diagnostic_id IS NULL
           ORDER BY (state<>'complete' AND abandoned_at IS NULL) DESC,created_at DESC""",
        (profile,),
    ).fetchall()
    return views.ProfileWriting(
        enabled=bool(enabled() and not legacy_open(db, profile)),
        latest=history[0]["id"] if history else None,
        history=history,
    )


def owned(db, owner, attempt, *, writable=False, lock=False):
    row = db.execute(
        """SELECT w.*,COALESCE(w.abandoned_at,d.abandoned_at) AS archived_at,
                  d.completed_at AS diagnostic_completed
           FROM writing_v2_attempts w
           JOIN language_profiles p ON p.id=w.profile_id AND p.archived_at IS NULL
           LEFT JOIN diagnostics d ON d.id=w.diagnostic_id
           WHERE w.id=%s AND p.owner_id=%s"""
        + (" FOR UPDATE OF w" if lock else ""),
        (attempt, owner),
    ).fetchone()
    if not row:
        raise HTTPException(404, "Writing diagnostic not found")
    if writable and row["archived_at"]:
        raise HTTPException(409, "Writing diagnostic is archived")
    if writable and row["diagnostic_id"]:
        diagnostic = db.execute(
            "SELECT abandoned_at FROM diagnostics WHERE id=%s FOR UPDATE",
            (row["diagnostic_id"],),
        ).fetchone()
        if diagnostic["abandoned_at"]:
            raise HTTPException(409, "Diagnostic is archived")
    return row


def assignment(db, attempt, task=None):
    if task is None:
        return db.execute(
            """SELECT * FROM writing_v2_assignments WHERE attempt_id=%s
               ORDER BY ordinal DESC LIMIT 1""",
            (attempt,),
        ).fetchone()
    return db.execute(
        "SELECT * FROM writing_v2_assignments WHERE attempt_id=%s AND id=%s",
        (attempt, task),
    ).fetchone()


def draft(db, task):
    row = db.execute(
        "SELECT original,revision,saved_at FROM writing_v2_drafts WHERE assignment_id=%s",
        (task,),
    ).fetchone()
    return row or {"original": "", "revision": 0, "saved_at": None}


def ensure_editable(db, owner, attempt, task):
    row = owned(db, owner, attempt, writable=True, lock=True)
    current = assignment(db, attempt)
    if row["state"] != "draft" or not current or current["id"] != task:
        raise HTTPException(409, "Writing task is closed")
    return row


def save_draft(db, owner, attempt, task, body):
    with db.transaction():
        ensure_editable(db, owner, attempt, task)
        old = draft(db, task)
        if old["revision"] != body.revision:
            if old["original"] == body.original:
                return views.Draft(**old)
            raise HTTPException(409, "A newer draft is available")
        if old["original"] == body.original:
            return views.Draft(**old)
        row = db.execute(
            """INSERT INTO writing_v2_drafts(assignment_id,original,revision) VALUES (%s,%s,1)
               ON CONFLICT(assignment_id) DO UPDATE SET original=excluded.original,
                   revision=writing_v2_drafts.revision+1,saved_at=now()
               RETURNING original,revision,saved_at""",
            (task, body.original),
        ).fetchone()
        return views.Draft(**row)


def submit(db, owner, attempt, task, body):
    with db.transaction():
        owned(db, owner, attempt, writable=True, lock=True)
        existing = db.execute(
            """SELECT * FROM writing_v2_submissions WHERE attempt_id=%s
               AND (request_id=%s OR assignment_id=%s)""",
            (attempt, body.request_id, task),
        ).fetchall()
        if existing:
            if (
                len(existing) == 1
                and existing[0]["assignment_id"] == task
                and (
                    existing[0]["original"] == body.original
                    and existing[0]["skipped"] == body.skipped
                )
            ):
                return existing[0]["id"]
            raise HTTPException(409, "Writing task is already submitted")
        ensure_editable(db, owner, attempt, task)
        if body.revision != draft(db, task)["revision"]:
            raise HTTPException(409, "A newer draft is available")
        submission = uuid4()
        db.execute(
            """INSERT INTO writing_v2_submissions
               (id,assignment_id,attempt_id,request_id,original,skipped)
               VALUES (%s,%s,%s,%s,%s,%s)""",
            (submission, task, attempt, body.request_id, body.original, body.skipped),
        )
        db.execute("INSERT INTO writing_v2_jobs(submission_id) VALUES (%s)", (submission,))
        db.execute(
            "UPDATE writing_v2_attempts SET state='queued',error_code=NULL WHERE id=%s", (attempt,)
        )
        return submission


def public_attempt(db, owner, attempt):
    with db.transaction():
        a = owned(db, owner, attempt, lock=True)
        current, d, submission = None, None, None
        if a["state"] in ("draft", "queued", "evaluating", "evaluation_failed"):
            current = assignment(db, attempt)
            if a["state"] == "draft":
                d = draft(db, current["id"])
            else:
                submission = db.execute(
                    "SELECT * FROM writing_v2_submissions WHERE assignment_id=%s",
                    (current["id"],),
                ).fetchone()
        count = db.execute(
            "SELECT count(*) AS total FROM writing_v2_submissions WHERE attempt_id=%s",
            (attempt,),
        ).fetchone()["total"]
        report = db.execute(
            "SELECT public FROM writing_v2_reports WHERE attempt_id=%s", (attempt,)
        ).fetchone()
        job = None
        if submission:
            job = db.execute(
                "SELECT tries,max_tries,phase FROM writing_v2_jobs WHERE submission_id=%s",
                (submission["id"],),
            ).fetchone()
        return views.Attempt(
            id=attempt,
            state=a["state"],
            language=a["language"],
            support_language=a["support_language"],
            current=views.Task(id=current["id"], ordinal=current["ordinal"], **current["public"])
            if current
            else None,
            draft=d,
            submission=submission,
            completed_tasks=count,
            preparing_task=a["error_code"] == "writing_task_requested" and not a["archived_at"],
            error=ERRORS.get(a["error_code"]),
            retry_available=bool(
                a["state"] == "evaluation_failed" and job and job["tries"] < job["max_tries"]
            ),
            phase=job["phase"] if job else None,
            report=report["public"]
            if report and (not a["diagnostic_id"] or a["diagnostic_completed"] or a["archived_at"])
            else None,
            archived=bool(a["archived_at"]),
        )


def archive(db, owner, attempt):
    with db.transaction():
        a = owned(db, owner, attempt, lock=True)
        if a["diagnostic_id"] or a["state"] == "complete":
            raise HTTPException(409, "Only unfinished standalone writing can be archived")
        if a["archived_at"]:
            return
        db.execute("UPDATE writing_v2_attempts SET abandoned_at=now() WHERE id=%s", (attempt,))
        db.execute(
            """UPDATE writing_v2_jobs j SET state='failed',lease=NULL,lease_until=NULL,
                   error_code='archived',updated_at=now()
               FROM writing_v2_submissions s WHERE s.id=j.submission_id
               AND s.attempt_id=%s AND j.state IN ('queued','running')""",
            (attempt,),
        )


def history(db, attempt):
    return db.execute(
        """SELECT x.*,s.id AS submission_id,s.original,s.skipped,r.decision
           FROM writing_v2_assignments x JOIN writing_v2_submissions s ON s.assignment_id=x.id
           LEFT JOIN writing_v2_sample_results r ON r.submission_id=s.id
           WHERE x.attempt_id=%s ORDER BY x.ordinal""",
        (attempt,),
    ).fetchall()
