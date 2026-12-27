-- Retire pre-v2.6 weighted-blueprint Reading records. Keep account, profile and
-- other skill rows, including their diagnostic and roadmap associations.
CREATE TEMP TABLE retired_reading ON COMMIT DROP AS
 SELECT id,diagnostic_id FROM assessment_attempts WHERE skill='reading';

DELETE FROM reading_phase_receipts;
ALTER TABLE reading_phases DISABLE TRIGGER reading_phase;
DELETE FROM reading_phases;
ALTER TABLE reading_phases ENABLE TRIGGER reading_phase;
DELETE FROM reading_reports;

DROP TABLE reading_save_receipts, reading_submissions, reading_drafts, reading_deliveries;
DROP TABLE reading_prefetch;
DROP FUNCTION check_reading_delivery_config(), protect_reading_delivery(),
 reading_timer_guard(), reading_response_guard(), reading_decision_guard();

ALTER TABLE assessment_responses DISABLE TRIGGER immutable_response;
ALTER TABLE assessment_evaluations DISABLE TRIGGER immutable_evaluation;
ALTER TABLE assessment_items DISABLE TRIGGER immutable_item;
DELETE FROM assessment_operations WHERE attempt_id IN (SELECT id FROM retired_reading);
WITH evaluations AS (
 DELETE FROM assessment_evaluations WHERE attempt_id IN (SELECT id FROM retired_reading)
), responses AS (
 DELETE FROM assessment_responses WHERE item_id IN (
  SELECT id FROM assessment_items WHERE attempt_id IN (SELECT id FROM retired_reading)
 )
), items AS (
 DELETE FROM assessment_items WHERE attempt_id IN (SELECT id FROM retired_reading)
)
DELETE FROM assessment_attempts WHERE id IN (SELECT id FROM retired_reading);
ALTER TABLE assessment_responses ENABLE TRIGGER immutable_response;
ALTER TABLE assessment_evaluations ENABLE TRIGGER immutable_evaluation;
ALTER TABLE assessment_items ENABLE TRIGGER immutable_item;

-- Keep the report identities referenced by shared roadmaps. A historical
-- combined placement is withheld once its Reading evidence is retired.
ALTER TABLE diagnostic_reports DISABLE TRIGGER immutable_diagnostic_report;
UPDATE diagnostic_reports
 SET report=(report - ARRAY['overall','priorities','strengths','weaknesses']) ||
     jsonb_build_object('overall',NULL,'status','withheld','priorities','[]'::jsonb,
                        'strengths','[]'::jsonb,'weaknesses','[]'::jsonb,
                        'skills',jsonb_set(report->'skills','{reading}',jsonb_build_object(
                         'attempt_id','','level',NULL,'status','incomplete','evidence','[]'::jsonb,
                         'diverse_evidence',false,'rubric_version','reading-module-1')))
 WHERE diagnostic_id IN (SELECT diagnostic_id FROM retired_reading)
   AND report->'skills' ? 'reading';
ALTER TABLE diagnostic_reports ENABLE TRIGGER immutable_diagnostic_report;

ALTER TABLE reading_modules DISABLE TRIGGER reading_module_guard;
DELETE FROM reading_modules;
ALTER TABLE reading_modules ENABLE TRIGGER reading_module_guard;
ALTER TABLE reading_modules DROP CONSTRAINT reading_accepted_shape,
 ADD CONSTRAINT reading_active_contract CHECK (
   skill_version='2.6.0' AND blueprint_version='2.6.0' AND blueprint_id IN ('B2','C1')
 ),
 ADD CONSTRAINT reading_accepted_shape CHECK (accepted_at IS NULL OR (
    candidate IS NULL AND public_module IS NOT NULL AND frozen_keys IS NOT NULL
    AND blind_review IS NOT NULL AND duplicate_checks IS NOT NULL AND module_hash IS NOT NULL
    AND passage_hashes IS NOT NULL AND cardinality(passage_hashes)=1
    AND semantic_clusters IS NOT NULL));
ALTER TABLE reading_phases ADD CONSTRAINT reading_single_phase CHECK (
    stage=1 AND purpose='base' AND second_module IS NOT NULL
);
DROP INDEX one_challenge_delivery;

