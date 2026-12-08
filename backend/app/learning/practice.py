"""Daily practice, using the diagnostic provider with independent persistence."""

from uuid import uuid4

from fastapi import HTTPException
from psycopg.types.json import Jsonb

from app.assessment import audio, provider
from app.assessment.contracts import LISTENING_RUBRIC, ChoiceTask
from app.db import get_pool
from app.learning import operations, roadmaps


def owned(db, owner, activity, *, lock=False):
    row = db.execute(
        """SELECT a.*,r.plan,r.language,r.support_language FROM practice_attempts a
           JOIN roadmaps r ON r.id=a.roadmap_id JOIN language_profiles p ON p.id=r.profile_id
           WHERE a.id=%s AND p.owner_id=%s AND p.archived_at IS NULL"""
        + (" FOR UPDATE OF a" if lock else ""),
        (activity, owner),
    ).fetchone()
    if not row:
        raise HTTPException(404, "Practice activity not found")
    return row


def detail(db, owner, activity):
    row = owned(db, owner, activity)
    task = row["task"]
    public = None
    if task:
        public = {key: task.get(key) for key in ("prompt", "choices", "band")}
        if row["skill"] == "reading":
            public["passage"] = task["passage"]
    ops = db.execute(
        """SELECT operation,provider,model,prompt_version,status,error_code,started_at,
                  finished_at,usage FROM learning_operations WHERE practice_id=%s
           ORDER BY started_at""",
        (activity,),
    ).fetchall()
    return {
        **{
            key: row[key]
            for key in (
                "id",
                "roadmap_id",
                "state",
                "skill",
                "language",
                "support_language",
                "study_day",
                "answer",
                "feedback",
            )
        },
        "task": public,
        "has_audio": row["recording_id"] is not None,
        "operations": ops,
    }


def start(db, owner, profile, roadmap, skill):
    with db.transaction():
        roadmaps.owner_lock(db, owner, profile)
        row = roadmaps.active(db, profile)
        if not row or row["id"] != roadmap:
            raise HTTPException(409, "Select the active roadmap to start practice")
        if skill not in row["plan"]["priorities"]:
            raise HTTPException(422, "Practice is unavailable for that skill")
        existing = db.execute(
            """SELECT id FROM practice_attempts WHERE roadmap_id=%s AND skill=%s
               AND study_day=(now() AT TIME ZONE 'UTC')::date""",
            (roadmap, skill),
        ).fetchone()
        if existing:
            return existing["id"]
        activity = uuid4()
        db.execute(
            """INSERT INTO practice_attempts(id,roadmap_id,skill,state,study_day)
               VALUES (%s,%s,%s,'generating',(now() AT TIME ZONE 'UTC')::date)""",
            (activity, roadmap, skill),
        )
        return activity


def claim(db, owner, activity):
    row = owned(db, owner, activity, lock=True)
    state = row["state"]
    if state in ("complete", "awaiting_answer"):
        return None
    operation = "generate" if state in ("generating", "generation_failed") else "evaluate"
    ticket = operations.claim(
        db,
        key=f"{activity}:{operation}",
        operation=operation,
        practice=activity,
        prompt_version=provider.PROMPT_VERSION,
    )
    if not ticket:
        return None
    db.execute(
        "UPDATE practice_attempts SET state=%s WHERE id=%s",
        ("generating" if operation == "generate" else "evaluating", activity),
    )
    milestone = next(m for m in row["plan"]["milestones"] if m["skill"] == row["skill"])
    version = LISTENING_RUBRIC if row["skill"] == "listening" else "cefr-1"
    rubric = db.execute(
        "SELECT bands,criteria FROM rubrics WHERE version=%s AND skill=%s",
        (version, row["skill"]),
    ).fetchone()
    band = milestone["band"]
    context = {
        "skill": row["skill"],
        "language": row["language"],
        "support_language": row["support_language"],
        "band": band,
        "ordinal": 1,
        "rubric_version": version,
        "previous": [],
        "descriptor": rubric["bands"][band],
        "criteria": rubric["criteria"],
        "purpose": "practice",
        "theme": milestone["theme"],
        "target_criterion": milestone["criterion"],
        "learner_goal": row["plan"]["purpose"],
        "correction_preference": row["plan"]["correction"],
    }
    if operation == "evaluate":
        context.update(prompt=row["task"]["prompt"], answer=row["answer"])
    else:
        previous = db.execute(
            """SELECT task->>'prompt' AS prompt FROM practice_attempts WHERE roadmap_id=%s
               AND skill=%s AND id<>%s AND task IS NOT NULL ORDER BY study_day DESC LIMIT 3""",
            (row["roadmap_id"], row["skill"], activity),
        ).fetchall()
        context["previous"] = [p["prompt"] for p in previous]
        context["sample_variant"] = row["study_day"].toordinal()
    return operation, ticket, context


