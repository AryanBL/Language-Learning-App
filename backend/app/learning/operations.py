"""Short database leases for roadmap and practice provider work."""

from uuid import uuid4

from fastapi import HTTPException
from psycopg.types.json import Jsonb

from app.assessment import provider


def claim(db, *, key, operation, prompt_version, practice=None):
    db.execute(
        """UPDATE learning_operations SET status='failed',finished_at=now(),
           error_code='lease_expired' WHERE context_key=%s AND status='running'
           AND started_at<now()-interval '135 seconds'""",
        (key,),
    )
    if db.execute(
        "SELECT 1 FROM learning_operations WHERE context_key=%s AND status='running'",
        (key,),
    ).fetchone():
        return None
    if (
        db.execute(
            """SELECT count(*) AS n FROM learning_operations WHERE context_key=%s
           AND started_at>now()-interval '5 minutes'""",
            (key,),
        ).fetchone()["n"]
        >= 3
    ):
        raise HTTPException(429, "Retry after five minutes")
    ticket = uuid4()
    source, model = provider.identity()
    db.execute(
        """INSERT INTO learning_operations
           (id,practice_id,operation,context_key,provider,model,prompt_version,status)
           VALUES (%s,%s,%s,%s,%s,%s,%s,'running')""",
        (ticket, practice, operation, key, source, model, prompt_version),
    )
    return ticket


def running(db, ticket):
    return db.execute(
        "SELECT id FROM learning_operations WHERE id=%s AND status='running' FOR UPDATE",
        (ticket,),
    ).fetchone()


def finish(db, ticket, *, model, usage, error=None, roadmap=None):
    db.execute(
        """UPDATE learning_operations SET model=%s,usage=%s,status=%s,error_code=%s,
           provider=CASE WHEN %s THEN 'local' ELSE provider END,roadmap_id=%s,
           finished_at=now() WHERE id=%s""",
        (
            model,
            Jsonb(usage),
            "failed" if error else "ok",
            error,
            model == "local-insufficient-v1",
            roadmap,
            ticket,
        ),
    )
