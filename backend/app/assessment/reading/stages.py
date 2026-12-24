"""Transactional delivery, exposure and objective stage scoring."""

from uuid import uuid4

from fastapi import HTTPException
from psycopg.types.json import Jsonb

from app.assessment import llm_log
from app.assessment.reading import policy, policy_v6
from app.assessment.reading.configuration import CONFIGURATION_UNAVAILABLE, resolve
from app.assessment.reading.contracts import (
    RUBRIC,
    Missing,
    ModuleEvidence,
    ReadingResult,
    ReadingView,
    StageSubmission,
)
from app.assessment.reading.text import ReadingError
from app.footprints import footprint, traced

BANK_UNAVAILABLE = "Reading content unavailable"
TECHNICALLY_MISSING = "Reading responses technically missing"


@traced
def _owned(db, owner, attempt, *, writable=False):
    from app.assessment.repository import owned

    row = owned(db, owner, attempt, lock=True, writable=writable)
    if row["rubric_version"] != RUBRIC:
        raise HTTPException(404, "Reading module attempt not found")
    if writable and row["reading_abandoned_at"]:
        raise HTTPException(409, "Reading attempt is archived")
    return row


@traced
def _active(db, attempt, *, lock_modules=False):
    return db.execute(
        """SELECT d.*, m.invalidated_at, m.public_module, m.provenance,
                  (reading_module_compatible(m, a.reading_config) AND (
                       d.submitted_at IS NULL OR (
                          d.routing_policy=a.reading_config->>'routing_policy'
                          AND d.scoring_policy=a.reading_config->>'scoring_policy'
                       )
                  )) AS compatible
           FROM reading_deliveries d JOIN reading_modules m ON m.id=d.module_id
           JOIN assessment_attempts a ON a.id=d.attempt_id
           WHERE d.attempt_id=%s AND d.voided_at IS NULL ORDER BY d.stage"""
        + (" FOR SHARE OF m" if lock_modules else ""),
        (attempt,),
    ).fetchall()


@traced
def _route(rows):
    if not rows:
        return 1, "screening", "initial_screening"
    last = rows[-1]
    if last["submitted_at"] is None:
        return last["stage"], last["blueprint_id"], last["routing_reason"]
    return last["stage"] + 1, last["next_blueprint"], last["next_reason"]


def _previous_invalid(rows):
    return next((row["stage"] for row in rows if row["invalidated_at"]), None)


@traced
def _runtime(a, rows):
    runtime = resolve(a["reading_config"], a["language"], a["rubric_version"])
    if any(not row["compatible"] for row in rows):
        raise HTTPException(409, CONFIGURATION_UNAVAILABLE)
    return runtime


@traced
def view(db, a, *, review_available, group_archived=False):
    if (a["reading_config"] or {}).get("snapshot_version") in (4, policy_v6.SNAPSHOT):
        from . import phases

        return phases.view(db, a, review_available, group_archived)
    adaptive = (a["reading_config"] or {}).get("snapshot_version") == 3
    timed = adaptive or (a["reading_config"] or {}).get("snapshot_version") == 2
    meta = {"version": 3, "max_units": 50} if timed else {}
    if adaptive:
        meta.update(max_stages=3, max_units=24)
    if a["state"] == "complete":
        if adaptive and review_available:
            from .reports import report_view

            meta.update(report_view(db, a["id"]))
        result = ReadingResult.model_validate(a["reading_result"])
        return ReadingView(
            stage=len(result.modules),
            state="archived" if group_archived else "complete",
            completed_units=sum(
                sum(m.passage_totals or [policy.STAGE_UNITS]) for m in result.modules
            ),
            **meta,
            result=result if review_available else None,
        )
    rows = _active(db, a["id"])
    invalid = _previous_invalid(rows)
    current = rows[-1] if rows and rows[-1]["submitted_at"] is None else None
    stage, _, _ = _route(rows)
    scored = sum(
        len(r["unit_ids"])
        for r in rows
        if r["submitted_at"] is not None and (invalid is None or r["stage"] < invalid)
    )
    if group_archived or a["reading_abandoned_at"]:
        return ReadingView(stage=min(stage, 4), state="archived", completed_units=scored)
    try:
        runtime = _runtime(a, rows)
    except HTTPException:
        footprint("reading.view.configuration_unavailable")
        return ReadingView(
            stage=min(stage, 4), state="configuration_unavailable", completed_units=scored
        )
    if invalid is not None:
        footprint("reading.view.technically_missing")
        return ReadingView(stage=invalid, state="technically_missing", completed_units=scored)
    if current:
        if timed:
            from .sessions import session_view

            return session_view(db, current, scored, adaptive=adaptive)
        return ReadingView(
            stage=stage,
            state="in_progress",
            completed_units=scored,
            delivery_id=current["id"],
            module=runtime.output.public.model_validate(current["public_module"]),
        )
    return ReadingView(
        stage=stage,
        state="ready_to_assign",
        completed_units=scored,
        **meta,
        submission_reason=rows[-1]["submission_reason"] if rows else None,
    )


