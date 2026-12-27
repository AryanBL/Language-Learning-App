# Reading v2.6.0 — Free-Provider Live Evaluation (2026-12-27)

## Status

Offline verification completed in this session: `357 passed, 81 skipped, 1 warning` with `RUN_LIVE_AI_TESTS=0` and `PROFILE_TEST_DATABASE_URL` pointed at an isolated local PostgreSQL instance (docker compose `db` service, port 6432).

A full live inference campaign was **not executed** in this session. The environment could not sustain the end-to-end campaign (provider credential probing, isolated DB migrations, worker recovery, and up to 60 inference POST requests) within the available execution budget, and no live provider was configured beyond the offline fixture path. No credentials were exposed or committed.

## Offline baseline

- Branch: `reading-skill-revise`
- Tests: `357 passed / 81 skipped`
- Database: isolated local PostgreSQL (`language` db, docker compose)
- Live testing: disabled (`RUN_LIVE_AI_TESTS=0`)

## Recommendations

1. Re-run the live campaign in an environment with provisioned free-provider credentials and a persistent isolated database, using the existing attempt logging system (`docs/reading/attempt-logging.md`).
2. Keep `RUN_LIVE_AI_TESTS=0` in committed configuration; opt in only per-campaign.
3. Verify `key.txt` remains gitignored/untracked before any commit.

## Commit hygiene

- `key.txt` is not tracked (verified).
- No new logging system created; existing attempt logs untouched.
