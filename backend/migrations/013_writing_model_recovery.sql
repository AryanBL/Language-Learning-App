-- Keep prior attempts and their audit records intact. Only submissions blocked
-- by the retired Kilo model get a fourth try, requested by the learner.
ALTER TABLE writing_v2_jobs
    ADD COLUMN max_tries smallint NOT NULL DEFAULT 3 CHECK (max_tries IN (3, 4)),
    DROP CONSTRAINT writing_v2_jobs_tries_check,
    ADD CONSTRAINT writing_v2_jobs_tries_check CHECK (tries BETWEEN 0 AND max_tries);
ALTER TABLE writing_v2_ai_calls
    DROP CONSTRAINT writing_v2_ai_calls_job_try_check,
    ADD CONSTRAINT writing_v2_ai_calls_job_try_check CHECK (job_try BETWEEN 1 AND 4);

UPDATE writing_v2_jobs j SET max_tries = 4
FROM writing_v2_submissions s JOIN writing_v2_attempts a ON a.id = s.attempt_id
WHERE j.submission_id = s.id AND j.state = 'failed' AND j.tries = 3
  AND j.error_code = 'unsupported_model'
  AND a.config #>> '{operations,evaluate,provider}' = 'custom'
  -- SHA-256 fingerprints of the two supported Kilo base URLs.
  AND a.config #>> '{operations,evaluate,endpoint_hash}' IN (
      'aea5f200640b17d3627ac7aac07c751b9aa03c359cb98666b0a1d28fa92b698c',
      '6f486fd32f775f2c30d7aee80bbcee4c81b21c2a6383a7e5facd39549be7aaf9'
  )
  AND a.config #>> '{operations,evaluate,model}' = 'meta/muse-ember-1.1:free';
