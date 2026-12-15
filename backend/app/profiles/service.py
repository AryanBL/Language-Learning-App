from uuid import uuid4

from fastapi import HTTPException

from app.footprints import traced
from app.profiles.schemas import Preferences, ProfileResponse, WorkspaceResponse

PROFILE = """SELECT p.id,p.learning_language,p.support_language,p.created_at,
    to_jsonb(s) - 'profile_id' AS preferences FROM language_profiles p
    LEFT JOIN study_preferences s ON s.profile_id=p.id
    WHERE p.archived_at IS NULL AND p.owner_id=%s"""


@traced
def owned_profile(db, owner_id, profile_id):
    row = db.execute(PROFILE + " AND p.id=%s", (owner_id, profile_id)).fetchone()
    if not row:
        raise HTTPException(404, "Profile not found")
    return ProfileResponse.model_validate(row)


@traced
def workspace(db, owner_id):
    settings = (
        db.execute("SELECT * FROM learner_settings WHERE owner_id=%s", (owner_id,)).fetchone() or {}
    )
    profiles = [
        ProfileResponse.model_validate(row)
        for row in db.execute(PROFILE + " ORDER BY p.created_at,p.id", (owner_id,))
    ]
    active = settings.get("active_profile_id")
    if not any(p.id == active for p in profiles):
        active = profiles[0].id if profiles else None
    return WorkspaceResponse(
        profiles=profiles,
        active_profile_id=active,
        interface_language=settings.get("interface_language", "en"),
    )


def set_active(db, owner_id, profile_id):
    db.execute(
        """INSERT INTO learner_settings(owner_id,active_profile_id) VALUES (%s,%s)
        ON CONFLICT (owner_id) DO UPDATE SET active_profile_id=excluded.active_profile_id""",
        (owner_id, profile_id),
    )


def create_profile(db, owner_id, body):
    profile_id = uuid4()
    with db.transaction():
        inserted = db.execute(
            """INSERT INTO language_profiles(id,owner_id,learning_language,support_language)
            VALUES (%s,%s,%s,%s) ON CONFLICT (owner_id,learning_language)
            WHERE archived_at IS NULL DO NOTHING""",
            (profile_id, owner_id, body.learning_language, body.support_language),
        )
        if not inserted.rowcount:
            raise HTTPException(409, "You already have a profile for this learning language")
        if body.preferences:
            save_preferences(db, profile_id, body.preferences)
        set_active(db, owner_id, profile_id)
        return owned_profile(db, owner_id, profile_id)


def save_preferences(db, profile_id, body: Preferences):
    db.execute(
        """INSERT INTO study_preferences(profile_id,purpose,
            interests,daily_minutes,target_skills,correction)
        VALUES (%(id)s,%(purpose)s,%(interests)s,%(daily_minutes)s,%(target_skills)s,%(correction)s)
        ON CONFLICT (profile_id) DO UPDATE
            SET purpose=excluded.purpose, interests=excluded.interests,
        daily_minutes=excluded.daily_minutes,
            target_skills=excluded.target_skills,correction=excluded.correction""",
        {"id": profile_id, **body.model_dump(mode="json")},
    )
    return body


def change_support(db, owner_id, profile_id, language):
    with db.transaction():
        db.execute(
            """UPDATE language_profiles SET support_language=%s
                   WHERE id=%s AND owner_id=%s AND archived_at IS NULL""",
            (language, profile_id, owner_id),
        )
        return owned_profile(db, owner_id, profile_id)


def save_interface(db, owner_id, language):
    db.execute(
        """INSERT INTO learner_settings(owner_id,interface_language) VALUES (%s,%s)
        ON CONFLICT (owner_id) DO UPDATE SET interface_language=excluded.interface_language""",
        (owner_id, language),
    )
