INSERT INTO rubrics(version,skill,criteria,bands)
VALUES ('reading-module-1','reading','{}','{}');

ALTER TABLE assessment_attempts
 ADD COLUMN reading_result jsonb,
 ADD COLUMN reading_abandoned_at timestamptz,
 ADD CONSTRAINT assessment_reading_exposure_identity UNIQUE(id,profile_id,language);
-- Replace the legacy completion rule with its equivalent for legacy attempts and
-- one requiring an immutable stage-based report for module-based reading.
ALTER TABLE assessment_attempts DROP CONSTRAINT assessment_attempts_check;
ALTER TABLE assessment_attempts ADD CONSTRAINT assessment_attempt_final_evidence CHECK (
 (rubric_version <> 'reading-module-1' AND reading_result IS NULL
  AND reading_abandoned_at IS NULL AND (state='complete')=(final_evidence_id IS NOT NULL))
 OR
 (rubric_version = 'reading-module-1' AND final_evidence_id IS NULL
  AND (state='complete')=(reading_result IS NOT NULL)
  AND (reading_abandoned_at IS NULL OR (state<>'complete' AND diagnostic_id IS NULL)))
);
DROP INDEX one_open_diagnostic;
CREATE UNIQUE INDEX one_open_diagnostic ON assessment_attempts(profile_id,skill)
 WHERE state <> 'complete' AND diagnostic_id IS NULL AND reading_abandoned_at IS NULL;

CREATE TABLE reading_modules (
 id uuid PRIMARY KEY,
 language text NOT NULL CHECK(language IN ('en','fr')),
 blueprint_id text NOT NULL CHECK(blueprint_id IN ('screening','A1','A2','B1','B2','C1','C2')),
 blueprint_version text NOT NULL,
 target_band text GENERATED ALWAYS AS (nullif(blueprint_id,'screening')) STORED,
 skill_version text NOT NULL,
 blueprint_hash text NOT NULL,
 status text NOT NULL CHECK(status IN ('candidate','validating','rejected','accepted','retired')),
 candidate jsonb,
 public_module jsonb,
 frozen_keys jsonb,
 blind_review jsonb,
 duplicate_checks jsonb,
 module_hash text,
 passage_hashes text[],
 semantic_clusters text[],
 provenance jsonb NOT NULL,
 generated_at timestamptz NOT NULL DEFAULT now(),
 accepted_at timestamptz,
 invalidated_at timestamptz,
 UNIQUE(id,language,blueprint_id),
 CHECK ((status IN ('accepted','retired')) = (accepted_at IS NOT NULL)),
 CHECK (accepted_at IS NULL OR (
    candidate IS NULL AND public_module IS NOT NULL AND frozen_keys IS NOT NULL
    AND blind_review IS NOT NULL AND duplicate_checks IS NOT NULL AND module_hash IS NOT NULL
    AND passage_hashes IS NOT NULL AND cardinality(passage_hashes)=2
    AND semantic_clusters IS NOT NULL
 )),
 CHECK (invalidated_at IS NULL OR status='retired')
);
CREATE INDEX reading_available_modules ON reading_modules(language,blueprint_id,blueprint_version)
 WHERE status='accepted';
CREATE UNIQUE INDEX reading_exact_module ON reading_modules(language,module_hash)
 WHERE accepted_at IS NOT NULL;

CREATE TABLE reading_deliveries (
 id uuid PRIMARY KEY,
 attempt_id uuid NOT NULL,
 profile_id uuid NOT NULL REFERENCES language_profiles(id),
 language text NOT NULL CHECK(language IN ('en','fr')),
 stage smallint NOT NULL CHECK(stage BETWEEN 1 AND 4),
 module_id uuid NOT NULL,
 blueprint_id text NOT NULL,
 passage_ids text[] NOT NULL CHECK(cardinality(passage_ids)=2),
 unit_ids text[] NOT NULL CHECK(cardinality(unit_ids)=8),
 passage_hashes text[] NOT NULL CHECK(cardinality(passage_hashes)=2),
 semantic_clusters text[] NOT NULL,
 routing_reason text NOT NULL,
 prior_evidence jsonb NOT NULL,
 delivered_at timestamptz NOT NULL DEFAULT now(),
 voided_at timestamptz,
 void_reason text,
 submitted_at timestamptz,
 responses jsonb,
 scores jsonb,
 evidence jsonb,
 next_blueprint text CHECK(next_blueprint IN ('A1','A2','B1','B2','C1','C2')),
 next_reason text,
 FOREIGN KEY(attempt_id,profile_id,language) REFERENCES assessment_attempts(id,profile_id,language),
 FOREIGN KEY(module_id,language,blueprint_id) REFERENCES reading_modules(id,language,blueprint_id),
 CHECK ((stage=1)=(blueprint_id='screening')),
 CHECK ((voided_at IS NULL)=(void_reason IS NULL)),
 CHECK ((submitted_at IS NULL)=(responses IS NULL)
    AND (submitted_at IS NULL)=(scores IS NULL) AND (submitted_at IS NULL)=(evidence IS NULL)),
 CHECK ((next_blueprint IS NULL)=(next_reason IS NULL) AND (stage<4 OR next_blueprint IS NULL))
);
CREATE UNIQUE INDEX reading_active_stage ON reading_deliveries(attempt_id,stage)
 WHERE voided_at IS NULL;
