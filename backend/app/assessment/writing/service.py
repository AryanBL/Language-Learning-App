"""Durable writing assignment and evaluation workflow."""

import asyncio
import logging
from secrets import choice
from uuid import uuid4

from fastapi import HTTPException
from psycopg.types.json import Jsonb

from app.assessment import provider
from app.assessment.writing import ai, bank, evaluation, policy, report, validation
from app.assessment.writing import repository as repo
from app.assessment.writing.skill import SkillError, resolve
from app.config import get_settings
from app.db import get_pool

LOG = logging.getLogger(__name__)


def deliver(db, owner, attempt, *, allow_request=True):
    with db.transaction():
        a = repo.owned(db, owner, attempt)
        repo.lock_profile(db, a["profile_id"])
        a = repo.owned(db, owner, attempt, writable=True, lock=True)
        if a["state"] != "awaiting_task":
            return
        try:
            skill = resolve(a["config"])
            rows = repo.history(db, attempt)
            delivered = bank.assign(db, a, skill, len(rows) + 1)
        except (SkillError, KeyError, TypeError):
            error = "writing_configuration_unavailable"
        else:
            error = None if delivered else "writing_bank_unavailable"
            if (
                not delivered
                and allow_request
                and get_settings().writing_replenish_on_demand
                and all(
                    ai.selected_provider(a["config"], op) != "fixture"
                    for op in ("generate", "review", "refine")
                )
            ):
                error = "writing_task_requested"
        db.execute(
            "UPDATE writing_v2_attempts SET state=%s,error_code=%s WHERE id=%s",
            ("awaiting_task" if error else "draft", error, attempt),
        )


def replenish_once():
    # One session lock per request. A crash releases the lock and leaves the
    # request queued. Never hold a transaction or learner lock over inference.
    with get_pool().connection() as db:
        request = db.execute(
            """SELECT w.*,p.owner_id,hashtextextended(w.id::text,0) AS lock_key
               FROM writing_v2_attempts w JOIN language_profiles p ON p.id=w.profile_id
               LEFT JOIN diagnostics d ON d.id=w.diagnostic_id
               WHERE w.state='awaiting_task' AND w.error_code='writing_task_requested'
               AND p.archived_at IS NULL AND w.abandoned_at IS NULL AND d.abandoned_at IS NULL
               ORDER BY w.created_at LIMIT 1"""
        ).fetchone()
        if not request:
            return
        args = (request["lock_key"],)
        if not db.execute("SELECT pg_try_advisory_lock(%s) AS locked", args).fetchone()["locked"]:
            return
        try:
            attempt = request["id"]
            owner = request["owner_id"]
            current = repo.owned(db, owner, attempt)
            if current["archived_at"] or current["error_code"] != "writing_task_requested":
                return
            config = current["config"]
            skill = resolve(config)
            route = current["route"]
            key = route["key"]
            families = [
                f
                for f in skill.blueprints[key]["task_families"]
                if (not route.get("mode") or skill.families[f]["mode"] == route["mode"])
                and f not in {"source_based_writing", "information_synthesis", "data_description"}
                and set(skill.blueprints[key]["mandatory_competencies"])
                <= set(skill.families[f]["competencies"])
            ]
            if families and get_settings().writing_replenish_on_demand:
                topic = choice(
                    (
                        "neighbourhood garden",
                        "library event",
                        "book exchange",
                        "shared workshop",
                        "community art project",
                        "local walking group",
                    )
                )
                family = choice(families)
                # A supported pair needs at least one sample without source material.
                # Reserve production tasks for that role; correspondence can include a note.
                if key != "screening" and skill.families[family]["mode"] == "production":
                    topic += (
                        ". Make this a self-contained task. Put instructions in the prompt "
                        "and leave the materials array empty."
                    )
                bank.generate(db, config, key, family, current["language"], topic)
            deliver(db, owner, attempt, allow_request=False)
        except (provider.ProviderError, SkillError, HTTPException) as exc:
            LOG.warning("Writing replenishment unavailable: %s", type(exc).__name__)
            db.execute(
                """UPDATE writing_v2_attempts SET error_code='writing_bank_unavailable'
                   WHERE id=%s AND error_code='writing_task_requested'""",
                (request["id"],),
            )
        finally:
            db.execute("SELECT pg_advisory_unlock(%s)", args)


def retry(db, owner, attempt):
    with db.transaction():
        a = repo.owned(db, owner, attempt, writable=True, lock=True)
        if a["state"] != "evaluation_failed":
            return
        task = repo.assignment(db, attempt)
        updated = db.execute(
            """UPDATE writing_v2_jobs j SET state='queued',error_code=NULL,updated_at=now()
               FROM writing_v2_submissions s WHERE s.id=j.submission_id AND s.assignment_id=%s
               AND j.state='failed' AND j.tries<j.max_tries RETURNING j.submission_id""",
            (task["id"],),
        ).fetchone()
        if not updated:
            raise HTTPException(409, "Writing evaluation retry limit reached")
        db.execute(
            "UPDATE writing_v2_attempts SET state='queued',error_code=NULL WHERE id=%s", (attempt,)
        )


