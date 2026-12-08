CREATE TABLE roadmaps (
 id uuid PRIMARY KEY,
 profile_id uuid NOT NULL REFERENCES language_profiles(id),
 diagnostic_id uuid NOT NULL,
 diagnostic_revision smallint NOT NULL,
 version integer NOT NULL CHECK(version > 0),
 basis_key text NOT NULL CHECK(basis_key ~ '^[0-9a-f]{64}$'),
 context_key text NOT NULL CHECK(context_key ~ '^[0-9a-f]{64}$'),
 language text NOT NULL CHECK(language IN ('en','fr')),
 support_language text NOT NULL CHECK(support_language IN ('en','fr')),
 plan jsonb NOT NULL CHECK(jsonb_typeof(plan)='object'),
 created_at timestamptz NOT NULL DEFAULT now(),
 accepted_at timestamptz, retired_at timestamptz,
 CHECK(retired_at IS NULL OR retired_at >= accepted_at AND accepted_at IS NOT NULL),
 FOREIGN KEY(profile_id,diagnostic_id) REFERENCES diagnostics(profile_id,id),
 FOREIGN KEY(diagnostic_id,diagnostic_revision) REFERENCES diagnostic_reports(diagnostic_id,revision),
 UNIQUE(profile_id,version), UNIQUE(profile_id,context_key)
);
CREATE UNIQUE INDEX one_active_roadmap ON roadmaps(profile_id)
 WHERE accepted_at IS NOT NULL AND retired_at IS NULL;
CREATE TABLE practice_attempts (
 id uuid PRIMARY KEY,
 roadmap_id uuid NOT NULL REFERENCES roadmaps(id),
 skill text NOT NULL CHECK(skill IN ('reading','writing','listening')),
 study_day date NOT NULL DEFAULT CURRENT_DATE,
 state text NOT NULL CHECK(state IN
  ('generating','generation_failed','awaiting_answer','evaluating','evaluation_failed','complete')),
 task jsonb, recording_id uuid CHECK(recording_id IS NULL OR skill='listening'),
 answer text CHECK(length(answer) BETWEEN 1 AND 6000), feedback jsonb,
 created_at timestamptz NOT NULL DEFAULT now(), completed_at timestamptz,
 UNIQUE(roadmap_id,skill,study_day),
 CHECK((state='complete')=(completed_at IS NOT NULL)),
 CHECK((state='complete')=(feedback IS NOT NULL)),
 CHECK((state IN ('generating','generation_failed'))=(task IS NULL)),
 CHECK((state IN ('evaluating','evaluation_failed','complete'))=(answer IS NOT NULL))
);
CREATE TABLE learning_operations (
 id uuid PRIMARY KEY,
 roadmap_id uuid REFERENCES roadmaps(id),
 practice_id uuid REFERENCES practice_attempts(id),
 operation text NOT NULL CHECK(operation IN ('plan','generate','evaluate')),
 context_key text NOT NULL,
 provider text NOT NULL, model text NOT NULL, prompt_version text NOT NULL,
 status text NOT NULL CHECK(status IN ('running','ok','failed')),
 error_code text, usage jsonb,
 started_at timestamptz NOT NULL DEFAULT now(), finished_at timestamptz,
 CHECK((roadmap_id IS NOT NULL)::int + (practice_id IS NOT NULL)::int <= 1),
 CHECK((operation='plan')=(practice_id IS NULL)),
 CHECK((status='running')=(finished_at IS NULL)),
 CHECK((status='failed')=(error_code IS NOT NULL)),
 UNIQUE(practice_id,id)
);
CREATE UNIQUE INDEX one_running_learning_operation ON learning_operations(context_key)
 WHERE status='running';
CREATE INDEX learning_operation_retries ON learning_operations(context_key,started_at);
ALTER TABLE practice_attempts
 ADD FOREIGN KEY(id,recording_id) REFERENCES learning_operations(practice_id,id);
