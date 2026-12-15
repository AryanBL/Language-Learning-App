from uuid import uuid4

from fastapi import HTTPException
from psycopg.types.json import Jsonb

from app.assessment import audio, diagnostics, listening, policy, provider
from app.assessment.contracts import ChoiceTask, Evaluation
from app.assessment.reading.configuration import snapshot_for_start
from app.assessment.reading.contracts import RUBRIC
from app.assessment.repository import evidence, owned
from app.assessment.writing import repository as writing
from app.db import get_pool
from app.footprints import footprint, traced
from app.profiles.service import owned_profile


@traced
def start(db, owner, profile, body):
    with db.transaction():
        # Serialize starts per profile, including different idempotency keys from two tabs.
        db.execute(
            "SELECT id FROM language_profiles WHERE id=%s AND owner_id=%s FOR UPDATE",
            (profile, owner),
        )
        p = owned_profile(db, owner, profile)
        old = db.execute(
            """SELECT id,skill FROM assessment_attempts
                   WHERE profile_id=%s AND request_id=%s""",
            (profile, body.request_id),
        ).fetchone()
        if old:
            footprint("assessment.start.idempotency_key_found")
            if old["skill"] != body.skill:
                raise HTTPException(409, "Request already used for another skill")
            return old["id"]
        active = db.execute(
            """SELECT id FROM assessment_attempts WHERE profile_id=%s
                          AND skill=%s AND state<>'complete' AND diagnostic_id IS NULL
                          AND reading_abandoned_at IS NULL""",
            (profile, body.skill),
        ).fetchone()
        if active:
            footprint("assessment.start.open_attempt_conflict")
            raise HTTPException(409, "An open attempt already exists for this skill")
        if body.skill == "writing" and (
            writing.enabled()
            or db.execute(
                """SELECT 1 FROM writing_v2_attempts WHERE profile_id=%s AND diagnostic_id IS NULL
               AND state<>'complete' AND abandoned_at IS NULL""",
                (profile,),
            ).fetchone()
        ):
            raise HTTPException(409, "Start Writing V2 for this profile")
        attempt = uuid4()
        rubric = diagnostics.attempt_rubric(body.skill)
        footprint("assessment.start.prepare_attempt_insert")
        db.execute(
            """INSERT INTO assessment_attempts
            (id,profile_id,request_id,skill,language,support_language,rubric_version,state,
             reading_config)
            VALUES (%s,%s,%s,%s,%s,%s,%s,'generating',%s)""",
            (
                attempt,
                profile,
                body.request_id,
                body.skill,
                p.learning_language,
                p.support_language,
                rubric,
                snapshot_for_start(rubric, p.learning_language),
            ),
        )
        return attempt


def finish_item(db, a, item, verdict, feedback):
    eid = uuid4()
    db.execute(
        """INSERT INTO assessment_evaluations(id,attempt_id,item_id,verdict,feedback)
        VALUES (%s,%s,%s,%s,%s)""",
        (eid, a["id"], item, verdict, Jsonb(feedback)),
    )
    history = evidence(db, a["id"])
    if len(history) == policy.MAX_TASKS:
        db.execute(
            """UPDATE assessment_attempts SET state='complete',result_level=%s,
            final_evidence_id=%s WHERE id=%s""",
            (policy.estimate(history), eid, a["id"]),
        )
        diagnostics.finalize(db, a["diagnostic_id"])
    else:
        db.execute("UPDATE assessment_attempts SET state='generating' WHERE id=%s", (a["id"],))


