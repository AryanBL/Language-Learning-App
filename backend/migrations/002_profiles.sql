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
