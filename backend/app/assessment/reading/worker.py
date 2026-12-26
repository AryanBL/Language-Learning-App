"""Persistent reading inventory worker with separate foreground and prefetch capacity."""

import logging
import signal
from concurrent.futures import ThreadPoolExecutor
from itertools import islice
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


def _recover_pending(connect, stop, module_id):
    if not stop.is_set():
        with connect() as db:
            return bank.resume_review(db, module_id, bank.ConfiguredContent())


def _foreground(settings, stop, connect, generate):
    language = settings.reading_worker_language
    size = settings.reading_generation_concurrency
    interval = settings.reading_worker_poll_seconds
    active = {}
    backoff = {}
    prefer_generation = False
    with ThreadPoolExecutor(max_workers=size, thread_name_prefix="reading-band") as pool:
        while not stop.is_set():
            for key, job in list(active.items()):
                if not job.done():
                    continue
                del active[key]
                try:
                    result = job.result()
                except Exception:
                    logger.warning("Reading task failed for %s", key)
                    backoff[key] = monotonic() + 30
                else:
                    if (
                        isinstance(result, dict)
                        and "module_id" in result
                        and not result["module_id"]
                    ):
                        reasons = result.get("reasons", ())
                        reason = reasons[-1] if reasons else "unknown"
                        if reason in bank.PERMANENT_ERRORS:
                            delay = settings.reading_provider_configuration_cooldown_seconds
                        elif reason in bank.reliability.ROUTE_BLOCKED:
                            delay = settings.reading_provider_cooldown_seconds
                        else:
                            delay = settings.reading_rejection_backoff_seconds
                        logger.warning("Reading %s could not replenish (%s)", key, reason)
                        backoff[key] = monotonic() + delay
                    else:
                        backoff.pop(key, None)
            if len(active) < size:
                try:
                    with connect() as db:
                        pending_ids = (
                            row["id"] for row in inventory.pending_review_modules(db, language)
                            if row["id"] not in active and monotonic() >= backoff.get(row["id"], 0)
                        )

                        def submit_recovery(capacity):
                            for module_id in islice(pending_ids, capacity):
                                if stop.is_set():
                                    break
                                active[module_id] = pool.submit(
                                    _recover_pending, connect, stop, module_id,
                                )

                        submit_recovery(max(0, size - len(active) - int(prefer_generation)))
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
                        submit_recovery(size - len(active))
                        prefer_generation = not prefer_generation
                except Exception:
                    logger.warning("Reading foreground inventory cycle failed")
            stop.wait(interval)


def health(db, settings):
    """Read compatibility, active route cooldowns and recent persisted activity."""
    from app.assessment.text_ai.configuration import ProviderError, resolve_reading

    from . import reliability

    language = settings.reading_worker_language
    snapshots = list(inventory.foreground_snapshots(db, language))
    stock = list(inventory.inventory(
        db, language, ["screening", *BANDS], per_band=settings.reading_stock_per_band,
        snapshot=snapshots[0][0],
    ))
    waiting = {row["blueprint"] for row in stock if row["waiting"]}
    for snapshot, _ in snapshots[1:]:
        waiting.update(inventory.stages.waiting_blueprints(db, language, snapshot))
    pending = db.execute(
        """SELECT count(*) AS count FROM reading_modules WHERE language=%s
           AND status='validating' AND provenance->>'outcome'='review_pending'""",
        (language,),
    ).fetchone()["count"]
    route_names: set[str] = set()
    configuration_errors = []
    for operation in ("generate", "review", "refine"):
        try:
            config = resolve_reading(settings, operation)
        except ProviderError as exc:
            configuration_errors.append({"operation": operation, "code": exc.code})
        else:
            route_names.add(reliability.route_identity(config))
    routes = db.execute(
        """SELECT route,failures,blocked,failure_code,actual_model,operation,available_at,
                  available_at>now() AS cooling_down
           FROM reading_provider_cooldowns WHERE route=ANY(%s) AND failures>0""",
        (sorted(route_names),),
    ).fetchall()
    activity = db.execute(
        """SELECT status,blueprint_id,generated_at,accepted_at,
                  provenance->>'outcome' AS outcome,
                  coalesce(provenance->'recovery'->>'last_failure_code',
                      provenance->'defects'->0->>'code') AS failure_code,
                  coalesce(provenance->'recovery'->>'last_failure_category',
                      provenance->'defects'->0->>'category') AS failure_category,
                  CASE WHEN coalesce(accepted_at,
                      (provenance->'recovery'->>'last_recovery_at')::timestamptz,
                      generated_at)>=now()-interval '15 minutes' THEN true ELSE false END AS recent
           FROM reading_modules WHERE language=%s
             AND NOT coalesce((provenance->>'fixture')::boolean,false)
           ORDER BY coalesce(accepted_at,
               (provenance->'recovery'->>'last_recovery_at')::timestamptz, generated_at) DESC
           LIMIT 10""",
        (language,),
    ).fetchall()
    latest_acceptance = db.execute(
        """SELECT blueprint_id,accepted_at FROM reading_modules WHERE language=%s
           AND accepted_at IS NOT NULL AND NOT coalesce((provenance->>'fixture')::boolean,false)
           ORDER BY accepted_at DESC LIMIT 1""",
        (language,),
    ).fetchone()
    return {
        "inventory": stock, "waiting_bands": sorted(waiting), "pending_candidates": pending,
        "waiting_only": settings.reading_waiting_only, "routes": routes,
        "configuration_errors": configuration_errors, "recent_activity": activity,
        "last_acceptance": latest_acceptance,
    }
