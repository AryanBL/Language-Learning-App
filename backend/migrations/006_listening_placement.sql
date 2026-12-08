INSERT INTO rubrics(version,skill,criteria,bands)
SELECT 'cefr-listening-2',skill,
       criteria || '{"vocabulary":"Infer the meaning of words in spoken context.",
       "instructions":"Follow spoken directions, conditions or sequences."}'::jsonb,
       bands FROM rubrics WHERE version='cefr-1' AND skill='listening';

CREATE TABLE diagnostics (
 id uuid PRIMARY KEY,
 profile_id uuid NOT NULL REFERENCES language_profiles(id),
 request_id uuid NOT NULL,
 created_at timestamptz NOT NULL DEFAULT now(),
 completed_at timestamptz, abandoned_at timestamptz,
 CHECK(completed_at IS NULL OR abandoned_at IS NULL),
 UNIQUE(profile_id,request_id), UNIQUE(profile_id,id)
);
CREATE UNIQUE INDEX one_open_three_skill_diagnostic ON diagnostics(profile_id)
 WHERE completed_at IS NULL AND abandoned_at IS NULL;

ALTER TABLE assessment_attempts DROP CONSTRAINT assessment_attempts_skill_check;
ALTER TABLE assessment_attempts
 ADD CHECK(skill IN ('reading','writing','listening')),
 ADD COLUMN diagnostic_id uuid,
 ADD FOREIGN KEY(profile_id,diagnostic_id) REFERENCES diagnostics(profile_id,id),
 ADD UNIQUE(diagnostic_id,skill);
DROP INDEX one_open_diagnostic;
CREATE UNIQUE INDEX one_open_diagnostic ON assessment_attempts(profile_id,skill)
 WHERE state <> 'complete' AND diagnostic_id IS NULL;

CREATE TABLE listening_recordings (
 id uuid PRIMARY KEY REFERENCES assessment_operations(id),
 item_id uuid NOT NULL REFERENCES assessment_items(id),
 revision smallint NOT NULL CHECK(revision BETWEEN 1 AND 3),
 duration_ms integer NOT NULL CHECK(duration_ms BETWEEN 2000 AND 120000),
 byte_count integer NOT NULL CHECK(byte_count BETWEEN 1 AND 6291456),
 sha256 text NOT NULL CHECK(sha256 ~ '^[0-9a-f]{64}$'),
 provider text NOT NULL, model text NOT NULL,
 voice text NOT NULL,
 status text NOT NULL DEFAULT 'ready' CHECK(status IN ('ready','missing','playback_failed')),
 created_at timestamptz NOT NULL DEFAULT now(),
 UNIQUE(item_id,revision)
);
CREATE TABLE listening_plays (
 recording_id uuid NOT NULL REFERENCES listening_recordings(id),
 request_id uuid NOT NULL,
 created_at timestamptz NOT NULL DEFAULT now(),
 PRIMARY KEY(recording_id,request_id)
);

CREATE TABLE diagnostic_reports (
 diagnostic_id uuid NOT NULL REFERENCES diagnostics(id),
 revision smallint NOT NULL DEFAULT 1 CHECK(revision > 0),
 policy_version text NOT NULL,
 report jsonb NOT NULL CHECK(jsonb_typeof(report)='object'),
 justification text NOT NULL,
 created_at timestamptz NOT NULL DEFAULT now(),
 PRIMARY KEY(diagnostic_id,revision)
);
CREATE TRIGGER immutable_diagnostic_report BEFORE UPDATE OR DELETE ON diagnostic_reports
 FOR EACH ROW EXECUTE FUNCTION protect_evidence();
CREATE OR REPLACE FUNCTION check_attempt_transition() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF TG_OP='INSERT' THEN
   IF NEW.state <> 'generating' OR NOT EXISTS (
     SELECT 1 FROM language_profiles WHERE id=NEW.profile_id AND archived_at IS NULL
       AND learning_language=NEW.language AND support_language=NEW.support_language
   ) THEN RAISE EXCEPTION 'Invalid diagnostic profile or initial state'; END IF;
   RETURN NEW;
 END IF;
 IF ROW(OLD.id,OLD.profile_id,OLD.request_id,OLD.skill,OLD.language,OLD.support_language,OLD.rubric_version,OLD.diagnostic_id)
    IS DISTINCT FROM ROW(NEW.id,NEW.profile_id,NEW.request_id,NEW.skill,NEW.language,NEW.support_language,NEW.rubric_version,NEW.diagnostic_id)
    OR OLD.state='complete' THEN RAISE EXCEPTION 'Diagnostic identity and final results are immutable'; END IF;
 IF OLD.state <> NEW.state AND NOT (
    (OLD.state='generating' AND NEW.state IN ('awaiting_answer','generation_failed')) OR
    (OLD.state='generation_failed' AND NEW.state='generating') OR
    (OLD.state='awaiting_answer' AND NEW.state='generation_failed' AND OLD.skill='listening') OR
    (OLD.state='awaiting_answer' AND NEW.state='evaluating' AND OLD.skill='writing') OR
    (OLD.state='awaiting_answer' AND NEW.state IN ('generating','complete') AND OLD.skill IN ('reading','listening')) OR
    (OLD.state='evaluating' AND NEW.state IN ('generating','complete','evaluation_failed')) OR
    (OLD.state='evaluation_failed' AND NEW.state='evaluating')
 ) THEN RAISE EXCEPTION 'Invalid diagnostic transition'; END IF;
 IF NEW.state='complete' AND (SELECT count(*) FROM assessment_evaluations WHERE attempt_id=NEW.id)<>5
 THEN RAISE EXCEPTION 'Missing diagnostic evidence'; END IF;
 RETURN NEW;
END $$;
