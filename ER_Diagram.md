# PostgreSQL entity relationships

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
```

The fresh migrated schema has 20 tables. Adopted installations may also retain the infrastructure-only `alembic_version(version_num varchar(32) PRIMARY KEY)` marker. The database enforces composite ownership, evidence membership, report revision references, one current roadmap, one open grouped diagnostic per profile and one active provider operation per scope. Mermaid marks single-column unique constraints with UK. The [data dictionary](docs/sprint01-s146/DataDictionary.tex) records composite key groups, partial indexes, checks, triggers, defaults, nullability and deletion behavior.