def process(owner, activity):
    with get_pool().connection() as db, db.transaction():
        job = claim(db, owner, activity)
    if not job:
        return
    operation, ticket, context = job
    _, model = provider.identity()
    usage = {}
    asset = None
    retained = False
    try:
        try:
            output, model, usage = provider.request(operation, context)
            if operation == "generate" and context["skill"] == "listening":
                data, recording = audio.synthesize(output.passage, context["language"])
                audio.store(ticket, data)
                asset = ticket
                usage = {**usage, "audio": audio.usage_metadata(recording)}
            error = None
        except provider.ProviderError as exc:
            error = exc.code
        with get_pool().connection() as db, db.transaction():
            owned(db, owner, activity, lock=True)
            if not operations.running(db, ticket):
                return
            operations.finish(db, ticket, model=model, usage=usage, error=error)
            if error:
                db.execute(
                    "UPDATE practice_attempts SET state=%s WHERE id=%s",
                    (
                        f"{'generation' if operation == 'generate' else 'evaluation'}_failed",
                        activity,
                    ),
                )
            elif operation == "generate":
                db.execute(
                    """UPDATE practice_attempts SET task=%s,recording_id=%s,
                       state='awaiting_answer' WHERE id=%s""",
                    (Jsonb(output.model_dump()), asset, activity),
                )
            else:
                complete(db, activity, output.model_dump())
        retained = bool(asset and not error)
    finally:
        if asset and not retained:
            audio.discard(asset)


def complete(db, activity, feedback, answer=None):
    db.execute(
        """UPDATE practice_attempts SET state='complete',completed_at=now(),
           feedback=%s,answer=COALESCE(%s,answer) WHERE id=%s""",
        (Jsonb(feedback), answer, activity),
    )


def submit(db, owner, activity, answer):
    with db.transaction():
        row = owned(db, owner, activity, lock=True)
        if row["answer"] is not None:
            if row["answer"] != answer:
                raise HTTPException(409, "Practice answer is already saved")
            return
        if row["state"] != "awaiting_answer":
            raise HTTPException(409, "Practice activity is not awaiting an answer")
        if not answer.strip() or (row["skill"] != "writing" and answer not in "0 1 2 3".split()):
            raise HTTPException(422, "Invalid answer")
        if row["skill"] == "writing":
            db.execute(
                "UPDATE practice_attempts SET answer=%s,state='evaluating' WHERE id=%s",
                (answer, activity),
            )
            return
        if row["skill"] == "listening":
            try:
                load_media(db, row)
            except provider.ProviderError:
                invalidate_media(db, activity)
                return False
        task = ChoiceTask.model_validate({k: v for k, v in row["task"].items() if k != "criterion"})
        correct = int(answer) == task.answer_index
        fr = row["support_language"] == "fr"
        note = (
            (
                "Réponse correcte. Repérez cet indice."
                if correct
                else "Revoyez cet indice pour comprendre la réponse attendue."
            )
            if fr
            else (
                "Correct. Review the clue that supports your answer."
                if correct
                else "Review this clue to see why the expected answer fits."
            )
        )
        complete(
            db,
            activity,
            {
                "verdict": "meets" if correct else "below",
                "explanation": note,
                "anchor": task.anchor,
                "expected": task.choices[task.answer_index],
                "selected": task.choices[int(answer)],
                "criterion": row["task"]["criterion"],
                "transcript": task.passage if row["skill"] == "listening" else None,
            },
            answer,
        )


def load_media(db, row):
    recording_id = row["recording_id"]
    meta = db.execute(
        """SELECT usage->'audio'->>'sha256' AS digest FROM learning_operations
           WHERE id=%s AND practice_id=%s AND status='ok'""",
        (recording_id, row["id"]),
    ).fetchone()
    if not meta or not meta["digest"]:
        raise provider.ProviderError("audio_unavailable")
    return audio.load(recording_id, meta["digest"])


def invalidate_media(db, activity):
    db.execute(
        """UPDATE practice_attempts SET task=NULL,recording_id=NULL,
           state='generation_failed' WHERE id=%s""",
        (activity,),
    )


def media(db, owner, activity):
    with db.transaction():
        row = owned(db, owner, activity, lock=True)
        if not row["recording_id"]:
            raise HTTPException(404, "Practice recording not found")
        try:
            return load_media(db, row)
        except provider.ProviderError:
            if row["state"] == "awaiting_answer":
                invalidate_media(db, activity)
    raise HTTPException(503, "Practice recording unavailable. Retry preparation")
