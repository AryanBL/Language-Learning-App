-- Pre-existing attempts have no reliable snapshot of the configuration at start.
-- Keep it NULL for them, including completed attempts with immutable reports.
ALTER TABLE assessment_attempts ADD COLUMN reading_config jsonb;
ALTER TABLE reading_deliveries
 ADD COLUMN routing_policy text,
 ADD COLUMN scoring_policy text;

CREATE FUNCTION protect_reading_config() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF TG_OP='UPDATE' AND NEW.reading_config IS DISTINCT FROM OLD.reading_config THEN
   RAISE EXCEPTION 'Reading assessment configuration is immutable';
 END IF;
 IF NEW.rubric_version='reading-module-1' THEN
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
CREATE TRIGGER reading_configuration_guard BEFORE INSERT OR UPDATE ON assessment_attempts
 FOR EACH ROW EXECUTE FUNCTION protect_reading_config();

CREATE FUNCTION reading_module_compatible(m reading_modules, config jsonb)
RETURNS boolean LANGUAGE sql IMMUTABLE STRICT AS $$
 SELECT coalesce(
     m.language=config->>'language'
     AND m.skill_version=config->>'skill_version'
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

CREATE FUNCTION check_reading_delivery_config() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF NOT EXISTS (
   SELECT 1 FROM assessment_attempts a JOIN reading_modules m ON m.id=NEW.module_id
   WHERE a.id=NEW.attempt_id AND reading_module_compatible(m, a.reading_config)
     AND (NEW.submitted_at IS NULL OR (
        NEW.routing_policy=a.reading_config->>'routing_policy'
        AND NEW.scoring_policy=a.reading_config->>'scoring_policy'
     ))
 ) THEN RAISE EXCEPTION 'Reading delivery requires a compatible assessment configuration'; END IF;
 RETURN NEW;
END $$;
CREATE TRIGGER reading_delivery_configuration_guard
 BEFORE INSERT OR UPDATE OF submitted_at ON reading_deliveries
 FOR EACH ROW EXECUTE FUNCTION check_reading_delivery_config();
