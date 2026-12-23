CREATE OR REPLACE FUNCTION reading_module_compatible(m reading_modules, config jsonb)
RETURNS boolean LANGUAGE sql IMMUTABLE STRICT AS $$
 SELECT coalesce(
     m.language=config->>'language'
     AND m.skill_version=config->>'skill_version'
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
