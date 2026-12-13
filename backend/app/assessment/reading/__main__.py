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

from app.assessment.contracts import BANDS
from app.assessment.reading.bank import ConfiguredContent, generate
from app.assessment.reading.text import ReadingError
from app.assessment.text_ai.capabilities import CUSTOM_PROFILES, MODELS, PROVIDER_NAMES
from app.assessment.text_ai.configuration import (
    OPERATIONS,
    ProviderError,
    credential_status,
    model_capability,
    reading_providers,
    redact_model,
    resolve_reading,
)
from app.config import get_settings


def inspect_operations(settings):
    output = {}
    valid = True
    for operation, label in OPERATIONS.items():
        try:
            config = resolve_reading(settings, operation, require_credentials=False)
            output[label] = {
                **config.metadata(),
                "credential_present": bool(config.credential),
                "credential_required": config.credential_required,
            }
            if config.credential_required and not config.credential:
                output[label].update(error="configuration", parameter="credential")
                valid = False
        except ProviderError as exc:
            status = credential_status(
                settings,
                exc.metadata["provider"],
                getattr(settings, f"reading_{label}_credential_alias"),
                exc.metadata.get("requested_model") or "",
            )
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
    stock = commands.add_parser("generate", help="Generate and independently review one module")
    stock.add_argument("language", choices=("en", "fr"))
    stock.add_argument("blueprint", choices=("screening", *BANDS))
    retire = commands.add_parser("retire")
    retire.add_argument("module_id", type=UUID)
    retire.add_argument("--invalidate", action="store_true", help="Replace in unfinished attempts")
    commands.add_parser("providers", help="List supported text providers")
    caps = commands.add_parser("capabilities", help="Inspect model profiles without calling an API")
    caps.add_argument("provider", choices=PROVIDER_NAMES)
    caps.add_argument("model", nargs="?")
    commands.add_parser("validate", help="Display and validate effective reading settings")
    trace = commands.add_parser("trace", help="Display private operation provenance for a trace")
    trace.add_argument("trace_id", type=UUID)
    args = parser.parse_args()
    if args.command == "providers":
        print(json.dumps(PROVIDER_NAMES, indent=2))
        return 0
    try:
        settings = get_settings()
    except (ValidationError, SettingsError):
        parser.exit(2, "Invalid backend settings. Check the root environment configuration.\n")
    if args.command == "capabilities":
        if args.model is not None:
            if redact_model(settings, args.model) != args.model:
                parser.exit(2, "Invalid model ID.\n")
            try:
                result = asdict(model_capability(settings, args.provider, args.model))
            except ProviderError as exc:
                parser.exit(2, f"{exc.code} ({exc.parameter})\n")
        else:
            result = {key: asdict(value) for key, value in MODELS[args.provider].items()}
            if args.provider == "custom":
                result = {key: asdict(value) for key, value in CUSTOM_PROFILES.items()}
        print(json.dumps(result, indent=2))
        return 0
    if args.command in ("validate", "generate"):
        effective, valid = inspect_operations(settings)
        if args.command == "validate" or not valid:
            print(json.dumps(effective, indent=2))
            return 0 if valid else 2
        if reading_providers(settings) != {"fixture"} and os.getenv("RUN_LIVE_AI_TESTS") != "1":
            parser.error("Live generation requires explicit opt-in via RUN_LIVE_AI_TESTS=1")
        logging.basicConfig(level=logging.INFO)
        logging.getLogger("httpx").setLevel(logging.WARNING)
    with psycopg.connect(settings.dsn, autocommit=True, row_factory=dict_row) as db:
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
