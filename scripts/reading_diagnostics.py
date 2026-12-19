#!/usr/bin/env python3
"""End-to-end reading diagnostics through a running Compose backend.

Connects to the backend started by ``docker compose`` without any manual
configuration, registers and verifies a learner, signs in, creates a profile,
starts a reading attempt and runs reading diagnostics so the readable
per-attempt artifacts are written. Prints the trace id so the artifacts can be
inspected with ``scripts/diagnostics.py --attempts``.

Defaults point at Compose's published ports (API 8000, Mailpit 8025, DB 6432)
and can be overridden with command-line options or environment variables.
"""

import argparse
import json
import os
import re
import sys
import time
import uuid
from pathlib import Path

import httpx
import psycopg
from psycopg import sql
from psycopg.conninfo import make_conninfo
from psycopg.rows import dict_row

DEFAULT_API_URL = "http://127.0.0.1:8000"
DEFAULT_MAILPIT_URL = "http://127.0.0.1:8025"
DEFAULT_DB_URL = "postgresql://language:language_dev_only@127.0.0.1:6432/language"
DEFAULT_ORIGIN = "http://localhost:3000"
TOKEN_RE = re.compile(r"token=([A-Za-z0-9_-]{6,})")
WAIT_FOR = 60
BACKEND = Path(__file__).resolve().parents[1] / "backend"
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))
# Keep host-run artifacts with the backend logs documented in the guide.
os.environ.setdefault("DIAGNOSTIC_LLM_LOG_DIR", str(BACKEND / "logs" / "diagnostics"))


def env(name, default):
    return os.environ.get(name) or default


def wait_for_url(url, client, label, timeout=WAIT_FOR):
    deadline = time.monotonic() + timeout
    last = None
    while time.monotonic() < deadline:
        try:
            response = client.get(url, timeout=3)
            if response.status_code < 500:
                return
        except Exception as exc:  # service not up yet
            last = exc
        time.sleep(1)
    raise SystemExit(f"{label} at {url} did not become ready: {last}")


def wait_for_db(db_url, timeout=WAIT_FOR):
    deadline = time.monotonic() + timeout
    last = None
    while time.monotonic() < deadline:
        try:
            with psycopg.connect(db_url, autocommit=True, connect_timeout=3) as db:
                db.execute("SELECT 1")
            return
        except Exception as exc:
            last = exc
        time.sleep(1)
    raise SystemExit(f"Database at {db_url} did not become ready: {last}")


def extract_token(mailpit_url, origin, email, timeout=WAIT_FOR):
    """Poll Mailpit for the verification email and extract the token."""
    client = httpx.Client(base_url=mailpit_url, timeout=10, headers={"Origin": origin})
    deadline = time.monotonic() + timeout
    last = None
    while time.monotonic() < deadline:
        try:
            response = client.get("/api/v1/messages", params={"kind": "to", "query": email}, timeout=5)
            messages = response.json().get("messages", [])
            for message in messages:
                match = TOKEN_RE.search(message.get("Snippet") or "")
                if not match and message.get("ID"):
                    detail = client.get(f"/api/v1/message/{message['ID']}", timeout=5).json()
                    body = detail.get("Text") or detail.get("HTML") or ""
                    match = TOKEN_RE.search(body)
                if match:
                    return match.group(1)
        except Exception as exc:
            last = exc
        time.sleep(1)
    raise SystemExit(f"Could not find a verification email for {email}: {last}")


def sign_in(client, api, mailpit, language, origin):
    """Register, verify via Mailpit, log in and return an authenticated client."""
    email = f"reading-diag-{uuid.uuid4().hex}@example.com"
    password = "ReadingDiagnostics!2026"

    response = client.post(f"{api}/api/auth/register", json={"email": email, "password": password})
    if response.status_code not in (200, 201):
        raise SystemExit(f"Register failed ({response.status_code}): {response.text}")

    token = extract_token(mailpit, origin, email)

    response = client.post(f"{api}/api/auth/verify", json={"token": token})
    if response.status_code not in (200, 201):
        raise SystemExit(f"Verify failed ({response.status_code}): {response.text}")

    response = client.post(f"{api}/api/auth/login", json={"email": email, "password": password})
    if response.status_code not in (200, 201):
        raise SystemExit(f"Login failed ({response.status_code}): {response.text}")

    session = httpx.Client(base_url=api, cookies=client.cookies, timeout=30, headers={"Origin": origin})
    me = session.get("/api/auth/me")
    if me.status_code != 200:
        raise SystemExit(f"Authenticated session check failed ({me.status_code}): {me.text}")
    account = me.json()
    print(f"signed in as {email} (account {account.get('id')})")
    return session, email


def create_profile(session, language):
    response = session.post(
        "/api/profiles",
        json={"learning_language": language, "support_language": "fr" if language == "en" else "en"},
    )
    if response.status_code not in (200, 201):
        raise SystemExit(f"Create profile failed ({response.status_code}): {response.text}")
    profile = response.json()
    profile_id = profile["id"]

    response = session.patch("/api/me/active-profile", json={"profile_id": profile_id})
    if response.status_code not in (200, 201):
        raise SystemExit(f"Select active profile failed ({response.status_code}): {response.text}")
    print(f"profile {profile_id} ({language}) active")
    return profile_id


