"""Record and replay the production reading lifecycle in a disposable schema."""

import argparse
import asyncio
import json
import os
from collections import Counter
from concurrent.futures import CancelledError, ThreadPoolExecutor, as_completed
from contextlib import contextmanager
from copy import deepcopy
from datetime import UTC, datetime
from pathlib import Path
from threading import Event
from uuid import UUID, uuid4

import psycopg
from fastapi import HTTPException
from psycopg import sql
from psycopg.conninfo import conninfo_to_dict, make_conninfo
from psycopg.rows import dict_row
from psycopg.types.json import Jsonb

from app.assessment.llm_log import _clean
from app.assessment.text_ai import transport
from app.assessment.text_ai.configuration import (
    ProviderError,
    credential_secrets,
    reading_providers,
)
from app.config import get_settings
from app.migrate import migrate

from . import attempt_log, bank, configuration, ledger, policy_v6
from .allocation import passage_plan
from .profiles import MODERN
from .skill import PassagePlan
from .text import ReadingError

TRACE_FORMAT = 5
BUDGET_FIELDS = (
    "reading_max_calls_per_module", "reading_max_http_attempts",
    "reading_module_deadline_seconds", "reading_passage_attempts", "reading_question_attempts",
    "reading_length_repairs", "reading_recovery_max_attempts", "reading_similarity_enabled",
    "reading_candidate_attempts", "reading_transport_retries", "reading_question_refinements",
    "reading_independent_review_attempts", "reading_suitability_attempts",
    "reading_opportunity_discovery_attempts", "reading_opportunity_review_attempts",
    "reading_passage_max_completion_tokens", "reading_questions_max_completion_tokens",
    "reading_review_max_completion_tokens",
    "reading_suitability_max_completion_tokens",
    "reading_opportunity_discovery_max_completion_tokens",
    "reading_opportunity_review_max_completion_tokens",
    "reading_free_spacing_seconds", "reading_custom_spacing_seconds",
    "reading_custom_retry_base_seconds", "reading_provider_failure_threshold",
    "reading_provider_cooldown_seconds", "reading_provider_configuration_cooldown_seconds",
)
WIRE_FIELDS = ("request_attempted", "http_attempts", "request_latency_ms", "retry_after")


class Unreplayable(ValueError):
    pass


class PartialReplay(Exception):
    pass


class WireTrace:
    """Supply recorded responses at the wire boundary, before production decoding."""

    def __init__(self, trace, *, replay, save, cancel_event=None):
        self.trace = trace
        self.replay = replay
        self.save = save
        self.exchanges = iter(trace["exchanges"])
        self.passage_plans = iter(trace["passage_plans"])
        self.candidate_ids = iter(trace["candidate_ids"])
        self.used = 0
        self.cancel_event = cancel_event

    def choose_passage(self, blueprint):
        if self.replay:
            metadata = next(self.passage_plans, None)
            if metadata is None:
                raise Unreplayable("Missing passage metadata")
            return PassagePlan.model_validate(metadata)
        metadata = passage_plan(blueprint, randomize=True)
        self.trace["passage_plans"].append(metadata.model_dump(mode="json"))
        self.save()
        return metadata

    def candidate_id(self):
        if self.replay:
            candidate_id = next(self.candidate_ids, None)
            if candidate_id is None:
                raise Unreplayable("Missing candidate identity for stable option order")
            return UUID(candidate_id)
        candidate_id = uuid4()
        self.trace["candidate_ids"].append(str(candidate_id))
        self.save()
        return candidate_id

    async def exchange(self, config, body, metadata, max_bytes, deadline):
        route = config.metadata()
        stable_route = {key: value for key, value in route.items() if key != "deadline_seconds"}
        secrets = credential_secrets(config.settings)
        request = _clean(body, secrets)
        if self.replay:
            operation = next(self.exchanges, None)
            if operation is None:
                if self.trace["finished"]:
                    raise Unreplayable("Replay requires an exchange absent from the finished trace")
                raise PartialReplay
            if operation["request"] != request or operation["route"] != stable_route:
                raise Unreplayable(
                    f"Production request or route differs at exchange {self.used + 1}"
                )
            self.used += 1
            metadata.update({key: operation["metadata"][key] for key in WIRE_FIELDS
                             if key in operation["metadata"]})
            metadata["http_status"] = operation["status"]
            if operation["error"] == "cancelled":
                raise PartialReplay
            if operation["error"]:
                raise ProviderError(operation["error"], operation.get("parameter"))
            return operation["status"], operation["response"].encode("utf-8", "surrogateescape")

        operation = {
            "request": request, "route": stable_route, "error": None,
            "status": None, "response": None,
        }
        try:
            request = transport._exchange(config, body, metadata, max_bytes, deadline)
            if self.cancel_event is None:
                status, response = await request
            else:
                task = asyncio.create_task(request)
                try:
                    while not self.cancel_event.is_set():
                        done, _ = await asyncio.wait((task,), timeout=0.1)
                        if done:
                            break
                    if self.cancel_event.is_set():
                        raise CancelledError
                    status, response = task.result()
                finally:
                    if not task.done():
                        task.cancel()
                    await asyncio.gather(task, return_exceptions=True)
            operation.update(
                status=status,
                response=_clean(bytes(response).decode("utf-8", "surrogateescape"), secrets),
            )
            return status, response
        except ProviderError as exc:
            operation.update(error=exc.code, parameter=exc.parameter,
                             status=metadata.get("http_status"))
            raise
        except CancelledError:
            operation["error"] = "cancelled"
            raise
        except Exception as exc:
            operation["error"] = type(exc).__name__
            raise
        finally:
            operation["metadata"] = {key: metadata[key] for key in WIRE_FIELDS if key in metadata}
            self.trace["exchanges"].append(operation)
            self.used += 1
            self.save()