@traced
def archived(db, owner, attempt):
    with db.transaction():
        a = _owned(db, owner, attempt)
        if a["state"] == "complete" or a["diagnostic_id"] is not None:
            raise HTTPException(409, "Only unfinished individual reading attempts can be archived")
        if (a["reading_config"] or {}).get("snapshot_version") == 4:
            from . import phases

            if phases.abandon(db, a):
                return
        if not a["reading_abandoned_at"]:
            db.execute(
                "UPDATE assessment_attempts SET reading_abandoned_at=now() WHERE id=%s", (attempt,)
            )


@traced
def _pick(db, a, blueprint_id, previous, missing_groups, *, real_only=False):
    prior_genres = [p["genre"] for row in previous for p in row["public_module"]["passages"]]
    prior_topics = [p["topic"] for row in previous for p in row["public_module"]["passages"]]
    return db.execute(
        """SELECT m.id,m.passage_hashes,m.semantic_clusters,m.public_module
           FROM reading_modules m
           WHERE m.language=%s AND m.blueprint_id=%s AND m.blueprint_version=%s
              AND m.status='accepted' AND reading_module_compatible(m, %s)
              AND (NOT %s OR NOT coalesce((m.provenance->>'fixture')::boolean,false))
             AND NOT EXISTS (
                 SELECT 1 FROM reading_deliveries e WHERE e.profile_id=%s AND e.language=m.language
                 AND (e.module_id=m.id OR e.passage_hashes && m.passage_hashes
                      OR e.semantic_clusters && m.semantic_clusters)
             )
           ORDER BY (SELECT count(*) FROM jsonb_array_elements(m.public_module->'scoring_units') u
               WHERE u->>'competency'=ANY(%s::text[])) DESC,
               (SELECT count(*) FROM jsonb_array_elements(m.public_module->'passages') p
               WHERE p->>'genre'=ANY(%s::text[]) OR p->>'topic'=ANY(%s::text[])), random()
            LIMIT 1"""
        + ("" if real_only else " FOR SHARE OF m"),
        (
            a["language"],
            blueprint_id,
            a["reading_config"]["blueprint_version"],
            Jsonb(a["reading_config"]),
            real_only,
            a["profile_id"],
            sorted({competency for group in missing_groups for competency in group}),
            prior_genres,
            prior_topics,
        ),
    ).fetchone()


def waiting_attempts(db, language, snapshot):
    """Unassigned stages are durable demand, including after a worker restart."""
    return db.execute(
        """SELECT DISTINCT a.id, a.profile_id, a.language, a.reading_config,
                  coalesce(last_stage.next_blueprint, 'screening') AS blueprint,
                  EXISTS(SELECT FROM reading_phases WHERE attempt_id=a.id AND stage=1
                         AND submitted_at IS NOT NULL) AS probe
           FROM assessment_attempts a
           LEFT JOIN diagnostics g ON g.id=a.diagnostic_id
           LEFT JOIN LATERAL (
               SELECT next_blueprint FROM reading_deliveries
               WHERE attempt_id=a.id AND voided_at IS NULL ORDER BY stage DESC LIMIT 1
           ) last_stage ON true
           WHERE a.language=%s AND a.reading_config=%s AND a.state='generating'
             AND a.reading_abandoned_at IS NULL AND g.abandoned_at IS NULL
             AND g.completed_at IS NULL ORDER BY a.id""",
        (language, snapshot),
    ).fetchall()


def waiting_blueprints(db, language, snapshot):
    waiting = waiting_attempts(db, language, snapshot)
    if snapshot.obj.get("snapshot_version") in (4, policy_v6.SNAPSHOT):
        from . import prefetch

        gaps = set()
        for a in waiting:
            if a["probe"]:
                if not prefetch.supply(db, a, ["A2"]):
                    gaps.add("A2")
            elif not prefetch.pair(db, a):
                gaps.update(["B2", "C1"])
        return gaps
    gaps = set()
    for attempt in waiting:
        blueprint = attempt["blueprint"]
        if blueprint not in gaps and not _pick(db, attempt, blueprint, [], [], real_only=True):
            gaps.add(blueprint)
    return gaps


