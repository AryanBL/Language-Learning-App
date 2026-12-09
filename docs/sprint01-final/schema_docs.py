"""Regenerate final schema documentation from an isolated PostgreSQL catalog."""
import os
from pathlib import Path
from runpy import run_path
from uuid import uuid4

import psycopg
from psycopg import sql
from psycopg.conninfo import make_conninfo

from app.migrate import migrate

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
generate = run_path(str(OUT.parent / "sprint01-s146" / "schema_docs.py"))["generate"]


def supplement(db):
    keys = db.execute(
        """SELECT conrelid::regclass::text, pg_get_constraintdef(oid)
           FROM pg_constraint WHERE connamespace=current_schema()::regnamespace
           AND contype IN ('p','f','u') ORDER BY 1, conname"""
    ).fetchall()
    partials = db.execute(
        """SELECT tablename,indexdef FROM pg_indexes WHERE schemaname=current_schema()
           AND indexdef LIKE 'CREATE UNIQUE INDEX% WHERE %' ORDER BY 1, indexname"""
    ).fetchall()
    schema = db.execute("SELECT current_schema()").fetchone()[0]
    definitions = [(name, definition.replace(schema + ".", "")) for name, definition in keys + partials]
    diagram = (ROOT / "ER_Diagram.mmd").read_text()
    diagram += "".join(f"    %% {name}: {constraint}\n" for name, constraint in definitions)
    (ROOT / "ER_Diagram.mmd").write_text(diagram)
    (ROOT / "ER_Diagram.md").write_text(
        "# PostgreSQL entity relationships\n\n"
        "The fresh migrated catalog contains 20 tables. The crow’s feet show relationships "
        "per row. A nullable child foreign key is optional. The runtime creates three skill "
        "attempts per grouped diagnostic and permits up to two grants per recording version.\n\n"
        "```mermaid\n" + diagram + "```\n\n"
        "## Keys and deletion rules\n\n"
        "The catalog groups composite keys exactly as PostgreSQL enforces them. An omitted "
        "`ON DELETE` clause uses `NO ACTION`. A historical installation may retain the "
        "migration-adoption marker `alembic_version(version_num varchar(32) PRIMARY KEY)`. "
        "Application routes do not query that marker. The compiled report data dictionary "
        "details defaults, nullability, checks, triggers, and indexes.\n\n"
        "| Table | SQL key or partial unique index |\n|---|---|\n"
        + "".join(f"| `{name}` | `{constraint}` |\n" for name, constraint in definitions)
        + "\n[Data dictionary](docs/sprint01-final/DataDictionary.tex) · "
          "[Rendered ER](docs/sprint01-final/assets/ER_Diagram.pdf)\n"
    )


if __name__ == "__main__":
    base = os.environ["PROFILE_TEST_DATABASE_URL"]
    schema = "sprint_final_docs_" + uuid4().hex
    with psycopg.connect(base, autocommit=True) as db:
        db.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(schema)))
        try:
            url = make_conninfo(base, options="-c search_path=" + schema)
            migrate(url)
            with psycopg.connect(url) as scoped:
                generate(scoped, OUT, ROOT)
                supplement(scoped)
        finally:
            db.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(sql.Identifier(schema)))
