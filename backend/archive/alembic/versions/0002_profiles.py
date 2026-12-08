"""Add language profiles, study preferences and learner settings."""

import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import ARRAY

from alembic import op

revision = "0002_profiles"
down_revision = "0001_accounts"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "language_profiles",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column(
            "owner_id", sa.Uuid(), sa.ForeignKey("accounts.id", ondelete="CASCADE"), nullable=False
        ),
        sa.Column("learning_language", sa.String(2), nullable=False),
        sa.Column("support_language", sa.String(2), nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.UniqueConstraint("owner_id", "learning_language", name="uq_profiles_owner_language"),
        sa.UniqueConstraint("owner_id", "id", name="uq_profiles_owner_id"),
        sa.CheckConstraint(
            "learning_language IN ('en','de','fr','it','fa')", name="ck_learning_language"
        ),
        sa.CheckConstraint(
            "support_language IN ('en','de','fr','it','fa')", name="ck_support_language"
        ),
    )
    op.create_table(
        "study_preferences",
        sa.Column(
            "profile_id",
            sa.Uuid(),
            sa.ForeignKey("language_profiles.id", ondelete="CASCADE"),
            primary_key=True,
        ),
        sa.Column("purpose", sa.String(16), nullable=False),
        sa.Column("interests", ARRAY(sa.String(16)), nullable=False),
        sa.Column("daily_minutes", sa.SmallInteger(), nullable=False),
        sa.Column("target_skills", ARRAY(sa.String(9)), nullable=False),
        sa.Column("correction", sa.String(16), nullable=False),
        sa.CheckConstraint(
            "purpose IN ('travel','academic','career','immigration','everyday','personal','exam')",
            name="ck_study_purpose",
        ),
        sa.CheckConstraint("daily_minutes BETWEEN 5 AND 180", name="ck_daily_minutes"),
        sa.CheckConstraint(
            "correction IN ('immediate','selective','end_of_session')", name="ck_correction"
        ),
        sa.CheckConstraint(
            "cardinality(interests) <= 9 AND coalesce(array_ndims(interests), 1) = 1 "
            "AND interests <@ ARRAY['technology','science','music','film','literature',"
            "'sports','travel','business','culture']::varchar[]",
            name="ck_interests",
        ),
        sa.CheckConstraint(
            "cardinality(target_skills) BETWEEN 1 AND 4 AND array_ndims(target_skills) = 1 "
            "AND target_skills <@ ARRAY['reading','writing','listening','speaking']::varchar[]",
            name="ck_target_skills",
        ),
    )
    op.create_table(
        "learner_settings",
        sa.Column(
            "owner_id",
            sa.Uuid(),
            sa.ForeignKey("accounts.id", ondelete="CASCADE"),
            primary_key=True,
        ),
        sa.Column("active_profile_id", sa.Uuid()),
        sa.Column("interface_language", sa.String(2), nullable=False, server_default="en"),
        sa.ForeignKeyConstraint(
            ["owner_id", "active_profile_id"],
            ["language_profiles.owner_id", "language_profiles.id"],
            name="fk_settings_owned_profile",
        ),
        sa.CheckConstraint("interface_language IN ('en','fa')", name="ck_interface_language"),
    )


def downgrade() -> None:
    op.drop_table("learner_settings")
    op.drop_table("study_preferences")
    op.drop_table("language_profiles")
