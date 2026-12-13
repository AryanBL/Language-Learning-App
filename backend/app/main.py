import asyncio
import logging
import uuid
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from psycopg import OperationalError
from psycopg_pool import PoolTimeout

from app.assessment.router import router as assessment_router
from app.assessment.writing import ai
from app.assessment.writing.router import router as writing_router
from app.assessment.writing.service import worker as writing_worker
from app.assessment.writing.skill import SkillError, bundle
from app.auth.router import router
from app.config import get_settings
from app.db import get_pool
from app.learning.router import router as learning_router
from app.profiles.router import router as profiles_router

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)
logging.getLogger("httpx").setLevel(logging.WARNING)
settings = get_settings()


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
    try:
        yield
    finally:
        stop.set()
        await writing
        pool.close()
        get_pool.cache_clear()


app = FastAPI(lifespan=lifespan, title="Language Learning API", version="0.2.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "PUT"],
    allow_headers=["Content-Type"],
)


@app.middleware("http")
async def browser_safety(request: Request, call_next):
    if request.method in {"POST", "PUT", "PATCH", "DELETE"}:
        origin = request.headers.get("origin")
        if origin != settings.frontend_origin:
            return JSONResponse({"detail": "Invalid request origin"}, status_code=403)
        if (
            request.url.path != "/api/auth/logout"
            and request.headers.get("content-type", "").split(";")[0] != "application/json"
        ):
            return JSONResponse({"detail": "JSON content type required"}, status_code=415)
    request_id = uuid.uuid4().hex[:12]
    try:
        response = await call_next(request)
    except (OperationalError, PoolTimeout):
        return JSONResponse({"detail": "Database unavailable"}, status_code=503)
    except Exception:
        logger.error("Unhandled error request_id=%s", request_id)
        return JSONResponse(
            {"detail": "Internal server error", "request_id": request_id}, status_code=500
        )
    response.headers["X-Request-ID"] = request_id
    response.headers["Cache-Control"] = "no-store"
    return response


app.include_router(router)
app.include_router(profiles_router)
app.include_router(assessment_router)
app.include_router(writing_router)
app.include_router(learning_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/health/ready")
def readiness() -> dict[str, str]:
    with get_pool().connection() as db:
        db.execute("SELECT 1")
    return {"status": "ready"}


@app.exception_handler(RequestValidationError)
async def validation_error(request, exc):
    # FastAPI's default validation response includes the original password/token/answer.
    return JSONResponse(status_code=422, content={"detail": "Invalid request fields"})
