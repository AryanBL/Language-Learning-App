ALTER TABLE reading_modules DROP CONSTRAINT reading_accepted_shape,
 ADD CONSTRAINT reading_accepted_shape CHECK (accepted_at IS NULL OR (
    candidate IS NULL AND public_module IS NOT NULL AND frozen_keys IS NOT NULL
    AND blind_review IS NOT NULL AND duplicate_checks IS NOT NULL AND module_hash IS NOT NULL
    AND passage_hashes IS NOT NULL AND cardinality(passage_hashes)=
       CASE WHEN skill_version IN ('2.2.0','2.3.0','2.5.0') AND blueprint_id<>'screening' THEN 1 ELSE 2 END
    AND semantic_clusters IS NOT NULL));

-- The two bank blueprints each supply ten questions across all six bands.
CREATE FUNCTION reading_weighted_module_valid(m reading_modules)
RETURNS boolean LANGUAGE sql IMMUTABLE STRICT AS $$
 SELECT coalesce(
     m.blueprint_id IN ('B2','C1')
     AND jsonb_array_length(m.public_module->'passages')=1
     AND jsonb_array_length(m.public_module->'scoring_units')=10
     AND (
       SELECT count(DISTINCT u->>'id')=10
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
           '{"A1":2,"A2":2,"B1":2,"B2":1,"C1":1,"C2":2}'::jsonb
         ELSE '{"A1":2,"A2":1,"B1":1,"B2":2,"C1":2,"C2":2}'::jsonb END
     ),false)
$$;

