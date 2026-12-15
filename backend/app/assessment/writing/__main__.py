"""Operator commands, run from backend with python -m app.assessment.writing."""

import argparse
import json

import psycopg
from psycopg.rows import dict_row

from app.assessment.writing import ai, bank, fixtures, metrics
from app.assessment.writing.skill import SkillError, bundle, resolve
from app.assessment.writing.text_ai.capabilities import REGISTRY
from app.assessment.writing.text_ai.configuration import ConfigurationError, capabilities
from app.assessment.writing.text_ai.transport import ProviderError
from app.config import get_settings


def display(value):
    print(json.dumps(value, ensure_ascii=False, indent=2, default=str))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("inventory")
    sub.add_parser("failures")
    sub.add_parser("seed")
    sub.add_parser("providers")
    model = sub.add_parser("model")
    model.add_argument("provider", choices=REGISTRY)
    model.add_argument("identifier")
    usage = sub.add_parser("usage")
    selection = usage.add_mutually_exclusive_group(required=True)
    selection.add_argument("--attempt")
    selection.add_argument("--revision")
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
    if args.command == "providers":
        display({name: sorted(models) for name, models in REGISTRY.items()})
        return
    if args.command == "model":
        try:
            display(capabilities(settings, args.provider, args.identifier).model_dump(mode="json"))
        except ConfigurationError as exc:
            parser.error(str(exc))
        return
    if args.command == "check" and not args.attempt:
        try:
            config = ai.snapshot(bundle())
            status = ai.inspect_config(config)
        except (SkillError, ConfigurationError) as exc:
            parser.error(str(exc))
        display({"config": config, "availability": status})
        if any(not entry["available"] for entry in status.values()):
            raise SystemExit(1)
        return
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
            row = db.execute(
                "SELECT config FROM writing_v2_attempts WHERE id=%s", (args.attempt,)
            ).fetchone()
            if not row:
                parser.error("Writing attempt not found")
            config = row["config"]
            try:
                resolve(config)
            except SkillError as exc:
                display({"config": config, "compatibility_error": str(exc)})
                raise SystemExit(1) from None
            value = {"config": config, "availability": ai.inspect_config(config)}
        elif args.command == "usage":
            value = (
                metrics.attempt_usage(db, args.attempt)
                if args.attempt
                else metrics.revision_usage(db, args.revision)
            )
        elif args.command == "seed":
            try:
                skill = bundle()
                config = ai.snapshot(skill)
            except SkillError as exc:
                parser.error(str(exc))
            if settings.app_environment == "production" or any(
                ai.selected_provider(config, name) != "fixture"
                for name in ("generate", "review", "refine")
            ):
                parser.error("Seeding requires fixture bank operations in development or test")
            with db.transaction():
                db.execute("SELECT pg_advisory_xact_lock(174202612)")
                value = {"added": fixtures.seed(db, skill, config)}
        elif args.command == "generate":
            try:
                config = ai.snapshot(bundle())
                status = ai.inspect_config(config)
                if any(not status[name]["available"] for name in ("generate", "review", "refine")):
                    parser.error("Generation, review and refinement need available credentials")
                value = {
                    "approved_revision": bank.generate(
                        db,
                        config,
                        args.blueprint,
                        args.family,
                        args.language,
                        args.topic,
                    )
                }
            except SkillError as exc:
                parser.error(str(exc))
            except ProviderError as exc:
                parser.error(f"Writing provider error: {exc.code}")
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
    display(value)


if __name__ == "__main__":
    main()
