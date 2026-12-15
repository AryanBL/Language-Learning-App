-- Coordinate free pool use across CLI, harness and bank workers.
CREATE TABLE reading_provider_cooldowns (
    route text PRIMARY KEY,
    available_at timestamptz NOT NULL DEFAULT now(),
    failures integer NOT NULL DEFAULT 0 CHECK (failures >= 0)
);
