CREATE TABLE writing_v2_attempts (
 id uuid PRIMARY KEY,
 profile_id uuid NOT NULL REFERENCES language_profiles(id),
 diagnostic_id uuid,
 request_id uuid NOT NULL,
 language text NOT NULL CHECK(language IN ('en','fr')),
 support_language text NOT NULL CHECK(support_language IN ('en','fr')),
 config jsonb NOT NULL CHECK(jsonb_typeof(config)='object'),
 state text NOT NULL DEFAULT 'awaiting_task' CHECK(state IN
  ('awaiting_task','draft','queued','evaluating','evaluation_failed','complete')),
 error_code text,
 route jsonb NOT NULL DEFAULT '{"key":"screening","reason":"screen"}',
 created_at timestamptz NOT NULL DEFAULT now(),
 abandoned_at timestamptz,
 CHECK(abandoned_at IS NULL OR (diagnostic_id IS NULL AND state<>'complete')),
 UNIQUE(profile_id,request_id), UNIQUE(diagnostic_id), UNIQUE(id,profile_id,language),
 FOREIGN KEY(profile_id,diagnostic_id) REFERENCES diagnostics(profile_id,id)
);
CREATE UNIQUE INDEX one_open_writing_v2 ON writing_v2_attempts(profile_id)
 WHERE diagnostic_id IS NULL AND state <> 'complete' AND abandoned_at IS NULL;
CREATE INDEX writing_v2_attempts_profile_history ON writing_v2_attempts(profile_id,created_at DESC);

CREATE TABLE writing_v2_bank (
 revision_id text PRIMARY KEY,
 task_id text NOT NULL,
 language text NOT NULL CHECK(language IN ('en','fr')),
 blueprint_key text NOT NULL CHECK(blueprint_key IN ('screening','A1','A2','B1','B2','C1','C2')),
 family text NOT NULL, topic text NOT NULL,
 bundle_hash text NOT NULL CHECK(bundle_hash ~ '^[0-9a-f]{64}$'),
 fingerprint text CHECK(fingerprint ~ '^[0-9a-f]{64}$'),
 state text NOT NULL CHECK(state IN ('generated','validation_failed','review_pending',
    'revision_required','rejected','approved','retired','invalidated')),
 public jsonb, private jsonb, review jsonb, provenance jsonb NOT NULL,
 fixture boolean NOT NULL DEFAULT false,
 created_at timestamptz NOT NULL DEFAULT now(),
 CHECK(state<>'approved' OR (review IS NOT NULL AND public IS NOT NULL
   AND private IS NOT NULL AND fingerprint IS NOT NULL)),
 UNIQUE(revision_id,language)
);
CREATE UNIQUE INDEX writing_v2_unique_prompt ON writing_v2_bank(language,fingerprint)
 WHERE fingerprint IS NOT NULL AND state IN ('approved','retired','invalidated');
CREATE UNIQUE INDEX writing_v2_one_current_revision ON writing_v2_bank(task_id)
 WHERE state='approved';
CREATE INDEX writing_v2_inventory ON writing_v2_bank(language,blueprint_key,bundle_hash,family)
 WHERE state='approved';