def load_trace(directory):
    try:
        trace = json.loads((directory / "trace.json").read_text(encoding="utf-8"))
        if (
            trace["format"] != TRACE_FORMAT
            or trace["snapshot"]["skill_version"] != MODERN.skill_version
            or trace["blueprint"] not in policy_v6.BLUEPRINTS
            or not isinstance(trace["finished"], bool)
            or not isinstance(trace["candidate_ids"], list)
            or not isinstance(trace["passage_plans"], list)
            or not isinstance(trace["exchanges"], list)
            or trace["entry_point"] not in {"generate", "resume_review"}
            or set(trace["budgets"]) != set(BUDGET_FIELDS)
            or (trace["entry_point"] == "resume_review" and not trace["pending"])
        ):
            raise Unreplayable("Trace lacks a supported v2.6.0 lifecycle context")
        try:
            configuration.resolve(trace["snapshot"], "en", bank.RUBRIC)
        except HTTPException as exc:
            raise Unreplayable("Trace blueprint configuration is stale or unavailable") from exc
        if trace["entry_point"] == "resume_review" and (
            trace["pending"]["provenance"]["review_input"]["config"] != trace["snapshot"]
        ):
            raise Unreplayable("Pending checkpoint does not match the recorded configuration")
        for candidate_id in trace["candidate_ids"]:
            UUID(candidate_id)
        for metadata in trace["passage_plans"]:
            PassagePlan.model_validate(metadata)
        for exchange in trace["exchanges"]:
            if (
                not isinstance(exchange["request"], dict)
                or not isinstance(exchange["route"], dict)
                or not isinstance(exchange["metadata"], dict)
                or (
                    not isinstance(exchange["error"], str)
                    and (not isinstance(exchange["status"], int)
                         or not isinstance(exchange["response"], str))
                )
            ):
                raise Unreplayable("Trace lacks a complete request or response")
        return trace
    except Unreplayable:
        raise
    except (OSError, KeyError, TypeError, AttributeError, ValueError) as exc:
        raise Unreplayable("Missing or incomplete v2.6.0 trace.json") from exc


@contextmanager
def disposable_schema(dsn):
    connection = conninfo_to_dict(dsn)
    host = connection.get("host", "")
    if (
        connection.get("service") or connection.get("hostaddr")
        or (not host.startswith("/") and host not in {"127.0.0.1", "::1"}) or "," in host
    ):
        raise ValueError("Provide an explicit disposable local PostgreSQL DSN")
    schema = f"reading_diagnostic_{uuid4().hex}"
    identifier = sql.Identifier(schema)
    with psycopg.connect(dsn, autocommit=True, connect_timeout=3) as base:
        base.execute(sql.SQL("CREATE SCHEMA {}").format(identifier))
        try:
            isolated = make_conninfo(dsn, options=f"-c search_path={schema}")
            migrate(isolated)
            yield isolated
        finally:
            base.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(identifier))