def submit(db, owner, attempt, item_id, answer):
    with db.transaction():
        a = owned(db, owner, attempt, lock=True, writable=True)
        if a["rubric_version"] == RUBRIC:
            raise HTTPException(409, "Use the reading stage endpoints")
        item = db.execute(
            """SELECT i.*,r.answer FROM assessment_items i LEFT JOIN assessment_responses r
                   ON i.id=r.item_id WHERE i.id=%s AND i.attempt_id=%s""",
            (item_id, attempt),
        ).fetchone()
        if not item:
            raise HTTPException(404, "Item not found")
        if item["answer"] is not None:
            if item["answer"] != answer:
                raise HTTPException(409, "Submitted answers are immutable")
            return
        if a["state"] != "awaiting_answer":
            raise HTTPException(409, "Item is not awaiting an answer")
        if not answer.strip() or (a["skill"] != "writing" and answer not in ("0", "1", "2", "3")):
            raise HTTPException(422, "Invalid answer")
        if a["skill"] == "listening":
            recording = listening.current_recording(db, item_id)
            if not recording or not recording["play_count"]:
                raise HTTPException(409, "Listen to the recording before submitting")
            try:
                audio.load(recording["id"], recording["sha256"])
            except provider.ProviderError:
                listening.invalidate(db, attempt, recording, "missing")
                return False
        db.execute(
            "INSERT INTO assessment_responses(item_id,answer) VALUES (%s,%s)", (item_id, answer)
        )
        if a["skill"] == "writing":
            db.execute("UPDATE assessment_attempts SET state='evaluating' WHERE id=%s", (attempt,))
        else:
            passed = int(answer) == item["answer_index"]
            finish_item(
                db,
                a,
                item_id,
                "meets" if passed else "below",
                {
                    "criterion": item["criterion"],
                    "selected": item["choices"][int(answer)],
                    "anchor": item["anchor"],
                    "method": "objective-v1",
                },
            )


def claim(db, owner, attempt, op, ordinal):
    with db.transaction():
        a = owned(db, owner, attempt, lock=True, writable=True)
        if a["rubric_version"] == RUBRIC:
            raise HTTPException(409, "Use the reading stage endpoints")
        states = {
            "generate": ("generating", "generation_failed"),
            "evaluate": ("evaluating", "evaluation_failed"),
        }
        history = evidence(db, attempt)
        if a["state"] not in states[op] or ordinal != len(history) + 1:
            return None
        db.execute(
            """UPDATE assessment_operations
                SET status='failed',finished_at=now(),error_code='lease_expired'
            WHERE attempt_id=%s AND status='running'
                AND started_at < now()-interval '135 seconds'""",
            (attempt,),
        )
        if db.execute(
            """SELECT 1 FROM assessment_operations WHERE attempt_id=%s AND status='running'""",
            (attempt,),
        ).fetchone():
            return None
        count = db.execute(
            """SELECT count(*) AS n FROM assessment_operations WHERE attempt_id=%s
           AND ordinal=%s AND operation=%s AND started_at>now()-interval '5 minutes'""",
            (attempt, ordinal, op),
        ).fetchone()["n"]
        if count >= 3:
            raise HTTPException(429, "Retry after five minutes")
        rubric = db.execute(
            "SELECT criteria,bands FROM rubrics WHERE version=%s AND skill=%s",
            (a["rubric_version"], a["skill"]),
        ).fetchone()
        band = policy.next_band(history)
        ctx = {k: a[k] for k in ("language", "support_language", "skill", "rubric_version")}
        ctx.update(
            band=band,
            descriptor=rubric["bands"][band],
            criteria=rubric["criteria"],
            ordinal=ordinal,
            previous=[s for h in history for s in (h["prompt"], h["passage"]) if s],
        )
        item_id = None
        if op == "generate":
            previous = db.execute(
                """SELECT i.prompt,i.passage FROM assessment_items i JOIN assessment_attempts p
                   ON i.attempt_id=p.id WHERE p.profile_id=%s AND p.skill=%s AND p.id<>%s
                   ORDER BY p.created_at DESC,i.ordinal LIMIT 5""",
                (a["profile_id"], a["skill"], attempt),
            ).fetchall()
            ctx["previous"].extend(
                value for task in previous for value in (task["prompt"], task["passage"]) if value
            )
            previous_same_skill = db.execute(
                """SELECT count(*) AS n FROM assessment_attempts WHERE profile_id=%s AND skill=%s
                   AND created_at<%s""",
                (a["profile_id"], a["skill"], a["created_at"]),
            ).fetchone()
            ctx["sample_variant"] = previous_same_skill["n"]
            if a["skill"] == "listening":
                existing = db.execute(
                    "SELECT id,passage FROM assessment_items WHERE attempt_id=%s AND ordinal=%s",
                    (attempt, ordinal),
                ).fetchone()
                if existing:
                    item_id = existing["id"]
                    if listening.current_recording(db, item_id)["revision"] >= audio.MAX_RECORDINGS:
                        raise HTTPException(409, "Recording replacement limit reached")
                    ctx["repair_script"] = existing["passage"]
        if op == "evaluate":
            item = db.execute(
                """SELECT i.id,i.prompt,r.answer FROM assessment_items i
                    JOIN assessment_responses r ON r.item_id=i.id
                        WHERE i.attempt_id=%s AND i.ordinal=%s""",
                (attempt, ordinal),
            ).fetchone()
            ctx.update(prompt=item["prompt"], answer=item["answer"], previous=[])
            item_id = item["id"]
        ticket = uuid4()
        source, model = provider.identity()
        db.execute(
            """INSERT INTO assessment_operations
            (id,attempt_id,ordinal,operation,provider,model,prompt_version,status)
            VALUES (%s,%s,%s,%s,%s,%s,%s,'running')""",
            (ticket, attempt, ordinal, op, source, model, provider.PROMPT_VERSION),
        )
        db.execute("UPDATE assessment_attempts SET state=%s WHERE id=%s", (states[op][0], attempt))
        return ticket, ctx, item_id


