"""Run from backend. Requires a built frontend, Node, Puppeteer and Chromium."""

import json
import os
import secrets
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from unittest.mock import patch
from uuid import uuid4

import httpx
import psycopg
import uvicorn
from psycopg import sql
from psycopg.conninfo import make_conninfo
from psycopg.rows import dict_row

from app.assessment import provider
from app.assessment.writing import evaluation as writing_evaluation
from app.assessment.writing import fixtures as writing_fixtures
from app.assessment.writing.skill import AI_OPERATIONS
from app.assessment.writing.skill import bundle as writing_bundle
from app.assessment.writing.text_ai.configuration import Overrides
from app.auth import service as auth
from app.config import Settings, get_settings
from app.migrate import migrate
from app.profiles import service as profiles
from app.profiles.schemas import ProfileCreate

ROOT = Path(__file__).resolve().parents[3]


def server():
    from app.assessment import diagnostics, service
    from app.assessment.reading import configuration, inventory
    from app.main import app

    def reading_snapshot(rubric, language):
        # Keep the two-passage compatibility journey explicit as new attempts
        # now use the single-passage snapshot by default.
        if os.getenv("BROWSER_READING_PAIR") == "1" and rubric == configuration.RUBRIC:
            return inventory._snapshot(language)
        return configuration.snapshot_for_start(rubric, language)

    trace_file = os.getenv("BROWSER_COMMUNICATION_TRACE_FILE")
    if trace_file:
        from app import communication_trace

        communication_trace.TRACE_FILE = Path(trace_file)
    original = provider.request
    fail_once = True

    def request(op, ctx):
        nonlocal fail_once
        if op == "evaluate" and fail_once:
            fail_once = False
            raise provider.ProviderError("timeout")
        return original(op, ctx)

    original_writing = writing_evaluation.evaluate
    release = os.getenv("BROWSER_WRITING_RELEASE")

    def writing_evaluate(*args):
        if release and not Path(release).with_suffix(".used").exists():
            for _ in range(400):
                if Path(release).exists():
                    Path(release).with_suffix(".used").touch()
                    break
                time.sleep(0.05)
            raise provider.ProviderError("timeout")
        return original_writing(*args)

    mailbox = Path(os.environ["BROWSER_MAILBOX"])

    def deliver(email, token):
        if email == "journey@example.org":
            draft = mailbox.with_suffix(".tmp")
            draft.write_text(token, encoding="utf-8")
            draft.replace(mailbox)

    with (
        patch.object(provider, "request", request),
        patch.object(writing_evaluation, "evaluate", writing_evaluate),
        patch.object(auth, "send_verification", deliver),
        patch.object(diagnostics, "snapshot_for_start", reading_snapshot),
        patch.object(service, "snapshot_for_start", reading_snapshot),
    ):
        uvicorn.run(
            app,
            host="127.0.0.1",
            port=int(os.getenv("BROWSER_API_PORT", "8000")),
            access_log=False,
            log_level="warning",
        )


def main():
    configured = os.getenv("BROWSER_WORKFLOWS")
    journeys = (
        [(configured, os.getenv("BROWSER_WRITING_V2") == "1")] if configured else
        [("workflow.cjs,three_skill.cjs", False), ("writing_v2.cjs", True)]
    )
    for scripts, writing in journeys:
        with tempfile.TemporaryDirectory(prefix="lingo-browser-") as workdir:
            run(Path(workdir), scripts, writing)


