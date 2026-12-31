"""Serialize timed reading saves and submissions on the owned attempt."""

from hashlib import sha256

from fastapi import HTTPException
from psycopg import DatabaseError
from psycopg.types.json import Jsonb
from pydantic import Field

from . import configuration, policy_v6, prefetch, sessions, stages
from .contracts import (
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


def runtime(a):
    return configuration.resolve(a["reading_config"], a["language"], a["rubric_version"])


def assign(db, a, stage):
    runtime(a)
    if stage != 1:
        raise HTTPException(409, "reading_delivery_changed")
    if a["state"] == "complete":
        return
    db.execute("SELECT id FROM language_profiles WHERE id=%s FOR NO KEY UPDATE", (a["profile_id"],))
    if a["state"] != "generating":
        return
    if (
        stage != 1
        or db.execute("SELECT id FROM reading_phases WHERE attempt_id=%s", (a["id"],)).fetchone()
    ):
        raise HTTPException(409, "reading_delivery_changed")
    selected = prefetch.select(db, a)
    if not selected:
        return "waiting_for_content"
    db.execute(
        """INSERT INTO reading_phases(attempt_id,stage,first_module,second_module) VALUES
            (%s,1,%s,%s)""",
        (a["id"], selected[0]["id"], selected[1]["id"] if len(selected) == 2 else None),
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


def view(db, a, review_available, archived):
    row = db.execute(
        """SELECT *,clock_timestamp() stamp FROM reading_phases WHERE attempt_id=%s ORDER BY
            stage DESC LIMIT 1""",
        (a["id"],),
    ).fetchone()
    passage_count = (1 + int(row["second_module"] is not None)) if row else len(prefetch.bands(a))
    max_units = len(row["unit_ids"]) if row else passage_count * policy_v6.UNITS_PER_PASSAGE
    data = dict(stage=1, purpose="base", version=5, max_units=max_units, max_stages=1,
                completed_units=0)
    if archived or a["reading_abandoned_at"]:
        return ReadingView(**data, state="archived")
    if a["state"] == "complete":
        data["completed_units"] = data["max_units"]
        if review_available:
            data.update(
                report_view(db, a["id"]),
                result=ReadingResult.model_validate(a["reading_result"]),
            )
        return ReadingView(**data, state="complete")
    runtime(a)
    if not row or a["state"] == "generating":
        return ReadingView(**data, state="ready_to_assign", passage_count=passage_count)
    if row["submitted_at"]:
        return ReadingView(**data, state="evaluating")
    data.update(
        delivery_id=row["id"],
        question_count=len(row["unit_ids"]),
        passage_count=passage_count,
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
    return dict(**ack, revision=revision)


def score(db, a, row, reason):
    weighted_counts = policy_v6.difficulty_counts()
    points = valid = 0
    scores = {}
    evidence = []
    fixture = False
    for m in modules(db, row):
        public = PublicModule.model_validate(m["public_module"])
        prefix = str(m["position"]) + "_"
        keys = {k["unit_id"]: PrivateAnswer.model_validate(k) for k in m["frozen_keys"]}
        outcomes = policy_v6.score(
            public, keys, {u.id: row["frozen"][prefix + u.id] for u in public.scoring_units}
        )
        scores.update({prefix + k: v for k, v in outcomes.items()})
        module = policy_v6.evidence(public, outcomes, reason)
        evidence.append(module.model_dump())
        for unit in public.scoring_units:
            weighted_counts[unit.difficulty].total += 1
            if outcomes[unit.id] == "answered_correctly":
                weighted_counts[unit.difficulty].correct += 1
        points += module.total_correct
        valid += sum(module.passage_answered)
        fixture |= bool(m["provenance"].get("fixture"))
    level, earned, maximum = policy_v6.placement(weighted_counts, single_passage=len(evidence) == 1)
    result = dict(
        purpose=row["purpose"],
        correct=points,
        valid=valid,
        reason=reason,
        modules=evidence,
        difficulty={band: count.model_dump() for band, count in weighted_counts.items()},
        placement=level, points=earned, max_points=maximum,
        fixture=fixture,
    )
    db.execute(
        "UPDATE reading_phases SET scores=%s,evidence=%s WHERE id=%s",
        (Jsonb(scores), Jsonb(result), row["id"]),
    )
    return result


def finish(db, a):
    from app.assessment.diagnostics import finalize

    evidence = db.execute(
        "SELECT evidence FROM reading_phases WHERE attempt_id=%s", (a["id"],),
    ).fetchone()["evidence"]
    cfg = runtime(a).config
    result = ReadingResult(
        result_version=3,
        weighted=WeightedEvidence.model_validate({
            key: evidence[key] for key in WeightedEvidence.model_fields
        }),
        status="supported" if evidence["valid"] else "inconclusive",
        level=evidence["placement"],
        modules=evidence["modules"],
        reasons=[] if evidence["valid"] else ["insufficient_assessment_evidence"],
        limitation="Pilot estimate. Timing and thresholds await calibration.",
        fixture=evidence["fixture"],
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


def submit(db, a, row):
    frozen = db.execute(
        "UPDATE reading_phases SET submitted_at=clock_timestamp() WHERE id=%s RETURNING *",
        (row["id"],),
    ).fetchone()
    score(db, a, frozen, frozen["reason"])
    finish(db, a)


def mutate(db, owner, attempt, stage, body):
    try:
        with db.transaction():
            a = stages._owned(db, owner, attempt, writable=True)
            runtime(a)
            if stage != 1:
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


def expire_due(db, attempt=None, owner=None):
    rows = db.execute(
        """SELECT b.id,b.stage,b.attempt_id,p.owner_id
        FROM reading_phases b JOIN assessment_attempts a ON a.id=b.attempt_id
        JOIN language_profiles p ON p.id=a.profile_id
        LEFT JOIN diagnostics g ON g.id=a.diagnostic_id
        WHERE a.state='awaiting_answer' AND a.reading_abandoned_at IS NULL
        AND g.abandoned_at IS NULL AND p.archived_at IS NULL
        AND (%s::uuid IS NULL OR (a.id=%s AND p.owner_id=%s))
        AND b.submitted_at IS NULL AND b.deadline_at<=now()
        ORDER BY b.deadline_at LIMIT 32""",
        (attempt, attempt, owner),
    ).fetchall()
    for row in rows:
        try:
            mutate(db, row["owner_id"], row["attempt_id"], row["stage"],
                   sessions.Delivery(delivery_id=row["id"]))
        except HTTPException as exc:
            if exc.status_code not in (404, 409):
                raise
