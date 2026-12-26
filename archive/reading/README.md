# Reading assessment archive

Reading v2.6.0 is the supported generation workflow. The archived material
documents earlier versions and model investigations, including screening
v1.0.0 and v1.1.0, timed diagnostics v2.0.0–v2.2.0, the v2.3.0 two-phase pilot,
and the v2.5.0 weighted rollout. See the [current operations guide](../../docs/reading/README.md).

- `legacy/` holds superseded diagnostics, harnesses and historical test source.
- `artifacts/` preserves experiment outputs and provider recordings by run ID.
- `logs/` holds the historical worker and diagnostic log backup.
- `reports/` holds completed reports and rollout documentation.
- `manifest.json` maps original paths to archive entries and records provenance,
  redaction, fixture derivation and checksums for substantial files.
- `private/` is an ignored local directory. Where available, it holds protected
  originals and local-only captures. These entries are listed for provenance
  and require access to the machine that supplied the original data.

Interpret results using the skill, blueprint and provider recorded for their
run. The two-request screening diagnostic and historical model measurements
describe the original experiment. Current worker, diagnostic and test
instructions are in the operations guide. Archived scripts and test source are
reference material.
