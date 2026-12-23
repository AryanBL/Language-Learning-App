"""Session claims prevent overlapping worker calls for a band."""

from contextlib import contextmanager


@contextmanager
def band_claim(db, language, blueprint):
    key = (language, blueprint)
    locked = db.execute(
        """SELECT pg_try_advisory_lock(14270825,
            hashtext(concat_ws(':',current_schema(),%s::text,%s::text))) AS locked""",
        key,
    ).fetchone()["locked"]
    try:
        yield locked
    finally:
        if locked and not db.closed:
            db.execute(
                """SELECT pg_advisory_unlock(14270825,
                    hashtext(concat_ws(':',current_schema(),%s::text,%s::text)))""",
                key,
            )
