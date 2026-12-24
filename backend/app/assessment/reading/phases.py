"""Serialize timed reading saves and submissions on the owned attempt."""

from hashlib import sha256
from typing import Literal

from fastapi import HTTPException
from psycopg import DatabaseError
from psycopg.types.json import Jsonb
from pydantic import Field

from . import configuration, policy_v3, policy_v6, prefetch, sessions, stages
from . import policy_v5 as policy
from .contracts import (
    Contract,
    PrivateAnswer,
    PublicModule,
    ReadingResult,
    ReadingView,
    WeightedEvidence,
)
from .reports import report_view


class Patch(sessions.Patch):
    changes: dict[str, str | None] = Field(max_length=26)
    flags: list[str] | None = Field(default=None, max_length=26)


class Decision(Contract):
    decision: Literal["skip", "start"]


def runtime(a):
    config = configuration.resolve(a["reading_config"], a["language"], a["rubric_version"])
    if config.config.snapshot_version not in (4, policy_v6.SNAPSHOT):
        raise HTTPException(409, "reading_delivery_changed")
    return config


def assign(db, a, stage):
    weighted = runtime(a).config.snapshot_version == policy_v6.SNAPSHOT
    if weighted and stage != 1:
        raise HTTPException(409, "reading_delivery_changed")
    if a["state"] == "complete":
        return
    db.execute("SELECT id FROM language_profiles WHERE id=%s FOR NO KEY UPDATE", (a["profile_id"],))
    if (
        stage == 2
        and a["state"] == "generating"
        and db.execute(
            """SELECT id FROM reading_phases WHERE attempt_id=%s AND stage=1 AND
                (evidence->>'correct')::int<8""",
            (a["id"],),
        ).fetchone()
    ):
        probes = prefetch.supply(db, a, ["A2"])
        if not probes:
            return "waiting_for_content"
        db.execute(
            """INSERT INTO reading_phases(attempt_id,stage,purpose,first_module) VALUES
                (%s,2,'probe',%s)""",
            (a["id"], probes[0]["id"]),
        )
        db.execute("UPDATE assessment_attempts SET state='awaiting_answer' WHERE id=%s", (a["id"],))
        return
    if a["state"] != "generating":
        return
    if (
        stage != 1
        or db.execute("SELECT id FROM reading_phases WHERE attempt_id=%s", (a["id"],)).fetchone()
    ):
        raise HTTPException(409, "reading_delivery_changed")
    selected = prefetch.pair(db, a)
    if not selected:
        return "waiting_for_content"
    db.execute(
        """INSERT INTO reading_phases(attempt_id,stage,first_module,second_module) VALUES
            (%s,1,%s,%s)""",
        (a["id"], *(m["id"] for m in selected)),
    )
    db.execute("UPDATE assessment_attempts SET state='awaiting_answer' WHERE id=%s", (a["id"],))


def modules(db, row):
    return db.execute(
        """SELECT m.*,l.position FROM reading_phase_modules l JOIN reading_modules m
        ON m.id=l.module_id WHERE phase_id=%s ORDER BY l.position""",
        (row["id"],),
    ).fetchall()


def evidence_order(module, keys):
    """Keep shared instructions together and order blocks by their first cited span."""
    positions = {p["id"]: i for i, p in enumerate(module["passages"][0]["paragraphs"])}
    spans = {k["unit_id"]: k["evidence"]["anchors"] for k in keys}
    blocks = {}
    for unit in module["scoring_units"]:
        blocks.setdefault(unit.get("task_id") or unit["id"], []).append(unit)

    def first(block):
        return min(
            (
                (positions[s["paragraph_id"]], s["start"])
                for unit in block
                for s in spans[unit["id"]]
            ),
            default=(len(positions), 0),
        )

    for block in sorted(blocks.values(), key=first):
        yield from block


def project(rows):
    result = {"language": rows[0]["language"], "passages": [], "groups": [], "scoring_units": []}
    for row in rows:
        p = row["public_module"]
        prefix = str(row["position"]) + "_"
        passage = p["passages"][0]
        result["passages"].append(
            dict(
                id=prefix + passage["id"], title=passage["title"], paragraphs=passage["paragraphs"]
            )
        )
        for group in p["groups"]:
            result["groups"].append(
                {**group, "passage_id": prefix + group["passage_id"], "id": prefix + group["id"]}
            )
        for u in evidence_order(p, row["frozen_keys"]):
            response = u["response"].copy()
            if "group_id" in response:
                response["group_id"] = prefix + response["group_id"]
            item = dict(
                id=prefix + u["id"],
                passage_id=prefix + u["passage_id"],
                prompt=u["prompt"],
                family=u["family"],
                response=response,
            )
            if u.get("task_id"):
                item["task_id"] = prefix + u["task_id"]
            result["scoring_units"].append(item)
    return result


