"""Run from backend with python -m app.migrate. All files commit together."""

from hashlib import sha256
from pathlib import Path
from uuid import uuid4

import psycopg
from psycopg import sql

from app.config import get_settings

FILES = Path(__file__).resolve().parents[1] / "migrations"
LEGACY = {"0001_accounts": 1, "0002_profiles": 2}
WRITING_PILOT = {
    "008_writing_diagnostics_v2.sql": "011_writing_diagnostics_v2.sql",
    "009_writing_ai_usage.sql": "012_writing_ai_usage.sql",
}


def signature(db, names):
    """Catalog definitions resolved in the selected schema, including defaults and indexes."""
    queries = [
        """SELECT c.relname,a.attname,format_type(a.atttypid,a.atttypmod),a.attnotnull,
                  pg_get_expr(d.adbin,d.adrelid)
           FROM pg_class c JOIN pg_attribute a ON a.attrelid=c.oid
           LEFT JOIN pg_attrdef d ON d.adrelid=c.oid AND d.adnum=a.attnum
           WHERE a.attnum>0 AND NOT a.attisdropped""",
        """SELECT c.relname,k.conname,pg_get_constraintdef(k.oid),k.convalidated
           FROM pg_class c JOIN pg_constraint k ON k.conrelid=c.oid WHERE true""",
        """SELECT c.relname,i.relname,pg_get_expr(x.indpred,c.oid),x.indkey::text,
                  x.indisunique,x.indisvalid,am.amname
           FROM pg_class c JOIN pg_index x ON c.oid=x.indrelid
           JOIN pg_class i ON x.indexrelid=i.oid JOIN pg_am am ON i.relam=am.oid WHERE true""",
    ]
    return [
        db.execute(
            q
            + """ AND c.relnamespace=current_schema()::regnamespace
               AND c.relname=ANY(%s) ORDER BY 1,2""",
            (names,),
        ).fetchall()
        for q in queries
    ]


def verify_legacy(db, files, count):
    names = ["accounts", "verification_tokens", "login_sessions"]
    if count == 2:
        names += ["language_profiles", "study_preferences", "learner_settings"]
    source = db.execute("SELECT current_schema()").fetchone()[0]
    actual = signature(db, names)
    scratch = sql.Identifier("baseline_" + uuid4().hex)
    db.execute(sql.SQL("CREATE SCHEMA {}").format(scratch))
    db.execute(sql.SQL("SET LOCAL search_path TO {}").format(scratch))
    for path in files[:count]:
        db.execute(path.read_text())
    if actual != signature(db, names):
        raise ValueError("Legacy catalog differs from the archived migration definitions")
    db.execute(sql.SQL("SET LOCAL search_path TO {}").format(sql.Identifier(source)))
    db.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(scratch))


def migrate(url: str, directory: Path = FILES):
    files = sorted(directory.glob("*.sql"))
    if not files or len({p.name.split("_")[0] for p in files}) != len(files):
        raise ValueError("Missing or ambiguous migration files")
    with psycopg.connect(url, connect_timeout=5) as db, db.transaction():
        db.execute("SELECT pg_advisory_xact_lock(174202611)")
        db.execute("""CREATE TABLE IF NOT EXISTS schema_migrations (
            name text PRIMARY KEY, checksum text NOT NULL, applied_at timestamptz NOT NULL
                DEFAULT now())""")
        applied: dict[str, str] = dict(
            db.execute("SELECT name,checksum FROM schema_migrations ORDER BY name")
        )
        names = [p.name for p in files]
        # The writing pilot branched at 007. Only accept that exact history and
        # byte-equivalent SQL; rename its ledger entries in this same transaction.
        if list(applied) != names[: len(applied)]:
            pilot = names[:7] + list(WRITING_PILOT)
            if (
                len(applied) not in (8, 9)
                or list(applied) != pilot[: len(applied)]
                or names[10:12] != list(WRITING_PILOT.values())
            ):
                raise ValueError("Unexpected migration history")
            for old, new in WRITING_PILOT.items():
                if old not in applied:
                    continue
                applied[new] = applied.pop(old)
                db.execute("UPDATE schema_migrations SET name=%s WHERE name=%s", (new, old))
        count = 0
        legacy = db.execute("SELECT to_regclass(current_schema()||'.alembic_version')").fetchone()
        if not applied and legacy and legacy[0]:
            revisions = db.execute("SELECT version_num FROM alembic_version").fetchall()
            if len(revisions) != 1 or revisions[0][0] not in LEGACY:
                raise ValueError("Unknown legacy migration revision")
            count = LEGACY[revisions[0][0]]
            verify_legacy(db, files, count)
        for index, path in enumerate(files):
            content = path.read_bytes().replace(b"\r\n", b"\n")
            checksum = sha256(content).hexdigest()
            if path.name in applied:
                if checksum != applied[path.name]:
                    raise ValueError("Changed migration: " + path.name)
                continue
            if index >= count:
                db.execute(content.decode())
            db.execute(
                "INSERT INTO schema_migrations(name,checksum) VALUES (%s,%s)", (path.name, checksum)
            )


if __name__ == "__main__":
    migrate(get_settings().dsn)
