"""Local, metadata-only traces for traffic between the frontend and API."""

import asyncio
import json
import logging
import re
from datetime import UTC, datetime
from pathlib import Path
from time import monotonic
from typing import Annotated, Literal
from uuid import uuid4

from fastapi import Request, Response
from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, StringConstraints, ValidationError
from starlette.datastructures import Headers, QueryParams
from starlette.requests import ClientDisconnect
from starlette.routing import Route
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from app.config import get_settings
from app.rotating_log import append_rotating

COLLECTOR_PATH = "/api/_debug/communication"
TRACE_HEADER = "X-Client-Trace-ID"
TRACE_FILE = Path("logs/communication/traffic.jsonl")
LOG_BYTES = 10 * 1024 * 1024
MAX_BATCH_BYTES = 32 * 1024
PRACTICE_AUDIO = "/api/practice/{param}/audio"
MEDIA_TRACE_PARAM = "__client_trace"
_UUID = r"[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}"
_REQUEST_ID = r"[0-9a-f]{12}"
_METHODS = {"GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"}
_logger = logging.getLogger(__name__)
ClientOutcome = Literal["ok", "http", "timeout", "network", "cancelled", "invalid_response"]


class ClientEvent(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, hide_input_in_errors=True)

    timestamp: AwareDatetime
    source: Literal["browser", "nextjs"]
    event: Literal[
        "request_start", "request_end", "media_load_start", "media_loaded", "media_error"
    ]
    transport: Literal["json", "audio", "media"]
    method: Literal["GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS", "OTHER"]
    route: Annotated[str, StringConstraints(max_length=128)] | None
    client_trace_id: Annotated[str, StringConstraints(pattern=f"^{_UUID}$")]
    request_id: Annotated[str, StringConstraints(pattern=f"^{_REQUEST_ID}$")] | None = None
    status: Annotated[int, Field(ge=100, le=599)] | None = None
    elapsed_ms: Annotated[int, Field(ge=0, le=86_400_000)] | None = None
    outcome: ClientOutcome | None = None


class ClientBatch(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, hide_input_in_errors=True)

    events: Annotated[list[ClientEvent], Field(min_length=1, max_length=20)]


def trace_enabled() -> bool:
    settings = get_settings()
    return settings.communication_trace and settings.app_environment in {"development", "test"}


def route_template(route: Route) -> str:
    return re.sub(r"\{[^}]+\}", "{param}", route.path)


def known_routes(scope: Scope) -> list[Route]:
    return [route for route in scope["app"].routes if isinstance(route, Route)]


def request_route(scope: Scope) -> str | None:
    route = scope.get("route")
    if isinstance(route, Route):
        return route_template(route)
    # CORS and browser safety can respond before routing runs.
    for candidate in known_routes(scope):
        if candidate.path_regex.fullmatch(scope["path"]):
            return route_template(candidate)
    return None


async def write_events(events: list[dict]) -> bool:
    try:
        records = "".join(json.dumps(event, separators=(",", ":")) + "\n" for event in events)
        await asyncio.to_thread(
            append_rotating, TRACE_FILE, records.encode(), max_bytes=LOG_BYTES, backups=3
        )
    except Exception as exc:
        _logger.warning("Communication trace write failed: %s", type(exc).__name__)
        return False
    return True


async def collect_events(request: Request) -> Response:
    if not trace_enabled():
        return Response(status_code=404)
    body = bytearray()
    try:
        async for chunk in request.stream():
            if len(body) + len(chunk) > MAX_BATCH_BYTES:
                return Response(status_code=413)
            body.extend(chunk)
        batch = ClientBatch.model_validate_json(body)
    except (ValidationError, ClientDisconnect):
        return Response(status_code=400)
    routes = {route_template(route) for route in known_routes(request.scope)} - {COLLECTOR_PATH}
    if any(event.route is not None and event.route not in routes for event in batch.events):
        return Response(status_code=400)
    written = await write_events([event.model_dump(mode="json") for event in batch.events])
    return Response(status_code=204 if written else 503)


class CommunicationTraceMiddleware:
    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if (
            scope["type"] != "http"
            or scope["path"].rstrip("/") == COLLECTOR_PATH
            or not trace_enabled()
        ):
            await self.app(scope, receive, send)
            return

        started = monotonic()
        started_at = datetime.now(UTC).isoformat(timespec="milliseconds")
        status = None
        request_id = None
        finished = False
        failed = False

        async def watch_send(message: Message) -> None:
            nonlocal status, request_id, finished
            if message["type"] == "http.response.start":
                status = message["status"]
                request_id = Headers(raw=message.get("headers", [])).get("X-Request-ID")
            await send(message)
            if message["type"] == "http.response.body" and not message.get("more_body"):
                finished = True

        try:
            await self.app(scope, receive, watch_send)
        except Exception:
            failed = True
            raise
        finally:
            route = request_route(scope)
            client_id = Headers(scope=scope).get(TRACE_HEADER)
            if client_id is None and route == PRACTICE_AUDIO and scope["method"] == "GET":
                client_id = QueryParams(scope["query_string"]).get(MEDIA_TRACE_PARAM)
            if failed:
                outcome = "internal"
                status = status if status is not None else 500
            elif not finished:
                outcome = "cancelled"
            else:
                outcome = "http" if status is not None and status >= 400 else "ok"
            if not re.fullmatch(_REQUEST_ID, request_id or ""):
                request_id = uuid4().hex[:12]
            await write_events(
                [
                    {
                        "timestamp": datetime.now(UTC).isoformat(timespec="milliseconds"),
                        "started_at": started_at,
                        "source": "fastapi",
                        "event": "request_end",
                        "method": scope["method"] if scope["method"] in _METHODS else "OTHER",
                        "route": route,
                        "client_trace_id": client_id
                        if re.fullmatch(_UUID, client_id or "")
                        else None,
                        "request_id": request_id,
                        "status": status,
                        "elapsed_ms": round((monotonic() - started) * 1000),
                        "outcome": outcome,
                    }
                ]
            )
