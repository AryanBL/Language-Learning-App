from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends
from psycopg import Connection

from app.auth.router import learner
from app.auth.schemas import AccountResponse as Account
from app.db import get_db
from app.footprints import traced
from app.profiles import service
from app.profiles.schemas import (
    ActiveUpdate,
    InterfaceUpdate,
    Preferences,
    ProfileCreate,
    ProfileResponse,
    SettingsResponse,
    SupportUpdate,
    WorkspaceResponse,
)

router = APIRouter(prefix="/api", tags=["learner profiles"])
Learner = Annotated[Account, Depends(learner)]
DB = Annotated[Connection, Depends(get_db)]


@router.get("/profiles")
@traced
def list_profiles(account: Learner, db: DB) -> WorkspaceResponse:
    """List the learner's profiles and restore their workspace settings."""
    return service.workspace(db, account.id)


@router.post("/profiles", status_code=201)
def create_profile(body: ProfileCreate, account: Learner, db: DB) -> ProfileResponse:
    """Create and select a profile, optionally with its full study preferences."""
    return service.create_profile(db, account.id, body)


@router.get("/profiles/{profile_id}")
def get_profile(profile_id: UUID, account: Learner, db: DB) -> ProfileResponse:
    return ProfileResponse.model_validate(service.owned_profile(db, account.id, profile_id))


@router.patch("/profiles/{profile_id}")
def update_support(
    profile_id: UUID, body: SupportUpdate, account: Learner, db: DB
) -> ProfileResponse:
    return service.change_support(db, account.id, profile_id, body.support_language)


@router.put("/profiles/{profile_id}/preferences")
def update_preferences(
    profile_id: UUID, body: Preferences, account: Learner, db: DB
) -> Preferences:
    with db.transaction():
        db.execute(
            "SELECT id FROM language_profiles WHERE id=%s AND owner_id=%s FOR UPDATE",
            (profile_id, account.id),
        )
        service.owned_profile(db, account.id, profile_id)
        return service.save_preferences(db, profile_id, body)


@router.patch("/me/active-profile")
def select_active(body: ActiveUpdate, account: Learner, db: DB) -> SettingsResponse:
    service.owned_profile(db, account.id, body.profile_id)
    service.set_active(db, account.id, body.profile_id)
    state = service.workspace(db, account.id)
    return SettingsResponse(
        active_profile_id=state.active_profile_id, interface_language=state.interface_language
    )


@router.patch("/me/settings")
def update_interface(body: InterfaceUpdate, account: Learner, db: DB) -> SettingsResponse:
    service.save_interface(db, account.id, body.interface_language)
    state = service.workspace(db, account.id)
    return SettingsResponse(
        active_profile_id=state.active_profile_id, interface_language=state.interface_language
    )
