import os
from uuid import uuid4

import psycopg
import pytest
from fastapi.testclient import TestClient
from psycopg import sql
from psycopg.conninfo import make_conninfo
from psycopg.rows import dict_row

from app.assessment.writing.text_ai.configuration import Overrides
from app.auth.router import _attempts
from app.config import Settings, get_settings
from app.db import get_pool
from app.migrate import migrate

ORIGIN = {"Origin": "http://localhost:3000"}
PASSWORD = "sample-project-passphrase"


@pytest.fixture(autouse=True)
def isolate_dotenv(monkeypatch):
    # Never inherit a developer's live endpoints or credentials in offline tests.
    for model in (Settings, Overrides):
        monkeypatch.setitem(model.model_config, "env_file", None)
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


@pytest.fixture
def database():
    base = os.getenv("PROFILE_TEST_DATABASE_URL")
    if not base:
        pytest.skip("PROFILE_TEST_DATABASE_URL required for isolated PostgreSQL schemas")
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
    monkeypatch.setenv("AI_DEFAULT_PROVIDER", "fixture")
    get_settings.cache_clear()
    signin(client, mail)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        yield client, db
