"""One disposable, content-free measurement run on the configured provider route."""

import json
import os
from uuid import uuid4

import psycopg
from psycopg import sql
from psycopg.conninfo import make_conninfo
from psycopg.rows import dict_row

from app.config import get_settings
from app.migrate import migrate

from . import bank


class ScopedFixture:
    """Inject a single synthetic finding so scoped requests are measurable offline."""

    def __init__(self):
        self.fixture = bank.ReadingFixture()

    def complete(self, schema, operation, data, system):
        value = self.fixture.complete(operation, data)
        if operation == "review" and "solve_scope" not in data:
            ref = next(
                q["slot"] for q in data["public"]["questions"] if q["family"] == "SHORT_ANSWER"
            )
            value["findings"] = [dict(dimension="clarity", affected=[ref], reason="Fixture repair")]
        if operation == "refine":
            value["questions"][0]["prompt"] += " Give the exact detail."
        return value, "synthetic-v1", {}


def pilot(bands, *, scoped_fixture=False):
    dsn = os.getenv("PROFILE_TEST_DATABASE_URL")
    if (
        not dsn
        or get_settings().reading_timed_skill != "2.3.0"
        or not get_settings().reading_diagnostic_v3_enabled
    ):
        raise SystemExit("Set PROFILE_TEST_DATABASE_URL and select timed skill 2.3.0.")
    schema = "reading_pilot_" + uuid4().hex
    scratch = make_conninfo(dsn, options="-c search_path=" + schema)
    with psycopg.connect(dsn, autocommit=True) as admin:
        admin.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(schema)))
        try:
            migrate(scratch)
            with psycopg.connect(scratch, autocommit=True, row_factory=dict_row) as db:
                failed = False
                for band in bands:
                    content = ScopedFixture() if scoped_fixture else bank.ConfiguredContent()
                    result = bank.generate(db, "en", band, content, fixture=scoped_fixture)
                    failed |= not result.module_id
                    rows = db.execute(
                        """SELECT status, provenance->'calls' calls FROM reading_modules
                        WHERE provenance->>'trace_id'=%s ORDER BY generated_at""",
                        (str(result.trace_id),),
                    )
                    fields = (
                        "operation",
                        "segment",
                        "attempt",
                        "skill_version",
                        "latency_ms",
                        "usage",
                        "retry_count",
                        "fallback",
                        "outcome",
                        "validation_failure",
                        "packet_chars",
                        "passage_words",
                        "paragraph_words",
                        "normalizations",
                        "schema_error_paths",
                        "full_chars",
                        "solve_count",
                        "requested_model",
                        "actual_model",
                        "provider",
                        "thinking",
                        "wire_reasoning",
                        "http_status",
                    )
                    print(
                        json.dumps(
                            dict(
                                band=band,
                                accepted=bool(result.module_id),
                                reasons=result.reasons,
                                calls=[
                                    {k: c.get(k) for k in fields}
                                    for row in rows
                                    for c in row["calls"]
                                ],
                            )
                        ),
                        flush=True,
                    )
                    if (
                        result.reasons
                        and result.reasons[-1] in bank.PERMANENT_ERRORS | bank.TRANSIENT_ERRORS
                    ):
                        break
                return int(failed)
        finally:
            admin.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(sql.Identifier(schema)))
