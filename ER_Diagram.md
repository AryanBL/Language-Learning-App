# PostgreSQL entity relationships

The fresh migrated catalog contains 20 tables. The crow’s feet show relationships per row. A nullable child foreign key is optional. The runtime creates three skill attempts per grouped diagnostic and permits up to two grants per recording version.

```mermaid
erDiagram
    schema_migrations {
        text name PK
        text checksum
        timestamptz applied_at
    }
    accounts {
        uuid id PK
        varchar(320) email UK
        varchar(255) password_hash
        varchar(16) role
        timestamptz verified_at
        timestamptz created_at
    }
    verification_tokens {
        uuid id PK
        uuid account_id FK
        varchar(64) token_hash UK
        timestamptz expires_at
        timestamptz consumed_at
        timestamptz created_at
    }
    login_sessions {
        uuid id PK
        uuid account_id FK
        varchar(64) token_hash UK
        timestamptz expires_at
        timestamptz revoked_at
        timestamptz created_at
    }
    language_profiles {
        uuid id PK
        uuid owner_id FK
        varchar(2) learning_language
        varchar(2) support_language
        timestamptz created_at
        timestamptz archived_at
    }
    study_preferences {
        uuid profile_id PK,FK
        varchar(16) purpose
        varchar(16)_array interests
        smallint daily_minutes
        varchar(9)_array target_skills
        varchar(16) correction
    }
    learner_settings {
        uuid owner_id PK,FK
        uuid active_profile_id FK
        varchar(2) interface_language
    }
    rubrics {
        text version PK
        text skill PK
        jsonb criteria
        jsonb bands
    }
    assessment_attempts {
        uuid id PK,FK
        uuid profile_id FK
        uuid request_id
        text skill FK
        text language
        text support_language
        text rubric_version FK
        text state
        text result_level
        uuid final_evidence_id FK
        timestamptz created_at
        uuid diagnostic_id FK
    }
    assessment_items {
        uuid id PK
        uuid attempt_id FK
        smallint ordinal
        text band
        text prompt
        text passage
        text_array choices
        smallint answer_index
        text anchor
        text criterion
    }
    assessment_responses {
        uuid item_id PK,FK
        text answer
        timestamptz submitted_at
    }
    assessment_evaluations {
        uuid id PK
        uuid attempt_id FK
        uuid item_id FK,UK
        text verdict
        jsonb feedback
        timestamptz created_at
    }
    assessment_operations {
        uuid id PK
        uuid attempt_id FK
        smallint ordinal
        text operation
        text provider
        text model
        text prompt_version
        timestamptz started_at
        timestamptz finished_at
        text status
        text error_code
        jsonb usage
    }
    diagnostics {
        uuid id PK
        uuid profile_id FK
        uuid request_id
        timestamptz created_at
        timestamptz completed_at
        timestamptz abandoned_at
    }
    diagnostic_reports {
        uuid diagnostic_id PK,FK
        smallint revision PK
        text policy_version
        jsonb report
        text justification
        timestamptz created_at
    }
    listening_recordings {
        uuid id PK,FK
        uuid item_id FK
        smallint revision
        integer duration_ms
        integer byte_count
        text sha256
        text provider
        text model
        text voice
        text status
        timestamptz created_at
    }
    listening_plays {
        uuid recording_id PK,FK
        uuid request_id PK
        timestamptz created_at
    }
    roadmaps {
        uuid id PK
        uuid profile_id FK
        uuid diagnostic_id FK
        smallint diagnostic_revision FK
        integer version
        text basis_key
        text context_key
        text language
        text support_language
        jsonb plan
        timestamptz created_at
        timestamptz accepted_at
        timestamptz retired_at
    }
    practice_attempts {
        uuid id PK,FK
        uuid roadmap_id FK
        text skill
        date study_day
        text state
        jsonb task
        uuid recording_id FK
        text answer
        jsonb feedback
        timestamptz created_at
        timestamptz completed_at
    }
    learning_operations {
        uuid id PK
        uuid roadmap_id FK
        uuid practice_id FK
        text operation
        text context_key
        text provider
        text model
        text prompt_version
        text status
        text error_code
        jsonb usage
        timestamptz started_at
        timestamptz finished_at
    }
    accounts ||--o{ verification_tokens : "issues"
    accounts ||--o{ login_sessions : "opens"
    accounts ||--o{ language_profiles : "owns"
    language_profiles ||--o| study_preferences : "has plan"
    accounts ||--o| learner_settings : "configures"
    language_profiles o|--o| learner_settings : "selected by owner"
    language_profiles ||--o{ assessment_attempts : "has diagnostics"
    rubrics ||--o{ assessment_attempts : "governs"
    assessment_attempts ||--o{ assessment_items : "contains"
    assessment_items ||--o| assessment_responses : "receives"
    assessment_responses ||--o| assessment_evaluations : "supports"
    assessment_items ||--o| assessment_evaluations : "scopes item and attempt"
    assessment_evaluations o|--o| assessment_attempts : "anchors final result"
    assessment_attempts ||--o{ assessment_operations : "audits"
    language_profiles ||--o{ diagnostics : "owns"
    diagnostics o|--o{ assessment_attempts : "groups"
    diagnostics ||--o{ diagnostic_reports : "preserves"
    assessment_items ||--o{ listening_recordings : "has versions"
    assessment_operations ||--o| listening_recordings : "produces"
    listening_recordings ||--o{ listening_plays : "grants"
    language_profiles ||--o{ roadmaps : "keeps versions"
    diagnostics ||--o{ roadmaps : "informs"
    diagnostic_reports ||--o{ roadmaps : "pins evidence revision"
    roadmaps ||--o{ practice_attempts : "plans"
    roadmaps o|--o{ learning_operations : "linked on success"
    practice_attempts o|--o{ learning_operations : "audits"
    learning_operations o|--o| practice_attempts : "produces recording"
    %% accounts: PRIMARY KEY (id)
    %% accounts: UNIQUE (email)
    %% assessment_attempts: UNIQUE (diagnostic_id, skill)
    %% assessment_attempts: FOREIGN KEY (id, final_evidence_id) REFERENCES assessment_evaluations(attempt_id, id)
    %% assessment_attempts: PRIMARY KEY (id)
    %% assessment_attempts: FOREIGN KEY (profile_id, diagnostic_id) REFERENCES diagnostics(profile_id, id)
    %% assessment_attempts: FOREIGN KEY (profile_id) REFERENCES language_profiles(id)
    %% assessment_attempts: UNIQUE (profile_id, request_id)
    %% assessment_attempts: FOREIGN KEY (rubric_version, skill) REFERENCES rubrics(version, skill)
    %% assessment_evaluations: UNIQUE (attempt_id, id)
    %% assessment_evaluations: FOREIGN KEY (attempt_id, item_id) REFERENCES assessment_items(attempt_id, id)
    %% assessment_evaluations: FOREIGN KEY (item_id) REFERENCES assessment_responses(item_id)
    %% assessment_evaluations: UNIQUE (item_id)
    %% assessment_evaluations: PRIMARY KEY (id)
    %% assessment_items: FOREIGN KEY (attempt_id) REFERENCES assessment_attempts(id)
    %% assessment_items: UNIQUE (attempt_id, id)
    %% assessment_items: UNIQUE (attempt_id, ordinal)
    %% assessment_items: PRIMARY KEY (id)
    %% assessment_operations: FOREIGN KEY (attempt_id) REFERENCES assessment_attempts(id)
    %% assessment_operations: PRIMARY KEY (id)
    %% assessment_responses: FOREIGN KEY (item_id) REFERENCES assessment_items(id)
    %% assessment_responses: PRIMARY KEY (item_id)
    %% diagnostic_reports: FOREIGN KEY (diagnostic_id) REFERENCES diagnostics(id)
    %% diagnostic_reports: PRIMARY KEY (diagnostic_id, revision)
    %% diagnostics: PRIMARY KEY (id)
    %% diagnostics: FOREIGN KEY (profile_id) REFERENCES language_profiles(id)
    %% diagnostics: UNIQUE (profile_id, id)
    %% diagnostics: UNIQUE (profile_id, request_id)
    %% language_profiles: FOREIGN KEY (owner_id) REFERENCES accounts(id) ON DELETE CASCADE
    %% language_profiles: PRIMARY KEY (id)
    %% language_profiles: UNIQUE (owner_id, id)
    %% learner_settings: FOREIGN KEY (owner_id, active_profile_id) REFERENCES language_profiles(owner_id, id)
    %% learner_settings: FOREIGN KEY (owner_id) REFERENCES accounts(id) ON DELETE CASCADE
    %% learner_settings: PRIMARY KEY (owner_id)
    %% learning_operations: PRIMARY KEY (id)
    %% learning_operations: FOREIGN KEY (practice_id) REFERENCES practice_attempts(id)
    %% learning_operations: UNIQUE (practice_id, id)
    %% learning_operations: FOREIGN KEY (roadmap_id) REFERENCES roadmaps(id)
    %% listening_plays: PRIMARY KEY (recording_id, request_id)
    %% listening_plays: FOREIGN KEY (recording_id) REFERENCES listening_recordings(id)
    %% listening_recordings: FOREIGN KEY (id) REFERENCES assessment_operations(id)
    %% listening_recordings: FOREIGN KEY (item_id) REFERENCES assessment_items(id)
    %% listening_recordings: UNIQUE (item_id, revision)
    %% listening_recordings: PRIMARY KEY (id)
    %% login_sessions: FOREIGN KEY (account_id) REFERENCES accounts(id) ON DELETE CASCADE
    %% login_sessions: PRIMARY KEY (id)
    %% login_sessions: UNIQUE (token_hash)
    %% practice_attempts: FOREIGN KEY (id, recording_id) REFERENCES learning_operations(practice_id, id)
    %% practice_attempts: PRIMARY KEY (id)
    %% practice_attempts: FOREIGN KEY (roadmap_id) REFERENCES roadmaps(id)
    %% practice_attempts: UNIQUE (roadmap_id, skill, study_day)
    %% roadmaps: FOREIGN KEY (diagnostic_id, diagnostic_revision) REFERENCES diagnostic_reports(diagnostic_id, revision)
    %% roadmaps: PRIMARY KEY (id)
    %% roadmaps: UNIQUE (profile_id, context_key)
    %% roadmaps: FOREIGN KEY (profile_id, diagnostic_id) REFERENCES diagnostics(profile_id, id)
    %% roadmaps: FOREIGN KEY (profile_id) REFERENCES language_profiles(id)
    %% roadmaps: UNIQUE (profile_id, version)
    %% rubrics: PRIMARY KEY (version, skill)
    %% schema_migrations: PRIMARY KEY (name)
    %% study_preferences: PRIMARY KEY (profile_id)
    %% study_preferences: FOREIGN KEY (profile_id) REFERENCES language_profiles(id) ON DELETE CASCADE
    %% verification_tokens: FOREIGN KEY (account_id) REFERENCES accounts(id) ON DELETE CASCADE
    %% verification_tokens: PRIMARY KEY (id)
    %% verification_tokens: UNIQUE (token_hash)
    %% assessment_attempts: CREATE UNIQUE INDEX one_open_diagnostic ON assessment_attempts USING btree (profile_id, skill) WHERE ((state <> 'complete'::text) AND (diagnostic_id IS NULL))
    %% assessment_operations: CREATE UNIQUE INDEX one_running_operation ON assessment_operations USING btree (attempt_id) WHERE (status = 'running'::text)
    %% diagnostics: CREATE UNIQUE INDEX one_open_three_skill_diagnostic ON diagnostics USING btree (profile_id) WHERE ((completed_at IS NULL) AND (abandoned_at IS NULL))
    %% language_profiles: CREATE UNIQUE INDEX uq_live_profile ON language_profiles USING btree (owner_id, learning_language) WHERE (archived_at IS NULL)
    %% learning_operations: CREATE UNIQUE INDEX one_running_learning_operation ON learning_operations USING btree (context_key) WHERE (status = 'running'::text)
    %% roadmaps: CREATE UNIQUE INDEX one_active_roadmap ON roadmaps USING btree (profile_id) WHERE ((accepted_at IS NOT NULL) AND (retired_at IS NULL))
```

