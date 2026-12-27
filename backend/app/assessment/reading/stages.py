"""Reading delivery entry points and durable bank demand."""

from fastapi import HTTPException

from app.footprints import traced

from .contracts import RUBRIC


@traced
def _owned(db, owner, attempt, *, writable=False):
    from app.assessment.repository import owned

    row = owned(db, owner, attempt, lock=True, writable=writable)
    if row["rubric_version"] != RUBRIC:
        raise HTTPException(404, "Reading module attempt not found")
    if writable and row["reading_abandoned_at"]:
        raise HTTPException(409, "Reading attempt is archived")
    return row


def view(db, a, *, review_available, group_archived=False):
    from . import phases

    phases.runtime(a)
    return phases.view(db, a, review_available, group_archived)


@traced
def archived(db, owner, attempt):
    with db.transaction():
        a = _owned(db, owner, attempt)
        if a["state"] == "complete" or a["diagnostic_id"] is not None:
            raise HTTPException(409, "Only unfinished individual reading attempts can be archived")
        if not a["reading_abandoned_at"]:
            db.execute(
                "UPDATE assessment_attempts SET reading_abandoned_at=now() WHERE id=%s", (attempt,)
            )


def waiting_attempts(db, language, snapshot):
    return db.execute(
        """SELECT a.id, a.profile_id, a.language, a.reading_config
           FROM assessment_attempts a LEFT JOIN diagnostics g ON g.id=a.diagnostic_id
           WHERE a.language=%s AND a.reading_config=%s AND a.state='generating'
             AND a.reading_abandoned_at IS NULL AND g.abandoned_at IS NULL
             AND g.completed_at IS NULL ORDER BY a.id""",
        (language, snapshot),
    ).fetchall()


def waiting_blueprints(db, language, snapshot):
    from . import policy_v6, prefetch

    if any(not prefetch.pair(db, attempt) for attempt in waiting_attempts(db, language, snapshot)):
        return set(policy_v6.BLUEPRINTS)
    return set()


@traced
def assign(db, owner, attempt, stage):
    from . import phases

    with db.transaction():
        return phases.assign(db, _owned(db, owner, attempt, writable=True), stage)