def load_ratings(db, submission):
    return {
        r["operation"]: r
        for r in db.execute(
            "SELECT * FROM writing_v2_ratings WHERE submission_id=%s",
            (submission,),
        ).fetchall()
    }


def load_history(db, attempt):
    rows = repo.history(db, attempt)
    for row in rows:
        row["ratings"] = load_ratings(db, row["submission_id"])
    return rows


def lock_worker(db, job, lease):
    """Match the lock order of learner writes and discard results from expired claims."""
    attempt = db.execute(
        "SELECT * FROM writing_v2_attempts WHERE id=%s FOR UPDATE", (job["attempt_id"],)
    ).fetchone()
    if attempt["abandoned_at"] or attempt["state"] not in ("queued", "evaluating"):
        return None
    if attempt["diagnostic_id"]:
        group = db.execute(
            "SELECT abandoned_at FROM diagnostics WHERE id=%s FOR UPDATE",
            (attempt["diagnostic_id"],),
        ).fetchone()
        if group["abandoned_at"]:
            return None
    return db.execute(
        """SELECT * FROM writing_v2_jobs WHERE submission_id=%s AND lease=%s
           AND state='running' AND lease_until>clock_timestamp() FOR UPDATE""",
        (job["id"], lease),
    ).fetchone()


def claim(db):
    job = db.execute(
        """SELECT s.* FROM writing_v2_jobs j JOIN writing_v2_submissions s ON s.id=j.submission_id
           JOIN writing_v2_attempts w ON w.id=s.attempt_id
           JOIN language_profiles p ON p.id=w.profile_id AND p.archived_at IS NULL
           LEFT JOIN diagnostics d ON d.id=w.diagnostic_id
           WHERE (j.state='queued' OR (j.state='running' AND j.lease_until<now()))
             AND w.state IN ('queued','evaluating') AND d.abandoned_at IS NULL
             AND w.abandoned_at IS NULL
           ORDER BY j.updated_at LIMIT 1"""
    ).fetchone()
    if not job:
        return None
    with db.transaction():
        a = db.execute(
            "SELECT * FROM writing_v2_attempts WHERE id=%s FOR UPDATE SKIP LOCKED",
            (job["attempt_id"],),
        ).fetchone()
        if not a or a["abandoned_at"] or a["state"] not in ("queued", "evaluating"):
            return None
        lease = uuid4()
        row = db.execute(
            """UPDATE writing_v2_jobs SET state='running',tries=tries+1,lease=%s,
                 lease_until=now()+interval '4 minutes',updated_at=now()
               WHERE submission_id=%s AND tries<max_tries AND
               (state='queued' OR (state='running' AND lease_until<now()))
               RETURNING tries""",
            (lease, job["id"]),
        ).fetchone()
        if not row:
            db.execute(
                """UPDATE writing_v2_jobs SET state='failed',lease=NULL,lease_until=NULL,
                   error_code='interrupted' WHERE submission_id=%s AND state='running'
                   AND lease_until<now() AND tries>=max_tries""",
                (job["id"],),
            )
            if db.execute(
                "SELECT 1 FROM writing_v2_jobs WHERE submission_id=%s AND state='failed'",
                (job["id"],),
            ).fetchone():
                db.execute(
                    """UPDATE writing_v2_attempts SET state='evaluation_failed',
                       error_code='writing_evaluation_unavailable' WHERE id=%s""",
                    (a["id"],),
                )
            return None
        db.execute("UPDATE writing_v2_attempts SET state='evaluating' WHERE id=%s", (a["id"],))
        return {**job, "job_try": row["tries"]}, a, lease


def final_report(db, attempt, compiled):
    from app.assessment.diagnostics import finalize

    summary, public, feedback = compiled
    db.execute(
        """INSERT INTO writing_v2_reports(attempt_id,summary,public,feedback_provenance)
           VALUES (%s,%s,%s,%s)""",
        (attempt["id"], Jsonb(summary), Jsonb(public), Jsonb(feedback) if feedback else None),
    )
    db.execute(
        "UPDATE writing_v2_attempts SET state='complete',error_code=NULL WHERE id=%s",
        (attempt["id"],),
    )
    finalize(db, attempt["diagnostic_id"])


