"""Persistent reading inventory worker with separate foreground and prefetch capacity."""

import logging
import signal
from concurrent.futures import ThreadPoolExecutor
from threading import Event, Thread
from time import monotonic

import psycopg
from psycopg.rows import dict_row

from app.assessment.contracts import BANDS

from . import bank, inventory, prefetch
from .profiles import WEIGHTED_SKILLS

logger = logging.getLogger(__name__)


def serve(settings):
    stop = Event()

    def shutdown(signum, frame):
        stop.set()

    for signum in (signal.SIGTERM, signal.SIGINT):
        signal.signal(signum, shutdown)
    language = settings.reading_worker_language
    interval = settings.reading_worker_poll_seconds
    target = settings.reading_stock_per_band

    def connect():
        return psycopg.connect(
            settings.dsn,
            autocommit=True,
            row_factory=dict_row,
            connect_timeout=3,
        )

    def generate(band, snapshot, waiting_only):
        with connect() as db:
            if stop.is_set():
                return None
            return inventory.generate_band(db, language, band, target, snapshot, waiting_only)

    def prefetch_loop():
        while not stop.is_set():
            try:
                with connect() as db:
                    prefetch.run_one(db, language)
            except Exception:
                logger.warning("Reading prefetch cycle failed")
            stop.wait(interval)

    phased = settings.reading_diagnostic_v3_enabled and settings.reading_timed_skill in {
        "2.3.0",
        *WEIGHTED_SKILLS,
    }
    background = None
    if phased and settings.reading_prefetch_enabled:
        background = Thread(target=prefetch_loop, name="reading-prefetch")
        background.start()
    try:
        if not phased:
            while not stop.is_set():
                delay = interval
                try:
                    with connect() as db:
                        results = list(
                            inventory.replenish(
                                db,
                                [language],
                                ["screening", *BANDS],
                                5,
                                target,
                                1,
                                waiting_only=settings.reading_waiting_only,
                            )
                        )
                    if any("module_id" in row and not row["module_id"] for row in results):
                        delay = 300
                except Exception:
                    logger.warning("Reading legacy inventory cycle failed")
                stop.wait(delay)
            return
        _foreground(settings, stop, connect, generate)
    finally:
        stop.set()
        if background:
            background.join()


def _foreground(settings, stop, connect, generate):
    language = settings.reading_worker_language
    size = settings.reading_generation_concurrency
    interval = settings.reading_worker_poll_seconds
    active = {}
    backoff = {}
    with ThreadPoolExecutor(max_workers=size, thread_name_prefix="reading-band") as pool:
        while not stop.is_set():
            for band, job in list(active.items()):
                if not job.done():
                    continue
                del active[band]
                try:
                    result = job.result()
                except Exception:
                    logger.warning("Reading generation task failed for %s", band)
                    backoff[band] = monotonic() + 30
                else:
                    if result and "module_id" in result and not result["module_id"]:
                        reasons = result.get("reasons") or ("unknown",)
                        reason = reasons[-1]
                        delay = (
                            300
                            if reason in bank.PERMANENT_ERRORS
                            else settings.reading_rejection_backoff_seconds
                        )
                        logger.warning("Reading %s generation rejected (%s)", band, reason)
                        backoff[band] = monotonic() + delay
                    else:
                        backoff.pop(band, None)
            if len(active) < size:
                try:
                    with connect() as db:
                        # Pending candidates awaiting review resume take priority
                        # over new generation so no candidate is stuck validating.
                        pending_rows = inventory.pending_review_modules(db, language)
                        pending_jobs = []
                        for row in pending_rows:
                            if len(active) >= size or stop.is_set():
                                break
                            mid = row["id"]
                            if mid in active or monotonic() < backoff.get(mid, 0):
                                continue
                            pending_jobs.append(mid)
                        for mid in pending_jobs:
                            active[mid] = pool.submit(
                                lambda m=mid: bank.resume_review(
                                    psycopg.connect(
                                        settings.dsn,
                                        autocommit=True,
                                        row_factory=dict_row,
                                        connect_timeout=3,
                                    ),
                                    m,
                                    bank.ConfiguredContent(),
                                )
                            )

                        if len(active) < size:
                            snapshots = inventory.foreground_snapshots(db, language)
                            pending = [
                                (row, snapshot)
                                for snapshot, demand_only in snapshots
                                for row, _ in inventory.phased_pending(
                                    db,
                                    language,
                                    snapshot.obj["blueprints"],
                                    settings.reading_stock_per_band,
                                    snapshot,
                                    demand_only or settings.reading_waiting_only,
                                )
                            ]
                            for row, snapshot in sorted(
                                pending, key=lambda x: (not x[0]["waiting"], x[0]["compatible"])
                            ):
                                band = row["blueprint"]
                                if len(active) >= size or stop.is_set():
                                    break
                                if band in active or monotonic() < backoff.get(band, 0):
                                    continue
                                active[band] = pool.submit(generate, band, snapshot, row["waiting"])
                except Exception:
                    logger.warning("Reading foreground inventory cycle failed")
            stop.wait(interval)