def run(workdir, scripts, writing):
    schema = "browser_test_" + uuid4().hex
    test_url = os.environ["PROFILE_TEST_DATABASE_URL"]
    url = make_conninfo(test_url, options="-c search_path=" + schema)
    api_port = os.getenv("BROWSER_API_PORT", "8000")
    frontend_port = os.getenv("BROWSER_FRONTEND_PORT", "3000")
    origin = f"http://localhost:{frontend_port}"
    captures = Path(os.getenv("BROWSER_ASSETS", str(workdir / "screenshots"))).resolve()
    captures.mkdir(parents=True, exist_ok=True)
    env = {
        **os.environ,
        "BROWSER_ORIGIN": origin,
        "FRONTEND_ORIGIN": origin,
        "NEXT_PUBLIC_API_URL": f"http://localhost:{api_port}",
        "DATABASE_URL": url,
        "AI_PROVIDER": "fixture",
        "AI_DEFAULT_PROVIDER": "fixture",
        # A developer's live model settings in .env must not leak into fixtures.
        **{
            f"READING_{operation}_{field}": value
            for operation in ("GENERATION", "REVIEW", "REFINEMENT")
            for field, value in (
                ("PROVIDER", "fixture"), ("MODEL", "synthetic-v1"), ("OUTPUT_MODE", " ")
            )
        },
        # Local live routes can set thinking toggles unsupported by fixtures.
        # Empty strings fall through to .env; whitespace resolves to None.
        "READING_GENERATION_THINKING": " ",
        "READING_REVIEW_THINKING": " ",
        "READING_REFINEMENT_THINKING": " ",
        "READING_GENERATION_REASONING_EFFORT": " ",
        "READING_REVIEW_REASONING_EFFORT": " ",
        "READING_REFINEMENT_REASONING_EFFORT": " ",
        "READING_REVIEW_TEMPERATURE": " ",
        "AUDIO_PROVIDER": "fixture",
        "READING_TIMED_SKILL": "2.6.0",
        "BROWSER_READING_PAIR": "1" if "reading_weighted.cjs" in scripts.split(",") else "0",
        "RUN_LIVE_AI_TESTS": "0",
        "APP_ENVIRONMENT": "test",
        "COMMUNICATION_TRACE": "false",
        "WRITING_DIAGNOSTIC_V2_ENABLED": "true" if writing else "false",
        "BROWSER_PASSWORD": secrets.token_urlsafe(24),
        "BROWSER_EXPECT_TIMEOUT": "1",
        "BROWSER_MAILBOX": str(workdir / "mailbox"),
        "BROWSER_ASSETS": str(captures),
        "AUDIO_DIRECTORY": str(workdir / "audio"),
        "READING_ATTEMPT_LOG_DIRECTORY": str(workdir / "reading-attempts"),
    }
    if os.getenv("BROWSER_COMMUNICATION_TRACE") == "1":
        env["COMMUNICATION_TRACE"] = "true"
        env["BROWSER_COMMUNICATION_TRACE_FILE"] = str(workdir / "communication" / "traffic.jsonl")
    if writing:
        env["BROWSER_WRITING_RELEASE"] = str(workdir / "writing-release")
    with psycopg.connect(test_url, autocommit=True) as admin:
        admin.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(schema)))
        processes = []
        try:
            migrate(url)
            with psycopg.connect(url, autocommit=True, row_factory=dict_row) as db:
                if writing:
                    skill = writing_bundle()
                    config = skill.snapshot(
                        "fixture", dict.fromkeys(AI_OPERATIONS, "writing-fixture-1")
                    )
                    writing_fixtures.seed(db, skill, config)
                with patch.object(auth, "send_verification") as mailbox:
                    auth.register(db, "browser@example.org", env["BROWSER_PASSWORD"])
                auth.verify(db, mailbox.call_args.args[1])
                owner = db.execute("SELECT id FROM accounts").fetchone()["id"]
                profiles.create_profile(
                    db,
                    owner,
                    ProfileCreate(learning_language="en", support_language="en"),
                )
                reading_journeys = {"reading_weighted.cjs", "three_skill.cjs", "writing_v2.cjs"}
                if reading_journeys.intersection(scripts.split(",")):
                    from app.assessment.reading import bank, policy_v6, supply_plan

                    answers = {}
                    with patch.dict(os.environ, env):
                        get_settings.cache_clear()
                        jobs = supply_plan.pair_jobs("en", [], "browser-v2.6.0")
                        blueprints = (
                            ("B2", policy_v6.DEFAULT_BLUEPRINT)
                            if "reading_weighted.cjs" in scripts.split(",")
                            else (policy_v6.DEFAULT_BLUEPRINT,)
                        )
                        for position, band in enumerate(blueprints, 1):
                            result = bank.generate(db, "en", band, bank.ConfiguredContent(),
                                                   **jobs[band])
                            assert result.module_id, result.reasons
                            module = db.execute(
                                "SELECT frozen_keys FROM reading_modules WHERE id=%s",
                                (result.module_id,),
                            ).fetchone()
                            for key in module["frozen_keys"]:
                                answer = key["answer"]
                                answers[f"{position}_{key['unit_id']}"] = (
                                    answer[0] if isinstance(answer, list) else answer
                                )
                    env["BROWSER_READING_FIXTURE_ANSWERS"] = json.dumps(answers)
                    get_settings.cache_clear()
            processes.append(
                subprocess.Popen(
                    [sys.executable, __file__, "serve"], env=env, start_new_session=True
                )
            )
            frontend = Path(os.getenv("BROWSER_FRONTEND_DIR", str(ROOT / "frontend")))
            processes.append(
                subprocess.Popen(
                    [
                        "node",
                        "node_modules/next/dist/bin/next",
                        "start",
                        "-H",
                        "127.0.0.1",
                        "-p",
                        frontend_port,
                    ],
                    cwd=frontend,
                    env=env,
                    start_new_session=True,
                )
            )
            for endpoint in [f"http://localhost:{api_port}/health/ready", f"{origin}/login"]:
                for _ in range(120):
                    if any(p.poll() is not None for p in processes):
                        raise RuntimeError("Test service failed to start")
                    try:
                        if httpx.get(endpoint, timeout=2).is_success:
                            break
                    except httpx.HTTPError:
                        pass
                    time.sleep(0.25)
                else:
                    raise RuntimeError("Test service unavailable")
            for script in scripts.split(","):
                subprocess.run(["node", str(Path(__file__).with_name(script))], env=env, check=True)
        finally:
            for p in processes:
                p.terminate()
            for p in processes:
                p.wait(timeout=10)
            admin.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(sql.Identifier(schema)))


if __name__ == "__main__":
    for model in (Settings, Overrides):
        model.model_config["env_file"] = None
    get_settings.cache_clear()
    if sys.argv[1:] == ["serve"] and get_settings().app_environment == "test":
        server()
    else:
        main()
