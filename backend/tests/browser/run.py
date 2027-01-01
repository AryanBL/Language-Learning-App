"""Run from backend. Requires a built frontend, Node, Puppeteer and Chromium."""

import json
import os
import secrets
import subprocess
import sys
import tempfile
import time
from contextlib import nullcontext
from pathlib import Path
from unittest.mock import patch
from uuid import uuid4

import httpx
import psycopg
import uvicorn
from psycopg import sql
from psycopg.conninfo import make_conninfo
from psycopg.rows import dict_row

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
    mailbox = Path(os.environ["BROWSER_MAILBOX"])
    writing_v3_fixture = nullcontext()
    if os.getenv("WRITING_DIAGNOSTIC_V3_ENABLED") == "true":
        from app.assessment.text_ai import transport
        from tests.test_writing_v3 import Wire

        wire = Wire(level="C2" if os.getenv("BROWSER_COMBINED") == "1" else "B2")
        for release_task in wire.release.values():
            release_task.set()
        writing_v3_fixture = patch.object(transport, "_exchange", wire.exchange)

    def deliver(email, token):
        if email == "journey@example.org":
            draft = mailbox.with_suffix(".tmp")
            draft.write_text(token, encoding="utf-8")
            draft.replace(mailbox)

    with (
        patch.object(auth, "send_verification", deliver),
        patch.object(diagnostics, "snapshot_for_start", reading_snapshot),
        patch.object(service, "snapshot_for_start", reading_snapshot),
        writing_v3_fixture,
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
    journeys = [configured] if configured else ["three_skill.cjs", "writing_v3.cjs"]
    for scripts in journeys:
        with tempfile.TemporaryDirectory(prefix="lingo-browser-") as workdir:
            run(Path(workdir), scripts)


def run(workdir, scripts):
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
        "INTERNAL_API_URL": f"http://127.0.0.1:{api_port}",
        "DATABASE_URL": url,
        "AI_PROVIDER": "fixture",
        "AI_DEFAULT_PROVIDER": "fixture",
        # Local live routes can set thinking toggles unsupported by fixtures.
        # Empty strings fall through to .env; whitespace resolves to None.
        "READING_GENERATION_THINKING": " ",
        "READING_REVIEW_THINKING": " ",
        "READING_REFINEMENT_THINKING": " ",
        "READING_GENERATION_REASONING_EFFORT": " ",
        "READING_REVIEW_REASONING_EFFORT": " ",
        "READING_REFINEMENT_REASONING_EFFORT": " ",
        "READING_REVIEW_TEMPERATURE": " ",
        "READING_PROVIDER": "fixture",
        "READING_MODEL": "synthetic-v1",
        "READING_REVIEW_PROVIDER": "fixture",
        "READING_REVIEW_MODEL": "synthetic-v1",
        "READING_INDEPENDENT_REVIEW_ENABLED": "true",
        "AUDIO_PROVIDER": "fixture",
        "READING_TIMED_SKILL": "2.6.0",
        "BROWSER_READING_PAIR": "1" if "reading_weighted.cjs" in scripts.split(",") else "0",
        "RUN_LIVE_AI_TESTS": "0",
        "AI_LOG_REQUEST_METADATA": "false",
        "APP_ENVIRONMENT": "test",
        "COMMUNICATION_TRACE": "false",
        "WRITING_DIAGNOSTIC_V3_ENABLED": "true",
        "BROWSER_COMBINED": "1" if "three_skill.cjs" in scripts.split(",") else "0",
        "WRITING_PROVIDER": "custom",
        "WRITING_MODEL": "primary",
        "WRITING_REVIEW_PROVIDER": "custom",
        "WRITING_REVIEW_MODEL": "reviewer",
        "WRITING_INDEPENDENT_REVIEW_ENABLED": "true",
        "CUSTOM_BASE_URL": "https://unused.invalid",
        "BROWSER_PASSWORD": secrets.token_urlsafe(24),
        "BROWSER_MAILBOX": str(workdir / "mailbox"),
        "BROWSER_ASSETS": str(captures),
        "AUDIO_DIRECTORY": str(workdir / "audio"),
        "READING_ATTEMPT_LOG_DIRECTORY": str(workdir / "reading-attempts"),
        "WRITING_V3_ATTEMPT_LOG_DIRECTORY": str(workdir / "writing-v3-attempts"),
    }
    if os.getenv("BROWSER_COMMUNICATION_TRACE") == "1":
        env["COMMUNICATION_TRACE"] = "true"
        env["BROWSER_COMMUNICATION_TRACE_FILE"] = str(workdir / "communication" / "traffic.jsonl")
    with psycopg.connect(test_url, autocommit=True) as admin:
        admin.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(schema)))
        processes = []
        try:
            migrate(url)
            with psycopg.connect(url, autocommit=True, row_factory=dict_row) as db:
                with patch.object(auth, "send_verification") as mailbox:
                    auth.register(db, "browser@example.org", env["BROWSER_PASSWORD"])
                auth.verify(db, mailbox.call_args.args[1])
                owner = db.execute("SELECT id FROM accounts").fetchone()["id"]
                profiles.create_profile(
                    db,
                    owner,
                    ProfileCreate(learning_language="en", support_language="en"),
                )
                reading_journeys = {"reading_weighted.cjs", "three_skill.cjs"}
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
    Settings.model_config["env_file"] = None
    get_settings.cache_clear()
    if sys.argv[1:] == ["serve"] and get_settings().app_environment == "test":
        server()
    else:
        main()