-- The immutable assignment is also the exposure event, created before the task is delivered.
CREATE TABLE writing_v2_assignments (
 id uuid PRIMARY KEY, attempt_id uuid NOT NULL, profile_id uuid NOT NULL, language text NOT NULL,
 ordinal smallint NOT NULL CHECK(ordinal BETWEEN 1 AND 4),
 revision_id text NOT NULL, task_id text NOT NULL, blueprint_key text NOT NULL,
 family text NOT NULL, topic text NOT NULL, fingerprint text NOT NULL,
 public jsonb NOT NULL, private jsonb NOT NULL, review jsonb NOT NULL,
 delivered_at timestamptz NOT NULL DEFAULT now(),
 UNIQUE(attempt_id,ordinal), UNIQUE(id,attempt_id),
 UNIQUE(profile_id,language,fingerprint),
 FOREIGN KEY(attempt_id,profile_id,language) REFERENCES writing_v2_attempts(id,profile_id,language),
 FOREIGN KEY(revision_id,language) REFERENCES writing_v2_bank(revision_id,language)
);
CREATE INDEX writing_v2_exposure_lineage ON writing_v2_assignments(profile_id,language,task_id);
CREATE TABLE writing_v2_drafts (
 assignment_id uuid PRIMARY KEY REFERENCES writing_v2_assignments(id),
 revision bigint NOT NULL CHECK(revision > 0),
 original text NOT NULL CHECK(length(original)<=12000),
 saved_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE writing_v2_submissions (
 id uuid PRIMARY KEY, assignment_id uuid NOT NULL UNIQUE,
 attempt_id uuid NOT NULL, request_id uuid NOT NULL,
 original text CHECK(length(original)<=12000),
 skipped boolean NOT NULL,
 submitted_at timestamptz NOT NULL DEFAULT now(),
 CHECK(skipped=(original IS NULL)),
 UNIQUE(attempt_id,request_id), UNIQUE(id,attempt_id),
 FOREIGN KEY(assignment_id,attempt_id) REFERENCES writing_v2_assignments(id,attempt_id)
);
CREATE TABLE writing_v2_jobs (
 submission_id uuid PRIMARY KEY REFERENCES writing_v2_submissions(id),
 state text NOT NULL DEFAULT 'queued' CHECK(state IN ('queued','running','failed','done')),
 phase text NOT NULL DEFAULT 'primary' CHECK(phase IN ('primary','additional_review','report')),
 tries smallint NOT NULL DEFAULT 0 CHECK(tries BETWEEN 0 AND 3),
 lease uuid, lease_until timestamptz, error_code text,
 updated_at timestamptz NOT NULL DEFAULT now(),
 CHECK((state='running')=(lease IS NOT NULL AND lease_until IS NOT NULL))
);
CREATE INDEX writing_v2_job_queue ON writing_v2_jobs(updated_at) WHERE state IN ('queued','running');
CREATE TABLE writing_v2_ratings (
 submission_id uuid NOT NULL REFERENCES writing_v2_submissions(id),
 operation text NOT NULL CHECK(operation IN ('evaluate','independent_evaluation','adjudicate')),
 payload jsonb NOT NULL, spans jsonb NOT NULL, provenance jsonb NOT NULL,
 created_at timestamptz NOT NULL DEFAULT now(),
 PRIMARY KEY(submission_id,operation)
);
CREATE TABLE writing_v2_evidence (
 submission_id uuid NOT NULL, attempt_id uuid NOT NULL, competency_id text NOT NULL,
 dimension text, observation jsonb NOT NULL, source_operation text NOT NULL,
 created_at timestamptz NOT NULL DEFAULT now(),
 PRIMARY KEY(submission_id,competency_id),
 FOREIGN KEY(submission_id,attempt_id) REFERENCES writing_v2_submissions(id,attempt_id),
 FOREIGN KEY(submission_id,source_operation) REFERENCES writing_v2_ratings(submission_id,operation)
);
CREATE INDEX writing_v2_evidence_attempt ON writing_v2_evidence(attempt_id);
CREATE TABLE writing_v2_sample_results (
 submission_id uuid PRIMARY KEY REFERENCES writing_v2_submissions(id),
 decision jsonb NOT NULL,
 created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE writing_v2_reports (
 attempt_id uuid PRIMARY KEY REFERENCES writing_v2_attempts(id),
 summary jsonb NOT NULL, public jsonb NOT NULL, feedback_provenance jsonb,
 created_at timestamptz NOT NULL DEFAULT now()
);

CREATE FUNCTION protect_writing_v2_attempt() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF TG_OP='INSERT' THEN
   IF NOT EXISTS (SELECT 1 FROM language_profiles WHERE id=NEW.profile_id
      AND archived_at IS NULL AND learning_language=NEW.language
      AND support_language=NEW.support_language) THEN
     RAISE EXCEPTION 'Invalid writing profile';
   END IF;
   RETURN NEW;
 END IF;
 IF OLD.state='complete' OR OLD.abandoned_at IS NOT NULL OR
    ROW(OLD.id,OLD.profile_id,OLD.diagnostic_id,OLD.request_id,OLD.language,OLD.support_language,
        OLD.config,OLD.created_at) IS DISTINCT FROM
    ROW(NEW.id,NEW.profile_id,NEW.diagnostic_id,NEW.request_id,NEW.language,NEW.support_language,
        NEW.config,NEW.created_at) THEN
   RAISE EXCEPTION 'Immutable writing configuration or final result';
 END IF;
 IF NEW.state='complete' AND NOT EXISTS (
   SELECT 1 FROM writing_v2_reports WHERE attempt_id=NEW.id
 ) THEN RAISE EXCEPTION 'Missing final writing report'; END IF;
 RETURN NEW;
END $$;
CREATE TRIGGER immutable_writing_v2_config BEFORE INSERT OR UPDATE ON writing_v2_attempts
 FOR EACH ROW EXECUTE FUNCTION protect_writing_v2_attempt();
CREATE TRIGGER immutable_writing_v2_assignment BEFORE UPDATE OR DELETE ON writing_v2_assignments
 FOR EACH ROW EXECUTE FUNCTION protect_evidence();
CREATE TRIGGER immutable_writing_v2_submission BEFORE UPDATE OR DELETE ON writing_v2_submissions
 FOR EACH ROW EXECUTE FUNCTION protect_evidence();
CREATE TRIGGER immutable_writing_v2_rating BEFORE UPDATE OR DELETE ON writing_v2_ratings
 FOR EACH ROW EXECUTE FUNCTION protect_evidence();
CREATE TRIGGER immutable_writing_v2_competency BEFORE UPDATE OR DELETE ON writing_v2_evidence
 FOR EACH ROW EXECUTE FUNCTION protect_evidence();
CREATE TRIGGER immutable_writing_v2_sample BEFORE UPDATE OR DELETE ON writing_v2_sample_results
 FOR EACH ROW EXECUTE FUNCTION protect_evidence();
CREATE TRIGGER immutable_writing_v2_report BEFORE UPDATE OR DELETE ON writing_v2_reports
 FOR EACH ROW EXECUTE FUNCTION protect_evidence();


CREATE FUNCTION protect_writing_v2_bank() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF TG_OP='DELETE' THEN
   RAISE EXCEPTION 'Writing bank revisions must be retained for exposure history';
 END IF;
 IF OLD.state IN ('approved','retired','invalidated','rejected','validation_failed') AND
    ROW(OLD.revision_id,OLD.task_id,OLD.language,OLD.blueprint_key,OLD.family,OLD.topic,
        OLD.bundle_hash,OLD.fingerprint,OLD.public,OLD.private,OLD.review,OLD.provenance,
        OLD.fixture,OLD.created_at) IS DISTINCT FROM
    ROW(NEW.revision_id,NEW.task_id,NEW.language,NEW.blueprint_key,NEW.family,NEW.topic,
        NEW.bundle_hash,NEW.fingerprint,NEW.public,NEW.private,NEW.review,NEW.provenance,
        NEW.fixture,NEW.created_at) THEN
   RAISE EXCEPTION 'Immutable reviewed writing revision';
 END IF;
 IF OLD.state IN ('approved','retired','invalidated','rejected','validation_failed') AND
    OLD.state<>NEW.state AND NOT (OLD.state IN ('approved','retired')
      AND NEW.state IN ('retired','invalidated')) THEN
   RAISE EXCEPTION 'Invalid writing bank lifecycle transition';
 END IF;
 RETURN NEW;
END $$;
CREATE TRIGGER immutable_writing_v2_bank BEFORE UPDATE OR DELETE ON writing_v2_bank
 FOR EACH ROW EXECUTE FUNCTION protect_writing_v2_bank();