def challenge_duration(db, a):
    extra = db.execute(
        "SELECT extra_percent FROM reading_accommodations WHERE profile_id=%s", (a["profile_id"],)
    ).fetchone()
    return policy.DURATIONS["challenge"] * (100 + (extra["extra_percent"] if extra else 0)) // 100


def view(db, a, review_available, archived):
    weighted = a["reading_config"]["snapshot_version"] == policy_v6.SNAPSHOT
    row = db.execute(
        """SELECT *,clock_timestamp() stamp FROM reading_phases WHERE attempt_id=%s ORDER BY
            stage DESC LIMIT 1""",
        (a["id"],),
    ).fetchone()
    stage = row["stage"] if row else 1
    purpose = row["purpose"] if row else "base"
    if row and a["state"] == "generating":
        purpose = "probe"
        stage = 2
    max_units = {"base": 26, "probe": 32, "challenge": 38}[purpose]
    if weighted:
        max_units = 2 * policy_v6.UNITS_PER_PASSAGE
    data = dict(
        stage=stage,
        purpose=purpose,
        version=5 if weighted else 4,
        max_units=max_units,
        max_stages=stage,
        completed_units=26 if stage == 2 else 0,
    )
    if archived or a["reading_abandoned_at"]:
        return ReadingView(**data, state="archived")
    if a["state"] == "complete":
        data["completed_units"] = data["max_units"]
        if review_available:
            data.update(
                report_view(db, a["id"]),
                result=ReadingResult.model_validate(a["reading_result"]),
            )
            if not weighted:
                data["base_placement"] = a["reading_result"]["base"]["placement"]
        return ReadingView(**data, state="complete")
    if not row or a["state"] == "generating":
        return ReadingView(**data, state="ready_to_assign")
    if row["submitted_at"]:
        job = db.execute(
            "SELECT offer_until FROM reading_prefetch WHERE attempt_id=%s AND status='offered'",
            (a["id"],),
        ).fetchone()
        if job:
            data["completed_units"] = 26
            return ReadingView(
                **data,
                state="challenge_choice",
                server_now=row["stamp"],
                base_placement=row["evidence"]["placement"],
                offer_expires_at=job["offer_until"],
                duration_seconds=challenge_duration(db, a),
            )
        return ReadingView(**data, state="evaluating")
    data.update(
        delivery_id=row["id"],
        question_count=len(row["unit_ids"]),
        passage_count=3 - stage,
        duration_seconds=row["duration_seconds"],
    )
    if not row["started_at"]:
        return ReadingView(**data, state="ready_to_start")
    if row["stamp"] >= row["deadline_at"]:
        return ReadingView(**data, state="evaluating")
    return ReadingView(
        **data,
        state="in_progress",
        module=project(modules(db, row)),
        server_now=row["stamp"],
        started_at=row["started_at"],
        deadline_at=row["deadline_at"],
        revision=row["revision"],
        responses=row["responses"],
        flagged_unit_ids=row["flags"],
    )


def save(db, a, row, body):
    digest = sha256(body.model_dump_json().encode()).hexdigest()
    receipt = db.execute(
        "SELECT * FROM reading_phase_receipts WHERE delivery_id=%s AND request_id=%s",
        (row["id"], body.request_id),
    ).fetchone()
    ack = dict(deadline_at=row["deadline_at"], server_now=row["stamp"])
    if receipt and receipt["digest"] == digest:
        return dict(**ack, revision=receipt["revision"])
    if receipt or body.base_revision != row["revision"]:
        raise HTTPException(409, "reading_revision_conflict")
    flags = row["flags"] if body.flags is None else body.flags
    if (set(flags) | set(body.changes)) - set(row["unit_ids"]):
        raise HTTPException(422, "Unknown reading unit")
    answers = row["responses"]
    for key, value in body.changes.items():
        if value and len(value) > 300:
            raise HTTPException(422, "Invalid reading answer")
        if value and value.strip():
            answers[key] = value
        else:
            answers.pop(key, None)
    revision = row["revision"] + 1
    db.execute(
        "UPDATE reading_phases SET responses=%s,flags=%s,revision=%s WHERE id=%s",
        (Jsonb(answers), flags, revision, row["id"]),
    )
    db.execute(
        "INSERT INTO reading_phase_receipts VALUES (%s,%s,%s,%s)",
        (row["id"], body.request_id, digest, revision),
    )
    if a["reading_config"]["snapshot_version"] == 4 and row["stage"] == 1 and answers:
        prefetch.trigger(db, a)
    return dict(**ack, revision=revision)


