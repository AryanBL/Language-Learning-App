import asyncio
import json
import logging
import uuid
from contextlib import asynccontextmanager, nullcontext
from urllib.parse import urlsplit

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from psycopg import OperationalError
from psycopg_pool import PoolTimeout

from app.assessment.reading.reports import worker as report_worker
from app.assessment.reading.sessions import worker as reading_worker
from app.assessment.router import router as assessment_router
from app.assessment.writing import ai
from app.assessment.writing.router import router as writing_router
from app.assessment.writing.service import worker as writing_worker
from app.assessment.writing.skill import SkillError, bundle
from app.auth.router import router
from app.communication_trace import (
    COLLECTOR_PATH,
    TRACE_HEADER,
    CommunicationTraceMiddleware,
    collect_events,
)
from app.config import get_settings
from app.db import get_pool
from app.footprints import capture, footprint, footprint_exception, traced
from app.learning.router import router as learning_router
from app.profiles.router import router as profiles_router

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)
settings = get_settings()


def allowed_frontend_origins() -> set[str]:
    origins = {settings.frontend_origin}
    if settings.app_environment in {"development", "test"}:
        parsed = urlsplit(settings.frontend_origin)
        if parsed.hostname in {"localhost", "127.0.0.1", "::1"}:
            port = f":{parsed.port}" if parsed.port is not None else ""
            origins.update(
                f"{parsed.scheme}://{host}{port}"
                for host in ("localhost", "127.0.0.1", "[::1]")
            )
    return origins


ALLOWED_FRONTEND_ORIGINS = allowed_frontend_origins()


@asynccontextmanager
async def lifespan(app):
    if get_settings().writing_diagnostic_v2_enabled:
        try:
            checks = ai.inspect_config(ai.snapshot(bundle()))
        except SkillError as exc:
            logger.warning("Writing configuration unavailable: %s", exc)
        else:
            for operation, status in checks.items():
                if not status["available"]:
                    logger.warning(
                        "Writing provider unavailable for %s: %s",
                        operation,
                        status.get("reason", "configuration"),
                    )
    pool = get_pool()
    pool.open()
    stop = asyncio.Event()
    writing = asyncio.create_task(writing_worker(stop))
    reading = asyncio.create_task(reading_worker(stop))
    reports = asyncio.create_task(report_worker(stop))
    try:
        yield
    finally:
        stop.set()
        await asyncio.gather(writing, reading, reports)
        pool.close()
        get_pool.cache_clear()


app = FastAPI(lifespan=lifespan, title="Language Learning API", version="0.2.0")


@app.middleware("http")
async def browser_safety(request: Request, call_next):
    request_id = uuid.uuid4().hex[:12]
    trace_requested = (
        settings.app_environment in {"development", "test"}
        and request.headers.get("X-Reading-Trace") == "1"
    )
    with capture() if trace_requested else nullcontext() as steps:
        footprint("main.browser_safety")
        response = await request_response(request, call_next, request_id)
        response.headers["X-Request-ID"] = request_id
        response.headers["Cache-Control"] = "no-store"
        if steps is not None:
            footprint(f"main.response:{response.status_code}")
            footprints = list(steps)
            response.headers["X-Reading-Footprints"] = json.dumps(footprints, separators=(",", ":"))
            logger.info(
                "reading_request %s",
                json.dumps({
                    "request_id": request_id,
                    "method": request.method,
                    "route": getattr(request.scope.get("route"), "path", None),
                    "status": response.status_code,
                    "footprints": footprints,
                }, separators=(",", ":")),
            )
        return response


app.add_middleware(
    CORSMiddleware,
    allow_origins=sorted(ALLOWED_FRONTEND_ORIGINS),
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "PUT"],
    allow_headers=["Content-Type", TRACE_HEADER],
    expose_headers=["X-Request-ID"],
)
app.add_middleware(CommunicationTraceMiddleware)
app.add_api_route(COLLECTOR_PATH, collect_events, methods=["POST"], include_in_schema=False)


async def request_response(request: Request, call_next, request_id: str):
    if request.method in {"POST", "PUT", "PATCH", "DELETE"}:
        origin = request.headers.get("origin")
        if origin not in ALLOWED_FRONTEND_ORIGINS:
            footprint("main.origin_rejected")
            return JSONResponse({"detail": "Invalid request origin"}, status_code=403)
        if (
            request.url.path != "/api/auth/logout"
            and request.headers.get("content-type", "").split(";")[0] != "application/json"
        ):
            footprint("main.content_type_rejected")
            return JSONResponse({"detail": "JSON content type required"}, status_code=415)
    footprint("main.route_dispatch")
    try:
        return await call_next(request)
    except (OperationalError, PoolTimeout) as exc:
        footprint_exception("main.database_unavailable", exc)
        return JSONResponse({"detail": "Database unavailable"}, status_code=503)
    except Exception as exc:
        footprint_exception("main.unhandled", exc)
        logger.error("Unhandled error request_id=%s", request_id)
        return JSONResponse(
            {"detail": "Internal server error", "request_id": request_id}, status_code=500
        )


app.include_router(router)
app.include_router(profiles_router)
app.include_router(assessment_router)
app.include_router(writing_router)
app.include_router(learning_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/health/ready")
@traced
def readiness() -> dict[str, str]:
    with get_pool().connection() as db:
        db.execute("SELECT 1")
    return {"status": "ready"}


@app.exception_handler(RequestValidationError)
async def validation_error(request, exc):
    footprint("main.request_validation_failed")
    # FastAPI's default validation response includes the original password/token/answer.
    return JSONResponse(status_code=422, content={"detail": "Invalid request fields"})
