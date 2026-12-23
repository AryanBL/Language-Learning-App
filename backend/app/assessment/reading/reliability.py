"""Shared free-route pacing. No database lock is held during a network call."""

from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from math import isfinite
from time import monotonic, sleep

from app.assessment import llm_log
from app.assessment.text_ai.configuration import ProviderError


def retry_after(value):
    try:
        seconds = float(value)
    except (ValueError, TypeError):
        try:
            seconds = (parsedate_to_datetime(str(value)) - datetime.now(UTC)).total_seconds()
        except (ValueError, TypeError, OverflowError):
            return 0
    return max(0, seconds) if isfinite(seconds) else 0


def acquire(db, route, spacing, deadline):
    while True:
        row = db.execute(
            """INSERT INTO reading_provider_cooldowns AS c(route,available_at)
               VALUES (%s,clock_timestamp()+%s*interval '1 second')
               ON CONFLICT(route) DO UPDATE SET available_at=clock_timestamp()+
                   (CASE WHEN c.failures>=2 THEN greatest(%s,60) ELSE %s END)*interval '1 second'
               WHERE c.available_at<=clock_timestamp() RETURNING available_at""",
            (route, spacing, spacing, spacing),
        ).fetchone()
        if row:
            return row["available_at"]
        state = db.execute(
            """SELECT failures,extract(epoch FROM available_at-clock_timestamp()) AS delay
               FROM reading_provider_cooldowns WHERE route=%s""",
            (route,),
        ).fetchone()
        delay = max(0.01, float(state["delay"]))
        if state["failures"] >= 2 or monotonic() + delay >= deadline:
            raise ProviderError("circuit_open", metadata={"retry_after": delay})
        with llm_log.phase("provider_cooldown", seconds=delay):
            sleep(delay)


def report(db, route, spacing, reservation, error=None, *, base=15):
    if error is None:
        # A late success must not clear a newer reservation or another worker's Retry-After.
        db.execute(
            """UPDATE reading_provider_cooldowns SET failures=0,
               available_at=clock_timestamp()+%s*interval '1 second'
               WHERE route=%s AND available_at=%s""",
            (spacing, route, reservation),
        )
    else:
        hint = min(86400, retry_after(error.metadata.get("retry_after")))
        db.execute(
            """UPDATE reading_provider_cooldowns SET failures=failures+1,
               available_at=greatest(available_at,clock_timestamp()+
                 greatest(%s,CASE WHEN failures>=1 THEN least(60,4*%s) ELSE %s END)
                 * interval '1 second')
               WHERE route=%s""",
            (hint, base, base, route),
        )
