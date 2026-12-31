"""Select compatible modules for weighted delivery."""

from psycopg.types.json import Jsonb

from app.config import get_settings

from . import policy_v6
from .compatibility import compatible_pair as compatible_pair
from .compatibility import find_pair


def supply(db, a, bands):
    return db.execute(
        """SELECT m.id,m.blueprint_id,m.public_module,m.frozen_keys,m.semantic_clusters,
        m.duplicate_checks
        FROM reading_modules m WHERE m.status='accepted'
        AND m.blueprint_id=ANY(%s) AND reading_module_compatible(m,%s)
        AND (%s OR NOT coalesce((m.provenance->>'fixture')::boolean,false))
        AND NOT EXISTS(SELECT FROM reading_phase_modules l JOIN assessment_attempts e ON
            e.id=l.attempt_id
           JOIN reading_modules h ON h.id=l.module_id WHERE e.profile_id=%s AND
           (h.id=m.id OR h.passage_hashes && m.passage_hashes))
        ORDER BY m.accepted_at""",
        (
            bands,
            Jsonb(a["reading_config"]),
            get_settings().app_environment != "production",
            a["profile_id"],
        ),
    ).fetchall()


def bands(attempt):
    if (attempt.get("reading_config") or {}).get("delivery") == "single_c1":
        return [policy_v6.DEFAULT_BLUEPRINT]
    return list(policy_v6.BLUEPRINTS)


def select(db, attempt):
    required = bands(attempt)
    rows = supply(db, attempt, required)
    return rows[:1] if len(required) == 1 else find_pair(rows)
