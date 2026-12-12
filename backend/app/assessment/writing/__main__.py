"""Operator commands, run from backend with python -m app.assessment.writing."""

import argparse
import json

import psycopg
from psycopg.rows import dict_row

from app.assessment.writing import ai, bank, fixtures
from app.assessment.writing.skill import bundle, resolve
from app.config import get_settings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("inventory")
    sub.add_parser("failures")
    sub.add_parser("seed")
    compatibility = sub.add_parser("check")
    compatibility.add_argument("--attempt")
    generate = sub.add_parser("generate")
    generate.add_argument("--language", choices=["en", "fr"], required=True)
    generate.add_argument("--blueprint", required=True)
    generate.add_argument("--family", required=True)
    generate.add_argument("--topic", required=True)
    generate.add_argument("--allow-live", action="store_true", required=True)
    for command in ("retire", "invalidate"):
        action = sub.add_parser(command)
        action.add_argument("revision")
    args = parser.parse_args()
    settings = get_settings()
    skill = bundle()
    with psycopg.connect(settings.dsn, row_factory=dict_row, autocommit=True) as db:
        if args.command == "inventory":
            value = db.execute(
                """SELECT language,blueprint_key,family,state,fixture,bundle_hash,count(*)
                   FROM writing_v2_bank GROUP BY 1,2,3,4,5,6 ORDER BY 1,2,3,4,5,6"""
            ).fetchall()
        elif args.command == "failures":
            value = db.execute(
                """SELECT revision_id,task_id,language,blueprint_key,family,state,review,
                   provenance->>'error' AS error FROM writing_v2_bank
                   WHERE state IN ('validation_failed','rejected','revision_required')
                   ORDER BY created_at DESC LIMIT 100"""
            ).fetchall()
        elif args.command == "check":
            config = ai.snapshot(skill)
            if args.attempt:
                row = db.execute(
                    "SELECT config FROM writing_v2_attempts WHERE id=%s", (args.attempt,)
                ).fetchone()
                if not row:
                    parser.error("Writing attempt not found")
                config = row["config"]
            resolve(config)
            value = config
        elif args.command == "seed":
            if settings.app_environment == "production" or settings.ai_provider != "fixture":
                parser.error("Seeding requires development or test and AI_PROVIDER=fixture")
            with db.transaction():
                db.execute("SELECT pg_advisory_xact_lock(174202612)")
                value = {"added": fixtures.seed(db, skill, ai.snapshot(skill))}
        elif args.command == "generate":
            if settings.ai_provider != "openai" or not settings.openai_api_key:
                parser.error("Live generation requires configured OpenAI credentials")
            value = {
                "approved_revision": bank.generate(
                    db,
                    ai.snapshot(skill),
                    args.blueprint,
                    args.family,
                    args.language,
                    args.topic,
                )
            }
        else:
            state = "retired" if args.command == "retire" else "invalidated"
            value = db.execute(
                """UPDATE writing_v2_bank SET state=%s
                   WHERE revision_id=%s AND state IN ('approved','retired')
                   RETURNING revision_id,state""",
                (state, args.revision),
            ).fetchone()
            if value is None:
                parser.error("Revision is absent or not eligible for this transition")
    print(json.dumps(value, ensure_ascii=False, indent=2, default=str))


if __name__ == "__main__":
    main()
