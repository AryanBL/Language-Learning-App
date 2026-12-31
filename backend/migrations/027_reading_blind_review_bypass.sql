-- Recognize an explicitly bypassed blind solve without requiring a provider call.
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
     AND (
       (
         m.provenance->'stages'->>'blind_review'='bypassed'
         AND m.provenance->'review_input'->'config'->'blueprints'->m.blueprint_id
             ->'source_hashes'->>'review'=config->'blueprints'->m.blueprint_id
             ->'source_hashes'->>'review'
         AND m.blind_review->>'contract_id'='reading-module-review'
         AND m.blind_review->>'contract_version'=config->>'output_contract_version'
       )
       OR m.provenance->'calls' @> jsonb_build_array(jsonb_build_object(
         'operation','review',
         'outcome','returned',
         'source_hash',config->'blueprints'->m.blueprint_id->'source_hashes'->>'review',
         'competency_version',config->>'competency_version',
         'contract_version',config->>'output_contract_version'
       ))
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
 FROM (SELECT config->'blueprints'->m.blueprint_id->'definition') pinned(definition)
$$;