## Keys and deletion rules

The catalog groups composite keys exactly as PostgreSQL enforces them. An omitted `ON DELETE` clause uses `NO ACTION`. A historical installation may retain the migration-adoption marker `alembic_version(version_num varchar(32) PRIMARY KEY)`. Application routes do not query that marker. The compiled report data dictionary details defaults, nullability, checks, triggers, and indexes.

| Table | SQL key or partial unique index |
|---|---|
| `accounts` | `PRIMARY KEY (id)` |
| `accounts` | `UNIQUE (email)` |
| `assessment_attempts` | `UNIQUE (diagnostic_id, skill)` |
| `assessment_attempts` | `FOREIGN KEY (id, final_evidence_id) REFERENCES assessment_evaluations(attempt_id, id)` |
| `assessment_attempts` | `PRIMARY KEY (id)` |
| `assessment_attempts` | `FOREIGN KEY (profile_id, diagnostic_id) REFERENCES diagnostics(profile_id, id)` |
| `assessment_attempts` | `FOREIGN KEY (profile_id) REFERENCES language_profiles(id)` |
| `assessment_attempts` | `UNIQUE (profile_id, request_id)` |
| `assessment_attempts` | `FOREIGN KEY (rubric_version, skill) REFERENCES rubrics(version, skill)` |
| `assessment_evaluations` | `UNIQUE (attempt_id, id)` |
| `assessment_evaluations` | `FOREIGN KEY (attempt_id, item_id) REFERENCES assessment_items(attempt_id, id)` |
| `assessment_evaluations` | `FOREIGN KEY (item_id) REFERENCES assessment_responses(item_id)` |
| `assessment_evaluations` | `UNIQUE (item_id)` |
| `assessment_evaluations` | `PRIMARY KEY (id)` |
| `assessment_items` | `FOREIGN KEY (attempt_id) REFERENCES assessment_attempts(id)` |
| `assessment_items` | `UNIQUE (attempt_id, id)` |
| `assessment_items` | `UNIQUE (attempt_id, ordinal)` |
| `assessment_items` | `PRIMARY KEY (id)` |
| `assessment_operations` | `FOREIGN KEY (attempt_id) REFERENCES assessment_attempts(id)` |
| `assessment_operations` | `PRIMARY KEY (id)` |
| `assessment_responses` | `FOREIGN KEY (item_id) REFERENCES assessment_items(id)` |
| `assessment_responses` | `PRIMARY KEY (item_id)` |
| `diagnostic_reports` | `FOREIGN KEY (diagnostic_id) REFERENCES diagnostics(id)` |
| `diagnostic_reports` | `PRIMARY KEY (diagnostic_id, revision)` |
| `diagnostics` | `PRIMARY KEY (id)` |
| `diagnostics` | `FOREIGN KEY (profile_id) REFERENCES language_profiles(id)` |
| `diagnostics` | `UNIQUE (profile_id, id)` |
| `diagnostics` | `UNIQUE (profile_id, request_id)` |
| `language_profiles` | `FOREIGN KEY (owner_id) REFERENCES accounts(id) ON DELETE CASCADE` |
| `language_profiles` | `PRIMARY KEY (id)` |
| `language_profiles` | `UNIQUE (owner_id, id)` |
| `learner_settings` | `FOREIGN KEY (owner_id, active_profile_id) REFERENCES language_profiles(owner_id, id)` |
| `learner_settings` | `FOREIGN KEY (owner_id) REFERENCES accounts(id) ON DELETE CASCADE` |
| `learner_settings` | `PRIMARY KEY (owner_id)` |
| `learning_operations` | `PRIMARY KEY (id)` |
| `learning_operations` | `FOREIGN KEY (practice_id) REFERENCES practice_attempts(id)` |
| `learning_operations` | `UNIQUE (practice_id, id)` |
| `learning_operations` | `FOREIGN KEY (roadmap_id) REFERENCES roadmaps(id)` |
| `listening_plays` | `PRIMARY KEY (recording_id, request_id)` |
| `listening_plays` | `FOREIGN KEY (recording_id) REFERENCES listening_recordings(id)` |
| `listening_recordings` | `FOREIGN KEY (id) REFERENCES assessment_operations(id)` |
| `listening_recordings` | `FOREIGN KEY (item_id) REFERENCES assessment_items(id)` |
| `listening_recordings` | `UNIQUE (item_id, revision)` |
| `listening_recordings` | `PRIMARY KEY (id)` |
| `login_sessions` | `FOREIGN KEY (account_id) REFERENCES accounts(id) ON DELETE CASCADE` |
| `login_sessions` | `PRIMARY KEY (id)` |
| `login_sessions` | `UNIQUE (token_hash)` |
| `practice_attempts` | `FOREIGN KEY (id, recording_id) REFERENCES learning_operations(practice_id, id)` |
| `practice_attempts` | `PRIMARY KEY (id)` |
| `practice_attempts` | `FOREIGN KEY (roadmap_id) REFERENCES roadmaps(id)` |
| `practice_attempts` | `UNIQUE (roadmap_id, skill, study_day)` |
| `roadmaps` | `FOREIGN KEY (diagnostic_id, diagnostic_revision) REFERENCES diagnostic_reports(diagnostic_id, revision)` |
| `roadmaps` | `PRIMARY KEY (id)` |
| `roadmaps` | `UNIQUE (profile_id, context_key)` |
| `roadmaps` | `FOREIGN KEY (profile_id, diagnostic_id) REFERENCES diagnostics(profile_id, id)` |
| `roadmaps` | `FOREIGN KEY (profile_id) REFERENCES language_profiles(id)` |
| `roadmaps` | `UNIQUE (profile_id, version)` |
| `rubrics` | `PRIMARY KEY (version, skill)` |
| `schema_migrations` | `PRIMARY KEY (name)` |
| `study_preferences` | `PRIMARY KEY (profile_id)` |
| `study_preferences` | `FOREIGN KEY (profile_id) REFERENCES language_profiles(id) ON DELETE CASCADE` |
| `verification_tokens` | `FOREIGN KEY (account_id) REFERENCES accounts(id) ON DELETE CASCADE` |
| `verification_tokens` | `PRIMARY KEY (id)` |
| `verification_tokens` | `UNIQUE (token_hash)` |
| `assessment_attempts` | `CREATE UNIQUE INDEX one_open_diagnostic ON assessment_attempts USING btree (profile_id, skill) WHERE ((state <> 'complete'::text) AND (diagnostic_id IS NULL))` |
| `assessment_operations` | `CREATE UNIQUE INDEX one_running_operation ON assessment_operations USING btree (attempt_id) WHERE (status = 'running'::text)` |
| `diagnostics` | `CREATE UNIQUE INDEX one_open_three_skill_diagnostic ON diagnostics USING btree (profile_id) WHERE ((completed_at IS NULL) AND (abandoned_at IS NULL))` |
| `language_profiles` | `CREATE UNIQUE INDEX uq_live_profile ON language_profiles USING btree (owner_id, learning_language) WHERE (archived_at IS NULL)` |
| `learning_operations` | `CREATE UNIQUE INDEX one_running_learning_operation ON learning_operations USING btree (context_key) WHERE (status = 'running'::text)` |
| `roadmaps` | `CREATE UNIQUE INDEX one_active_roadmap ON roadmaps USING btree (profile_id) WHERE ((accepted_at IS NOT NULL) AND (retired_at IS NULL))` |

[Data dictionary](docs/sprint01-final/DataDictionary.tex) · [Rendered ER](docs/sprint01-final/assets/ER_Diagram.pdf)
