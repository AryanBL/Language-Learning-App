BEGIN;

CREATE TABLE alembic_version (
    version_num VARCHAR(32) NOT NULL, 
    CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num)
);

-- Running upgrade  -> 0001_accounts

CREATE TABLE accounts (
    id UUID NOT NULL, 
    email VARCHAR(320) NOT NULL, 
    password_hash VARCHAR(255) NOT NULL, 
    role VARCHAR(16) DEFAULT 'learner' NOT NULL, 
    verified_at TIMESTAMP WITH TIME ZONE, 
    created_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    PRIMARY KEY (id), 
    CONSTRAINT ck_accounts_email_lower CHECK (email = lower(email)), 
    CONSTRAINT ck_accounts_role CHECK (role IN ('learner', 'tutor')), 
    CONSTRAINT uq_accounts_email UNIQUE (email)
);

CREATE TABLE verification_tokens (
    id UUID NOT NULL, 
    account_id UUID NOT NULL, 
    token_hash VARCHAR(64) NOT NULL, 
    expires_at TIMESTAMP WITH TIME ZONE NOT NULL, 
    consumed_at TIMESTAMP WITH TIME ZONE, 
    created_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    PRIMARY KEY (id), 
    FOREIGN KEY(account_id) REFERENCES accounts (id) ON DELETE CASCADE, 
    UNIQUE (token_hash)
);

CREATE INDEX ix_verification_tokens_account ON verification_tokens (account_id);

CREATE TABLE login_sessions (
    id UUID NOT NULL, 
    account_id UUID NOT NULL, 
    token_hash VARCHAR(64) NOT NULL, 
    expires_at TIMESTAMP WITH TIME ZONE NOT NULL, 
    revoked_at TIMESTAMP WITH TIME ZONE, 
    created_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    PRIMARY KEY (id), 
    FOREIGN KEY(account_id) REFERENCES accounts (id) ON DELETE CASCADE, 
    UNIQUE (token_hash)
);

CREATE INDEX ix_login_sessions_account ON login_sessions (account_id);

INSERT INTO alembic_version (version_num) VALUES ('0001_accounts') RETURNING alembic_version.version_num;

-- Running upgrade 0001_accounts -> 0002_profiles

CREATE TABLE language_profiles (
    id UUID NOT NULL, 
    owner_id UUID NOT NULL, 
    learning_language VARCHAR(2) NOT NULL, 
    support_language VARCHAR(2) NOT NULL, 
    created_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    PRIMARY KEY (id), 
    CONSTRAINT uq_profiles_owner_language UNIQUE (owner_id, learning_language), 
    CONSTRAINT uq_profiles_owner_id UNIQUE (owner_id, id), 
    CONSTRAINT ck_learning_language CHECK (learning_language IN ('en','de','fr','it','fa')), 
    CONSTRAINT ck_support_language CHECK (support_language IN ('en','de','fr','it','fa')), 
    FOREIGN KEY(owner_id) REFERENCES accounts (id) ON DELETE CASCADE
);

CREATE TABLE study_preferences (
    profile_id UUID NOT NULL, 
    purpose VARCHAR(16) NOT NULL, 
    interests VARCHAR(16)[] NOT NULL, 
    daily_minutes SMALLINT NOT NULL, 
    target_skills VARCHAR(9)[] NOT NULL, 
    correction VARCHAR(16) NOT NULL, 
    PRIMARY KEY (profile_id), 
    CONSTRAINT ck_study_purpose CHECK (purpose IN ('travel','academic','career','immigration','everyday','personal','exam')), 
    CONSTRAINT ck_daily_minutes CHECK (daily_minutes BETWEEN 5 AND 180), 
    CONSTRAINT ck_correction CHECK (correction IN ('immediate','selective','end_of_session')), 
    CONSTRAINT ck_interests CHECK (cardinality(interests) <= 9 AND coalesce(array_ndims(interests), 1) = 1 AND interests <@ ARRAY['technology','science','music','film','literature','sports','travel','business','culture']::varchar[]), 
    CONSTRAINT ck_target_skills CHECK (cardinality(target_skills) BETWEEN 1 AND 4 AND array_ndims(target_skills) = 1 AND target_skills <@ ARRAY['reading','writing','listening','speaking']::varchar[]), 
    FOREIGN KEY(profile_id) REFERENCES language_profiles (id) ON DELETE CASCADE
);

CREATE TABLE learner_settings (
    owner_id UUID NOT NULL, 
    active_profile_id UUID, 
    interface_language VARCHAR(2) DEFAULT 'en' NOT NULL, 
    PRIMARY KEY (owner_id), 
    CONSTRAINT fk_settings_owned_profile FOREIGN KEY(owner_id, active_profile_id) REFERENCES language_profiles (owner_id, id), 
    CONSTRAINT ck_interface_language CHECK (interface_language IN ('en','fa')), 
    FOREIGN KEY(owner_id) REFERENCES accounts (id) ON DELETE CASCADE
);

UPDATE alembic_version SET version_num='0002_profiles' WHERE alembic_version.version_num = '0001_accounts';

COMMIT;

