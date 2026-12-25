"""One durable speculative demand per pinned phase attempt."""

import logging

from psycopg.types.json import Jsonb

from app.config import get_settings

from . import bank
from .claims import band_claim
from .compatibility import compatible_pair as compatible_pair
from .compatibility import find_pair
from .profiles import WEIGHTED_SKILLS

logger = logging.getLogger(__name__)


def supply(db, a, bands, *, lock=False):
    return db.execute(
        """SELECT m.id,m.blueprint_id,m.public_module,m.frozen_keys,m.semantic_clusters
        FROM reading_modules m WHERE m.status='accepted'
        AND m.blueprint_id=ANY(%s) AND reading_module_compatible(m,%s)
        AND (%s OR NOT coalesce((m.provenance->>'fixture')::boolean,false))
        AND NOT EXISTS(SELECT FROM reading_prefetch j WHERE j.module_id=m.id AND j.status IN
            ('ready','offered','started'))
        AND NOT EXISTS(SELECT FROM reading_phase_modules l JOIN assessment_attempts e ON
            e.id=l.attempt_id
           JOIN reading_modules h ON h.id=l.module_id WHERE e.profile_id=%s AND
           (h.id=m.id OR h.passage_hashes && m.passage_hashes OR h.semantic_clusters &&
               m.semantic_clusters))
        AND NOT EXISTS(SELECT FROM reading_deliveries d WHERE d.profile_id=%s AND
           (d.passage_hashes && m.passage_hashes OR d.semantic_clusters && m.semantic_clusters))
        ORDER BY m.accepted_at"""
        + (" LIMIT 1 FOR UPDATE OF m SKIP LOCKED" if lock else ""),
        (
            bands,
            Jsonb(a["reading_config"]),
            get_settings().app_environment != "production",
            a["profile_id"],
            a["profile_id"],
        ),
    ).fetchall()


def pair(db, a):
    return find_pair(supply(db, a, ["B2", "C1"]))


def reserve(db, a):
    rows = supply(db, a, ["C2"], lock=True)
    if not rows:
        return False
    grace = a["reading_config"]["phase_settings"]["grace_seconds"]
    return bool(
        db.execute(
            """UPDATE reading_prefetch j SET status='ready',module_id=%s,
        reserved_at=clock_timestamp(),reserved_until=b.deadline_at+%s*interval '1 second'
        FROM reading_phases b WHERE b.attempt_id=j.attempt_id AND b.stage=1 AND b.submitted_at
            IS NULL
        AND b.deadline_at>clock_timestamp() AND j.attempt_id=%s AND j.status IN ('queued','working')
        AND NOT (%s=ANY(j.exclusions))""",
            (rows[0]["id"], grace, a["id"], rows[0]["id"]),
        ).rowcount
    )


def trigger(db, a):
    if (
        not a["reading_config"]["phase_settings"]["prefetch"]
        or not get_settings().reading_prefetch_enabled
    ):
        return
    try:
        with db.transaction():
            if db.execute(
                """INSERT INTO reading_prefetch(attempt_id,exclusions)
                SELECT %s,array(SELECT l.module_id FROM reading_phase_modules l JOIN
                    assessment_attempts h
                ON h.id=l.attempt_id WHERE h.profile_id=%s) ON CONFLICT DO NOTHING""",
                (a["id"], a["profile_id"]),
            ).rowcount:
                reserve(db, a)
    except Exception:
        logger.warning("Reading prefetch unavailable")


def release(db, attempt):
    db.execute(
        """UPDATE reading_prefetch SET status=CASE WHEN status='ready' THEN 'released'
        WHEN status='offered' THEN 'skipped' ELSE 'late' END,released_at=clock_timestamp()
        WHERE attempt_id=%s AND status IN ('queued','working','ready','offered')""",
        (attempt,),
    )


def run_one(db, language="en"):
    """Reserve bank supply or generate C2 in its own worker slot."""
    cfg = get_settings()
    if (
        not cfg.reading_prefetch_enabled
        or not cfg.reading_diagnostic_v3_enabled
        or cfg.reading_timed_skill not in {"2.3.0", *WEIGHTED_SKILLS}
    ):
        return
    with band_claim(db, language, "C2") as locked:
        if locked:
            _run_claimed(db, cfg, language)


def _run_claimed(db, cfg, language):
    with db.transaction():
        a = db.execute("""SELECT a.* FROM assessment_attempts a JOIN reading_prefetch j ON
            j.attempt_id=a.id
            JOIN reading_phases b ON b.attempt_id=a.id AND b.stage=1
            LEFT JOIN diagnostics g ON g.id=a.diagnostic_id
            WHERE (j.status='queued' OR (j.status='working' AND j.lease_until<=now()))
            AND b.deadline_at>now() AND b.submitted_at IS NULL AND a.reading_abandoned_at IS NULL
            AND g.abandoned_at IS NULL AND a.language=%s
            AND a.reading_config->>'snapshot_version'='4' ORDER BY j.queued_at LIMIT 1
            FOR UPDATE OF a,j SKIP LOCKED""", (language,)).fetchone()
        if not a or reserve(db, a):
            return
        job = db.execute(
            """UPDATE reading_prefetch SET status='working',tries=tries+1,
            lease_until=now()+%s*interval '1 second' WHERE attempt_id=%s RETURNING tries""",
            (cfg.reading_module_deadline_seconds + 30, a["id"]),
        ).fetchone()
    try:
        if job["tries"] <= 2:
            bank.generate(
                db, a["language"], "C2", bank.ConfiguredContent(),
                snapshot=Jsonb(a["reading_config"]),
            )
            with db.transaction():
                db.execute("SELECT FROM assessment_attempts WHERE id=%s FOR UPDATE", (a["id"],))
                if reserve(db, a):
                    return
    except Exception:
        logger.warning("Reading prefetch failed")
    db.execute(
        """UPDATE reading_prefetch SET status='failed' WHERE attempt_id=%s AND
            status='working' AND tries=%s""",
        (a["id"], job["tries"]),
    )