@contextmanager
def disposable_bank(dsn):
    with disposable_schema(dsn) as isolated:
        with psycopg.connect(isolated, autocommit=True, row_factory=dict_row) as db:
            yield db


def checkpoint(db, row):
    """Restore only the saved pending row into the empty diagnostic bank."""
    pending = deepcopy(row["provenance"])
    if (
        row["skill_version"] != MODERN.skill_version
        or pending["outcome"] != "review_pending"
        or pending.get("semantic_required")
    ):
        raise Unreplayable("Checkpoint is not a self-contained modern pending candidate")
    journal = attempt_log.AttemptLog.create(
        get_settings().reading_attempt_log_directory,
        parent=pending.get("attempt_log_id"), reading_skill_version=row["skill_version"],
        blueprint_version=row["blueprint_version"], cefr_level=row["blueprint_id"],
        language=row["language"],
    )
    try:
        journal.event("review", "diagnostic-checkpoint", status="passed",
                      data={"candidate": row["candidate"], "review_input": pending["review_input"]},
                      section="Question generation")
        journal.finish("pending", provenance=pending)
    finally:
        journal.close()
    pending["attempt_log_id"] = journal.id
    db.execute(
        """INSERT INTO reading_modules (id,language,blueprint_id,blueprint_version,
           skill_version,blueprint_hash,status,generated_at,provenance)
           VALUES (%s,%s,%s,%s,%s,%s,'candidate',%s,%s)""",
        (row["id"], row["language"], row["blueprint_id"], row["blueprint_version"],
         row["skill_version"], row["blueprint_hash"], row["generated_at"], Jsonb(pending)),
    )
    db.execute(
        """UPDATE reading_modules SET status='validating',candidate=%s,blind_review=%s
           WHERE id=%s""",
        (Jsonb(row["candidate"]), Jsonb(row["blind_review"]), row["id"]),
    )


def outcome(row, *, partial=False):
    provenance = row["provenance"] if row else {}
    stages = provenance.get("stages", {})
    defects = provenance.get("defects", [])
    calls = provenance.get("calls", [])
    current = calls[-1] if calls else {}
    verified_review = stages.get("review") in {"passed", "advisory"}
    category = defects[0].get("category") if defects else None
    status = row["status"] if row else None
    bank_approved = status == "accepted" and stages.get("bank_acceptance") == "passed"
    if bank_approved:
        verdict = "completed_isolated_approval"
    elif status == "validating" and (partial or provenance.get("outcome") == "review_pending"):
        verdict = "awaiting_independent_review"
    elif partial:
        verdict = "partial_replay"
    elif category in {"educational", "structural", "contract"}:
        verdict = f"blocking_{category}_defect"
    elif category == "execution":
        verdict = "provider_failure"
    elif stages.get("educational_validation") == "passed":
        verdict = "locally_valid_candidate"
    else:
        verdict = provenance.get("outcome", "incomplete")
    allocation = provenance.get("opportunity_plan") or {}
    frozen_allocations = (provenance.get("review_input") or {}).get("allocations", ())
    difficulty_counts = Counter(
        band for plan in frozen_allocations for band in plan.get("difficulties", ())
    )
    format_counts = Counter(
        family for plan in frozen_allocations for family in plan.get("families", ())
    )
    return {
        "outcome": verdict, "partial": partial,
        "blueprint_id": row.get("blueprint_id") if row else None,
        "blueprint_version": row.get("blueprint_version") if row else None,
        "blueprint_hash": row.get("blueprint_hash") if row else None,
        "response_decoded": current.get("response_json_decoded", False),
        "schema_valid": current.get("schema_valid", False),
        "slot_plan_valid": stages.get("questions_draft") == "passed",
        "allocation_valid": stages.get("educational_validation") == "passed",
        "difficulty_counts": dict(difficulty_counts) or allocation.get("difficulty_counts", {}),
        "format_counts": dict(format_counts) or allocation.get("format_counts", {}),
        "allocation_deficits": next((
            defect["observed"]["content_plan_revision"] for defect in defects
            if isinstance(defect.get("observed"), dict)
            and "content_plan_revision" in defect["observed"]
        ), None),
        "passage_valid": stages.get("passage_length_check") == "passed",
        "questions_projected": stages.get("assembly") == "passed",
        "evidence_validated": stages.get("educational_validation") == "passed",
        "independent_review_passed": verified_review,
        "approval_prerequisites_satisfied": verified_review and (
            stages.get("educational_validation") == "passed"
        ),
        "bank_approval_completed": bank_approved,
        "provider_failure": category == "execution",
        "resource_accounting": {
            "content_operations": provenance.get("content_operations"),
            "request_budget_used": provenance.get("request_budget_used"),
            "call_counts": provenance.get("trace_call_counts", provenance.get("call_counts")),
            "trace_usage": provenance.get("trace_usage"),
        },
        "stages": stages, "defects": defects,
        "first_failing_stage": defects[0].get("stage") if defects else None,
        "recovery": provenance.get("recovery"),
    }


