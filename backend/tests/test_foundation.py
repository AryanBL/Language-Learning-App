from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from uuid import uuid4

import psycopg
import pytest
from conftest import PASSWORD, signin
from psycopg.errors import CheckViolation, ForeignKeyViolation

from app.auth.security import check_password
from app.migrate import FILES, migrate

PLAN = dict(
    purpose="career",
    interests=["technology"],
    daily_minutes=25,
    target_skills=["writing"],
    correction="selective",
)


@pytest.mark.parametrize("support", ["en", "fr"])
def test_workspace(site, database, support):
    client, sent = site
    assert client.get("/api/profiles").status_code == 401
    owner = signin(client, sent)
    ids = []
    for language in ["en", "fr"]:
        payload = dict(learning_language=language, support_language=support, preferences=PLAN)
        res = client.post("/api/profiles", json=payload)
        assert res.status_code == 201, res.text
        ids.append(res.json()["id"])
        assert client.post("/api/profiles", json=payload).status_code == 409
    for invalid in ["fa", "de", "it", "xx"]:
        for field in ("learning_language", "support_language"):
            assert client.post("/api/profiles", json={**payload, field: invalid}).status_code == 422
    assert client.patch("/api/me/active-profile", json={"profile_id": ids[0]}).status_code == 200
    assert client.patch("/api/me/settings", json={"interface_language": "fa"}).status_code == 200
    state = client.get("/api/profiles").json()
    assert state["interface_language"] == "fa" and state["active_profile_id"] == ids[0]
    assert state["profiles"][0]["preferences"] == PLAN
    assert client.post("/api/auth/logout").status_code == 200
    assert client.get("/api/auth/me").status_code == 401
    signin(client, sent, "second@example.org")
    assert client.get("/api/profiles/" + ids[0]).status_code == 404
    assert client.patch("/api/me/active-profile", json={"profile_id": ids[0]}).status_code == 404
    with psycopg.connect(database) as db:
        assert check_password(
            db.execute("SELECT password_hash FROM accounts WHERE id=%s", (owner,)).fetchone()[0],
            PASSWORD,
        )
        with pytest.raises(ForeignKeyViolation), db.transaction():
            db.execute(
                "UPDATE learner_settings SET active_profile_id=%s WHERE owner_id=%s",
                (uuid4(), owner),
            )
        with pytest.raises(CheckViolation), db.transaction():
            db.execute(
                "INSERT INTO "
                "language_profiles(id,owner_id,learning_language,support_language) "
                "VALUES (%s,%s,'en','fa')",
                (uuid4(), owner),
            )


def test_upgrade(database):
    from fastapi import HTTPException
    from psycopg.rows import dict_row

    from app.assessment.contracts import Start
    from app.assessment.service import start
    from app.auth.security import hash_password, hash_token, new_token
    from app.auth.service import account_for_session, login
    from app.profiles.service import workspace

    session_token = new_token()
    password_digest = hash_password(PASSWORD)
    owner, valid, archived = uuid4(), uuid4(), uuid4()
    with psycopg.connect(database) as db:
        db.execute(Path("archive/legacy_head.sql").read_text())
        db.execute(
            "INSERT INTO accounts(id,email,password_hash,verified_at) "
            "VALUES (%s,'test@example.org',%s,now())",
            (owner, password_digest),
        )
        db.execute(
            """INSERT INTO login_sessions(id,account_id,token_hash,expires_at)
               VALUES (%s,%s,%s,now()+interval '1 hour')""",
            (uuid4(), owner, hash_token(session_token)),
        )
        for pid, learn, support in [(valid, "fr", "en"), (archived, "en", "fa")]:
            db.execute(
                "INSERT INTO "
                "language_profiles(id,owner_id,learning_language,support_language) "
                "VALUES (%s,%s,%s,%s)",
                (pid, owner, learn, support),
            )
        db.execute(
            "INSERT INTO study_preferences VALUES (%s,'career','{}',20,'{writing}','selective')",
            (archived,),
        )
        db.execute("INSERT INTO learner_settings VALUES (%s,%s,'fa')", (owner, archived))
    with ThreadPoolExecutor(2) as workers:
        list(workers.map(migrate, [database, database]))
    with psycopg.connect(database) as db:
        assert db.execute(
            "SELECT id FROM language_profiles WHERE archived_at IS NULL"
        ).fetchone() == (valid,)
        assert db.execute("SELECT profile_id FROM study_preferences").fetchone() == (archived,)
        assert db.execute(
            "SELECT active_profile_id,interface_language FROM learner_settings"
        ).fetchone() == (None, "fa")
        assert db.execute("SELECT password_hash FROM accounts").fetchone() == (password_digest,)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        assert account_for_session(db, session_token).id == owner
        assert login(db, "test@example.org", PASSWORD)[0].id == owner
        restored = workspace(db, owner)
        assert [p.id for p in restored.profiles] == [valid]
        assert restored.active_profile_id == valid and restored.interface_language == "fa"
        command = Start(skill="reading", request_id=str(uuid4()))
        with pytest.raises(HTTPException) as missing:
            start(db, owner, archived, command)
        assert missing.value.status_code == 404
        assert start(db, owner, valid, command)


