"""Generate reading feedback from aggregate evidence outside the scoring transaction."""

import asyncio
import logging
from urllib.parse import urlsplit

from psycopg.types.json import Jsonb

from app.assessment import llm_log
from app.assessment.text_ai.configuration import ProviderError, resolve_reading
from app.assessment.text_ai.transport import complete
from app.config import get_settings
from app.db import get_pool

from .contracts import Feedback

MAX_TRIES = 3
logger = logging.getLogger(__name__)


def report_view(db, attempt):
    return (
        db.execute(
            """SELECT status AS report_status,report,error AS report_error
           FROM reading_reports WHERE attempt_id=%s""",
            (attempt,),
        ).fetchone()
        or {}
    )


def validated_feedback(value, citations):
    feedback = Feedback.model_validate(value)
    if not feedback.resources:
        raise ValueError("missing_resources")
    for resource in feedback.resources:
        url = urlsplit(resource.url)
        if (
            url.scheme != "https"
            or not url.hostname
            or url.username
            or resource.url not in citations
        ):
            raise ValueError("uncited_resource")
    return feedback


def generate(result, breakdown, *, trace_id=None):
    if result["fixture"]:
        return Feedback(
            summary="Practice assessment completed.",
            strengths=[],
            next_steps=["Read a short passage and summarize its main idea."],
            resources=[],
        )
    metadata = {}
    with llm_log.capture("reading", trace_id=trace_id, operation="report"):
        config = resolve_reading(get_settings(), "report")
        if result.get("result_version") in (2, 3) and config.thinking:
            config = resolve_reading(
                get_settings().model_copy(
                    update={
                        "reading_report_thinking": False,
                        "reading_report_reasoning_effort": "",
                        "reading_report_thinking_budget": None,
                    }
                ),
                "report",
            )
        instructions = (
            "Give concise English reading feedback based only on the provisional evidence. "
            "Respect missing answers and never change the placement. "
            "Return plain text fields without Markdown. "
        )
        if result.get("result_version") == 2:
            instructions += (
                "Discuss the final level and each supplied phase only. "
                "Never mention an unattempted challenge. "
                "Treat difficulty as relative to the passage band. "
            )
        elif result.get("weighted"):
            instructions += (
                "Explain the weighted score and use the per-question CEFR difficulty counts. "
                "An A1 floor with zero valid answers provides no evidence of strengths. "
            )
        if config.web_search:
            instructions += (
                "Use web search to find one to three relevant learning activities. "
                "Include exact HTTPS URLs from search citations only in resources."
            )
        else:
            instructions += (
                "Give self-contained practice suggestions and return an empty resources list."
            )
        value, _, _ = complete(
            Feedback,
            "report",
            {k: result[k] for k in ("level", "status", "modules", "reasons")}
            | {"difficulty": breakdown}
            | {
                key: result[key]
                for key in ("base", "challenge", "probe", "weighted") if key in result
            },
            instructions,
            config,
            metadata,
        )
    if not config.web_search:
        return Feedback.model_validate({**value, "resources": []})
    return validated_feedback(value, metadata.get("citations", []))


def run_one():
    with get_pool().connection() as db:
        job = db.execute(
            """WITH due AS (SELECT attempt_id FROM reading_reports
               WHERE status='pending' AND lease_until<=now() ORDER BY lease_until
               LIMIT 1 FOR UPDATE SKIP LOCKED)
               UPDATE reading_reports r SET tries=tries+1,lease_until=now()+interval '4 minutes'
               FROM due,assessment_attempts a
               WHERE due.attempt_id=r.attempt_id AND a.id=r.attempt_id
               RETURNING r.attempt_id,r.tries,a.reading_result"""
        ).fetchone()
        if not job:
            return False
        breakdown = db.execute(
            """SELECT u->>'difficulty' difficulty,d.scores->>(u->>'id') outcome,count(*) units
               FROM reading_deliveries d JOIN reading_modules m ON m.id=d.module_id,
               jsonb_array_elements(m.public_module->'scoring_units') u
               WHERE d.attempt_id=%s AND d.voided_at IS NULL GROUP BY 1,2""",
            (job["attempt_id"],),
        ).fetchall()
        if job["reading_result"].get("result_version") == 2:
            breakdown = {
                band: counts
                for phase in ("base", "challenge", "probe")
                for band, counts in job["reading_result"]
                .get(phase, {})
                .get("difficulty", {})
                .items()
            }
        elif weighted := job["reading_result"].get("weighted"):
            breakdown = weighted["difficulty"]
    report = error = None
    status = "ready"
    try:
        if job["tries"] > MAX_TRIES:
            raise TimeoutError
        report = Jsonb(
            generate(
                job["reading_result"],
                breakdown,
                trace_id=str(job["attempt_id"]),
            ).model_dump()
        )
    except Exception as exc:
        logger.warning(
            "Reading feedback failed (%s)",
            exc.code if isinstance(exc, ProviderError) else type(exc).__name__,
        )
        status = "pending" if job["tries"] < MAX_TRIES else "failed"
        if status == "failed":
            error = "feedback_unavailable"
    with get_pool().connection() as db:
        db.execute(
            """UPDATE reading_reports SET status=%s,report=%s,error=%s,
               lease_until=now()+tries*interval '30 seconds'
               WHERE attempt_id=%s AND tries=%s AND status='pending'""",
            (status, report, error, job["attempt_id"], job["tries"]),
        )
    return True


async def worker(stop):
    while not stop.is_set():
        try:
            if await asyncio.to_thread(run_one):
                continue
        except Exception:
            logger.exception("Reading feedback queue unavailable")
        try:
            await asyncio.wait_for(stop.wait(), 1.2)
        except TimeoutError:
            pass