CREATE OR REPLACE FUNCTION reading_module_compatible(m reading_modules, config jsonb)
RETURNS boolean LANGUAGE sql IMMUTABLE STRICT AS $$
 SELECT coalesce(
     m.language=config->>'language'
     AND m.skill_version='2.6.0' AND m.skill_version=config->>'skill_version'
     AND m.blueprint_version='2.6.0'
     AND reading_weighted_module_valid(m)
     AND m.blueprint_version=config->>'blueprint_version'
     AND m.blueprint_hash=(config->'blueprint_hashes'->>m.blueprint_id)
     AND m.provenance->>'scoring_policy'=config->>'scoring_policy'
     AND m.provenance->'competency_groups'=
         config->'blueprints'->m.blueprint_id->'definition'->'module_competency_groups'
     AND m.provenance->'calls' @> jsonb_build_array(jsonb_build_object(
       'operation','review',
       'outcome','returned',
       'source_hash',config->'blueprints'->m.blueprint_id->'source_hashes'->>'review',
       'competency_version',config->>'competency_version',
       'contract_version',config->>'output_contract_version'
     ))
     AND EXISTS (
       SELECT 1 FROM unnest(ARRAY['generate','refine']) AS op(name)
       WHERE m.provenance->'calls' @> jsonb_build_array(jsonb_build_object(
         'operation',op.name,
         'outcome','returned',
         'source_hash',config->'blueprints'->m.blueprint_id->'source_hashes'->>op.name,
         'competency_version',config->>'competency_version',
         'contract_version',config->>'output_contract_version'
       ))
     ), false)
$$;

CREATE OR REPLACE FUNCTION reading_phase_guard() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE a assessment_attempts; stamp timestamptz; extra int; points int; valid int;
        counts jsonb; earned int; maximum int; placement text;
