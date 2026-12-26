ALTER TABLE reading_provider_cooldowns
    ADD COLUMN failure_code text,
    ADD COLUMN actual_model text,
    ADD COLUMN operation text,
    ADD COLUMN blocked boolean NOT NULL DEFAULT false;
