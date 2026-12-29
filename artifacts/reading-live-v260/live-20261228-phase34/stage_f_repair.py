#!/usr/bin/env python3
"""Controlled-fixture Stage F repair exercise (zero inference POSTs).

Uses the production Reading pipeline and existing test RepairScenario on a
disposable PostgreSQL schema. Clearly labelled offline/controlled-fixture.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "backend"))
sys.path.insert(0, str(ROOT / "backend" / "tests"))
BASE = "postgresql://language:language_dev_only@127.0.0.1:6432/language"
OUT = Path(__file__).resolve().parent / "stage-f-repair-raw.json"
ATTEMPTS = Path(__file__).resolve().parent / "stage-f-attempts"

import psycopg
from psycopg import sql
from psycopg.conninfo import make_conninfo
from psycopg.rows import dict_row

from app.config import Settings, get_settings
from app.migrate import migrate

Settings.model_config["env_file"] = None
for role in ("GENERATION", "REVIEW", "REFINEMENT"):
    os.environ[f"READING_{role}_PROVIDER"] = "fixture"
    os.environ[f"READING_{role}_MODEL"] = "synthetic-v1"
os.environ["READING_ATTEMPT_LOG_DIRECTORY"] = str(ATTEMPTS)
os.environ["RUN_LIVE_AI_TESTS"] = "0"
os.environ["APP_ENVIRONMENT"] = "test"
get_settings.cache_clear()

from test_reading_targeted_repair import RepairScenario
from app.assessment.reading import bank


def run_case(band, mode, *, max_calls=None):
    if max_calls is not None:
        os.environ["READING_MAX_CALLS_PER_MODULE"] = str(max_calls)
    else:
        os.environ.pop("READING_MAX_CALLS_PER_MODULE", None)
    get_settings.cache_clear()
    schema = "stage_f_" + uuid4().hex
    with psycopg.connect(BASE, autocommit=True) as admin:
        admin.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(schema)))
    dsn = make_conninfo(BASE, options="-c search_path=" + schema)
    try:
        migrate(dsn)
        with psycopg.connect(dsn, autocommit=True, row_factory=dict_row) as db:
            ctx = bank.load_blueprint_contexts("en", band, "2.6.0")["generate"]
            scenario = RepairScenario(mode)
            result = bank.generate(
                db, "en", band, scenario, fixture=True,
                allocations=bank.select_allocations(ctx.blueprint),
            )
            row = db.execute(
                "SELECT status, candidate, provenance, frozen_keys "
                "FROM reading_modules ORDER BY generated_at DESC LIMIT 1",
            ).fetchone()
            prov = row["provenance"] or {}
            history = prov.get("refinement_history") or []
            return {
                "blueprint": band,
                "mode": mode,
                "classification": "offline_controlled_fixture",
                "inference_posts": 0,
                "approved": bool(result.module_id),
                "reasons": result.reasons,
                "call_sequence": scenario.calls,
                "review_count": len(scenario.reviews),
                "refine_count": len(scenario.repairs),
                "repair_requests": [
                    {
                        "repair_scope": req.get("repair_scope"),
                        "defects": [
                            {
                                "code": d.get("code"),
                                "entity": d.get("entity"),
                                "slot_id": d.get("slot_id"),
                                "question_id": d.get("question_id"),
                                "defective_field": d.get("defective_field"),
                                "repair_action": d.get("repair_action"),
                                "editable_fields": d.get("editable_fields"),
                                "repair_scope": d.get("repair_scope"),
                                "immutable_fields": d.get("immutable_fields"),
                            }
                            for d in req.get("defects") or []
                        ],
                    }
                    for req in scenario.repairs
                ],
                "final_module": {
                    "status": row["status"],
                    "immutable_change": any(h.get("immutable_change") for h in history),
                    "refinement_history_count": len(history),
                    "unresolved_refinement": prov.get("unresolved_refinement"),
                    "refinement_exhausted": prov.get("refinement_exhausted"),
                    "final_rejection_reason": prov.get("final_rejection_reason")
                    or (prov.get("rejection") or {}).get("reason"),
                },
            }
    finally:
        os.environ.pop("READING_MAX_CALLS_PER_MODULE", None)
        get_settings.cache_clear()
        with psycopg.connect(BASE, autocommit=True) as admin:
            admin.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(sql.Identifier(schema)))


def main():
    matrix = [
        # Field-level repair scopes.
        ("B2", "distractor", None),
        ("C1", "evidence", None),
        # Question-level repair scopes.
        ("B2", "reference", None),
        ("C1", "synthesis", None),
        # Bounded dependency repair cycle.
        ("B2", "dependencies", None),
        # Failed-repair paths.
        ("C1", "distractor_drift", None),
        ("C1", "persistent", None),
        ("B2", "budget", 6),
    ]
    results = [run_case(band, mode, max_calls=mc) for band, mode, mc in matrix]
    payload = {
        "campaign_id": "free-provider-live-20261228-phase34",
        "stage": "F",
        "classification": "offline_controlled_fixture",
        "inference_posts": 0,
        "note": (
            "No live candidate reached the review/refinement stage: both B2 and C1 "
            "terminated at question feasibility. These runs exercise the existing "
            "controlled RepairScenario fixture through the production pipeline."
        ),
        "cases": results,
    }
    OUT.write_text(json.dumps(payload, indent=2, default=str, ensure_ascii=False) + "\n")
    print(json.dumps(payload, indent=2, default=str, ensure_ascii=False))


if __name__ == "__main__":
    main()
