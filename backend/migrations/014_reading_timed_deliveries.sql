-- NULL timing identifies historical, untimed deliveries. Their keys and reports stay frozen.
CREATE TABLE reading_accommodations (
 profile_id uuid PRIMARY KEY REFERENCES language_profiles(id),
 extra_percent smallint NOT NULL CHECK(extra_percent IN (25,50))
);
ALTER TABLE reading_deliveries
 DROP CONSTRAINT reading_deliveries_unit_ids_check,
 ADD COLUMN timing_policy text,
 ADD COLUMN duration_seconds integer,
 ADD COLUMN extra_percent smallint NOT NULL DEFAULT 0 CHECK(extra_percent IN (0,25,50)),
 ADD COLUMN started_at timestamptz,
 ADD COLUMN deadline_at timestamptz,
 ADD COLUMN submission_reason text CHECK(submission_reason IN ('manual','timeout')),
 ADD CONSTRAINT reading_timing_shape CHECK(
   (timing_policy IS NULL AND cardinality(unit_ids)=8 AND duration_seconds IS NULL
     AND started_at IS NULL AND deadline_at IS NULL AND submission_reason IS NULL)
   OR (timing_policy IS NOT NULL AND duration_seconds IS NOT NULL AND duration_seconds>0
     AND (started_at IS NULL)=(deadline_at IS NULL)
     AND (started_at IS NULL OR deadline_at=started_at+duration_seconds*interval '1 second')
     AND (submitted_at IS NULL)=(submission_reason IS NULL))
 );
CREATE INDEX reading_expiring ON reading_deliveries(deadline_at)
 WHERE voided_at IS NULL AND submitted_at IS NULL AND deadline_at IS NOT NULL;

CREATE TABLE reading_drafts (
 delivery_id uuid PRIMARY KEY REFERENCES reading_deliveries(id),
 revision bigint NOT NULL DEFAULT 0,
 responses jsonb NOT NULL DEFAULT '{}' CHECK(jsonb_typeof(responses)='object'),
 flags text[] NOT NULL DEFAULT '{}',
 updated_at timestamptz NOT NULL DEFAULT clock_timestamp()
);
CREATE TABLE reading_save_receipts (
 delivery_id uuid REFERENCES reading_drafts(delivery_id),
 request_id uuid,
 digest text NOT NULL,
 revision bigint NOT NULL,
 PRIMARY KEY(delivery_id,request_id)
);
CREATE TABLE reading_submissions (
 delivery_id uuid PRIMARY KEY REFERENCES reading_drafts(delivery_id),
 revision bigint NOT NULL,
 responses jsonb NOT NULL,
 reason text NOT NULL CHECK(reason IN ('manual','timeout')),
 submitted_at timestamptz NOT NULL,
 recorded_at timestamptz NOT NULL
);

CREATE FUNCTION reading_timer_guard() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE cfg jsonb;
BEGIN
 IF TG_OP='INSERT' THEN
   SELECT reading_config INTO cfg FROM assessment_attempts WHERE id=NEW.attempt_id;
   IF NEW.timing_policy IS DISTINCT FROM cfg->>'timing_policy'
      OR NEW.started_at IS NOT NULL OR NEW.submitted_at IS NOT NULL
      OR (cfg->>'snapshot_version'='2' AND (NEW.timing_policy IS NULL OR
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
CREATE TRIGGER reading_timer BEFORE INSERT OR UPDATE ON reading_deliveries
 FOR EACH ROW EXECUTE FUNCTION reading_timer_guard();

CREATE FUNCTION reading_response_guard() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE d reading_deliveries; draft reading_drafts; stamp timestamptz;
BEGIN
 IF TG_OP='DELETE' OR (TG_TABLE_NAME='reading_submissions' AND TG_OP='UPDATE')
 THEN RAISE EXCEPTION 'Reading responses retained'; END IF;
 SELECT * INTO STRICT d FROM reading_deliveries WHERE id=NEW.delivery_id FOR UPDATE;
 IF d.started_at IS NULL OR d.voided_at IS NOT NULL OR d.submitted_at IS NOT NULL
    OR EXISTS(SELECT FROM reading_submissions WHERE delivery_id=d.id)
    OR NOT EXISTS(SELECT FROM assessment_attempts a LEFT JOIN diagnostics g ON g.id=a.diagnostic_id
      WHERE a.id=d.attempt_id AND a.state='awaiting_answer' AND a.reading_abandoned_at IS NULL
      AND g.abandoned_at IS NULL)
 THEN RAISE EXCEPTION 'Reading delivery closed'; END IF;
 stamp=clock_timestamp();
 IF TG_TABLE_NAME='reading_drafts' THEN
   IF stamp>=d.deadline_at THEN RAISE EXCEPTION 'Reading deadline' USING ERRCODE='P1401'; END IF;
   IF TG_OP='UPDATE' AND (OLD.delivery_id<>NEW.delivery_id OR NEW.revision<>OLD.revision+1)
   THEN RAISE EXCEPTION 'Invalid reading revision'; END IF;
   IF NOT NEW.flags <@ d.unit_ids OR EXISTS(SELECT FROM jsonb_each(NEW.responses) x
      WHERE NOT x.key=ANY(d.unit_ids) OR jsonb_typeof(x.value)<>'string')
   THEN RAISE EXCEPTION 'Unknown reading response'; END IF;
   NEW.updated_at=stamp;
 ELSE
   SELECT * INTO STRICT draft FROM reading_drafts WHERE delivery_id=d.id FOR UPDATE;
   NEW.recorded_at=stamp;
   NEW.reason=CASE WHEN stamp>=d.deadline_at THEN 'timeout' ELSE 'manual' END;
   NEW.submitted_at=least(stamp,d.deadline_at);
   NEW.revision=draft.revision;
   SELECT jsonb_object_agg(u,CASE WHEN draft.responses ? u
     THEN jsonb_build_object('status','answered','answer',draft.responses->>u)
     ELSE jsonb_build_object('status',CASE WHEN NEW.reason='timeout' THEN 'timeout_unanswered'
                                         ELSE 'learner_skipped' END) END)
     INTO NEW.responses FROM unnest(d.unit_ids) u;
 END IF;
 RETURN NEW;
END $$;
CREATE TRIGGER reading_draft_guard BEFORE INSERT OR UPDATE OR DELETE ON reading_drafts
 FOR EACH ROW EXECUTE FUNCTION reading_response_guard();
CREATE TRIGGER reading_submission_guard BEFORE INSERT OR UPDATE OR DELETE ON reading_submissions
 FOR EACH ROW EXECUTE FUNCTION reading_response_guard();
