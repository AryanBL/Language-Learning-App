"""Request contracts and deadline sweep for weighted Reading delivery."""

import asyncio
import logging
from typing import Annotated, Literal
from uuid import UUID

from pydantic import Field

from app.assessment.contracts import Contract
from app.config import get_settings
from app.db import get_pool

from .contracts import Id

logger = logging.getLogger(__name__)


class Delivery(Contract):
    delivery_id: UUID = Field(strict=False)


class Start(Delivery):
    confirmed: Literal[True]


class Submit(Start):
    expected_revision: int = Field(ge=0)


class Patch(Delivery):
    request_id: UUID = Field(strict=False)
    base_revision: int = Field(ge=0)
    changes: dict[Id, Annotated[str, Field(max_length=300)] | None] = Field(max_length=14)
    flags: list[Id] | None = Field(default=None, max_length=14)


def sweep():
    from .phases import expire_due

    with get_pool().connection() as db:
        expire_due(db)


async def worker(stop):
    interval = get_settings().reading_expiration_interval
    while not stop.is_set():
        try:
            await asyncio.to_thread(sweep)
        except Exception:
            logger.exception("Reading expiration sweep failed")
        try:
            await asyncio.wait_for(stop.wait(), interval)
        except TimeoutError:
            pass
