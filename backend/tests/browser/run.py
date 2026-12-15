"""Run from backend. Requires a built frontend, Node, Puppeteer and Chromium."""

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
from app.auth import service as auth
from app.config import Settings, get_settings
from app.migrate import migrate
from app.profiles import service as profiles
from app.profiles.schemas import ProfileCreate

ROOT = Path(__file__).resolve().parents[3]


def server():
    Settings.model_config["env_file"] = None
    from app.main import app

    original = provider.request
    fail_once = True

    def request(op, ctx):
        nonlocal fail_once
        if op == "evaluate" and fail_once:
            fail_once = False
            raise provider.ProviderError("timeout")
        return original(op, ctx)

    mailbox = Path(os.environ["BROWSER_MAILBOX"])

    def deliver(email, token):
        if email == "journey@example.org":
            draft = mailbox.with_suffix(".tmp")
            draft.write_text(token, encoding="utf-8")
            draft.replace(mailbox)

    with (
        patch.object(provider, "request", request),
        patch.object(auth, "send_verification", deliver),
    ):
        uvicorn.run(
            app,
            host="127.0.0.1",
            port=int(os.getenv("BROWSER_API_PORT", "8000")),
            access_log=False,
            log_level="warning",
        )


def seed_reading(db):
    sys.path.insert(0, str(ROOT / "backend" / "tests"))
    from reading_fixtures import stock

    from app.assessment.reading import bank
    from app.assessment.reading.skill import select_allocations

    def choose(blueprint, **_):
        allocation = select_allocations(blueprint)
        if blueprint.id == "screening":
            allocation[1].families = [
                "MATCHING_HEADINGS",
                "TRUE_FALSE_NOT_GIVEN",
                "SHORT_ANSWER",
                "MULTIPLE_CHOICE",
            ]
            allocation[0].families = [
                "MULTIPLE_CHOICE",
                "TRUE_FALSE_NOT_GIVEN",
                "SHORT_ANSWER",
                "REFERENCE_IDENTIFICATION",
            ]
        return allocation

    with patch.object(bank, "select_allocations", choose):
        stock(db, "fr", "screening", 71)
    for seed in (30, 42, 91):
        stock(db, "fr", "A1", seed)


def main():
    with tempfile.TemporaryDirectory(prefix="lingo-browser-") as workdir:
        run(Path(workdir))


def run(workdir):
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
        "AUDIO_PROVIDER": "fixture",
        "READING_DIAGNOSTIC_V2_ENABLED": "true"
        if os.getenv("BROWSER_READING_V2") == "1"
        else "false",
        "APP_ENVIRONMENT": "test",
        "BROWSER_PASSWORD": secrets.token_urlsafe(24),
        "BROWSER_MAILBOX": str(workdir / "mailbox"),
        "BROWSER_ASSETS": str(captures),
        "AUDIO_DIRECTORY": str(workdir / "audio"),
    }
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
                for language, support in [("fr", "en"), ("en", "fr")]:
                    profiles.create_profile(
                        db,
                        owner,
                        ProfileCreate(learning_language=language, support_language=support),
                    )
                if os.getenv("BROWSER_READING_V2") == "1":
                    seed_reading(db)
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
            scripts = os.getenv(
                "BROWSER_WORKFLOWS",
                "reading.cjs"
                if os.getenv("BROWSER_READING_V2") == "1"
                else "workflow.cjs,three_skill.cjs",
            )
            for script in scripts.split(","):
                subprocess.run(["node", str(Path(__file__).with_name(script))], env=env, check=True)
        finally:
            for p in processes:
                p.terminate()
            for p in processes:
                p.wait(timeout=10)
            admin.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(sql.Identifier(schema)))


if __name__ == "__main__":
    if sys.argv[1:] == ["serve"] and get_settings().app_environment == "test":
        server()
    else:
        main()