def run(db, trace, *, replay, save=lambda: None, provider_db=None, cancel_event=None):
    wire = WireTrace(trace, replay=replay, save=save, cancel_event=cancel_event)
    content = bank.ConfiguredContent(
        exchange=wire.exchange, replay=replay, provider_db=provider_db, cancel_event=cancel_event,
    )
    partial = False
    failure = None
    result = None
    try:
        if trace["entry_point"] == "resume_review":
            row = trace["pending"]
            checkpoint(db, row)
            result = bank.resume_review(
                db, row["id"], content, candidate_id_factory=wire.candidate_id,
            )
        else:
            result = bank.generate(
                db, "en", trace["blueprint"], content, snapshot=Jsonb(trace["snapshot"]),
                choose_passage=wire.choose_passage, candidate_id_factory=wire.candidate_id,
                session_id=trace.get("session_id"),
            )
    except PartialReplay:
        partial = True
    except CancelledError:
        if cancel_event is None:
            raise
        failure = ("cancelled", "cancelled")
    except Exception as exc:
        if cancel_event is None:
            raise
        failure = ("session_error", _configuration_failure(exc))
    if replay and wire.used != len(trace["exchanges"]):
        raise Unreplayable("Recorded exchanges remain after the production lifecycle stopped")
    rows = db.execute("SELECT * FROM reading_modules ORDER BY generated_at,id").fetchall()
    row = rows[-1] if rows else None
    summary = outcome(row, partial=partial)
    summary.update(_trace_blueprint(trace))
    summary["operation_ledger"] = ledger.campaign(rows)
    if result:
        summary["reasons"] = list(result.reasons)
    if failure:
        summary.update(outcome=failure[0], reasons=[failure[1]])
    if not replay:
        trace["finished"] = failure is None
        trace["summary"] = summary
        trace["candidates"] = [{key: item[key] for key in (
            "id", "skill_version", "blueprint_version", "blueprint_hash", "status", "provenance",
            "candidate", "blind_review", "public_module", "frozen_keys",
        )} for item in rows]
        if row and row["provenance"].get("outcome") == "review_pending":
            trace["pending"] = {key: row[key] for key in (
                "id", "language", "blueprint_id", "blueprint_version", "skill_version",
                "blueprint_hash", "generated_at", "provenance", "candidate", "blind_review",
            )}
        save()
    return summary


def _trace_blueprint(trace):
    snapshot = trace.get("snapshot", {})
    return {
        "blueprint_id": trace["blueprint"],
        "blueprint_version": snapshot.get("blueprint_version"),
        "blueprint_hash": snapshot.get("blueprint_hashes", {}).get(trace["blueprint"]),
    }


def _configuration_failure(exc):
    if isinstance(exc, ReadingError):
        return str(exc)
    if isinstance(exc, HTTPException) and exc.detail == configuration.CONFIGURATION_UNAVAILABLE:
        return "incompatible_configuration"
    return type(exc).__name__


def new_trace(settings, blueprint, *, config=None):
    config = config if config is not None else configuration.current_config("en")
    return {
        "format": TRACE_FORMAT, "finished": False, "entry_point": "generate",
        "recorded_at": datetime.now(UTC).isoformat(),
        "blueprint": blueprint,
        "snapshot": config.model_dump(mode="json"),
        "budgets": {key: getattr(settings, key) for key in BUDGET_FIELDS},
        "passage_plans": [], "exchanges": [], "candidate_ids": [],
    }


def save_trace(directory, trace, secrets):
    temporary = directory / ".trace.json.tmp"
    temporary.write_text(
        json.dumps(_clean(trace, secrets), default=str, indent=2), encoding="utf-8",
    )
    temporary.replace(directory / "trace.json")