def close(owner, attempt):
    with get_pool().connection() as db:
        with db.transaction():
            a = repo.owned(db, owner, attempt, writable=True, lock=True)
            if a["state"] == "complete":
                return
            if a["state"] not in ("awaiting_task", "draft", "evaluation_failed"):
                raise HTTPException(409, "Wait for submitted writing to be reviewed")
            rows = load_history(db, attempt)
    skill = repo.pinned(a)
    results = [evaluation.sample(skill, r, r["decision"]) for r in rows if r["decision"]]
    pending = policy.requested(skill, results, len(rows))
    reason = "technical_failure" if a["error_code"] else "learner_stopped"
    decision = (
        pending
        if pending.status == "supported"
        else policy.Decision(
            "inconclusive", reason=reason, conflicts=pending.conflicts, missing=pending.missing
        )
    )
    compiled = report.compile_report(skill, a, decision, rows, detailed_feedback=False)
    with get_pool().connection() as db, db.transaction():
        latest = repo.owned(db, owner, attempt, writable=True, lock=True)
        if latest["state"] == "complete":
            return
        if any(latest[k] != a[k] for k in ("state", "route", "error_code")):
            raise HTTPException(409, "Writing diagnostic has changed")
        final_report(db, latest, compiled)


def set_phase(job, lease, phase):
    with get_pool().connection() as db, db.transaction():
        if not lock_worker(db, job, lease):
            return False
        db.execute(
            "UPDATE writing_v2_jobs SET phase=%s WHERE submission_id=%s AND lease=%s",
            (phase, job["id"], lease),
        )
        return True


def store_rating(db, job, lease, operation, result):
    with db.transaction():
        if not lock_worker(db, job, lease):
            return None
        value, spans, provenance = result
        db.execute(
            """INSERT INTO writing_v2_ratings(submission_id,operation,payload,spans,provenance)
               VALUES (%s,%s,%s,%s,%s)""",
            (job["id"], operation, Jsonb(value), Jsonb(spans), Jsonb(provenance)),
        )
        db.execute(
            """UPDATE writing_v2_jobs SET lease_until=now()+interval '4 minutes',updated_at=now()
               WHERE submission_id=%s AND lease=%s""",
            (job["id"], lease),
        )
        return {"payload": value, "spans": spans, "provenance": provenance}


def work(job, attempt, lease):
    skill = resolve(attempt["config"])
    with get_pool().connection() as db:
        rows = load_history(db, attempt["id"])
    current = rows[-1]
    prior = [evaluation.sample(skill, r, r["decision"]) for r in rows[:-1] if r["decision"]]
    ratings = current["ratings"]

    def get(operation, compute):
        if operation in ratings:
            return ratings[operation]
        result = compute()
        with get_pool().connection() as db:
            rated = store_rating(db, job, lease, operation, result)
        if rated:
            ratings[operation] = rated
        return rated

    def rate(operation):
        return evaluation.evaluate(skill, attempt["config"], operation, current, job)

    primary = get("evaluate", lambda: rate("evaluate"))
    if primary is None:
        return
    first_sample = evaluation.sample(skill, current, evaluation.reconcile(primary, None, [], None))
    second = None
    if policy.needs_second(first_sample, prior, str(job["id"])):
        if not set_phase(job, lease, "additional_review"):
            return
        second = get("independent_evaluation", lambda: rate("independent_evaluation"))
        if second is None:
            return
    scopes = policy.disagreements(primary["payload"], second["payload"]) if second else []
    adjudication = None
    if scopes:
        try:
            adjudication = get(
                "adjudicate",
                lambda: evaluation.adjudicate(
                    skill,
                    attempt["config"],
                    current,
                    job,
                    primary,
                    second,
                    scopes,
                ),
            )
        except provider.ProviderError as exc:
            # Preserve the disagreement even when the adjudication provider exhausts its budget.
            unavailable = (
                {"adjudication_id": None, "resolutions": []},
                {},
                {**exc.provenance, "error": exc.code},
            )
            adjudication = get("adjudicate", lambda: unavailable)
        if adjudication is None:
            return
    verdict = evaluation.reconcile(primary, second, scopes, adjudication)
    if adjudication:
        try:
            validation.rating(
                skill,
                "evaluate",
                verdict["rating"],
                {"response_id": str(job["id"]), "revision_id": current["revision_id"]},
                current["private"],
                job["original"],
                job["skipped"],
            )
        except SkillError:
            # A mix of individually valid judgments can violate cross-scope
            # constraints. Preserve both originals but withhold this sample.
            verdict["rating"] = primary["payload"]
            verdict["sources"] = {}
            verdict["dimension_sources"] = {}
            verdict["independent_spans"] = {}
            verdict["unresolved"] = scopes
    current["decision"] = verdict
    outcome = policy.requested(
        skill, [*prior, evaluation.sample(skill, current, verdict)], len(rows)
    )
    compiled = None
    if outcome.status:
        if not set_phase(job, lease, "report"):
            return
        compiled = report.compile_report(skill, attempt, outcome, rows)
    with get_pool().connection() as db, db.transaction():
        if not lock_worker(db, job, lease):
            return
        db.execute(
            "INSERT INTO writing_v2_sample_results(submission_id,decision) VALUES (%s,%s)",
            (job["id"], Jsonb(verdict)),
        )
        for observation in verdict["rating"]["competencies"]:
            cid = observation["competency_id"]
            source = verdict["sources"].get(cid, "evaluate")
            # The evidence table references the original rating, not the
            # reconciled projection with its namespaced span IDs.
            source_row = next(
                row
                for row in ratings[source]["payload"]["competencies"]
                if row["competency_id"] == cid
            )
            db.execute(
                """INSERT INTO writing_v2_evidence
                   (submission_id,attempt_id,competency_id,dimension,observation,source_operation)
                   VALUES (%s,%s,%s,%s,%s,%s)""",
                (
                    job["id"],
                    attempt["id"],
                    cid,
                    skill.competencies[cid]["dimension"],
                    Jsonb(source_row),
                    source,
                ),
            )
        db.execute(
            """UPDATE writing_v2_jobs SET state='done',lease=NULL,lease_until=NULL,updated_at=now()
               WHERE submission_id=%s""",
            (job["id"],),
        )
        if compiled:
            final_report(db, attempt, compiled)
        else:
            db.execute(
                """UPDATE writing_v2_attempts SET state='awaiting_task',route=%s,error_code=NULL
                   WHERE id=%s""",
                (Jsonb(outcome.route()), attempt["id"]),
            )


