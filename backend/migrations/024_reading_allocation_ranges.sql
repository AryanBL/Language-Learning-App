-- The phase guard already computes weighted cuts from the delivered questions.
CREATE OR REPLACE FUNCTION reading_weighted_module_valid(m reading_modules)
RETURNS boolean LANGUAGE sql IMMUTABLE STRICT AS $$
 SELECT coalesce(
     m.blueprint_id IN ('B2','C1')
     AND jsonb_array_length(m.public_module->'passages')=1
     AND jsonb_array_length(m.public_module->'scoring_units')=10
     AND (
       SELECT count(DISTINCT u->>'id')=10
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