def run_campaign(dsn, directory, *, cancel_events=None):
    """Run each level in its own disposable bank and share only provider admission."""
    settings = get_settings()
    secrets = credential_secrets(settings)
    zone = attempt_log.zone_name()
    campaign_id = str(uuid4())
    started = attempt_log.stamp(zone)
    config = configuration.current_config("en")
    directory.mkdir(mode=0o700, parents=True, exist_ok=False)
    cancel_events = cancel_events or {}
    controls = {level: cancel_events.get(level, Event()) for level in policy_v6.BLUEPRINTS}

    def session(level, provider_dsn):
        started = attempt_log.stamp(zone)
        session_id = str(uuid4())
        artifacts = directory / f"{level.lower()}-{session_id}"
        trace = {"session_id": session_id, "campaign_id": campaign_id, "started": started}

        def save():
            save_trace(artifacts, trace, secrets)

        try:
            artifacts.mkdir(mode=0o700)
            trace.update(new_trace(settings, level, config=config))
            save()
            if controls[level].is_set():
                raise CancelledError
            with (
                disposable_bank(dsn) as db,
                psycopg.connect(provider_dsn, autocommit=True, row_factory=dict_row) as provider_db,
            ):
                summary = run(
                    db, trace, replay=False, save=save,
                    provider_db=provider_db, cancel_event=controls[level],
                )
        except Exception as exc:
            summary = outcome(None)
            if isinstance(exc, CancelledError):
                summary.update(outcome="cancelled", reasons=["cancelled"])
            else:
                summary.update(outcome="session_error", reasons=[_configuration_failure(exc)])
            summary["operation_ledger"] = ledger.campaign([])
        trace.update(completed=attempt_log.stamp(zone), summary=summary)
        try:
            save()
        except OSError as exc:
            summary["artifact_error"] = type(exc).__name__
        trace_path = artifacts / "trace.json"
        return {
            "session_id": session_id, "level": level, "started": started,
            "completed": trace["completed"],
            "trace": str(trace_path.relative_to(directory)) if trace_path.is_file() else None,
            **summary,
            "blueprint_id": level,
            "blueprint_version": config.blueprint_version,
            "blueprint_hash": config.blueprint_hashes[level],
            "attempts": [
                {
                    "candidate_id": str(row["id"]), "status": row["status"],
                    "attempt_id": row["provenance"].get("attempt_log_id"),
                    "blueprint_version": row["blueprint_version"],
                    "blueprint_hash": row["blueprint_hash"],
                    "candidate_attempt": row["provenance"].get("candidate_attempt"),
                    "refinement_attempt": row["provenance"].get("refinement_attempt"),
                    **ledger.passage_word_counts(row["provenance"].get("calls", [])),
                    "stages": row["provenance"].get("stages", {}),
                    "defects": row["provenance"].get("defects", []),
                }
                for row in trace.get("candidates", [])
            ],
        }

    results = {}
    with disposable_schema(dsn) as provider_dsn, ThreadPoolExecutor(
        max_workers=min(len(controls), settings.reading_generation_concurrency),
        thread_name_prefix="reading-campaign",
    ) as executor:
        sessions = {executor.submit(session, level, provider_dsn): level for level in controls}
        try:
            for future in as_completed(sessions):
                results[sessions[future]] = future.result()
        except KeyboardInterrupt:
            for control in controls.values():
                control.set()
            for future, level in sessions.items():
                results[level] = future.result()

    approved = sum(result["bank_approval_completed"] for result in results.values())
    status = {0: "failed", len(controls): "approved"}.get(approved, "partial_success")
    report = _clean({
        "campaign_id": campaign_id, "status": status, "started": started,
        "completed": attempt_log.stamp(zone), "approved_sessions": approved,
        "bank_approval_completed": status == "approved",
        "sessions": {level: results[level] for level in controls},
    }, secrets)
    (directory / "campaign.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    sections = [
        "# Reading assessment campaign",
        f"Campaign {campaign_id} ran from {started['display']} "
        f"to {report['completed']['display']}. "
        f"Status **{status}**. Approved {approved} of {len(controls)} sessions.",
    ]
    for level, result in report["sessions"].items():
        sections.extend([
            f"## {level}",
            f"Session {result['session_id']} ran from {result['started']['display']} "
            f"to {result['completed']['display']}. Outcome **{result['outcome']}**.",
            f"Blueprint `{result['blueprint_version']}` with SHA-256 `{result['blueprint_hash']}`.",
        ])
        if result["trace"]:
            sections.append(f"[Session trace]({result['trace']})")
        for reason in result.get("reasons", []):
            sections.append(f"Recorded reason `{reason}`.")
        if result["attempts"]:
            rows = [
                "| Candidate ID | Attempt ID | Blueprint version | SHA-256 | "
                "Initial words | Final words | Status |",
                "| --- | --- | --- | --- | ---: | ---: | --- |",
            ]
            for attempt in result["attempts"]:
                initial = attempt["initial_words"]
                final = attempt["final_words"]
                rows.append(
                    f"| {attempt['candidate_id']} | {attempt['attempt_id']} | "
                    f"{attempt['blueprint_version']} | `{attempt['blueprint_hash']}` | "
                    f"{initial if initial is not None else '—'} | "
                    f"{final if final is not None else '—'} | {attempt['status']} |",
                )
            sections.append("\n".join(rows))
        counts = result["operation_ledger"]["retry_counters"]
        sections.append("\n".join(
            f"- {kind.replace('_', ' ').capitalize()} `{count}`" for kind, count in counts.items()
        ))
    (directory / "README.md").write_text("\n\n".join(sections) + "\n", encoding="utf-8")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--replay", type=Path, metavar="ARTIFACT_DIRECTORY")
    mode.add_argument("--live", action="store_true")
    parser.add_argument("--artifacts", type=Path, help="New private directory for a live recording")
    parser.add_argument("--recover-from", type=Path, help="Saved pending checkpoint for a live run")
    parser.add_argument("--database", default=os.environ.get("PROFILE_TEST_DATABASE_URL"),
                        help="Disposable local Unix-socket PostgreSQL DSN")
    levels = parser.add_mutually_exclusive_group()
    levels.add_argument("--blueprint", choices=policy_v6.BLUEPRINTS)
    levels.add_argument(
        "--campaign", action="store_true", help="Run B2 and C1 as independent sessions",
    )
    args = parser.parse_args()
    settings = get_settings()
    try:
        configuration.require_active_skill(settings.reading_timed_skill)
        if args.replay:
            if args.artifacts or args.recover_from or args.campaign:
                parser.error("--replay uses only its recorded lifecycle context")
            trace = load_trace(args.replay)
            if trace["budgets"] != {key: getattr(settings, key) for key in BUDGET_FIELDS}:
                raise Unreplayable("Restore the recorded resource and recovery settings")
        else:
            if os.environ.get("RUN_LIVE_AI_TESTS") != "1":
                parser.error("Live diagnostic requires RUN_LIVE_AI_TESTS=1")
            if not args.artifacts:
                parser.error("--live requires a new --artifacts directory")
            if args.campaign and args.recover_from:
                parser.error("--campaign starts fresh sessions for both levels")
            trace = (
                new_trace(settings, args.blueprint or policy_v6.DEFAULT_BLUEPRINT)
                if not args.campaign else None
            )
            if args.recover_from:
                prior = load_trace(args.recover_from)
                if not prior.get("pending"):
                    raise Unreplayable("Recording has no pending candidate")
                trace.update(entry_point="resume_review", pending=prior["pending"],
                             blueprint=prior["blueprint"], snapshot=prior["snapshot"])
        if "fixture" in reading_providers(settings):
            parser.error("Wire diagnostics require configured non-fixture routes")
        if not args.database:
            parser.error("Specify a disposable local PostgreSQL DSN with --database")

        if args.campaign:
            report = run_campaign(args.database, args.artifacts)
        else:
            if args.live:
                args.artifacts.mkdir(mode=0o700, parents=True, exist_ok=False)

            def save():
                if args.live:
                    save_trace(args.artifacts, trace, credential_secrets(settings))

            with disposable_bank(args.database) as db:
                report = run(db, trace, replay=bool(args.replay), save=save)
    except Unreplayable as exc:
        parser.exit(2, f"Unreplayable: {exc}\n")
    except (KeyError, OSError, TypeError, ValueError, psycopg.Error) as exc:
        parser.exit(
            2, f"Diagnostic could not run ({type(exc).__name__}). Check trace and database.\n",
        )
    print(json.dumps(report, indent=2))
    return 0 if report["bank_approval_completed"] else 1
