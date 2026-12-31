# Reading attempt logging

The bank generation pipeline keeps one journal per candidate attempt in `READING_ATTEMPT_LOG_DIRECTORY`. The default is `artifacts/reading-attempts` relative to the application process. The journal starts before configuration resolution or inference. A UUID identifies the attempt independently of its database module IDs. A regenerated candidate receives a new UUID, a fresh session ID and reset operation, HTTP, deadline and stage-attempt budgets, and records its parent and retry number. Scoped refinement records successive module revisions in the same journal and session.

```text
artifacts/reading-attempts/
└── YYYY/MM/DD/attempt-<uuid>/
    ├── README.md
    ├── timeline.md
    ├── attempt.json
    └── events/
        ├── 000001-YYYYMMDD-HHMMSS+0330-attempt-created.json
        ├── 000002-YYYYMMDD-HHMMSS+0330-configuration-allocation-resolved.json
        └── …
```

Open `README.md` for the attempt identity, configuration, passage drafts, revisions, questions, author answers, independent answers, review findings, rejection details and final result. Each recorded event links to its full data in `events/`. The report generates sections for stages with data. The journal stores the sanitized HTTP response body before envelope decoding. A timed-out or oversized response retains the bytes collected within its limit and is marked partial. Model content, decoded output, normalized output and validated responses are separate records. Read `timeline.md` for the ordered stage history and `attempt.json` for schema version 1 metadata and artifact references.

Local timestamps follow the process environment. The worker checks `TZ`, the system zoneinfo symlink and the system timezone file. If an IANA name is unavailable it uses the host's local conversion and records the observed abbreviation and offset. A journal pins the named timezone at creation. Its event files and Markdown use local calendar dates and times, and structured timestamps retain UTC and the numeric offset. Sequence numbers and UTC distinguish repeated daylight-saving times.

Events are immutable and synced to disk before snapshots advance. The timeline is append-only. A file lock excludes concurrent owners of a journal. Restart reconciliation marks abandoned running journals interrupted and preserves the last completed stage. Pending review recovery appends to the original journal and uses its frozen candidate and durable remaining budget. If an event write fails before approval, the approval transaction rolls back and the storage error surfaces. PostgreSQL is authoritative for bank acceptance if the process stops between its commit and the final journal update.

Compose mounts `reading_attempt_logs` at `/srv/reading-attempts` in the API and worker. Container replacement retains the named volume. Ordinary worker cleanup has no attempt-log deletion step. To archive, stop the owner of the journal or select a completed attempt and copy or tar its entire directory to a private destination. Check the archive before removing a copy and retain any journal referenced by a pending database candidate. Compose volume deletion permanently removes the files.

Logs contain generated educational material and its answer keys. The directory is private and ignored by Git. The writer strips configured secrets, credential-bearing fields, authorization values and URLs. Operation diagnostics use provider error codes. Apply normal private retention practices to exported archives and keep the volume outside any public document root.

Run the inspection commands from the repository root. Omit `--attempt-root` to inspect the Compose volume through the running API container.

```sh
python scripts/diagnostics.py --attempt-root backend/artifacts/reading-attempts --attempts
python scripts/diagnostics.py --attempts --trace ATTEMPT_UUID
python scripts/diagnostics.py --trace ATTEMPT_UUID --call 1
```

## Suitability and opportunity recovery

The suitability events record decoded responses before normalization, validated records, exact
record defects and automatic corrections. Repair requests include the defective original, field
path, actual value, constraint, available sentence IDs, passage context and retained records.
The disposition event lists retained and unknown competencies and gives the reason discovery
continues with those findings or independently across the full contract.

The discovery event records every returned opportunity and its individual validation result. Qualification events show accepted and discarded records, including their exact reason and passage evidence. Revision requests carry the field, expected constraint, actual value and corrective action. The journal links original and replacement records and records which unaffected approvals were retained.

Allocation events record a jointly selectable set, uncovered capacity, conflicting opportunities, approved difficulty and competency distribution, and search exhaustion. Recovery events give reasons for skipped or exhausted attempts, including remaining budget, paragraph repairs and full passage regeneration.

## B2 and C1 campaigns

The Reading diagnostic supports `--live --campaign` with the existing live opt-in, an explicit disposable local database, and a new `--artifacts` directory. Each level has its own disposable bank, session UUID, trace, and attempt journals. Up to `READING_GENERATION_CONCURRENCY` sessions can run together. Sessions share the provider route's request admission, cooldown, and rate-limit state within the campaign. Requests to a route with capacity for one call wait for admission within the session's deadline.

The campaign's `README.md` and `campaign.json` report both session outcomes and the total approved. A campaign with one approval has status `partial_success`, and the CLI returns a failing exit status whenever either approval is missing. The private session trace captures lifecycle data and links candidate IDs to their attempt journals. Both reports record local and UTC times.

The ledger distinguishes transport retries, malformed response retries, schema corrections and semantic revisions. Each generation and review stage tracks its own attempts. The attempt journal records the computed initial and final prose counts and the result of each repair. Operation, HTTP request, and time budgets still apply across the session.

## Sanitized example

A synthetic C1 run completes with three logical stages.

| Stage | Event | Result |
| --- | --- | --- |
| Configuration | Allocated ten C1-blueprint slots | Passed |
| Passage | Received, validated and froze the passage | Passed |
| Questions | Persisted authored questions and answer keys | Passed |
| Review | Persisted ten independently anchored answers | Passed |
| Approval | Passed validation and duplicate gates | Approved |

This historical excerpt comes from the offline underlength-passage regression before the current length limits. It omits generated prose and identifiers. The full journal preserved the passage, the failed rule and the link to the next candidate attempt.

```text
# Reading attempt

## Attempt overview

Created 2026-12-27 21:25:15 +0330 (Asia/Tehran). Noted status: rejected.

## Passage generation

### 2026-12-27 21:25:15 +0330 · passage · passage-validation

## Rejection reasons

### 2026-12-27 21:25:15 +0330 · passage_length_check · validation-rejected
[Event 8](events/000008-20261227-212515+0330-passage_length_check-validation-rejected.json)

code                    passage_length
observed                9
expected                600–800 prose words; aim for 675
required_correction     600–800 prose words; aim for 675

## Final result

status                  rejected
last_completed_stage    passage
reported_cost           Not available
```

The associated `attempt.json` recorded `2026-12-27T21:25:15.464990+03:30` as local time, `2026-12-27T17:55:15.464990Z` as UTC, and `+0330` as the numeric offset.
