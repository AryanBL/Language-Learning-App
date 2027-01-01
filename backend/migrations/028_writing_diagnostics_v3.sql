ALTER TABLE diagnostics ADD COLUMN writing_v3 boolean NOT NULL DEFAULT false;
ALTER TABLE diagnostics DROP CONSTRAINT diagnostics_profile_id_request_id_key;
CREATE UNIQUE INDEX diagnostics_v3_request ON diagnostics(profile_id, request_id) WHERE writing_v3;
DROP INDEX one_open_three_skill_diagnostic;
CREATE UNIQUE INDEX one_open_three_skill_diagnostic ON diagnostics(profile_id)
    WHERE writing_v3 AND completed_at IS NULL AND abandoned_at IS NULL;

CREATE TABLE writing_v3_attempts (
    id uuid PRIMARY KEY,
    profile_id uuid NOT NULL REFERENCES language_profiles(id) ON DELETE CASCADE,
    diagnostic_id uuid UNIQUE,
    request_id uuid NOT NULL,
    state text NOT NULL CHECK (state IN
        ('generating','draft','evaluating','reporting','complete','failed','archived')),
    policy jsonb NOT NULL,
    tasks jsonb CHECK (jsonb_typeof(tasks) = 'array' AND jsonb_array_length(tasks) = 3),
    drafts jsonb NOT NULL DEFAULT '["","",""]',
    draft_revision integer NOT NULL DEFAULT 0 CHECK (draft_revision >= 0),
    classification jsonb,
    feedback jsonb,
    feedback_failed boolean NOT NULL DEFAULT false,
    journal_sequence bigint NOT NULL DEFAULT 0,
    error_code text,
    created_at timestamptz NOT NULL DEFAULT now(),
    closed_at timestamptz,
    UNIQUE (profile_id, request_id),
    FOREIGN KEY (profile_id, diagnostic_id) REFERENCES diagnostics(profile_id,id) ON DELETE CASCADE
);

CREATE UNIQUE INDEX writing_v3_open_attempt ON writing_v3_attempts(profile_id)
    WHERE diagnostic_id IS NULL AND state NOT IN ('complete','archived');
CREATE INDEX writing_v3_history ON writing_v3_attempts(profile_id, created_at DESC);

CREATE TABLE writing_v3_submissions (
    attempt_id uuid PRIMARY KEY REFERENCES writing_v3_attempts(id) ON DELETE CASCADE,
    request_id uuid NOT NULL,
    originals jsonb NOT NULL CHECK (
        jsonb_typeof(originals) = 'array' AND jsonb_array_length(originals) = 3
    ),
    created_at timestamptz NOT NULL DEFAULT now()
);

-- Slot 0 prepares the set, slots 1–3 evaluate submissions, slot 4 finalizes.
CREATE TABLE writing_v3_jobs (
    attempt_id uuid NOT NULL REFERENCES writing_v3_attempts(id) ON DELETE CASCADE,
    slot smallint NOT NULL CHECK (slot BETWEEN 0 AND 4),
    session_id uuid NOT NULL UNIQUE,
    state text NOT NULL DEFAULT 'queued' CHECK (state IN ('queued','running','done','failed')),
    due_at timestamptz NOT NULL DEFAULT now(),
    lease uuid,
    lease_until timestamptz,
    outcome jsonb,
    error_code text,
    PRIMARY KEY (attempt_id, slot),
    CHECK ((state = 'running') = (lease IS NOT NULL AND lease_until IS NOT NULL))
);
CREATE INDEX writing_v3_due_jobs ON writing_v3_jobs(due_at, lease_until)
    WHERE state IN ('queued','running');

CREATE TABLE writing_v3_checkpoints (
    attempt_id uuid NOT NULL,
    slot smallint NOT NULL,
    stage text NOT NULL,
    input_id text NOT NULL,
    output jsonb NOT NULL,
    accepted_at timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (attempt_id, slot, stage, input_id),
    FOREIGN KEY (attempt_id, slot) REFERENCES writing_v3_jobs(attempt_id, slot) ON DELETE CASCADE
);

CREATE TABLE writing_v3_events (
    sequence bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    attempt_id uuid NOT NULL REFERENCES writing_v3_attempts(id) ON DELETE CASCADE,
    slot smallint,
    stage text NOT NULL,
    event text NOT NULL,
    data jsonb NOT NULL DEFAULT '{}',
    created_at timestamptz NOT NULL DEFAULT clock_timestamp()
);
CREATE INDEX writing_v3_timeline ON writing_v3_events(attempt_id, sequence);

CREATE TABLE writing_v3_audit_payloads (
    event_id bigint PRIMARY KEY REFERENCES writing_v3_events(sequence) ON DELETE CASCADE,
    payload jsonb NOT NULL
);

CREATE FUNCTION protect_writing_v3_input() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    IF TG_TABLE_NAME = 'writing_v3_submissions' THEN
        RAISE EXCEPTION 'Writing V3 submissions are immutable';
    END IF;
    IF NEW.policy IS DISTINCT FROM OLD.policy OR
       (OLD.tasks IS NOT NULL AND NEW.tasks IS DISTINCT FROM OLD.tasks) OR
       (OLD.classification IS NOT NULL AND NEW.classification IS DISTINCT FROM OLD.classification)
    THEN
        RAISE EXCEPTION 'Writing V3 accepted inputs and classification are immutable';
    END IF;
    RETURN NEW;
END $$;

CREATE TRIGGER writing_v3_freeze_submission BEFORE UPDATE ON writing_v3_submissions
    FOR EACH ROW EXECUTE FUNCTION protect_writing_v3_input();
CREATE TRIGGER writing_v3_freeze_attempt BEFORE UPDATE ON writing_v3_attempts
    FOR EACH ROW EXECUTE FUNCTION protect_writing_v3_input();