def score(db, a, row, reason):
    weighted = a["reading_config"]["snapshot_version"] == policy_v6.SNAPSHOT
    weighted_counts = policy_v6.difficulty_counts() if weighted else None
    scorer = policy_v6 if weighted else policy
    cuts = (
        policy_v3.CUTS if weighted
        else {6: (4, 5, 3, 4, 5), 12: (10, 10, 12, 10, 10), 14: (11, 12, 14, 11, 12)}
    )
    points = valid = 0
    scores = {}
    evidence = []
    breakdown = {}
    fixture = False
    for m in modules(db, row):
        public = PublicModule.model_validate(m["public_module"])
        prefix = str(m["position"]) + "_"
        keys = {k["unit_id"]: PrivateAnswer.model_validate(k) for k in m["frozen_keys"]}
        outcomes = scorer.score(
            public, keys, {u.id: row["frozen"][prefix + u.id] for u in public.scoring_units}
        )
        scores.update({prefix + k: v for k, v in outcomes.items()})
        groups = a["reading_config"]["blueprints"][m["blueprint_id"]]["definition"][
            "module_competency_groups"
        ]
        module = policy_v3.evidence(
            public,
            row["stage"],
            outcomes,
            groups,
            reason,
            cuts=cuts,
        )
        evidence.append(module.model_dump())
        counts = breakdown[m["blueprint_id"]] = {}
        for u in public.scoring_units:
            if weighted_counts is not None:
                if outcomes[u.id] == "answered_correctly":
                    weighted_counts[u.difficulty].correct += 1
                continue
            count = counts.setdefault(u.difficulty, dict(correct=0, total=0))
            count["total"] += 1
            count["correct"] += int(outcomes[u.id] == "answered_correctly")
        points += module.total_correct
        valid += sum(module.passage_answered)
        fixture |= bool(m["provenance"].get("fixture"))
    result = dict(
        purpose=row["purpose"],
        correct=points,
        valid=valid,
        reason=reason,
        modules=evidence,
        difficulty=breakdown,
        fixture=fixture,
    )
    if weighted_counts is not None:
        level, earned, maximum = policy_v6.placement(weighted_counts)
        result.update(
            placement=level,
            points=earned,
            max_points=maximum,
            difficulty={band: count.model_dump() for band, count in weighted_counts.items()},
        )
    elif row["stage"] == 1:
        result.update(
            placement=policy.placement(points), perfect=points == 26 and reason == "manual"
        )
    elif row["purpose"] == "probe":
        result.update(placement=policy.probe_placement(points))
    else:
        base = db.execute(
            """SELECT evidence->>'placement' placement FROM reading_phases
                         WHERE attempt_id=%s AND stage=1""",
            (a["id"],),
        ).fetchone()
        result.update(placement=policy.promote(base["placement"], points, valid, reason))
    db.execute(
        "UPDATE reading_phases SET scores=%s,evidence=%s WHERE id=%s",
        (Jsonb(scores), Jsonb(result), row["id"]),
    )
    return result


