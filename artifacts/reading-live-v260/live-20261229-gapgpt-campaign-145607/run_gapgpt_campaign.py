#!/usr/bin/env python3
"""Launch the production Reading v2.6.0 --live --campaign diagnostic using GapGPT.

Only process environment variables are adjusted. No repository or application
source file is modified. Credentials are loaded from root key.txt into memory.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

ROOT = Path("/mnt/f/Software Engineering/Project/Language-Learning-App")
CAMPAIGN_DIR = ROOT / "artifacts/reading-live-v260/live-20261229-gapgpt-campaign-145607"
DSN = "postgresql://language:language_dev_only@127.0.0.1:65432/language"
PROVIDER = "gapgpt"


def dotenv_values(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, value = stripped.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def gapgpt_config() -> dict[str, str]:
    for line in (ROOT / "key.txt").read_text(encoding="utf-8").splitlines():
        parts = line.strip().split()
        if len(parts) >= 4 and parts[1].lower() == "gapgpt":
            return {"key": parts[0], "base_url": parts[2], "model": parts[3]}
    raise RuntimeError("GapGPT credential, base URL and model not found in key.txt")


def prepare() -> dict[str, str]:
    cfg = gapgpt_config()
    env_file = dotenv_values(ROOT / ".env")
    providers = json.loads(env_file.get("AI_CUSTOM_PROVIDERS") or "{}")
    credentials = json.loads(env_file.get("AI_CREDENTIALS") or "{}")
    pricing = json.loads(env_file.get("AI_PRICING") or "{}")
    providers[PROVIDER] = {
        "base_url": cfg["base_url"],
        "model": cfg["model"],
        "adapter": "deepseek",
    }
    credentials[PROVIDER] = {
        alias: cfg["key"]
        for alias in ("generate", "review", "refine", "report", "solver")
    }
    pricing[f"{PROVIDER}:{cfg['model']}"] = {"input": 0.15, "output": 0.60}
    os.environ["AI_CUSTOM_PROVIDERS"] = json.dumps(providers, separators=(",", ":"))
    os.environ["AI_CREDENTIALS"] = json.dumps(credentials, separators=(",", ":"))
    os.environ["AI_PRICING"] = json.dumps(pricing, separators=(",", ":"))

    for stage, alias in (
        ("GENERATION", "generate"),
        ("REVIEW", "review"),
        ("REFINEMENT", "refine"),
        ("REPORT", "report"),
        ("SOLVER", "solver"),
    ):
        os.environ[f"READING_{stage}_PROVIDER"] = PROVIDER
        os.environ[f"READING_{stage}_MODEL"] = cfg["model"]
        os.environ[f"READING_{stage}_OUTPUT_MODE"] = "json_object"
        os.environ[f"READING_{stage}_THINKING"] = "false"
        os.environ[f"READING_{stage}_REASONING_EFFORT"] = " "
        os.environ[f"READING_{stage}_THINKING_BUDGET"] = " "
        os.environ[f"READING_{stage}_CREDENTIAL_ALIAS"] = alias

    for key in (
        "READING_PASSAGE_MODEL",
        "READING_PASSAGE_REPAIR_MODEL",
        "READING_QUESTIONS_MODEL",
        "READING_GENERATION_FALLBACK_MODEL",
    ):
        os.environ[key] = " "

    os.environ["READING_TIMED_SKILL"] = "2.6.0"
    # At most two retries per operation: 3 candidate attempts and 2 refinements.
    os.environ["READING_CANDIDATE_ATTEMPTS"] = "3"
    os.environ["READING_QUESTION_REFINEMENTS"] = "2"
    os.environ["READING_ATTEMPT_LOG_DIRECTORY"] = str(CAMPAIGN_DIR / "attempts")
    os.environ["DIAGNOSTIC_LLM_LOG_DIR"] = str(CAMPAIGN_DIR / "diagnostic-logs")
    os.environ["RUN_LIVE_AI_TESTS"] = "1"
    return cfg


def main() -> int:
    sys.path.insert(0, str(ROOT / "backend"))
    cfg = prepare()
    from app.assessment.reading.__main__ import inspect_operations
    from app.config import get_settings

    settings = get_settings()
    routes, valid = inspect_operations(settings)
    if not valid:
        print("Invalid route configuration", file=sys.stderr)
        print(json.dumps(routes, indent=2), file=sys.stderr)
        return 2
    if any(
        route.get("provider") != PROVIDER or route.get("requested_model") != cfg["model"]
        for route in routes.values()
    ):
        print("Route mismatch", file=sys.stderr)
        print(json.dumps(routes, indent=2), file=sys.stderr)
        return 2
    print("Route preflight OK:", PROVIDER, cfg["model"], cfg["base_url"], flush=True)
    print(
        "Budgets:",
        {
            "candidate_attempts": settings.reading_candidate_attempts,
            "passage_attempts": settings.reading_passage_attempts,
            "question_attempts": settings.reading_question_attempts,
            "length_repairs": settings.reading_length_repairs,
            "transport_retries": settings.reading_transport_retries,
            "question_refinements": settings.reading_question_refinements,
            "independent_review_attempts": settings.reading_independent_review_attempts,
            "max_calls_per_module": settings.reading_max_calls_per_module,
            "max_http_attempts": settings.reading_max_http_attempts,
            "module_deadline_seconds": settings.reading_module_deadline_seconds,
            "concurrency": settings.reading_generation_concurrency,
        },
        flush=True,
    )
    from app.assessment.reading import diagnostic

    sys.argv = [
        "python -m app.assessment.reading.diagnostic",
        "--live",
        "--campaign",
        "--artifacts",
        str(CAMPAIGN_DIR),
        "--database",
        DSN,
    ]
    code = diagnostic.main()
    return 0 if code is None else code


if __name__ == "__main__":
    raise SystemExit(main())
