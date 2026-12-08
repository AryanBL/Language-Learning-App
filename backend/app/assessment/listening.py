"""Owner-scoped recording delivery and bounded repair for unscored items."""

from fastapi import HTTPException
from psycopg.types.json import Jsonb

from app.assessment import audio, provider
from app.assessment.repository import owned


def current_recording(db, item):
    return db.execute(
        """SELECT a.*,(SELECT count(*) FROM listening_plays WHERE recording_id=a.id)
               AS play_count FROM listening_recordings a WHERE a.item_id=%s
               ORDER BY a.revision DESC LIMIT 1""",
        (item,),
    ).fetchone()


def persist(db, item, ticket, recording):
    previous = current_recording(db, item)
    db.execute(
        """INSERT INTO listening_recordings(id,item_id,revision,duration_ms,byte_count,
           sha256,provider,model,voice) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
        (
            ticket,
            item,
            previous["revision"] + 1 if previous else 1,
            recording.duration_ms,
            recording.byte_count,
            recording.sha256,
            recording.provider,
            recording.model,
            recording.voice,
        ),
    )


def invalidate(db, attempt, recording, code):
    db.execute("UPDATE listening_recordings SET status=%s WHERE id=%s", (code, recording["id"]))
    db.execute("UPDATE assessment_attempts SET state='generation_failed' WHERE id=%s", (attempt,))


def authorize(db, owner, attempt, item):
    a = owned(db, owner, attempt, lock=True, writable=True)
    row = db.execute(
        """SELECT i.id FROM assessment_items i WHERE i.id=%s AND i.attempt_id=%s
           AND NOT EXISTS (SELECT 1 FROM assessment_responses r WHERE r.item_id=i.id)""",
        (item, attempt),
    ).fetchone()
    if a["skill"] != "listening" or not row:
        raise HTTPException(404, "Listening item not found")
    recording = current_recording(db, item)
    if a["state"] != "awaiting_answer" or not recording or recording["status"] != "ready":
        raise HTTPException(409, "Recording unavailable. Retry audio preparation")
    return recording


def play(db, owner, attempt, item, grant):
    with db.transaction():
        row = authorize(db, owner, attempt, item)
        replay = db.execute(
            "SELECT 1 FROM listening_plays WHERE recording_id=%s AND request_id=%s",
            (row["id"], grant),
        ).fetchone()
        if replay:
            raise HTTPException(409, "Playback request already used")
        if row["play_count"] >= audio.PLAY_LIMIT:
            raise HTTPException(409, "Playback limit reached")
        try:
            data = audio.load(row["id"], row["sha256"])
        except provider.ProviderError:
            invalidate(db, attempt, row, "missing")
        else:
            db.execute(
                "INSERT INTO listening_plays(recording_id,request_id) VALUES (%s,%s)",
                (row["id"], grant),
            )
            return data
    raise HTTPException(503, "Recording unavailable. Retry audio preparation")


def playback_failed(db, owner, attempt, item, grant):
    with db.transaction():
        row = authorize(db, owner, attempt, item)
        valid = db.execute(
            "SELECT 1 FROM listening_plays WHERE recording_id=%s AND request_id=%s",
            (row["id"], grant),
        ).fetchone()
        if not valid:
            raise HTTPException(409, "Playback request is stale")
        invalidate(db, attempt, row, "playback_failed")


def recording_usage(usage, recording):
    return Jsonb({**usage, "audio": audio.usage_metadata(recording)})
