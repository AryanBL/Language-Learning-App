CREATE TABLE writing_v2_ai_calls (
    submission_id uuid NOT NULL REFERENCES writing_v2_submissions(id),
    job_try integer NOT NULL CHECK (job_try BETWEEN 1 AND 3),
    operation text NOT NULL CHECK (
        operation IN ('evaluate', 'independent_evaluation', 'adjudicate', 'feedback')
    ),
    call_number integer NOT NULL CHECK (call_number BETWEEN 1 AND 3),
    started_at timestamptz NOT NULL DEFAULT now(),
    finished_at timestamptz,
    provenance jsonb NOT NULL,
    PRIMARY KEY (submission_id, job_try, operation, call_number)
);
