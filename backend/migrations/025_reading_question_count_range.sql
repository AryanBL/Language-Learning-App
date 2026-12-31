-- Accept the actual approved allocation under the immutable blueprint pin.
CREATE OR REPLACE FUNCTION reading_weighted_module_valid(m reading_modules)
RETURNS boolean LANGUAGE sql IMMUTABLE STRICT AS $$
 SELECT coalesce(
     m.blueprint_id IN ('B2','C1')
     AND jsonb_array_length(m.public_module->'passages')=1
     AND jsonb_array_length(m.public_module->'scoring_units') BETWEEN 8 AND 10
     AND (
       SELECT count(DISTINCT u->>'id')=count(*)
          AND count(DISTINCT u->>'competency')>=6
          AND count(DISTINCT u->>'family')>=2
          AND count(*) FILTER (WHERE u->>'family'='MULTIPLE_CHOICE')<=6
          AND count(*) FILTER (WHERE u->>'family' IN ('SHORT_ANSWER','SENTENCE_COMPLETION'))<=4
          AND bool_and(coalesce(u->>'competency' IN ('R01','R02','R03','R04','R05','R06','R07','R08','R09'),false))
          AND bool_and(coalesce(u->>'passage_id'=m.public_module->'passages'->0->>'id',false))
          AND bool_and(coalesce(u->>'difficulty' IN ('A2','B1','B2','C1','C2'),false))
          AND count(*) FILTER (WHERE u->>'difficulty'='A2')
                 BETWEEN CASE m.blueprint_id WHEN 'B2' THEN 2 ELSE 1 END
                     AND CASE m.blueprint_id WHEN 'B2' THEN 4 ELSE 3 END
          AND count(*) FILTER (WHERE u->>'difficulty'='B1') BETWEEN 1 AND 3
          AND count(*) FILTER (WHERE u->>'difficulty'='B2') BETWEEN 1 AND 3
          AND count(*) FILTER (WHERE u->>'difficulty'='C1')
                 BETWEEN 1 AND CASE m.blueprint_id WHEN 'B2' THEN 2 ELSE 3 END
          AND count(*) FILTER (WHERE u->>'difficulty'='C2') BETWEEN 1 AND 3
       FROM jsonb_array_elements(m.public_module->'scoring_units') u
     ),false)
$$;

CREATE OR REPLACE FUNCTION reading_module_compatible(m reading_modules, config jsonb)
RETURNS boolean LANGUAGE sql IMMUTABLE STRICT AS $$
 SELECT coalesce(
     m.language=config->>'language'
     AND m.skill_version='2.6.0' AND m.skill_version=config->>'skill_version'
     AND m.blueprint_version='2.6.0'
     AND reading_weighted_module_valid(m)
     AND jsonb_array_length(m.public_module->'scoring_units') BETWEEN
         coalesce((definition->>'min_scoring_unit_count')::int,
                  (definition->>'scoring_unit_count')::int)
         AND (definition->>'scoring_unit_count')::int
     AND CASE WHEN jsonb_typeof(m.frozen_keys)='array' THEN
       jsonb_array_length(m.frozen_keys)=jsonb_array_length(m.public_module->'scoring_units')
       AND (
       SELECT count(DISTINCT k->>'unit_id')=count(*) AND bool_and(EXISTS (
         SELECT FROM jsonb_array_elements(m.public_module->'scoring_units') u
         WHERE u->>'id'=k->>'unit_id'
       ))
       FROM jsonb_array_elements(m.frozen_keys) k
       )
       ELSE false END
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
 FROM (SELECT config->'blueprints'->m.blueprint_id->'definition') pinned(definition)
$$;

CREATE OR REPLACE FUNCTION reading_phase_guard() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE a assessment_attempts; stamp timestamptz; extra int; points int; valid int;
        counts jsonb; earned int; maximum int; placement text; delivered_modules int;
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
   SELECT count(DISTINCT x.pos), array_agg(x.pos||'_'||(u->>'id') ORDER BY x.pos,n)
   INTO delivered_modules,NEW.unit_ids
   FROM (VALUES (1,NEW.first_module,'B2'),(2,NEW.second_module,'C1')) x(pos,id,band)
   JOIN reading_modules m ON m.id=x.id AND m.blueprint_id=x.band
   CROSS JOIN LATERAL jsonb_array_elements(m.public_module->'scoring_units')
      WITH ORDINALITY AS q(u,n)
   WHERE m.status='accepted' AND reading_module_compatible(m,a.reading_config);
   IF delivered_modules<>2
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
