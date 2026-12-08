from datetime import datetime
from enum import StrEnum
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


class Language(StrEnum):
    EN = "en"
    FR = "fr"


class InterfaceLanguage(StrEnum):
    EN = "en"
    FA = "fa"


class Purpose(StrEnum):
    TRAVEL = "travel"
    ACADEMIC = "academic"
    CAREER = "career"
    IMMIGRATION = "immigration"
    EVERYDAY = "everyday"
    PERSONAL = "personal"
    EXAM = "exam"


class Interest(StrEnum):
    TECHNOLOGY = "technology"
    SCIENCE = "science"
    MUSIC = "music"
    FILM = "film"
    LITERATURE = "literature"
    SPORTS = "sports"
    TRAVEL = "travel"
    BUSINESS = "business"
    CULTURE = "culture"


class Skill(StrEnum):
    READING = "reading"
    WRITING = "writing"
    LISTENING = "listening"
    SPEAKING = "speaking"


class Correction(StrEnum):
    IMMEDIATE = "immediate"
    SELECTIVE = "selective"
    END_OF_SESSION = "end_of_session"


class Preferences(BaseModel):
    model_config = ConfigDict(extra="forbid", from_attributes=True)

    purpose: Purpose
    interests: list[Interest] = Field(max_length=9)
    daily_minutes: int = Field(strict=True, ge=5, le=180)
    target_skills: list[Skill] = Field(min_length=1, max_length=4)
    correction: Correction

    @field_validator("interests", "target_skills")
    @classmethod
    def unique_choices(cls, values: list[Interest] | list[Skill]) -> list[Interest] | list[Skill]:
        if len(set(values)) != len(values):
            raise ValueError("Choose each option at most once")
        return values


class ProfileCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    learning_language: Language
    support_language: Language
    preferences: Preferences | None = None


class SupportUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    support_language: Language


class ActiveUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    profile_id: UUID


class InterfaceUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    interface_language: InterfaceLanguage


class ProfileResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    learning_language: Language
    support_language: Language
    created_at: datetime
    preferences: Preferences | None


class SettingsResponse(BaseModel):
    active_profile_id: UUID | None
    interface_language: InterfaceLanguage


class WorkspaceResponse(SettingsResponse):
    profiles: list[ProfileResponse]