CREATE INDEX reading_profile_exposure ON reading_deliveries(profile_id,language);

CREATE FUNCTION protect_reading_module() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF TG_OP='INSERT' THEN
   IF NEW.status<>'candidate' THEN RAISE EXCEPTION 'Reading generation starts with a candidate'; END IF;
   RETURN NEW;
 END IF;
 IF TG_OP='DELETE' THEN
   RAISE EXCEPTION 'Reading bank records are retained';
 END IF;
 IF OLD.status IN ('accepted','retired') AND (
   NEW.status <> 'retired'
   OR (OLD.invalidated_at IS NOT NULL AND OLD.invalidated_at IS DISTINCT FROM NEW.invalidated_at)
   OR to_jsonb(OLD) - ARRAY['status','invalidated_at','target_band']
      IS DISTINCT FROM to_jsonb(NEW) - ARRAY['status','invalidated_at','target_band']
 ) THEN
   RAISE EXCEPTION 'Accepted reading content and keys are frozen';
 END IF;
 IF OLD.status='rejected'
   OR (OLD.status='candidate' AND NEW.status NOT IN ('candidate','validating','rejected'))
   OR (OLD.status='validating' AND NEW.status NOT IN ('validating','rejected','accepted'))
 THEN
   RAISE EXCEPTION 'Invalid reading module transition';
 END IF;
 RETURN NEW;
END $$;
CREATE TRIGGER reading_module_guard BEFORE INSERT OR UPDATE OR DELETE ON reading_modules
 FOR EACH ROW EXECUTE FUNCTION protect_reading_module();

CREATE FUNCTION protect_reading_delivery() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF TG_OP='INSERT' THEN
   IF NOT EXISTS (SELECT 1 FROM reading_modules WHERE id=NEW.module_id AND status='accepted')
      OR NOT EXISTS (SELECT 1 FROM assessment_attempts WHERE id=NEW.attempt_id
                     AND rubric_version='reading-module-1' AND reading_abandoned_at IS NULL
                     AND state<>'complete')
   THEN RAISE EXCEPTION 'Reading delivery requires an accepted module and open reading attempt'; END IF;
   RETURN NEW;
 END IF;
 IF TG_OP='DELETE' THEN
   RAISE EXCEPTION 'Reading exposure is permanent';
 END IF;
 IF NEW.attempt_id<>OLD.attempt_id OR NEW.profile_id<>OLD.profile_id
   OR NEW.language<>OLD.language OR NEW.module_id<>OLD.module_id OR NEW.stage<>OLD.stage
   OR NEW.id<>OLD.id OR NEW.delivered_at<>OLD.delivered_at OR NEW.blueprint_id<>OLD.blueprint_id
   OR NEW.passage_ids<>OLD.passage_ids OR NEW.unit_ids<>OLD.unit_ids
   OR NEW.passage_hashes<>OLD.passage_hashes OR NEW.semantic_clusters<>OLD.semantic_clusters
   OR NEW.routing_reason<>OLD.routing_reason OR NEW.prior_evidence<>OLD.prior_evidence
   OR OLD.voided_at IS NOT NULL
   OR (OLD.submitted_at IS NOT NULL AND
       to_jsonb(OLD) - ARRAY['voided_at','void_reason']
       IS DISTINCT FROM to_jsonb(NEW) - ARRAY['voided_at','void_reason'])
 THEN
   RAISE EXCEPTION 'Reading assignments and submitted responses are immutable';
 END IF;
 RETURN NEW;
END $$;
CREATE TRIGGER reading_delivery_guard BEFORE INSERT OR UPDATE OR DELETE ON reading_deliveries
 FOR EACH ROW EXECUTE FUNCTION protect_reading_delivery();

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
 IF NEW.rubric_version='reading-module-1' THEN
   IF OLD.reading_abandoned_at IS NOT NULL OR NEW.state NOT IN
      ('generating','awaiting_answer','complete')
   THEN RAISE EXCEPTION 'Invalid module reading transition'; END IF;
   IF NEW.state='complete' AND (
       (SELECT count(*) FROM reading_deliveries
        WHERE attempt_id=NEW.id AND voided_at IS NULL AND submitted_at IS NOT NULL) NOT IN (3,4)
       OR NOT EXISTS (
          SELECT 1 FROM reading_deliveries WHERE attempt_id=NEW.id AND voided_at IS NULL
             AND submitted_at IS NOT NULL AND stage>=3 AND next_blueprint IS NULL
       )
   ) THEN RAISE EXCEPTION 'Missing module reading evidence'; END IF;
   RETURN NEW;
 END IF;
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