def finish(db, a):
    from app.assessment.diagnostics import finalize

    parts = [
        r["evidence"]
        for r in db.execute(
            "SELECT evidence FROM reading_phases WHERE attempt_id=%s ORDER BY stage", (a["id"],)
        )
    ]
    placement = parts[-1]["placement"]
    cfg = runtime(a).config
    weighted = cfg.snapshot_version == policy_v6.SNAPSHOT
    weighted_evidence = (
        WeightedEvidence.model_validate({
            key: parts[0][key]
            for key in WeightedEvidence.model_fields
        })
        if weighted else None
    )
    result = ReadingResult(
        result_version=3 if weighted else 2,
        weighted=weighted_evidence,
        base=None if weighted else parts[0],
        challenge=parts[-1] if parts[-1]["purpose"] == "challenge" else None,
        probe=parts[-1] if parts[-1]["purpose"] == "probe" else None,
        status="supported",
        level=placement,
        modules=[m for p in parts for m in p["modules"]],
        reasons=[],
        limitation="Pilot estimate. Timing and thresholds await calibration.",
        fixture=any(p["fixture"] for p in parts),
        assessment_versions=cfg.versions(),
        routing_policy=cfg.routing_policy,
        scoring_policy=cfg.scoring_policy,
    )
    db.execute(
        """UPDATE assessment_attempts SET state='complete',result_level=%s,reading_result=%s
            WHERE id=%s""",
        (result.level, Jsonb(result.model_dump()), a["id"]),
    )
    db.execute("INSERT INTO reading_reports(attempt_id) VALUES (%s)", (a["id"],))
    finalize(db, a["diagnostic_id"])


def submit(db, a, row, abandon=False):
    frozen = db.execute(
        "UPDATE reading_phases SET submitted_at=clock_timestamp() WHERE id=%s RETURNING *",
        (row["id"],),
    ).fetchone()
    evidence = score(db, a, frozen, "abandoned" if abandon else frozen["reason"])
    if a["reading_config"]["snapshot_version"] == policy_v6.SNAPSHOT:
        finish(db, a)
        return
    if evidence.get("perfect"):
        params = a["reading_config"]["phase_settings"]
        if db.execute(
            """UPDATE reading_prefetch j SET status='offered',
            offer_until=statement_timestamp()+%s*interval '1 second',
            reserved_until=statement_timestamp()+%s*interval '1 second'
            FROM reading_modules m WHERE j.attempt_id=%s AND j.status='ready'
            AND j.reserved_until>clock_timestamp() AND m.id=j.module_id AND m.status='accepted'""",
            (params["offer_seconds"], params["offer_seconds"] + params["grace_seconds"], a["id"]),
        ).rowcount:
            return
    prefetch.release(db, a["id"])
    if evidence["placement"] is None:
        db.execute("UPDATE assessment_attempts SET state='generating' WHERE id=%s", (a["id"],))
        return
    finish(db, a)


def mutate(db, owner, attempt, stage, body):
    try:
        with db.transaction():
            a = stages._owned(db, owner, attempt, writable=True)
            cfg = runtime(a).config
            if cfg.snapshot_version == policy_v6.SNAPSHOT and stage != 1:
                raise HTTPException(409, "reading_delivery_changed")
            row = db.execute(
                """SELECT *,clock_timestamp() stamp FROM reading_phases WHERE attempt_id=%s
                    AND stage=%s AND id=%s FOR UPDATE""",
                (attempt, stage, body.delivery_id),
            ).fetchone()
            if not row or row["submitted_at"]:
                if row and type(body) in (sessions.Submit, sessions.Delivery):
                    return
                raise HTTPException(409, "reading_delivery_closed")
            if not row["started_at"]:
                if type(body) is not sessions.Start:
                    raise HTTPException(409, "reading_not_started")
                db.execute("UPDATE reading_phases SET started_at=now() WHERE id=%s", (row["id"],))
                return
            if row["stamp"] < row["deadline_at"]:
                if isinstance(body, Patch):
                    return save(db, a, row, body)
                if type(body) is sessions.Start:
                    return
                if type(body) is not sessions.Submit:
                    raise HTTPException(409, "reading_not_expired")
                if body.expected_revision != row["revision"]:
                    raise HTTPException(409, "reading_revision_conflict")
            submit(db, a, row)
    except DatabaseError as exc:
        if exc.sqlstate != "P1401":
            raise
        raise HTTPException(409, "reading_deadline_expired") from None
    if isinstance(body, Patch):
        raise HTTPException(409, "reading_deadline_expired")


