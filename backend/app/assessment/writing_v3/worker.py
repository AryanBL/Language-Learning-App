"""Run sibling jobs concurrently and hand off to the transactional completion barrier."""

import asyncio
import logging
from time import monotonic

from app.assessment.writing_v3 import audit, pipeline, store
from app.assessment.writing_v3.executor import Deferred, Executor, Failed
from app.config import get_settings
from app.db import get_pool

logger = logging.getLogger(__name__)


def _work(attempt, job):
    try:
        with Executor(attempt, job) as executor:
            slot = job["slot"]
            if slot == 0:
                result = pipeline.prepare(executor)
            else:
                with get_pool().connection() as db:
                    originals = db.execute(
                        "SELECT originals FROM writing_v3_submissions WHERE attempt_id=%s",
                        (attempt["id"],),
                    ).fetchone()["originals"]
                result = (
                    pipeline.finalize(executor, originals) if slot == 4
                    else pipeline.evaluate(executor, originals[slot - 1])
                )
        with get_pool().connection() as db:
            store.settle(db, job, result=result)
    except store.LostLease:
        return
    except Deferred as exc:
        _defer(job, exc.delay)
    except Failed as exc:
        _fail(job, str(exc))
    except Exception as exc:
        logger.error("Writing V3 job failed (%s)", type(exc).__name__)
        _fail(job, "internal_evaluation_error")


def _defer(job, seconds):
    try:
        with get_pool().connection() as db, db.transaction():
            store.lock_job(db, job)
            db.execute(
                """UPDATE writing_v3_jobs SET state='queued',lease=NULL,lease_until=NULL,
                   due_at=now()+%s*interval '1 second' WHERE attempt_id=%s AND slot=%s""",
                (seconds, job["attempt_id"], job["slot"]),
            )
            store.event(db, job["attempt_id"], job["slot"], "session", "deferred", {
                "seconds": seconds, "session_id": str(job["session_id"]),
            })
    except store.LostLease:
        return


def _fail(job, code):
    try:
        with get_pool().connection() as db:
            store.settle(db, job, error=code)
    except store.LostLease:
        return


def _claim():
    with get_pool().connection() as db:
        return store.claim(db)


async def run_batch():
    jobs = await asyncio.to_thread(_claim)
    if not jobs:
        return False
    await asyncio.gather(*(asyncio.to_thread(_work, attempt, job) for attempt, job in jobs))
    return True


async def _run_queue(stop):
    while not stop.is_set():
        busy = False
        try:
            if get_settings().writing_v3_available:
                busy = await run_batch()
        except Exception as exc:
            logger.error("Writing V3 queue unavailable (%s)", type(exc).__name__)
        if not busy:
            await _pause(stop)


async def _run_audit(stop):
    next_expiry = 0.0
    while not stop.is_set():
        try:
            if get_settings().writing_diagnostic_v3_enabled:
                await asyncio.to_thread(audit.export_next)
            if monotonic() >= next_expiry:
                next_expiry = monotonic() + 3600
                await asyncio.to_thread(audit.expire_payloads)
        except Exception as exc:
            logger.error("Writing V3 audit maintenance unavailable (%s)", type(exc).__name__)
        await _pause(stop)


async def _pause(stop):
    try:
        await asyncio.wait_for(stop.wait(), timeout=0.75)
    except TimeoutError:
        pass


async def worker(stop):
    await asyncio.gather(_run_queue(stop), _run_audit(stop))
