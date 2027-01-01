"""Owner-scoped loading and explicit public projections."""

from fastapi import HTTPException

from app.assessment.policy import MAX_TASKS
from app.assessment.reading import stages
from app.assessment.reading.contracts import RUBRIC
from app.footprints import traced


@traced
def owned(db, owner, attempt, *, lock=False, writable=False):
    query = """SELECT a.* FROM assessment_attempts a JOIN language_profiles p ON a.profile_id=p.id
               WHERE a.id=%s AND p.owner_id=%s AND p.archived_at IS NULL AND a.skill<>'writing'
               AND (a.diagnostic_id IS NULL OR EXISTS (
                   SELECT 1 FROM diagnostics d WHERE d.id=a.diagnostic_id AND d.writing_v3))"""
    row = db.execute(query + (" FOR UPDATE OF a" if lock else ""), (attempt, owner)).fetchone()
    if not row:
        raise HTTPException(404, "Attempt not found")
    if writable and row["diagnostic_id"]:
        # Serialize scored writes with archive and report finalization.
        group = db.execute(
            "SELECT abandoned_at FROM diagnostics WHERE id=%s FOR UPDATE",
            (row["diagnostic_id"],),
        ).fetchone()
        if group["abandoned_at"]:
            raise HTTPException(409, "Diagnostic is archived")
    return row


def evidence(db, attempt):
    return db.execute(
        """SELECT i.ordinal,i.band,i.prompt,
        CASE WHEN a.skill <> 'listening' THEN i.passage END AS passage,i.choices,r.answer,i.id,
        e.verdict,CASE WHEN a.skill='listening' THEN e.feedback - 'anchor' ELSE e.feedback END
        AS feedback FROM assessment_items i JOIN assessment_responses r ON r.item_id=i.id
        JOIN assessment_attempts a ON a.id=i.attempt_id
        JOIN assessment_evaluations e ON e.item_id=i.id WHERE i.attempt_id=%s ORDER BY i.ordinal""",
        (attempt,),
    ).fetchall()


@traced
def snapshot(db, owner, attempt):
    with db.transaction():
        a = owned(db, owner, attempt, lock=True)
        a.pop("request_id")
        a.pop("final_evidence_id")
        reading_config = a.pop("reading_config")
        a["archived_at"] = a.pop("reading_abandoned_at")
        if a["rubric_version"] == RUBRIC:
            group = (
                db.execute("SELECT completed_at,abandoned_at FROM diagnostics WHERE id=%s",
                           (a["diagnostic_id"],)).fetchone()
                if a["diagnostic_id"] else None
            )
            reviewed = bool(group["completed_at"]) if group else a["state"] == "complete"
            reading = stages.view(
                db,
                a | {"reading_abandoned_at": a["archived_at"], "reading_config": reading_config},
                review_available=reviewed, group_archived=bool(group and group["abandoned_at"]),
            )
            a.pop("reading_result")
            if not reviewed:
                a["result_level"] = None
            return {
                **a, "reading": reading, "history": [], "current": None, "operations": [],
                "max_tasks": reading.max_units,
                "unassessed_skills": ["speaking"] if group else ["listening", "speaking"],
            }
        a.pop("reading_result")
        history = evidence(db, attempt)
        if a["diagnostic_id"]:
            group = db.execute(
                "SELECT completed_at,abandoned_at FROM diagnostics WHERE id=%s",
                (a["diagnostic_id"],),
            ).fetchone()
            review_available = bool(group["completed_at"] or group["abandoned_at"])
        else:
            review_available = a["state"] == "complete"
        if not review_available:
            a["result_level"] = None
            history = [{**item, "verdict": None, "feedback": {}} for item in history]
        current = db.execute(
            """SELECT i.id,i.ordinal,i.band,i.prompt,
             CASE WHEN %s <> 'listening' THEN i.passage END AS passage,
             i.choices,r.answer,
             (SELECT CASE WHEN l.status='ready' THEN greatest(0,2-(SELECT count(*) FROM
                 listening_plays WHERE recording_id=l.id)) ELSE 0 END
              FROM listening_recordings l WHERE l.item_id=i.id ORDER BY l.revision DESC LIMIT 1)
              AS plays_remaining
             FROM assessment_items i LEFT JOIN assessment_responses r ON r.item_id=i.id
             LEFT JOIN assessment_evaluations e ON e.item_id=i.id
             WHERE i.attempt_id=%s AND e.id IS NULL""",
            (a["skill"], attempt),
        ).fetchone()
        ops = db.execute(
            """SELECT operation,ordinal,status,error_code,provider,model,prompt_version,
                 started_at,finished_at,usage FROM assessment_operations
                 WHERE attempt_id=%s ORDER BY started_at""",
            (attempt,),
        ).fetchall()
        return {
            **a,
            "history": history,
            "current": current,
            "operations": ops,
            "max_tasks": MAX_TASKS,
            "unassessed_skills": ["speaking"] if a["skill"] == "listening"
            or a["diagnostic_id"] else ["listening", "speaking"],
        }


@traced
def list_attempts(db, owner, profile):
    from app.profiles.service import owned_profile

    owned_profile(db, owner, profile)
    return db.execute(
        """SELECT id,skill,state,result_level,created_at,
            reading_abandoned_at AS archived_at FROM assessment_attempts
            WHERE profile_id=%s AND diagnostic_id IS NULL AND skill<>'writing'
            ORDER BY created_at DESC,id""",
        (profile,),
    ).fetchall()