BEGIN
 IF TG_OP='DELETE' THEN RAISE EXCEPTION 'Phase retained'; END IF;
 SELECT * INTO STRICT a FROM assessment_attempts WHERE id=NEW.attempt_id FOR UPDATE;
 IF a.reading_config->>'snapshot_version' IS DISTINCT FROM '5'
 OR a.state='complete' OR NEW.stage<>1 OR NEW.purpose<>'base'
 OR a.reading_abandoned_at IS NOT NULL
 OR EXISTS(SELECT FROM diagnostics WHERE id=a.diagnostic_id AND abandoned_at IS NOT NULL)
 THEN RAISE EXCEPTION 'Phase closed'; END IF;
 IF TG_OP='INSERT' THEN
   IF NEW.reason IS NOT NULL OR NEW.started_at IS NOT NULL OR NEW.deadline_at IS NOT NULL OR NEW.submitted_at IS NOT NULL
      OR NEW.frozen IS NOT NULL OR NEW.scores IS NOT NULL OR NEW.evidence IS NOT NULL
      OR NEW.revision<>0 OR NEW.responses<>'{}' OR NEW.flags<>'{}'
   THEN RAISE EXCEPTION 'Invalid phase initialization'; END IF;
   PERFORM FROM reading_modules WHERE id IN (NEW.first_module,NEW.second_module) FOR SHARE;
   SELECT array_agg(x.pos||'_'||(u->>'id') ORDER BY x.pos,n) INTO NEW.unit_ids
   FROM (VALUES (1,NEW.first_module,'B2'),(2,NEW.second_module,'C1')) x(pos,id,band)
   JOIN reading_modules m ON m.id=x.id AND m.blueprint_id=x.band
   CROSS JOIN LATERAL jsonb_array_elements(m.public_module->'scoring_units')
      WITH ORDINALITY AS q(u,n)
   WHERE m.status='accepted' AND reading_module_compatible(m,a.reading_config);
   IF cardinality(NEW.unit_ids) IS DISTINCT FROM 20
   THEN RAISE EXCEPTION 'Incomplete phase'; END IF;
   SELECT extra_percent INTO extra FROM reading_accommodations WHERE profile_id=a.profile_id;
   NEW.duration_seconds=1800*(100+coalesce(extra,0))/100;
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
              count(*) FILTER (WHERE outcome='answered_correctly') AS correct, count(*) AS total
       FROM slots JOIN (VALUES ('A1',1),('A2',2),('B1',3),('B2',4),('C1',5),('C2',6))
            w(band,weight) USING(band)
       GROUP BY band,weight
     )
     SELECT jsonb_object_agg(band,jsonb_build_object('weight',weight,'correct',correct,'total',total)),
            sum(correct*weight),sum(total*weight)
     INTO counts,earned,maximum FROM by_band;
     SELECT band INTO placement
     FROM (VALUES ('A2',8),('B1',16),('B2',27),('C1',41),('C2',58)) b(band,cut)
     WHERE earned>=cut AND (counts->band->>'correct')::int>=2 ORDER BY cut DESC LIMIT 1;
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
   IF NEW.rubric_version IS DISTINCT FROM 'reading-module-1'
      OR NEW.reading_config->>'skill_version' IS DISTINCT FROM '2.6.0'
      OR NEW.reading_config->>'blueprint_version' IS DISTINCT FROM '2.6.0'
      OR NEW.reading_config->>'output_contract_version' IS DISTINCT FROM '2.6.0'
      OR NEW.reading_config->>'snapshot_version' IS DISTINCT FROM '5'
   THEN RAISE EXCEPTION 'Reading requires the current weighted configuration'; END IF;
   IF TG_OP='INSERT' AND (
      jsonb_typeof(NEW.reading_config) IS DISTINCT FROM 'object'
      OR NEW.reading_config->>'rubric_version' IS DISTINCT FROM NEW.rubric_version
      OR NEW.reading_config->>'language' IS DISTINCT FROM NEW.language
      OR jsonb_typeof(NEW.reading_config->'blueprints') IS DISTINCT FROM 'object'
      OR jsonb_typeof(NEW.reading_config->'source_manifest') IS DISTINCT FROM 'object'
      OR NEW.reading_config->>'routing_policy' IS NULL
      OR NEW.reading_config->>'scoring_policy' IS NULL
   ) THEN RAISE EXCEPTION 'A new reading attempt requires an assessment configuration'; END IF;
   IF TG_OP='UPDATE' AND NEW.state IS DISTINCT FROM OLD.state AND NEW.reading_config IS NULL
   THEN RAISE EXCEPTION 'Reading assessment configuration is unavailable'; END IF;
   IF NEW.state='complete' AND (
      NEW.reading_result->>'routing_policy' IS DISTINCT FROM NEW.reading_config->>'routing_policy'
      OR NEW.reading_result->>'scoring_policy' IS DISTINCT FROM NEW.reading_config->>'scoring_policy'
      OR NEW.reading_result->'assessment_versions' IS DISTINCT FROM
         NEW.reading_config - ARRAY['snapshot_version','language','source_manifest','blueprints']
   ) THEN RAISE EXCEPTION 'Reading report must identify the pinned configuration'; END IF;
 ELSIF NEW.reading_config IS NOT NULL THEN
   RAISE EXCEPTION 'Reading configuration is only for module reading attempts';
 END IF;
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
     IF NEW.state='complete' AND (OLD.state<>'awaiting_answer'
        OR NEW.reading_result->>'result_version' IS DISTINCT FROM '3'
        OR NEW.result_level IS DISTINCT FROM NEW.reading_result->>'level'
        OR NOT EXISTS(
           SELECT FROM reading_phases b WHERE b.attempt_id=NEW.id AND b.stage=1
           AND b.submitted_at IS NOT NULL AND b.evidence->>'placement'=NEW.result_level
           AND b.evidence->'modules'=NEW.reading_result->'modules'
           AND b.evidence-ARRAY['purpose','modules','fixture']=NEW.reading_result->'weighted'))
     THEN RAISE EXCEPTION 'Missing weighted reading evidence'; END IF;
   RETURN NEW;
 END IF;
 IF OLD.state <> NEW.state AND NOT (
    (OLD.state='generating' AND NEW.state IN ('awaiting_answer','generation_failed')) OR
    (OLD.state='generation_failed' AND NEW.state='generating') OR
    (OLD.state='awaiting_answer' AND NEW.state='generation_failed' AND OLD.skill='listening') OR
    (OLD.state='awaiting_answer' AND NEW.state='evaluating' AND OLD.skill='writing') OR
    (OLD.state='awaiting_answer' AND NEW.state IN ('generating','complete') AND OLD.skill='listening') OR
    (OLD.state='evaluating' AND NEW.state IN ('generating','complete','evaluation_failed')) OR
    (OLD.state='evaluation_failed' AND NEW.state='evaluating')
 ) THEN RAISE EXCEPTION 'Invalid diagnostic transition'; END IF;
 IF NEW.state='complete' AND (SELECT count(*) FROM assessment_evaluations WHERE attempt_id=NEW.id)<>5
 THEN RAISE EXCEPTION 'Missing diagnostic evidence'; END IF;
 RETURN NEW;
END $$;
