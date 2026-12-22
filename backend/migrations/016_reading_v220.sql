ALTER TABLE reading_modules DROP CONSTRAINT reading_modules_check1,
 ADD CONSTRAINT reading_accepted_shape CHECK (accepted_at IS NULL OR (
    candidate IS NULL AND public_module IS NOT NULL AND frozen_keys IS NOT NULL
    AND blind_review IS NOT NULL AND duplicate_checks IS NOT NULL AND module_hash IS NOT NULL
    AND passage_hashes IS NOT NULL AND cardinality(passage_hashes)=
       CASE WHEN skill_version='2.2.0' AND blueprint_id<>'screening' THEN 1 ELSE 2 END
    AND semantic_clusters IS NOT NULL));
ALTER TABLE reading_deliveries DROP CONSTRAINT reading_deliveries_passage_ids_check,
 DROP CONSTRAINT reading_deliveries_passage_hashes_check,
 ADD CHECK (cardinality(passage_ids)=cardinality(passage_hashes)
    AND cardinality(passage_ids)=CASE WHEN timing_policy='reading-timing-2' AND stage>1 THEN 1 ELSE 2 END),
 ADD CHECK (timing_policy IS DISTINCT FROM 'reading-timing-2' OR
    (stage<=3 AND (stage<3 OR next_blueprint IS NULL)));

CREATE TABLE reading_reports (
 attempt_id uuid PRIMARY KEY REFERENCES assessment_attempts(id),
 status text NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','ready','failed')),
 tries int NOT NULL DEFAULT 0,
 lease_until timestamptz NOT NULL DEFAULT now(),
 report jsonb, error text,
 CHECK ((status='ready')=(report IS NOT NULL)),
 CHECK ((status='failed')=(error IS NOT NULL))
);
CREATE INDEX reading_reports_due ON reading_reports(lease_until) WHERE status='pending';

CREATE OR REPLACE FUNCTION reading_timer_guard() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE cfg jsonb;
BEGIN
 IF TG_OP='INSERT' THEN
   SELECT reading_config INTO cfg FROM assessment_attempts WHERE id=NEW.attempt_id;
   IF NEW.timing_policy IS DISTINCT FROM cfg->>'timing_policy'
      OR NEW.started_at IS NOT NULL OR NEW.submitted_at IS NOT NULL
      OR (cfg->>'snapshot_version' IN ('2','3') AND (NEW.timing_policy IS NULL OR
         cardinality(NEW.unit_ids) IS DISTINCT FROM
           (cfg->'blueprints'->NEW.blueprint_id->'definition'->>'scoring_unit_count')::int
         OR NEW.unit_ids IS DISTINCT FROM ARRAY(SELECT u->>'id' FROM reading_modules m,
              jsonb_array_elements(m.public_module->'scoring_units') u WHERE m.id=NEW.module_id)))
   THEN RAISE EXCEPTION 'Invalid reading delivery configuration'; END IF;
   RETURN NEW;
 END IF;
 IF ROW(NEW.duration_seconds,NEW.timing_policy,NEW.extra_percent)
     IS DISTINCT FROM ROW(OLD.duration_seconds,OLD.timing_policy,OLD.extra_percent)
    OR (OLD.started_at IS NOT NULL AND ROW(NEW.started_at,NEW.deadline_at)
       IS DISTINCT FROM ROW(OLD.started_at,OLD.deadline_at))
 THEN RAISE EXCEPTION 'Reading timing is immutable'; END IF;
 IF NEW.timing_policy IS NULL THEN RETURN NEW; END IF;
 IF OLD.started_at IS NULL AND NEW.started_at IS NOT NULL THEN
   NEW.started_at=clock_timestamp();
   NEW.deadline_at=NEW.started_at+NEW.duration_seconds*interval '1 second';
 END IF;
 IF NEW.submitted_at IS NOT NULL AND NOT EXISTS (
    SELECT FROM reading_submissions s WHERE s.delivery_id=NEW.id AND
     s.submitted_at=NEW.submitted_at AND s.reason=NEW.submission_reason AND s.responses=NEW.responses)
 THEN RAISE EXCEPTION 'Reading evaluation needs its frozen submission'; END IF;
 RETURN NEW;
END $$;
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
        WHERE attempt_id=NEW.id AND voided_at IS NULL AND submitted_at IS NOT NULL) NOT BETWEEN
         CASE WHEN NEW.reading_config->>'snapshot_version'='3' THEN 1 ELSE 3 END
         AND CASE WHEN NEW.reading_config->>'snapshot_version'='3' THEN 3 ELSE 4 END
       OR NOT EXISTS (
          SELECT 1 FROM reading_deliveries WHERE attempt_id=NEW.id AND voided_at IS NULL
             AND submitted_at IS NOT NULL AND stage>=CASE WHEN NEW.reading_config->>'snapshot_version'='3' THEN 1 ELSE 3 END AND next_blueprint IS NULL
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
