"""Operator tools for pre-generation and retirement."""

import argparse
import json
import os
from dataclasses import asdict
from uuid import UUID

import psycopg
from psycopg.rows import dict_row

from app.assessment.contracts import BANDS
from app.assessment.reading.bank import OpenAIContent, generate
from app.assessment.reading.text import ReadingError
from app.config import get_settings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    stock = commands.add_parser("generate")
    stock.add_argument("language", choices=("en", "fr"))
    stock.add_argument("blueprint", choices=("screening", *BANDS))
    retire = commands.add_parser("retire")
    retire.add_argument("module_id", type=UUID)
    retire.add_argument("--invalidate", action="store_true", help="Replace in unfinished attempts")
    args = parser.parse_args()
    settings = get_settings()
    if args.command == "generate" and (
        os.getenv("RUN_LIVE_AI_TESTS") != "1"
        or not settings.openai_api_key
        or settings.ai_provider != "openai"
    ):
        parser.error("Live generation requires explicit opt-in, OpenAI mode and a configured key")
    with psycopg.connect(settings.dsn, autocommit=True, row_factory=dict_row) as db:
        if args.command == "generate":
            try:
                result = generate(db, args.language, args.blueprint, OpenAIContent())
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