def fail(job, lease, code, error):
    with get_pool().connection() as db, db.transaction():
        if not lock_worker(db, job, lease):
            return
        db.execute(
            """UPDATE writing_v2_jobs SET state='failed',lease=NULL,lease_until=NULL,error_code=%s,
               updated_at=now() WHERE submission_id=%s""",
            (code, job["id"]),
        )
        db.execute(
            "UPDATE writing_v2_attempts SET state='evaluation_failed',error_code=%s WHERE id=%s",
            (error, job["attempt_id"]),
        )


def audit_calls(job, lease):
    def begin(operation, attempt, deadline, metadata):
        with get_pool().connection() as db, db.transaction():
            if not lock_worker(db, job, lease):
                raise provider.ProviderError("lease_lost")
            db.execute(
                """UPDATE writing_v2_jobs SET lease_until=GREATEST(
                       lease_until, clock_timestamp() + %s * interval '1 second')
                   WHERE submission_id=%s AND lease=%s""",
                (deadline + 30, job["id"], lease),
            )
            db.execute(
                """INSERT INTO writing_v2_ai_calls
                   (submission_id,job_try,operation,call_number,provenance)
                   VALUES (%s,%s,%s,%s,%s)""",
                (
                    job["id"],
                    job["job_try"],
                    operation,
                    attempt + 1,
                    Jsonb({**metadata, "validation_outcome": "interrupted_or_pending"}),
                ),
            )

    def finish(operation, attempt, metadata):
        with get_pool().connection() as db:
            db.execute(
                """UPDATE writing_v2_ai_calls SET finished_at=clock_timestamp(),provenance=%s
                   WHERE submission_id=%s AND job_try=%s AND operation=%s AND call_number=%s""",
                (Jsonb(metadata), job["id"], job["job_try"], operation, attempt + 1),
            )

    return ai.Audit(begin, finish)


def process_once():
    with get_pool().connection() as db:
        claimed = claim(db)
    if not claimed:
        return
    job, attempt, lease = claimed
    audit = ai.AUDIT.set(audit_calls(job, lease))
    try:
        work(job, attempt, lease)
    except SkillError:
        fail(job, lease, "configuration", "writing_configuration_unavailable")
    except provider.ProviderError as exc:
        fail(
            job,
            lease,
            exc.code,
            "writing_configuration_unavailable"
            if exc.code
            in (
                "configuration",
                "invalid_credentials",
                "quota_exhausted",
                "data_policy_unavailable",
                "unsupported_model",
                "unsupported_parameter",
            )
            else "writing_evaluation_unavailable",
        )
    except Exception as exc:
        LOG.error("Writing job interrupted error_type=%s", type(exc).__name__)
        fail(job, lease, "interrupted", "writing_evaluation_unavailable")
    finally:
        ai.AUDIT.reset(audit)


async def run_queue(stop, process):
    while not stop.is_set():
        try:
            await asyncio.to_thread(process)
        except Exception as exc:
            LOG.warning("Writing queue unavailable error_type=%s", type(exc).__name__)
        try:
            await asyncio.wait_for(stop.wait(), timeout=1.2)
        except TimeoutError:
            pass


async def worker(stop):
    await asyncio.gather(run_queue(stop, process_once), run_queue(stop, replenish_once))
