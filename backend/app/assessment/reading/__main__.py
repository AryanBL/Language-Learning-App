"""Operator tools for provider inspection, pre-generation and retirement."""

import argparse
import json
import logging
import os
from dataclasses import asdict
from uuid import UUID

import psycopg
from psycopg.rows import dict_row
from pydantic import ValidationError
from pydantic_settings import SettingsError

from app.assessment.reading import configuration, diagnostics, inventory
from app.assessment.reading.bank import (
    ConfiguredContent,
    content_settings,
    generate,
    resolve_content,
)
from app.assessment.reading.policy_v6 import BLUEPRINTS, DEFAULT_BLUEPRINT
from app.assessment.reading.text import ReadingError
from app.assessment.text_ai.capabilities import CUSTOM_PROFILES, MODELS, PROVIDER_NAMES
from app.assessment.text_ai.configuration import (
    OPERATIONS,
    ProviderError,
    credential_status,
    model_capability,
    reading_providers,
    redact_model,
)
from app.config import get_settings
from app.footprints import traced


@traced
def inspect_operations(settings):
    output = {}
    valid = True
    stages = (
        ("generate", "generation", "passage"),
        ("generate", "generation_questions", "questions"),
        ("review", "review", None),
        ("refine", "refinement", None),
    )
    for operation, label, segment in stages:
        if operation == "review" and not settings.reading_independent_review_enabled:
            output[label] = {"status": "SKIPPED_BY_CONFIGURATION"}
            continue
        try:
            effective = content_settings(settings, operation, segment=segment)
            config = resolve_content(
                effective, operation, require_credentials=False, reviewer=operation == "review",
            )
            output[label] = {
                **config.metadata(),
                "credential_present": bool(config.credential),
                "credential_required": config.credential_required,
            }
            if config.credential_required and not config.credential:
                output[label].update(error="configuration", parameter="credential")
                valid = False
        except ProviderError as exc:
            provider = exc.metadata.get("provider")
            status = credential_status(
                settings, provider,
                getattr(settings, f"reading_{OPERATIONS[operation]}_credential_alias"),
            ) if provider else {}
            output[label] = {
                **exc.metadata,
                **status,
                "error": exc.code,
                "parameter": exc.parameter,
            }
            valid = False
    providers = reading_providers(settings)
    if "fixture" in providers and providers != {"fixture"}:
        output["error"] = "mixed_fixture_operations"
        valid = False
    return output, valid


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("worker", help="Run the persistent reading inventory worker")
    stock = commands.add_parser("generate", help="Generate and independently review one module")
    stock.add_argument("language", choices=("en",))
    stock.add_argument("blueprint", nargs="?", choices=BLUEPRINTS, default=DEFAULT_BLUEPRINT)
    stock.add_argument("--skill-version", default=None)
    commands.add_parser("worker-health", help="Read worker inventory, activity and cooldowns")
    commands.add_parser("phase-metrics", help="Pilot operation, placement and reservation metrics")
    commands.add_parser("metrics", help="Aggregate real generation traces by route and band")
    commands.add_parser("diagnostics", help="Aggregate acceptance, failure categories and recovery")
    for command in ("inventory", "replenish"):
        job = commands.add_parser(command)
        job.add_argument("--language", choices=("en",))
        job.add_argument("--blueprint", choices=BLUEPRINTS)
        job.add_argument("--per-band", type=int, default=3)
        if command == "replenish":
            job.add_argument("--waiting-only", action="store_true")
            job.add_argument("--limit", type=int, choices=range(1, 21), default=1)
    retire = commands.add_parser("retire")
    retire.add_argument("module_id", type=UUID)
    retire.add_argument("--invalidate", action="store_true", help="Replace in unfinished attempts")
    commands.add_parser("providers", help="List built-in and configured text providers")
    caps = commands.add_parser("capabilities", help="Inspect model profiles without calling an API")
    caps.add_argument("provider")
    caps.add_argument("model", nargs="?")
    commands.add_parser("validate", help="Display and validate effective reading settings")
    trace = commands.add_parser("trace", help="Display private operation provenance for a trace")
    trace.add_argument("trace_id", type=UUID)
    args = parser.parse_args()
    try:
        settings = get_settings()
    except (ValidationError, SettingsError):
        parser.exit(2, "Invalid backend settings. Check the root environment configuration.\n")
    if args.command == "providers":
        names = dict.fromkeys((*PROVIDER_NAMES, *settings.ai_custom_providers))
        print(json.dumps([redact_model(settings, name) for name in names], indent=2))
        return 0
    if args.command == "capabilities":
        if args.model is not None:
            if redact_model(settings, args.model) != args.model:
                parser.exit(2, "Invalid model ID.\n")
            try:
                result = asdict(model_capability(settings, args.provider, args.model))
            except ProviderError as exc:
                parser.exit(2, f"{exc.code} ({exc.parameter})\n")
        else:
            result = {key: asdict(value) for key, value in MODELS.get(args.provider, {}).items()}
            if args.provider == "custom":
                result = {key: asdict(value) for key, value in CUSTOM_PROFILES.items()}
        print(json.dumps(result, indent=2))
        return 0
    if args.command in ("validate", "generate", "replenish", "worker"):
        try:
            configuration.require_active_skill(settings.reading_timed_skill)
            if args.command == "generate" and args.skill_version is not None:
                configuration.require_active_skill(args.skill_version)
        except ReadingError as exc:
            parser.error(str(exc))
        effective, valid = inspect_operations(settings)
        if args.command == "validate" or not valid:
            print(json.dumps(effective, indent=2))
            return 0 if valid else 2
        if reading_providers(settings) != {"fixture"} and os.getenv("RUN_LIVE_AI_TESTS") != "1":
            parser.error("Live generation requires explicit opt-in via RUN_LIVE_AI_TESTS=1")
        if args.command in ("replenish", "worker") and "fixture" in reading_providers(settings):
            parser.error("Replenishment requires real providers")
        logging.basicConfig(level=logging.INFO)
        logging.getLogger("httpx").setLevel(logging.WARNING)
    if args.command == "worker":
        from .worker import serve

        serve(settings)
        return 0
    if args.command == "worker-health":
        from .worker import health

        with psycopg.connect(settings.dsn, autocommit=True, row_factory=dict_row,
                             connect_timeout=3) as db, db.transaction():
            db.execute("SET TRANSACTION READ ONLY")
            db.execute("SET LOCAL statement_timeout = '4s'")
            print(json.dumps(health(db, settings), default=str))
        return 0
    with psycopg.connect(settings.dsn, autocommit=True, row_factory=dict_row) as db:
        if args.command == "phase-metrics":
            print(json.dumps(inventory.pilot_metrics(db), default=str, indent=2))
            return 0
        if args.command == "diagnostics":
            print(json.dumps(diagnostics.summarize(diagnostics.rows_from_database(db)), indent=2))
            return 0
        if args.command == "metrics":
            print(json.dumps(inventory.metrics(db), default=str, indent=2))
            return 0
        if args.command in ("inventory", "replenish"):
            languages = [args.language or "en"]
            default_blueprints = BLUEPRINTS if args.command == "inventory" else (DEFAULT_BLUEPRINT,)
            blueprints = [args.blueprint] if args.blueprint else list(default_blueprints)
            if args.command == "inventory":
                print(
                    json.dumps(
                        [
                            row
                            for lang in languages
                            for row in inventory.inventory(
                                db, lang, blueprints, args.per_band
                            )
                        ],
                        indent=2,
                    )
                )
                return 0
            failed = False
            for row in inventory.replenish(
                db,
                languages,
                blueprints,
                args.per_band,
                args.limit,
                waiting_only=args.waiting_only,
            ):
                print(json.dumps(row), flush=True)
                failed |= "module_id" in row and not row["module_id"]
            return int(failed)
        if args.command == "trace":
            rows = db.execute(
                """SELECT id, status, provenance FROM reading_modules
                   WHERE provenance->>'trace_id'=%s
                   ORDER BY (provenance->>'retry_count')::int""",
                (str(args.trace_id),),
            ).fetchall()
            print(json.dumps(rows, indent=2, default=str))
            return 0 if rows else 1
        if args.command == "generate":
            try:
                result = generate(db, args.language, args.blueprint, ConfiguredContent())
            except ReadingError as exc:
                parser.exit(1, f"Skill could not be loaded ({exc})\n")
            print(json.dumps(asdict(result)))
            return 0 if result.module_id else 1
        updated = db.execute(
            """UPDATE reading_modules SET status='retired',
               invalidated_at=CASE WHEN %s THEN COALESCE(invalidated_at,now())
                                   ELSE invalidated_at END
               WHERE id=%s AND status IN ('accepted','retired')""",
            (args.invalidate, args.module_id),
        )
        return 0 if updated.rowcount else 1


if __name__ == "__main__":
    raise SystemExit(main())