def start_attempt(session, profile_id):
    response = session.post(
        f"/api/profiles/{profile_id}/attempts",
        json={"skill": "reading", "request_id": str(uuid.uuid4())},
    )
    if response.status_code not in (200, 201):
        raise SystemExit(f"Start attempt failed ({response.status_code}): {response.text}")
    attempt = response.json()
    attempt_id = attempt["id"]
    print(f"attempt {attempt_id} started")
    return attempt_id


def assign_and_begin_reading(session, attempt_id):
    """Assign stage 1 and begin it, which runs the reading generation pipeline."""
    response = session.post(f"/api/attempts/{attempt_id}/reading/stage", json={"stage": 1})
    if response.status_code not in (200, 201):
        raise SystemExit(f"Assign reading stage failed ({response.status_code}): {response.text}")
    reading = response.json().get("reading") or {}
    delivery_id = reading.get("delivery_id")
    if not delivery_id:
        raise SystemExit(f"No delivery returned for stage 1: {response.text}")
    print(f"stage 1 assigned (delivery {delivery_id})")

    response = session.post(
        f"/api/attempts/{attempt_id}/reading/stages/1/start",
        json={"delivery_id": delivery_id, "confirmed": True},
    )
    if response.status_code not in (200, 201):
        raise SystemExit(f"Begin reading stage failed ({response.status_code}): {response.text}")
    print("stage 1 begun")


def run_generation(db_url, language, blueprint="screening"):
    """Run bank.generate() in an isolated disposable schema so diagnostic
    logs are written deterministically, then clean up the schema."""
    from app.assessment.reading import bank
    from app.assessment.reading.text import ReadingError
    from app.config import get_settings
    from app.migrate import migrate

    get_settings.cache_clear()
    schema = "reading_diag_" + uuid.uuid4().hex
    with psycopg.connect(db_url, autocommit=True) as admin:
        admin.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(schema)))
        try:
            url = make_conninfo(db_url, options="-c search_path=" + schema)
            migrate(url)
            with psycopg.connect(url, autocommit=True, row_factory=dict_row) as db:
                result = bank.generate(db, language, blueprint, bank.ConfiguredContent())
            return result
        except ReadingError as exc:
            raise SystemExit(f"Reading skill could not be loaded: {exc}") from None
        finally:
            admin.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(sql.Identifier(schema)))


def discover_trace(api, session):
    """Best-effort: ask the API container to list the latest diagnostic attempt."""
    try:
        import subprocess

        code = (
            "import json,glob,os\n"
            "root='/srv/logs/diagnostics/reading/attempts'\n"
            "rows=[]\n"
            "for d in glob.glob(root+'/*'):\n"
            "    p=os.path.join(d,'summary.json')\n"
            "    if os.path.exists(p):\n"
            "        try: rows.append(json.load(open(p)))\n"
            "        except Exception: pass\n"
            "rows.sort(key=lambda r:r.get('finished_at') or r.get('started_at') or '')\n"
            "print(json.dumps(rows[-5:]))\n"
        )
        output = subprocess.check_output(
            ["docker", "compose", "exec", "-T", "api", "python", "-c", code],
            cwd=Path(__file__).resolve().parents[1],
            text=True,
            timeout=30,
        )
        return json.loads(output)
    except Exception:
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--api-url", default=env("API_BASE_URL", DEFAULT_API_URL))
    parser.add_argument("--mailpit-url", default=env("MAILPIT_BASE_URL", DEFAULT_MAILPIT_URL))
    parser.add_argument("--database-url", default=env("PROFILE_TEST_DATABASE_URL", DEFAULT_DB_URL))
    parser.add_argument(
        "--origin",
        default=env("FRONTEND_ORIGIN", DEFAULT_ORIGIN),
        help="Origin header the backend expects (default: http://localhost:3000)",
    )
    parser.add_argument("--language", choices=("en", "fr"), default="en")
    parser.add_argument(
        "--blueprint",
        choices=("screening", "A1", "A2", "B1", "B2", "C1", "C2"),
        default="screening",
    )
    parser.add_argument(
        "--skip-generation",
        action="store_true",
        help="Only sign in and start an attempt; do not run bank.generate()",
    )
    args = parser.parse_args()

    client = httpx.Client(timeout=10, headers={"Origin": args.origin})
    wait_for_url(f"{args.api_url}/health", client, "API")
    wait_for_url(f"{args.mailpit_url}/api/v1/messages", client, "Mailpit")
    wait_for_db(args.database_url)

    session, email = sign_in(client, args.api_url, args.mailpit_url, args.language, args.origin)
    profile_id = create_profile(session, args.language)
    attempt_id = start_attempt(session, profile_id)

    if not args.skip_generation:
        result = run_generation(args.database_url, args.language, args.blueprint)
        assign_and_begin_reading(session, attempt_id)
        print(f"trace_id: {result.trace_id}")
        print(f"module_id: {result.module_id}")
        print(f"accepted: {bool(result.module_id)}")
        if not result.module_id:
            print(f"reasons: {', '.join(result.reasons) or 'unknown'}", file=sys.stderr)
            return 1
    else:
        print(f"attempt {attempt_id} ready; generation skipped")

    traces = discover_trace(args.api_url, session)
    if traces:
        print("latest diagnostic attempts:")
        for row in traces:
            print(" ", row.get("trace_id"), row.get("status"), f"calls={row.get('totals',{}).get('api_calls',0)}")

    print("Inspect artifacts: python scripts/diagnostics.py --attempts")
    print("Inspect a trace:   python scripts/diagnostics.py --attempts --trace <TRACE_ID>")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
