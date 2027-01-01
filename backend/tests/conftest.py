import os
import socket
from ipaddress import ip_address
from uuid import uuid4

import psycopg
import pytest
from fastapi.testclient import TestClient
from psycopg import sql
from psycopg.conninfo import conninfo_to_dict, make_conninfo
from psycopg.rows import dict_row

from app.auth.router import _attempts
from app.config import Settings, get_settings
from app.db import get_pool
from app.migrate import migrate

ORIGIN = {"Origin": "http://localhost:3000"}
PASSWORD = "sample-project-passphrase"


@pytest.fixture(autouse=True)
def isolate_dotenv(monkeypatch):
    # Never inherit a developer's live endpoints or credentials in offline tests.
    monkeypatch.setitem(Settings.model_config, "env_file", None)
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def _local_host(host):
    if host in {"localhost", None}:
        return True
    try:
        return ip_address(host).is_loopback
    except ValueError:
        return False


@pytest.fixture(autouse=True)
def isolate_reading_attempt_journal(monkeypatch, tmp_path):
    monkeypatch.setenv("READING_ATTEMPT_LOG_DIRECTORY", str(tmp_path / "reading-attempts"))


@pytest.fixture(autouse=True)
def offline_network(monkeypatch, isolate_dotenv):
    if os.environ.get("RUN_LIVE_AI_TESTS") == "1":
        return
    monkeypatch.setenv("RUN_LIVE_AI_TESTS", "0")

    def only_local_connect(original):
        def connect(sock, address):
            if sock.family in (socket.AF_INET, socket.AF_INET6) and not _local_host(address[0]):
                raise AssertionError("Offline test attempted an external connection")
            return original(sock, address)
        return connect

    resolve = socket.getaddrinfo

    def local_lookup(host, *args, **kwargs):
        if not _local_host(host):
            raise AssertionError("Offline test attempted an external DNS lookup")
        return resolve(host, *args, **kwargs)

    monkeypatch.setattr(socket.socket, "connect", only_local_connect(socket.socket.connect))
    monkeypatch.setattr(socket.socket, "connect_ex", only_local_connect(socket.socket.connect_ex))
    monkeypatch.setattr(socket, "getaddrinfo", local_lookup)


@pytest.fixture
def database():
    base = os.getenv("PROFILE_TEST_DATABASE_URL")
    if not base:
        pytest.skip("PROFILE_TEST_DATABASE_URL required for isolated PostgreSQL schemas")
    connection = conninfo_to_dict(base)
    if os.environ.get("RUN_LIVE_AI_TESTS") != "1":
        host = connection.get("host", "")
        address = connection.get("hostaddr")
        if (
            not host or (not host.startswith("/") and not _local_host(host))
            or (address is not None and not _local_host(address)) or "service" in connection
        ):
            pytest.fail("Offline integration requires an explicit local PostgreSQL DSN")
    schema = "sprint_test_" + uuid4().hex
    with psycopg.connect(base, autocommit=True) as db:
        db.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(schema)))
        try:
            yield make_conninfo(base, options="-c search_path=" + schema)
        finally:
            db.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(sql.Identifier(schema)))


@pytest.fixture
def site(database, monkeypatch):
    from app.main import app

    migrate(database)
    monkeypatch.setenv("DATABASE_URL", database)
    get_settings.cache_clear()
    get_pool.cache_clear()
    _attempts.clear()
    messages = []
    monkeypatch.setattr(
        "app.auth.service.send_verification", lambda email, token: messages.append(token)
    )
    with TestClient(app, headers=ORIGIN) as client:
        yield client, messages
    get_settings.cache_clear()


def signin(client, messages, email="learner@example.org"):
    data = {"email": email, "password": PASSWORD}
    assert client.post("/api/auth/register", json=data).status_code == 201
    assert client.post("/api/auth/login", json=data).status_code == 403
    assert client.post("/api/auth/verify", json={"token": messages[-1]}).status_code == 200
    assert client.post("/api/auth/verify", json={"token": messages[-1]}).status_code == 400
    assert client.post("/api/auth/login", json=data).status_code == 200
    return client.get("/api/auth/me").json()["id"]


@pytest.fixture
def configured_reading_site(site, database, monkeypatch):
    client, mail = site
    monkeypatch.setenv("APP_ENVIRONMENT", "test")
    for prefix in ("READING_", "READING_REVIEW_"):
        monkeypatch.setenv(f"{prefix}PROVIDER", "fixture")
        monkeypatch.setenv(f"{prefix}MODEL", "synthetic-v1")
    get_settings.cache_clear()
    signin(client, mail)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        yield client, db

@pytest.fixture
def writing_v3_fixture(monkeypatch, tmp_path):
    from app.assessment.text_ai import transport
    from tests.test_writing_v3 import Wire

    wire = Wire(level="C2")
    for signal in wire.release.values():
        signal.set()
    for name, value in {
        "APP_ENVIRONMENT": "test", "WRITING_DIAGNOSTIC_V3_ENABLED": "true",
        "WRITING_PROVIDER": "custom", "WRITING_MODEL": "primary",
        "WRITING_REVIEW_PROVIDER": "custom", "WRITING_REVIEW_MODEL": "reviewer",
        "CUSTOM_BASE_URL": "https://unused.invalid",
        "WRITING_V3_ATTEMPT_LOG_DIRECTORY": str(tmp_path / "writing-v3"),
    }.items():
        monkeypatch.setenv(name, value)
    real_exchange = transport._exchange

    async def exchange(config, *args, **kwargs):
        if config.model in {"primary", "reviewer"}:
            return await wire.exchange(config, *args, **kwargs)
        return await real_exchange(config, *args, **kwargs)

    monkeypatch.setattr(transport, "_exchange", exchange)
    get_settings.cache_clear()
