-- Normalize saved report evidence from stored outcomes before activating the revised contract.
-- Historical scores, placements, blueprint pins and question content are retained.
CREATE TEMP TABLE reading_coverage_upgrade ON COMMIT DROP AS
WITH coverage AS (
 SELECT p.attempt_id, report.ordinal,
        (report.evidence - ARRAY['competency_groups_supported','competency_groups_not_supported'])
        || jsonb_build_object(
            'competencies_assessed', c.assessed,
            'competencies_unassessed', c.unassessed
        ) AS evidence
 FROM reading_phases p
 JOIN assessment_attempts a ON a.id=p.attempt_id AND a.state='complete'
 CROSS JOIN LATERAL jsonb_array_elements(p.evidence->'modules')
      WITH ORDINALITY report(evidence,ordinal)
 JOIN reading_modules m ON m.id=CASE report.ordinal
     WHEN 1 THEN p.first_module WHEN 2 THEN p.second_module END
 CROSS JOIN LATERAL (
     SELECT coalesce(jsonb_agg(competency ORDER BY competency) FILTER (WHERE answered), '[]') assessed,
            coalesce(jsonb_agg(competency ORDER BY competency) FILTER (WHERE NOT answered), '[]') unassessed
     FROM (
       SELECT competency, EXISTS (
         SELECT 1 FROM jsonb_array_elements(m.public_module->'scoring_units') unit
         WHERE unit->>'competency'=competency
           AND p.scores->>(report.ordinal::text||'_'||(unit->>'id'))
               IN ('answered_correctly','answered_incorrectly')
       ) AS answered
       FROM unnest(ARRAY['R01','R02','R03','R04','R05','R06','R07','R08','R09']) c(competency)
     ) by_competency
 ) c
 WHERE a.reading_config->>'snapshot_version'='5'
   AND report.evidence ? 'competency_groups_supported'
)
SELECT attempt_id,jsonb_agg(evidence ORDER BY ordinal) AS modules
FROM coverage GROUP BY attempt_id HAVING count(*)=2;

ALTER TABLE reading_phases DISABLE TRIGGER reading_phase;
UPDATE reading_phases p
 SET evidence=jsonb_set(p.evidence,'{modules}',u.modules)
 FROM reading_coverage_upgrade u WHERE p.attempt_id=u.attempt_id;
ALTER TABLE reading_phases ENABLE TRIGGER reading_phase;

ALTER TABLE assessment_attempts DISABLE TRIGGER attempt_transition;
ALTER TABLE assessment_attempts DISABLE TRIGGER reading_configuration_guard;
UPDATE assessment_attempts a
 SET reading_result=jsonb_set(a.reading_result,'{modules}',u.modules)
 FROM reading_coverage_upgrade u WHERE a.id=u.attempt_id;
ALTER TABLE assessment_attempts ENABLE TRIGGER reading_configuration_guard;
ALTER TABLE assessment_attempts ENABLE TRIGGER attempt_transition;

ALTER TABLE diagnostic_reports DISABLE TRIGGER immutable_diagnostic_report;
UPDATE diagnostic_reports d
 SET report=jsonb_set(d.report,'{skills,reading,reading,modules}',u.modules)
 FROM reading_coverage_upgrade u
 WHERE d.report#>>'{skills,reading,attempt_id}'=u.attempt_id::text
   AND jsonb_typeof(d.report#>'{skills,reading,reading}')='object';
ALTER TABLE diagnostic_reports ENABLE TRIGGER immutable_diagnostic_report;

CREATE OR REPLACE FUNCTION reading_weighted_module_valid(m reading_modules)
RETURNS boolean LANGUAGE sql IMMUTABLE STRICT AS $$
 SELECT coalesce(
     m.blueprint_id IN ('B2','C1')
     AND jsonb_array_length(m.public_module->'passages')=1
     AND jsonb_array_length(m.public_module->'scoring_units')=10
     AND (
       SELECT count(DISTINCT u->>'id')=10
          AND count(DISTINCT u->>'competency')>=6
          AND bool_and(coalesce(u->>'competency' IN ('R01','R02','R03','R04','R05','R06','R07','R08','R09'),false))
          AND bool_and(coalesce(u->>'passage_id'=m.public_module->'passages'->0->>'id',false))
       FROM jsonb_array_elements(m.public_module->'scoring_units') u
     )
     AND EXISTS (
       SELECT 1 FROM (
         SELECT jsonb_object_agg(band,n) AS counts
         FROM (
           SELECT u->>'difficulty' AS band,count(*) AS n
           FROM jsonb_array_elements(m.public_module->'scoring_units') u GROUP BY 1
         ) bands WHERE band IS NOT NULL
       ) mix WHERE mix.counts=CASE WHEN m.blueprint_id='B2' THEN
           '{"A2":3,"B1":2,"B2":2,"C1":1,"C2":2}'::jsonb
         ELSE '{"A2":2,"B1":2,"B2":2,"C1":2,"C2":2}'::jsonb END
     ),false)
$$;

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
     AND m.provenance->'minimum_distinct_competencies'=
         config->'blueprints'->m.blueprint_id->'definition'->'min_distinct_competencies'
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
       SELECT band, correct, weight, 2*weight + coalesce(
          sum(total*weight) OVER (ORDER BY weight ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING),0
       ) AS cut
       FROM jsonb_each(counts) c(band, evidence)
       CROSS JOIN LATERAL jsonb_to_record(evidence) n(correct int,total int,weight int)
     ) bands
     WHERE earned>=cut AND correct>=2 ORDER BY weight DESC LIMIT 1;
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
