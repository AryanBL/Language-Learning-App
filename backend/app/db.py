from collections.abc import Iterator
from functools import lru_cache

from psycopg import Connection
from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

from app.config import get_settings
from app.footprints import footprint


def configure(db: Connection) -> None:
    db.execute("SET statement_timeout = '10s'")


@lru_cache
def get_pool() -> ConnectionPool:
    return ConnectionPool(
        get_settings().dsn,
        min_size=0,
        max_size=8,
        timeout=4,
        open=False,
        configure=configure,
        check=ConnectionPool.check_connection,
        kwargs={"autocommit": True, "row_factory": dict_row, "connect_timeout": 3},
    )


def get_db() -> Iterator[Connection]:
    footprint("db.acquire_connection")
    with get_pool().connection() as db:
        footprint("db.connection_ready")
        yield db
