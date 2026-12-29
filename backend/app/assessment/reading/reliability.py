"""Persistent route cooldowns with session-level admission claims."""

from contextlib import contextmanager
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from hashlib import sha256
from math import isfinite
from time import monotonic, sleep

from app.assessment import llm_log
from app.assessment.text_ai.configuration import PERMANENT_ERRORS, ProviderError

ROUTE_FAILURES = PERMANENT_ERRORS | {
    "rate_limit", "timeout", "connection", "dns_failure", "provider_error",
    "reasoning_only_truncated", "empty_response",
}
OPERATION_RETRIES = {"content_truncated", "truncated_json"}
ROUTE_BLOCKED = {"circuit_open", "route_busy"}


def retry_after(value):
    if isinstance(value, bool):
        return 0
    try:
        seconds = float(value)
    except (ValueError, TypeError):
        try:
            seconds = (parsedate_to_datetime(str(value)) - datetime.now(UTC)).total_seconds()
        except (ValueError, TypeError, OverflowError):
            return 0
    # Keep provider timestamps representable when storing cooldowns or adding Python timedeltas.
    return min(2**31 - 1, max(0, seconds)) if isfinite(seconds) else 0


def _route_state(db, route):
    return db.execute(
        """SELECT failures,blocked,failure_code,actual_model,operation,
                  extract(epoch FROM available_at-clock_timestamp()) AS delay
           FROM reading_provider_cooldowns WHERE route=%s""",
        (route,),
    ).fetchone()


def _blocked(state, deadline, threshold):
    if not state or state["delay"] <= 0:
        return
    delay = float(state["delay"])
    if state["blocked"] or state["failures"] >= threshold or monotonic() + delay >= deadline:
        raise ProviderError("circuit_open", metadata={
            "retry_after": delay, "circuit_reason": state["failure_code"],
            "consecutive_failures": state["failures"],
            "circuit_actual_model": state["actual_model"],
            "circuit_operation": state["operation"],
        })


def check_availability(db, config, deadline, *, threshold):
    """Consult persisted route state without spending a request or taking a lease."""
    _blocked(_route_state(db, route_identity(config)), deadline, threshold)


def acquire(db, route, spacing, deadline, *, threshold=2, probe_cooldown=60, wait=sleep):
    while True:
        if monotonic() >= deadline:
            raise ProviderError("module_deadline")
        row = db.execute(
            """INSERT INTO reading_provider_cooldowns AS c(route,available_at)
               VALUES (%s,clock_timestamp()+%s*interval '1 second')
               ON CONFLICT(route) DO UPDATE SET available_at=clock_timestamp()+
                   (CASE WHEN c.blocked OR c.failures>=%s THEN greatest(%s,%s) ELSE %s END)
                   * interval '1 second'
               WHERE c.available_at<=clock_timestamp() RETURNING available_at""",
            (route, spacing, threshold, spacing, probe_cooldown, spacing),
        ).fetchone()
        if row:
            return row["available_at"]
        state = _route_state(db, route)
        _blocked(state, deadline, threshold)
        if state and state["delay"] > 0:
            with llm_log.phase("provider_cooldown", seconds=float(state["delay"])):
                wait(float(state["delay"]))


def report(
    db, route, spacing, reservation, error=None, *, base=15, threshold=2,
    cooldown=60, configuration_cooldown=900, operation=None, actual_model=None,
):
    if error is None:
        # A late success must not clear a newer reservation or another worker's Retry-After.
        db.execute(
            """UPDATE reading_provider_cooldowns SET failures=0,blocked=false,failure_code=NULL,
               actual_model=%s,operation=%s,
               available_at=clock_timestamp()+%s*interval '1 second'
               WHERE route=%s AND available_at=%s""",
            (actual_model, operation, spacing, route, reservation),
        )
    else:
        permanent = error.code in PERMANENT_ERRORS
        throttle = error.code == "rate_limit" or (
            error.code == "provider_error" and retry_after(error.metadata.get("retry_after")) > 0
        )
        limit = configuration_cooldown if permanent else cooldown
        # An upstream Retry-After can exceed our local circuit cooldown.
        hint = retry_after(error.metadata.get("retry_after"))
        db.execute(
            """UPDATE reading_provider_cooldowns SET failures=failures+1,
               blocked=%s OR failures+1 >= %s, failure_code=%s, actual_model=%s, operation=%s,
               available_at=greatest(available_at,clock_timestamp()+
                 greatest(%s,CASE WHEN %s OR failures+1 >= %s THEN %s ELSE %s END)
                 * interval '1 second')
               WHERE route=%s""",
            (
                permanent or throttle, threshold, error.code, actual_model, operation, hint,
                permanent or throttle, threshold, limit, min(base, limit), route,
            ),
        )


def route_identity(config):
    endpoint = sha256(config.endpoint.encode()).hexdigest()[:16]
    safe = config.metadata()
    return f"{safe['provider']}:{config.adapter}:{safe['requested_model']}@{endpoint}"


@contextmanager
def route_claim(db, config, *, deadline=None, wait=sleep):
    """Serialize a requested model's calls across workers, including half-open probes."""
    route = route_identity(config)
    while True:
        if deadline is not None:
            remaining = deadline - monotonic()
            if remaining <= 0:
                raise ProviderError("module_deadline")
        if db.execute(
            """SELECT pg_try_advisory_lock(14270826,
               hashtext(current_schema() || ':' || %s)) AS locked""",
            (route,),
        ).fetchone()["locked"]:
            break
        if deadline is None:
            raise ProviderError("route_busy", metadata={"retry_after": 15})
        wait(min(0.1, remaining))
    try:
        yield route
    finally:
        if not db.closed:
            db.execute(
                "SELECT pg_advisory_unlock(14270826, hashtext(current_schema() || ':' || %s))",
                (route,),
            )