def process(owner, attempt, op, ordinal):
    with get_pool().connection() as db:
        job = claim(db, owner, attempt, op, ordinal)
    if not job:
        return
    ticket, ctx, item_id = job
    output = None
    recording = None
    stored = False
    retained = False
    usage = {}
    _, model = provider.identity()
    try:
        try:
            if "repair_script" in ctx:
                data, recording = audio.synthesize(ctx["repair_script"], ctx["language"])
                model = recording.model
            else:
                output, model, usage = provider.request(op, ctx)
                if ctx["skill"] == "listening":
                    data, recording = audio.synthesize(output.passage, ctx["language"])
            if recording:
                audio.store(ticket, data)
                stored = True
            error = None
        except provider.ProviderError as exc:
            error = exc.code
        with get_pool().connection() as db, db.transaction():
            a = owned(db, owner, attempt, lock=True, writable=True)
            if not db.execute(
                "SELECT id FROM assessment_operations WHERE id=%s AND status='running'", (ticket,)
            ).fetchone():
                return
            if error:
                db.execute(
                    """UPDATE assessment_operations SET status='failed',error_code=%s,model=%s,
                       usage=%s,finished_at=now() WHERE id=%s""",
                    (error, model, Jsonb(usage), ticket),
                )
                db.execute(
                    "UPDATE assessment_attempts SET state=%s WHERE id=%s",
                    ("generation_failed" if op == "generate" else "evaluation_failed", attempt),
                )
                return
            db.execute(
                """UPDATE assessment_operations SET status='ok',model=%s,usage=%s,
                       provider=CASE WHEN %s THEN 'local' ELSE provider END,
                       finished_at=now() WHERE id=%s""",
                (
                    model,
                    listening.recording_usage(usage, recording) if recording else Jsonb(usage),
                    model == "local-insufficient-v1",
                    ticket,
                ),
            )
            if isinstance(output, Evaluation):
                finish_item(db, a, item_id, output.verdict, output.model_dump())
            else:
                if item_id is None:
                    item_id = uuid4()
                    insert_item(db, attempt, item_id, ordinal, ctx, output)
                if recording:
                    listening.persist(db, item_id, ticket, recording)
                db.execute(
                    "UPDATE assessment_attempts SET state='awaiting_answer' WHERE id=%s", (attempt,)
                )
        retained = bool(recording)
    finally:
        if stored and not retained:
            audio.discard(ticket)


def insert_item(db, attempt, item, ordinal, ctx, output):
    objective = isinstance(output, ChoiceTask)
    db.execute(
        """INSERT INTO assessment_items
        (id,attempt_id,ordinal,band,prompt,passage,choices,answer_index,anchor,criterion)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
        (
            item,
            attempt,
            ordinal,
            ctx["band"],
            output.prompt,
            output.passage if objective else None,
            output.choices if objective else None,
            output.answer_index if objective else None,
            output.anchor if objective else None,
            output.criterion if objective else None,
        ),
    )