@traced
@llm_log.workflow("reading")
def assign(db, owner, attempt, stage):
    llm_log.bind(operation="assignment", stage=stage)
    unavailable = False
    with db.transaction():
        a = _owned(db, owner, attempt, writable=True)
        if (a["reading_config"] or {}).get("snapshot_version") in (4, policy_v6.SNAPSHOT):
            from . import phases

            return phases.assign(db, a, stage)
        if a["state"] == "complete":
            return
        rows = _active(db, attempt, lock_modules=True)
        runtime = _runtime(a, rows)
        if runtime.config.snapshot_version == 3 and stage > 3:
            raise HTTPException(422, "Invalid adaptive reading stage")
        invalid = _previous_invalid(rows)
        if invalid is not None:
            footprint("reading.assign.void_invalid_deliveries")
            # Keep all old exposures and answers. A replacement gets a new immutable delivery.
            db.execute(
                """UPDATE reading_deliveries SET voided_at=now(),void_reason=%s
                   WHERE attempt_id=%s AND stage>=%s AND voided_at IS NULL""",
                (TECHNICALLY_MISSING, attempt, invalid),
            )
            db.execute("UPDATE assessment_attempts SET state='generating' WHERE id=%s", (attempt,))
            rows = [r for r in rows if r["stage"] < invalid]
        expected, blueprint, reason = _route(rows)
        if stage != expected or blueprint is None or any(r["stage"] == stage for r in rows):
            footprint("reading.assign.noop")
            return
        missing_groups = next(
            (
                r["evidence"]["competency_groups_not_supported"]
                for r in reversed(rows)
                if r["blueprint_id"] == blueprint
                and r["evidence"]["classification"] == "strong_unsupported"
            ),
            [],
        )
        # A combined and standalone reading can coexist. Serialize their exposure selection.
        db.execute(
            "SELECT id FROM language_profiles WHERE id=%s FOR NO KEY UPDATE", (a["profile_id"],)
        )
        llm_log.bind(blueprint=blueprint, language=runtime.config.language)
        with llm_log.phase("bank_lookup"):
            chosen = _pick(db, a, blueprint, rows, missing_groups)
        if chosen is None:
            footprint("reading.assign.bank_exhausted")
            if runtime.config.snapshot_version == 3:
                # The generating attempt is durable demand for the bank worker.
                llm_log.event("awaiting_content")
                return "waiting_for_content"
            llm_log.event("bank_exhausted", failed=True)
            unavailable = True
        else:
            footprint("reading.assign.persist_delivery")
            public = runtime.output.public.model_validate(chosen["public_module"])
            timing = runtime.config.timing_policy
            duration = None
            extra = 0
            if timing:
                accommodation = db.execute(
                    "SELECT extra_percent FROM reading_accommodations WHERE profile_id=%s",
                    (a["profile_id"],),
                ).fetchone()
                extra = accommodation["extra_percent"] if accommodation else 0
                duration = runtime.routing.DURATIONS[blueprint] * (100 + extra) // 100
            db.execute(
                """INSERT INTO reading_deliveries(
                   id,attempt_id,profile_id,language,stage,module_id,blueprint_id,
                   passage_ids,unit_ids,passage_hashes,semantic_clusters,routing_reason,prior_evidence,
                   timing_policy,duration_seconds,extra_percent)
                   VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                (
                    uuid4(),
                    attempt,
                    a["profile_id"],
                    a["language"],
                    stage,
                    chosen["id"],
                    blueprint,
                    [p.id for p in public.passages],
                    [u.id for u in public.scoring_units],
                    chosen["passage_hashes"],
                    chosen["semantic_clusters"],
                    reason,
                    Jsonb([r["evidence"] for r in rows]),
                    timing,
                    duration,
                    extra,
                ),
            )
            db.execute(
                "UPDATE assessment_attempts SET state='awaiting_answer' WHERE id=%s", (attempt,)
            )
    if unavailable:
        raise HTTPException(503, BANK_UNAVAILABLE)


@traced
def _changed_boundary(db, attempt, modules, routing):
    current = {module.stage: module for module in modules}
    replaced = set()
    for row in db.execute(
        """SELECT stage,evidence FROM reading_deliveries
           WHERE attempt_id=%s AND voided_at IS NOT NULL AND submitted_at IS NOT NULL""",
        (attempt,),
    ).fetchall():
        old = ModuleEvidence.model_validate(row["evidence"])
        new = current.get(old.stage)
        if new and old.stage == 1:
            original_route = routing.screening_route(old)
            replacement_route = routing.screening_route(new)
            if original_route != replacement_route:
                replaced.add(replacement_route[0])
        if (
            new
            and old.band
            and (new.band, new.classification, new.supported)
            != (old.band, old.classification, old.supported)
        ):
            replaced.add(old.band)
    return replaced


@traced
def submit(db, owner, attempt, stage, body: StageSubmission | None):
    from app.assessment.diagnostics import finalize

    with db.transaction():
        a = _owned(db, owner, attempt, writable=True)
        rows = _active(db, attempt, lock_modules=True)
        runtime = _runtime(a, rows) if a["state"] != "complete" else None
        if _previous_invalid(rows) is not None and a["state"] != "complete":
            raise HTTPException(409, TECHNICALLY_MISSING)
        row = next(
            (
                r
                for r in rows
                if r["stage"] == stage and (body is None or r["id"] == body.delivery_id)
            ),
            None,
        )
        if row is None:
            footprint("reading.submit.delivery_changed")
            raise HTTPException(409, "Reading assignment changed. Reload the attempt")
        if bool(row["timing_policy"]) != (body is None):
            raise HTTPException(409, "Use the assigned reading protocol")
        if body is None:
            frozen = db.execute(
                "SELECT * FROM reading_submissions WHERE delivery_id=%s", (row["id"],)
            ).fetchone()
            if not frozen:
                raise HTTPException(409, "No frozen reading submission")
            responses = frozen["responses"]
            reason = frozen["reason"]
            submitted_at = frozen["submitted_at"]
        else:
            responses = body.model_dump(mode="json")["responses"]
            reason = submitted_at = None
        if row["submitted_at"] is not None:
            if row["responses"] != responses:
                footprint("reading.submit.replay_conflict")
                raise HTTPException(409, "Submitted answers are immutable")
            footprint("reading.submit.identical_replay")
            return
        if runtime is None or row != rows[-1] or a["state"] != "awaiting_answer":
            footprint("reading.submit.stage_closed")
            raise HTTPException(409, "Reading stage is not accepting responses")
        unit_ids = set(row["unit_ids"])
        if set(responses) - unit_ids:
            footprint("reading.submit.unknown_unit")
            raise HTTPException(422, "Unknown reading scoring unit")
        if unit_ids - set(responses) or any(
            isinstance(v, Missing) for v in (body.responses.values() if body else [])
        ):
            footprint("reading.submit.incomplete_responses")
            raise HTTPException(409, TECHNICALLY_MISSING)
        footprint("reading.submit.load_scoring_keys")
        public = runtime.output.public.model_validate(row["public_module"])
        key_row = db.execute(
            "SELECT frozen_keys FROM reading_modules WHERE id=%s", (row["module_id"],)
        ).fetchone()
        frozen_keys = runtime.output.keys.validate_python(key_row["frozen_keys"])
        keys = {key.unit_id: key for key in frozen_keys}
        try:
            scores = runtime.scoring.score(public, keys, body.responses if body else responses)
        except ReadingError:
            raise HTTPException(422, "Invalid reading response") from None
        correct = {unit for unit, status in scores.items() if status == "answered_correctly"}
        answered = {unit for unit, status in scores.items() if status != "learner_skipped"}
        blueprint = runtime.config.blueprints[row["blueprint_id"]].definition
        current = (
            runtime.routing.evidence(
                public, stage, scores, blueprint.module_competency_groups, reason
            )
            if not body
            else runtime.routing.evidence(
                public, stage, correct, blueprint.module_competency_groups, answered
            )
        )
        modules = [ModuleEvidence.model_validate(r["evidence"]) for r in rows[:-1]] + [current]
        replaced = _changed_boundary(db, attempt, modules, runtime.routing)
        next_step = runtime.routing.next_stage(modules, replaced)
        footprint("reading.submit.persist_evidence")
        db.execute(
            """UPDATE reading_deliveries SET responses=%s,scores=%s,evidence=%s,
               submitted_at=coalesce(%s,now()),submission_reason=%s,
               next_blueprint=%s,next_reason=%s,routing_policy=%s,scoring_policy=%s WHERE id=%s""",
            (
                Jsonb(responses),
                Jsonb(scores),
                Jsonb(current.model_dump()),
                submitted_at,
                reason,
                next_step.band if next_step else None,
                next_step.reason if next_step else None,
                runtime.config.routing_policy,
                runtime.config.scoring_policy,
                row["id"],
            ),
        )
        if next_step:
            db.execute("UPDATE assessment_attempts SET state='generating' WHERE id=%s", (attempt,))
        else:
            footprint("reading.submit.finalize_result")
            result = runtime.routing.report(
                modules,
                replaced,
                scoring_policy=runtime.config.scoring_policy,
                assessment_versions=runtime.config.versions(),
                fixture=any(r["provenance"].get("fixture") for r in rows),
            )
            db.execute(
                """UPDATE assessment_attempts SET state='complete',result_level=%s,reading_result=%s
                   WHERE id=%s""",
                (result.level, Jsonb(result.model_dump()), attempt),
            )
            if runtime.config.snapshot_version == 3:
                db.execute(
                    "INSERT INTO reading_reports(attempt_id) VALUES (%s) ON CONFLICT DO NOTHING",
                    (attempt,),
                )
            finalize(db, a["diagnostic_id"])