CREATE OR REPLACE FUNCTION reading_module_compatible(m reading_modules, config jsonb)
RETURNS boolean LANGUAGE sql IMMUTABLE STRICT AS $$
 SELECT coalesce(
     m.language=config->>'language'
     AND m.skill_version=config->>'skill_version'
     AND (m.skill_version<>'2.5.0' OR reading_weighted_module_valid(m))
     AND m.blueprint_version=config->>'blueprint_version'
     AND m.blueprint_hash=(config->'blueprint_hashes'->>m.blueprint_id)
     AND m.provenance->>'scoring_policy'=config->>'scoring_policy'
     AND m.provenance->'competency_groups'=
         config->'blueprints'->m.blueprint_id->'definition'->'module_competency_groups'
     AND EXISTS (
       SELECT 1
       FROM unnest(ARRAY['returned','schema_validation','invalid_json','review_coverage'])
         AS review_call(outcome)
       WHERE m.provenance->'calls' @> jsonb_build_array(jsonb_build_object(
         'operation','review',
         'outcome',review_call.outcome,
         'source_hash',config->'blueprints'->m.blueprint_id->'source_hashes'->>'review',
         'competency_version',config->>'competency_version',
         'contract_version',config->>'output_contract_version'
       ))
       AND (
         review_call.outcome='returned'
         OR (
           config->>'snapshot_version'='4'
           AND m.skill_version='2.3.0'
           AND m.provenance->'stages'->>'review'='advisory'
           AND m.blind_review->>'status'='inconclusive'
           AND m.blind_review->'warnings' @> jsonb_build_array(review_call.outcome)
         )
       )
     )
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
        weighted boolean; counts jsonb; earned int; maximum int; placement text;
BEGIN
 IF TG_OP='DELETE' THEN RAISE EXCEPTION 'Phase retained'; END IF;
 SELECT * INTO STRICT a FROM assessment_attempts WHERE id=NEW.attempt_id FOR UPDATE;
 weighted=coalesce(a.reading_config->>'snapshot_version'='5',false);
 IF (NOT weighted AND a.reading_config->>'snapshot_version' IS DISTINCT FROM '4') OR a.state='complete'
 OR (weighted AND (NEW.stage<>1 OR NEW.purpose<>'base'))
 OR a.reading_abandoned_at IS NOT NULL OR EXISTS(SELECT FROM diagnostics WHERE id=a.diagnostic_id AND abandoned_at IS NOT NULL)
 THEN RAISE EXCEPTION 'Phase closed'; END IF;
 IF TG_OP='INSERT' THEN
   IF NEW.reason IS NOT NULL OR NEW.started_at IS NOT NULL OR NEW.deadline_at IS NOT NULL OR NEW.submitted_at IS NOT NULL
      OR NEW.frozen IS NOT NULL OR NEW.scores IS NOT NULL OR NEW.evidence IS NOT NULL
      OR NEW.revision<>0 OR NEW.responses<>'{}' OR NEW.flags<>'{}'
   THEN RAISE EXCEPTION 'Invalid phase initialization'; END IF;
   PERFORM FROM reading_modules WHERE id IN (NEW.first_module,NEW.second_module) FOR SHARE;
   SELECT array_agg(x.pos||'_'||(u->>'id') ORDER BY x.pos,n) INTO NEW.unit_ids
   FROM (VALUES (1,NEW.first_module,CASE WHEN NEW.stage=1 THEN 'B2' WHEN NEW.purpose='probe' THEN 'A2' ELSE 'C2' END),
                (2,NEW.second_module,'C1')) x(pos,id,band)
   JOIN reading_modules m ON m.id=x.id AND m.blueprint_id=x.band
   CROSS JOIN LATERAL jsonb_array_elements(m.public_module->'scoring_units') WITH ORDINALITY AS q(u,n)
   WHERE m.status='accepted' AND reading_module_compatible(m,a.reading_config)
   AND (weighted OR jsonb_array_length(m.public_module->'scoring_units')=
                    CASE WHEN x.band='C1' THEN 14 WHEN x.band='A2' THEN 6 ELSE 12 END);
   IF cardinality(NEW.unit_ids) IS DISTINCT FROM (
      CASE WHEN weighted THEN 20 WHEN NEW.stage=1 THEN 26 WHEN NEW.purpose='probe' THEN 6 ELSE 12 END)
   THEN RAISE EXCEPTION 'Incomplete phase'; END IF;
   IF NEW.purpose='probe' AND NOT EXISTS (SELECT FROM reading_phases b WHERE b.attempt_id=a.id
      AND b.stage=1 AND (b.evidence->>'correct')::int<8 AND b.submitted_at IS NOT NULL)
   THEN RAISE EXCEPTION 'Probe locked'; END IF;
   IF NEW.purpose='challenge' AND NOT EXISTS (
     SELECT FROM reading_phases b JOIN reading_prefetch p USING(attempt_id)
     WHERE b.attempt_id=a.id AND b.stage=1 AND b.submitted_at IS NOT NULL AND b.reason='manual'
       AND b.evidence->>'perfect'='true' AND p.status='started' AND p.module_id=NEW.first_module
       AND p.decided_at<p.offer_until AND p.decided_at<p.reserved_until
       AND NOT EXISTS (SELECT FROM unnest(b.unit_ids) u WHERE b.scores->>u IS DISTINCT FROM 'answered_correctly'))
   THEN RAISE EXCEPTION 'Challenge locked'; END IF;
   SELECT extra_percent INTO extra FROM reading_accommodations WHERE profile_id=a.profile_id;
   NEW.duration_seconds=(CASE WHEN NEW.stage=1 THEN 1800 WHEN NEW.purpose='probe' THEN 360 ELSE 960 END)*(100+coalesce(extra,0))/100;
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
      OR (NOT weighted AND OLD.stage=1 AND (NEW.evidence->>'perfect')::boolean IS DISTINCT FROM
          (points=26 AND OLD.reason='manual'))
      OR (OLD.purpose='challenge' AND NEW.evidence->>'placement' IS DISTINCT FROM
          (CASE WHEN points>=10 AND valid=12 AND OLD.reason='manual'
              AND NEW.evidence->>'reason'='manual' THEN 'C2' ELSE 'C1' END))
   THEN RAISE EXCEPTION 'Inconsistent phase scores'; END IF;
   IF weighted THEN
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
   END IF;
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
   IF NEW.reading_config->>'snapshot_version'='5' THEN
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
   IF NEW.reading_config->>'snapshot_version'='4' THEN
     IF NEW.state='complete' AND (NEW.reading_result->>'result_version' IS DISTINCT FROM '2'
        OR NEW.result_level IS DISTINCT FROM NEW.reading_result->>'level'
        OR NEW.result_level IS DISTINCT FROM (SELECT evidence->>'placement' FROM reading_phases
             WHERE attempt_id=NEW.id ORDER BY stage DESC LIMIT 1)
        OR NOT EXISTS(SELECT FROM reading_phases WHERE attempt_id=NEW.id AND stage=1
           AND evidence=NEW.reading_result->'base')
        OR ((NEW.reading_result->'base'->>'correct')::int<8 AND NOT EXISTS(
             SELECT FROM reading_phases WHERE attempt_id=NEW.id AND purpose='probe'))
        OR EXISTS(SELECT FROM reading_prefetch WHERE attempt_id=NEW.id AND status='offered')
        OR EXISTS(SELECT FROM reading_phases WHERE attempt_id=NEW.id AND stage=2 AND
            (evidence IS NULL OR evidence IS DISTINCT FROM NEW.reading_result->purpose)))
     THEN RAISE EXCEPTION 'Missing phase evidence'; END IF;
     RETURN NEW;
   END IF;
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