def test_drift_rollback(database, tmp_path):
    for p in FILES.glob("*.sql"):
        (tmp_path / p.name).write_bytes(p.read_bytes())
    migrate(database, tmp_path)
    (tmp_path / "999_bad.sql").write_text(
        "CREATE TABLE rollback_probe(id int); SELECT unknown_column;"
    )
    with pytest.raises(psycopg.Error):
        migrate(database, tmp_path)
    with psycopg.connect(database) as db:
        assert db.execute("SELECT to_regclass('rollback_probe')").fetchone() == (None,)
    with (tmp_path / "001_accounts.sql").open("a") as f:
        f.write("-- drift")
    with pytest.raises(ValueError, match="Changed migration"):
        migrate(database, tmp_path)


def test_refuse_drifted_legacy(database):
    with psycopg.connect(database) as db:
        db.execute(Path("archive/legacy_head.sql").read_text())
        db.execute("ALTER TABLE accounts DROP CONSTRAINT uq_accounts_email")
    with pytest.raises(ValueError, match="catalog"):
        migrate(database)


def test_pool_and_outage(site, monkeypatch):
    from psycopg_pool import PoolTimeout

    from app.db import get_pool

    client, _ = site
    pool = get_pool()
    assert client.get("/health/ready").status_code == 200
    with pool.connection() as conn:
        assert conn.autocommit
        assert conn.execute("SHOW statement_timeout").fetchone()["statement_timeout"] == "10s"
        with pytest.raises(RuntimeError), conn.transaction():
            conn.execute("CREATE TABLE rollback_test(id int)")
            raise RuntimeError("test rollback")
    with pool.connection() as conn:
        assert conn.execute("SELECT to_regclass('rollback_test') AS tab").fetchone()["tab"] is None

    def unavailable(*args):
        raise PoolTimeout()

    monkeypatch.setattr(pool, "connection", unavailable)
    assert client.get("/health/ready").status_code == 503
    assert client.get("/health").status_code == 200


def test_auth_edge_cases(site, database):
    client, sent = site
    data = {"email": "author@example.org", "password": PASSWORD}
    assert (
        client.post(
            "/api/auth/register", json=data, headers={"Origin": "https://elsewhere.test"}
        ).status_code
        == 403
    )
    assert (
        client.post(
            "/api/auth/register", content="{}", headers={"Content-Type": "text/plain"}
        ).status_code
        == 415
    )
    assert client.post("/api/auth/register", json=data).status_code == 201
    assert client.post("/api/auth/register", json=data).status_code == 409
    with psycopg.connect(database) as db:
        db.execute("UPDATE verification_tokens SET expires_at=now()-interval '1 second'")
    assert client.post("/api/auth/verify", json={"token": sent[0]}).status_code == 400
    assert client.post("/api/auth/resend", json={"email": data["email"]}).status_code == 200
    assert client.post("/api/auth/verify", json={"token": sent[-1]}).status_code == 200
    assert client.post("/api/auth/login", json={**data, "password": "incorrect"}).status_code == 401
    logged = client.post("/api/auth/login", json=data)
    assert (
        "HttpOnly" in logged.headers["set-cookie"]
        and "SameSite=lax" in logged.headers["set-cookie"]
    )
    with psycopg.connect(database) as db:
        db.execute("UPDATE login_sessions SET expires_at=now()-interval '1 second'")
    assert client.get("/api/auth/me").status_code == 401


def test_account_only_upgrade(database):
    sql = (
        Path("archive/legacy_head.sql").read_text().split("-- Running upgrade 0001_accounts ->")[0]
    )
    with psycopg.connect(database) as db:
        db.execute(sql + "COMMIT;")
    migrate(database)
    migrate(database)
    with psycopg.connect(database) as db:
        assert db.execute("SELECT count(*) FROM schema_migrations").fetchone() == (
            len(list(FILES.glob("*.sql"))),
        )