def decide(db, owner, attempt, decision):
    with db.transaction():
        a = stages._owned(db, owner, attempt, writable=True)
        if runtime(a).config.snapshot_version != 4:
            raise HTTPException(409, "reading_delivery_changed")
        job = db.execute(
            """SELECT *,least(offer_until,reserved_until)<=clock_timestamp() expired FROM
                reading_prefetch WHERE attempt_id=%s AND status='offered' FOR UPDATE""",
            (attempt,),
        ).fetchone()
        if not job:
            if (
                a["state"] == "complete"
                or db.execute(
                    "SELECT id FROM reading_phases WHERE attempt_id=%s AND stage=2", (attempt,)
                ).fetchone()
            ):
                return
            raise HTTPException(409, "reading_delivery_changed")
        available = db.execute(
            "SELECT id FROM reading_modules WHERE id=%s AND status='accepted' FOR SHARE",
            (job["module_id"],),
        ).fetchone()
        outcome = "expired" if job["expired"] else "lost" if not available else "skipped"
        if outcome == "skipped" and decision == "start":
            try:
                with db.transaction():
                    db.execute(
                        "UPDATE reading_prefetch SET status='started' WHERE attempt_id=%s",
                        (attempt,),
                    )
                    db.execute(
                        """INSERT INTO reading_phases(attempt_id,stage,purpose,first_module)
                            VALUES (%s,2,'challenge',%s)""",
                        (attempt, job["module_id"]),
                    )
                    db.execute(
                        """UPDATE reading_phases SET started_at=now() WHERE attempt_id=%s AND
                            stage=2""",
                        (attempt,),
                    )
                    return
            except DatabaseError as exc:
                if exc.sqlstate != "P1402":
                    raise
                outcome = "expired"
        db.execute(
            """UPDATE reading_prefetch SET status=%s,released_at=clock_timestamp() WHERE
                attempt_id=%s""",
            (outcome, attempt),
        )
        finish(db, a)


def abandon(db, a):
    row = db.execute(
        "SELECT * FROM reading_phases WHERE attempt_id=%s ORDER BY stage DESC LIMIT 1", (a["id"],)
    ).fetchone()
    if (row and row["purpose"] == "probe") or a["state"] == "generating":
        return False
    if row and row["stage"] == 2:
        submit(db, a, row, True)
        return True
    prefetch.release(db, a["id"])
    if row and row["submitted_at"]:
        finish(db, a)
        return True
    return False


def expire_due(db, attempt, owner):
    rows = db.execute(
        """SELECT b.id,b.stage,b.attempt_id,p.owner_id,b.submitted_at
        FROM reading_phases b JOIN assessment_attempts a ON a.id=b.attempt_id
        JOIN language_profiles p ON p.id=a.profile_id
        LEFT JOIN diagnostics g ON g.id=a.diagnostic_id
        LEFT JOIN reading_prefetch j ON j.attempt_id=a.id
        LEFT JOIN reading_modules m ON m.id=j.module_id
        WHERE a.state='awaiting_answer' AND a.reading_abandoned_at IS NULL AND g.abandoned_at
            IS NULL
        AND p.archived_at IS NULL AND (%s::uuid IS NULL OR (a.id=%s AND p.owner_id=%s))
        AND ((b.submitted_at IS NULL AND b.deadline_at<=now()) OR (b.stage=1 AND j.status='offered'
           AND (least(j.offer_until,j.reserved_until)<=now() OR m.status IS DISTINCT FROM
               'accepted')))
        ORDER BY b.deadline_at LIMIT 32""",
        (attempt, attempt, owner),
    ).fetchall()
    for r in rows:
        try:
            if r["submitted_at"]:
                decide(db, r["owner_id"], r["attempt_id"], "skip")
            else:
                mutate(
                    db,
                    r["owner_id"],
                    r["attempt_id"],
                    r["stage"],
                    sessions.Delivery(delivery_id=r["id"]),
                )
        except HTTPException as exc:
            if exc.status_code not in (404, 409):
                raise
    if attempt is None:
        db.execute("""UPDATE reading_prefetch j SET status=CASE WHEN j.status='offered' THEN
            'expired' ELSE 'released' END,
            released_at=clock_timestamp() FROM assessment_attempts a JOIN language_profiles p
                ON p.id=a.profile_id
            LEFT JOIN diagnostics g ON g.id=a.diagnostic_id WHERE a.id=j.attempt_id
            AND j.status IN ('ready','working','queued','offered') AND (a.reading_abandoned_at
                IS NOT NULL
            OR p.archived_at IS NOT NULL OR g.abandoned_at IS NOT NULL OR (j.status='ready'
                AND j.reserved_until<=now()))""")
