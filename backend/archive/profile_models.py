from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    SmallInteger,
    String,
    UniqueConstraint,
    func,
)
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base


class LanguageProfile(Base):
    __tablename__ = "language_profiles"
    __table_args__ = (
        UniqueConstraint("owner_id", "learning_language", name="uq_profiles_owner_language"),
        # The composite FK from learner_settings must reference a unique column pair.
        UniqueConstraint("owner_id", "id", name="uq_profiles_owner_id"),
        CheckConstraint(
            "learning_language IN ('en','de','fr','it','fa')", name="ck_learning_language"
        ),
        CheckConstraint(
            "support_language IN ('en','de','fr','it','fa')", name="ck_support_language"
        ),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    owner_id: Mapped[UUID] = mapped_column(ForeignKey("accounts.id", ondelete="CASCADE"))
    learning_language: Mapped[str] = mapped_column(String(2))
    support_language: Mapped[str] = mapped_column(String(2))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    preferences: Mapped["StudyPreferences | None"] = relationship(
        lazy="joined", cascade="all, delete-orphan", single_parent=True
    )


class StudyPreferences(Base):
    __tablename__ = "study_preferences"
    __table_args__ = (
        CheckConstraint(
            "purpose IN ('travel','academic','career','immigration','everyday','personal','exam')",
            name="ck_study_purpose",
        ),
        CheckConstraint("daily_minutes BETWEEN 5 AND 180", name="ck_daily_minutes"),
        CheckConstraint(
            "correction IN ('immediate','selective','end_of_session')",
            name="ck_correction",
        ),
        CheckConstraint(
            "cardinality(interests) <= 9 AND coalesce(array_ndims(interests), 1) = 1 "
            "AND interests <@ ARRAY['technology','science','music','film','literature',"
            "'sports','travel','business','culture']::varchar[]",
            name="ck_interests",
        ),
        CheckConstraint(
            "cardinality(target_skills) BETWEEN 1 AND 4 AND array_ndims(target_skills) = 1 "
            "AND target_skills <@ ARRAY['reading','writing','listening','speaking']::varchar[]",
            name="ck_target_skills",
        ),
    )

    profile_id: Mapped[UUID] = mapped_column(
        ForeignKey("language_profiles.id", ondelete="CASCADE"), primary_key=True
    )
    purpose: Mapped[str] = mapped_column(String(16))
    interests: Mapped[list[str]] = mapped_column(ARRAY(String(16)))
    daily_minutes: Mapped[int] = mapped_column(SmallInteger)
    target_skills: Mapped[list[str]] = mapped_column(ARRAY(String(9)))
    correction: Mapped[str] = mapped_column(String(16))


class LearnerSettings(Base):
    __tablename__ = "learner_settings"
    __table_args__ = (
        ForeignKeyConstraint(
            ["owner_id", "active_profile_id"],
            ["language_profiles.owner_id", "language_profiles.id"],
            name="fk_settings_owned_profile",
        ),
        CheckConstraint("interface_language IN ('en','fa')", name="ck_interface_language"),
    )

    owner_id: Mapped[UUID] = mapped_column(
        ForeignKey("accounts.id", ondelete="CASCADE"), primary_key=True
    )
    active_profile_id: Mapped[UUID | None]
    interface_language: Mapped[str] = mapped_column(String(2), server_default="en")
