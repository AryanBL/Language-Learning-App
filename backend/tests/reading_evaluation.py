"""Opt-in live evaluation. Isolated schemas; one free route request at a time."""

import argparse
import json
import os
from pathlib import Path
from time import monotonic
from uuid import uuid4

import httpx
import psycopg
from psycopg import sql
from psycopg.conninfo import make_conninfo
from psycopg.rows import dict_row

from app.assessment.reading import bank, configuration
from app.assessment.text_ai.configuration import resolve_reading
from app.config import get_settings
from app.migrate import migrate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bands", nargs="+", choices=configuration.BLUEPRINT_IDS)
    parser.add_argument("--language", choices=("en", "fr"), default="en")
    parser.add_argument("--samples", type=int, default=1)
    parser.add_argument("--budget", type=int, default=6)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 2 <= args.budget <= 30 or args.samples < 1:
        parser.error("Use a request budget of 2–30 and positive samples.")
    base = os.environ["PROFILE_TEST_DATABASE_URL"]
    os.umask(0o077)
    args.output.mkdir(parents=True, exist_ok=False)
    os.environ.update(
        READING_DIAGNOSTIC_V3_ENABLED="true",
        DIAGNOSTIC_LLM_LOG="full",
        DIAGNOSTIC_LLM_LOG_DIR=str(args.output.resolve()),
        READING_KILO_FALLBACK="false",
    )
    get_settings.cache_clear()
    settings = get_settings()
    catalogs = {
        "kilo": "https://api.kilo.ai/api/gateway/models",
        "openrouter": "https://openrouter.ai/api/v1/models",
    }
    prices = {}
    for op in ("generate", "review", "refine"):
        config = resolve_reading(settings, op)
        catalog = catalogs.get(config.adapter)
        if not catalog or config.endpoint != catalog.removesuffix("models") + "chat/completions":
            raise SystemExit("Unverified provider endpoint")
        if config.adapter not in prices:
            models = httpx.get(catalogs[config.adapter], timeout=15).raise_for_status()
            prices[config.adapter] = {
                m["id"]: m.get("pricing", {}) for m in models.json()["data"]
            }
        if (
            not config.model.endswith(":free")
            or any(
                prices[config.adapter].get(config.model, {}).get(k) not in ("0", 0)
                for k in ("prompt", "completion")
            )
        ):
            raise SystemExit("Cannot verify free route")
    schema = "reading_eval_" + uuid4().hex
    url = make_conninfo(base, options="-c search_path=" + schema)
    remaining = args.budget
    accepted = 0
    with psycopg.connect(base, autocommit=True) as admin:
        admin.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(schema)))
        try:
            migrate(url)
            with psycopg.connect(url, autocommit=True, row_factory=dict_row) as db:
                for band in args.bands * args.samples:
                    if remaining < 2:
                        break
                    settings.reading_max_http_attempts = min(remaining, 6)
                    start = monotonic()
                    result = bank.generate(db, args.language, band, bank.ConfiguredContent())
                    events = [
                        e
                        for line in (args.output / "reading/calls.jsonl").read_text().splitlines()
                        if (e := json.loads(line))["trace_id"] == result.trace_id
                    ]
                    calls = sum(e["event"] == "request" for e in events)
                    remaining -= calls
                    accepted += int(bool(result.module_id))
                    row = dict(
                        trace=result.trace_id,
                        band=band,
                        language=args.language,
                        seconds=round(monotonic() - start, 2),
                        calls=calls,
                        accepted=bool(result.module_id),
                        reasons=result.reasons,
                        tokens=sum(e.get("usage", {}).get("total_tokens", 0) for e in events),
                    )
                    print(json.dumps(row), flush=True)
                    with (args.output / "results.jsonl").open("a") as out:
                        print(json.dumps(row), file=out)
                    if not calls or any(e.get("http_status") == 429 for e in events):
                        break
        finally:
            admin.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(sql.Identifier(schema)))
    if accepted != len(args.bands) * args.samples:
        raise SystemExit("Incomplete live evaluation; inspect private results.")


if __name__ == "__main__":
    main()
