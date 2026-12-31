-- New attempts pin a single C1 passage. Existing attempts retain their two-module delivery.
DO $$
DECLARE legacy_name name;
BEGIN
 SELECT conname INTO STRICT legacy_name
 FROM pg_constraint
 WHERE conrelid='reading_phases'::regclass AND contype='c'
   AND pg_get_constraintdef(oid) LIKE '%(stage = 1) = (second_module IS NOT NULL)%';
 EXECUTE format('ALTER TABLE reading_phases DROP CONSTRAINT %I', legacy_name);
END $$;

ALTER TABLE reading_phases DROP CONSTRAINT reading_single_phase,
 ADD CONSTRAINT reading_single_phase CHECK (stage=1 AND purpose='base');

CREATE OR REPLACE VIEW reading_phase_modules AS
 SELECT id phase_id,attempt_id,stage,1 position,first_module module_id FROM reading_phases
 UNION ALL SELECT id,attempt_id,stage,2,second_module FROM reading_phases
 WHERE second_module IS NOT NULL;

CREATE OR REPLACE FUNCTION reading_phase_guard() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE a assessment_attempts; stamp timestamptz; extra int; points int; valid int;
        counts jsonb; earned int; maximum int; placement text; delivered_modules int;
        single_c1 boolean;
BEGIN
 IF TG_OP='DELETE' THEN RAISE EXCEPTION 'Phase retained'; END IF;
 SELECT * INTO STRICT a FROM assessment_attempts WHERE id=NEW.attempt_id FOR UPDATE;
 IF a.reading_config->>'snapshot_version' IS DISTINCT FROM '6'
 OR a.state='complete' OR NEW.stage<>1 OR NEW.purpose<>'base'
 OR a.reading_abandoned_at IS NOT NULL
 OR EXISTS(SELECT FROM diagnostics WHERE id=a.diagnostic_id AND abandoned_at IS NOT NULL)
 THEN RAISE EXCEPTION 'Phase closed'; END IF;
 IF TG_OP='INSERT' THEN
   IF NEW.reason IS NOT NULL OR NEW.started_at IS NOT NULL OR NEW.deadline_at IS NOT NULL OR NEW.submitted_at IS NOT NULL
      OR NEW.frozen IS NOT NULL OR NEW.scores IS NOT NULL OR NEW.evidence IS NOT NULL
      OR NEW.revision<>0 OR NEW.responses<>'{}' OR NEW.flags<>'{}'
   THEN RAISE EXCEPTION 'Invalid phase initialization'; END IF;
   single_c1=coalesce(a.reading_config->>'delivery'='single_c1',false);
   IF single_c1 IS DISTINCT FROM (NEW.second_module IS NULL)
   THEN RAISE EXCEPTION 'Invalid passage count'; END IF;
   PERFORM FROM reading_modules WHERE id IN (NEW.first_module,NEW.second_module) FOR SHARE;
   SELECT count(DISTINCT x.pos), array_agg(x.pos||'_'||(u->>'id') ORDER BY x.pos,n)
   INTO delivered_modules,NEW.unit_ids
   FROM (VALUES (1,NEW.first_module,CASE WHEN single_c1 THEN 'C1' ELSE 'B2' END),(2,NEW.second_module,'C1')) x(pos,id,band)
   JOIN reading_modules m ON m.id=x.id AND m.blueprint_id=x.band
   CROSS JOIN LATERAL jsonb_array_elements(m.public_module->'scoring_units')
      WITH ORDINALITY AS q(u,n)
   WHERE m.status='accepted' AND reading_module_compatible(m,a.reading_config);
   IF delivered_modules<>(CASE WHEN single_c1 THEN 1 ELSE 2 END)
   THEN RAISE EXCEPTION 'Incomplete phase'; END IF;
   SELECT extra_percent INTO extra FROM reading_accommodations WHERE profile_id=a.profile_id;
   NEW.duration_seconds=(CASE WHEN single_c1 THEN 900 ELSE 1800 END)*(100+coalesce(extra,0))/100;
   RETURN NEW;
 END IF;
 IF NEW.purpose<>OLD.purpose OR ROW(NEW.id,NEW.attempt_id,NEW.stage,NEW.first_module,NEW.second_module,NEW.unit_ids,NEW.duration_seconds,NEW.deadline_at)
 IS DISTINCT FROM ROW(OLD.id,OLD.attempt_id,OLD.stage,OLD.first_module,OLD.second_module,OLD.unit_ids,OLD.duration_seconds,OLD.deadline_at)
 OR OLD.evidence IS NOT NULL OR a.state<>'awaiting_answer'
 THEN RAISE EXCEPTION 'Immutable phase'; END IF;
 stamp=clock_timestamp();
 IF OLD.submitted_at IS NOT NULL THEN
   IF (to_jsonb(NEW)-ARRAY['scores','evidence']) IS DISTINCT FROM (to_jsonb(OLD)-ARRAY['scores','evidence'])
     OR NEW.scores IS NULL OR NEW.evidence IS NULL OR NOT NEW.scores ?& OLD.unit_ids
   THEN RAISE EXCEPTION 'Immutable submission'; END IF;
   SELECT count(*) FILTER (WHERE value='answered_correctly'),
          count(*) FILTER (WHERE value IN ('answered_correctly','answered_incorrectly'))
   INTO points,valid FROM jsonb_each_text(NEW.scores);
   IF (SELECT count(*) FROM jsonb_object_keys(NEW.scores))<>cardinality(OLD.unit_ids)
      OR (NEW.evidence->>'correct')::int IS DISTINCT FROM points
      OR (NEW.evidence->>'valid')::int IS DISTINCT FROM valid
      OR NEW.evidence->>'purpose' IS DISTINCT FROM OLD.purpose
      OR EXISTS(SELECT FROM jsonb_each_text(NEW.scores) s
          WHERE s.value IN ('answered_correctly','answered_incorrectly') AND
          OLD.frozen->s.key->>'status' IS DISTINCT FROM 'answered')
   THEN RAISE EXCEPTION 'Inconsistent phase scores'; END IF;
     WITH slots AS (
       SELECT u->>'difficulty' AS band, NEW.scores->>(x.pos||'_'||(u->>'id')) AS outcome
       FROM (VALUES (1,OLD.first_module),(2,OLD.second_module)) x(pos,id)
       JOIN reading_modules m ON m.id=x.id
       CROSS JOIN LATERAL jsonb_array_elements(m.public_module->'scoring_units') u
     ), by_band AS (
       SELECT band, weight,
              count(*) FILTER (WHERE outcome='answered_correctly') AS correct, count(slots.band) AS total
       FROM (VALUES ('A1',1),('A2',2),('B1',3),('B2',4),('C1',5),('C2',6))
            w(band,weight) LEFT JOIN slots USING(band)
       GROUP BY band,weight
     )
     SELECT jsonb_object_agg(band,jsonb_build_object('weight',weight,'correct',correct,'total',total)),
            sum(correct*weight),sum(total*weight)
     INTO counts,earned,maximum FROM by_band;
     SELECT band INTO placement
     FROM (
       SELECT band, correct, weight, required, required*weight + coalesce(
          sum(total*weight) OVER (ORDER BY weight ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING),0
       ) AS cut
       FROM jsonb_each(counts) c(band, evidence)
       CROSS JOIN LATERAL jsonb_to_record(evidence) n(correct int,total int,weight int)
       CROSS JOIN LATERAL (
         SELECT CASE WHEN OLD.second_module IS NULL THEN least(2,total) ELSE 2 END AS required
       ) threshold
     ) bands
     WHERE earned>=cut AND required>0 AND correct>=required ORDER BY weight DESC LIMIT 1;
     IF NEW.evidence->'difficulty' IS DISTINCT FROM counts
        OR (NEW.evidence->>'points')::int IS DISTINCT FROM earned
        OR (NEW.evidence->>'max_points')::int IS DISTINCT FROM maximum
        OR NEW.evidence->>'placement' IS DISTINCT FROM coalesce(placement,'A1')
        OR NEW.evidence->>'reason' IS DISTINCT FROM OLD.reason
     THEN RAISE EXCEPTION 'Inconsistent weighted reading scores'; END IF;
   RETURN NEW;
 END IF;
 IF NEW.scores IS NOT NULL OR NEW.evidence IS NOT NULL OR NEW.frozen IS NOT NULL OR NEW.reason IS NOT NULL
 THEN RAISE EXCEPTION 'Missing frozen submission'; END IF;
 IF OLD.started_at IS NULL THEN
   IF NEW.started_at IS NULL OR NEW.submitted_at IS NOT NULL OR NEW.revision<>0 OR NEW.responses<>'{}' OR NEW.flags<>'{}'
   THEN RAISE EXCEPTION 'Invalid start'; END IF;
   NEW.started_at=stamp;
   NEW.deadline_at=stamp+NEW.duration_seconds*interval '1 second';
 ELSIF NEW.started_at IS DISTINCT FROM OLD.started_at THEN RAISE EXCEPTION 'Immutable start';
 ELSIF NEW.submitted_at IS NULL THEN
   IF stamp>=OLD.deadline_at THEN RAISE EXCEPTION 'Deadline' USING ERRCODE='P1401'; END IF;
   IF NEW.revision<>OLD.revision+1 OR NOT NEW.flags <@ OLD.unit_ids
      OR EXISTS(SELECT FROM jsonb_each(NEW.responses) x WHERE NOT x.key=ANY(OLD.unit_ids)
         OR jsonb_typeof(x.value)<>'string' OR length(x.value#>>'{}') NOT BETWEEN 1 AND 300)
   THEN RAISE EXCEPTION 'Invalid draft'; END IF;
 ELSE
   IF ROW(NEW.revision,NEW.responses,NEW.flags) IS DISTINCT FROM ROW(OLD.revision,OLD.responses,OLD.flags)
   THEN RAISE EXCEPTION 'Submit saved revision only'; END IF;
   NEW.submitted_at=least(stamp,OLD.deadline_at);
   NEW.reason=CASE WHEN stamp>=OLD.deadline_at THEN 'timeout' ELSE 'manual' END;
   SELECT jsonb_object_agg(u,CASE WHEN OLD.responses ? u
     THEN jsonb_build_object('status','answered','answer',OLD.responses->>u)
     ELSE jsonb_build_object('status',CASE WHEN NEW.reason='timeout' THEN 'timeout_unanswered'
                                         ELSE 'learner_skipped' END) END)
     INTO NEW.frozen FROM unnest(OLD.unit_ids) u;
 END IF;
 RETURN NEW;
END $$;

CREATE OR REPLACE FUNCTION protect_reading_config() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF TG_OP='UPDATE' AND NEW.reading_config IS DISTINCT FROM OLD.reading_config THEN
   RAISE EXCEPTION 'Reading assessment configuration is immutable';
 END IF;
 IF NEW.skill='reading' THEN
   IF TG_OP='UPDATE' AND OLD.reading_abandoned_at IS NULL
      AND NEW.reading_abandoned_at IS NOT NULL
      AND (to_jsonb(NEW)-'reading_abandoned_at') IS NOT DISTINCT FROM
          (to_jsonb(OLD)-'reading_abandoned_at')
   THEN RETURN NEW; END IF;
   IF NEW.rubric_version IS DISTINCT FROM 'reading-module-1'
      OR NEW.reading_config->>'skill_version' IS DISTINCT FROM '2.6.0'
      OR NEW.reading_config->>'blueprint_version' IS DISTINCT FROM '2.6.0'
      OR NEW.reading_config->>'output_contract_version' IS DISTINCT FROM '2.6.0'
      OR NEW.reading_config->>'snapshot_version' IS DISTINCT FROM '6'
   THEN RAISE EXCEPTION 'Reading requires the current weighted configuration'; END IF;
   IF TG_OP='INSERT' AND (
      jsonb_typeof(NEW.reading_config) IS DISTINCT FROM 'object'
      OR NEW.reading_config->>'rubric_version' IS DISTINCT FROM NEW.rubric_version
      OR NEW.reading_config->>'language' IS DISTINCT FROM NEW.language
      OR jsonb_typeof(NEW.reading_config->'blueprints') IS DISTINCT FROM 'object'
      OR jsonb_typeof(NEW.reading_config->'source_manifest') IS DISTINCT FROM 'object'
      OR NEW.reading_config->>'routing_policy' IS NULL
      OR NEW.reading_config->>'scoring_policy' IS NULL
      OR (NEW.reading_config ? 'delivery'
          AND NEW.reading_config->>'delivery' IS DISTINCT FROM 'single_c1')
   ) THEN RAISE EXCEPTION 'A new reading attempt requires an assessment configuration'; END IF;
   IF TG_OP='UPDATE' AND NEW.state IS DISTINCT FROM OLD.state AND NEW.reading_config IS NULL
   THEN RAISE EXCEPTION 'Reading assessment configuration is unavailable'; END IF;
   IF NEW.state='complete' AND (
      NEW.reading_result->>'routing_policy' IS DISTINCT FROM NEW.reading_config->>'routing_policy'
      OR NEW.reading_result->>'scoring_policy' IS DISTINCT FROM NEW.reading_config->>'scoring_policy'
      OR NEW.reading_result->'assessment_versions' IS DISTINCT FROM
         NEW.reading_config - ARRAY['snapshot_version','language','source_manifest','blueprints','delivery']
   ) THEN RAISE EXCEPTION 'Reading report must identify the pinned configuration'; END IF;
 ELSIF NEW.reading_config IS NOT NULL THEN
   RAISE EXCEPTION 'Reading configuration is only for module reading attempts';
 END IF;
 RETURN NEW;
END $$;
