-- The migration runner wraps the cleanup and guard restoration in one transaction.
CREATE TEMP TABLE removed_profiles ON COMMIT DROP AS
 SELECT id FROM language_profiles WHERE learning_language='fr';
CREATE TEMP TABLE removed_attempts ON COMMIT DROP AS
 SELECT id FROM assessment_attempts WHERE profile_id IN (TABLE removed_profiles)
 OR language='fr';
CREATE TEMP TABLE removed_deliveries ON COMMIT DROP AS
 SELECT id FROM reading_deliveries WHERE attempt_id IN (TABLE removed_attempts);
CREATE TEMP TABLE removed_writing ON COMMIT DROP AS
 SELECT id FROM writing_v2_attempts WHERE profile_id IN (TABLE removed_profiles)
 OR language='fr';
CREATE TEMP TABLE removed_samples ON COMMIT DROP AS
 SELECT id FROM writing_v2_submissions WHERE attempt_id IN (TABLE removed_writing);
CREATE TEMP TABLE removed_maps ON COMMIT DROP AS
 SELECT id FROM roadmaps WHERE profile_id IN (TABLE removed_profiles)
 OR language='fr';

-- Suspend only the application retention triggers. Foreign keys remain enforced.
ALTER TABLE assessment_responses DISABLE TRIGGER immutable_response;
ALTER TABLE assessment_evaluations DISABLE TRIGGER immutable_evaluation;
ALTER TABLE assessment_items DISABLE TRIGGER immutable_item;
ALTER TABLE diagnostic_reports DISABLE TRIGGER immutable_diagnostic_report;
ALTER TABLE reading_modules DISABLE TRIGGER reading_module_guard;
ALTER TABLE reading_deliveries DISABLE TRIGGER reading_delivery_guard;
ALTER TABLE writing_v2_assignments DISABLE TRIGGER immutable_writing_v2_assignment;
ALTER TABLE writing_v2_submissions DISABLE TRIGGER immutable_writing_v2_submission;
ALTER TABLE writing_v2_ratings DISABLE TRIGGER immutable_writing_v2_rating;
ALTER TABLE writing_v2_evidence DISABLE TRIGGER immutable_writing_v2_competency;
ALTER TABLE writing_v2_sample_results DISABLE TRIGGER immutable_writing_v2_sample;
ALTER TABLE writing_v2_reports DISABLE TRIGGER immutable_writing_v2_report;
ALTER TABLE writing_v2_bank DISABLE TRIGGER immutable_writing_v2_bank;
ALTER TABLE reading_drafts DISABLE TRIGGER reading_draft_guard;
ALTER TABLE reading_submissions DISABLE TRIGGER reading_submission_guard;
-- Preserve English study history when only the support language was retired.
ALTER TABLE language_profiles DISABLE TRIGGER immutable_profile_archive;
ALTER TABLE assessment_attempts DISABLE TRIGGER attempt_transition;
ALTER TABLE writing_v2_attempts DISABLE TRIGGER immutable_writing_v2_config;
UPDATE language_profiles SET support_language='en' WHERE support_language='fr';
UPDATE assessment_attempts SET support_language='en' WHERE support_language='fr';
UPDATE writing_v2_attempts SET support_language='en' WHERE support_language='fr';
UPDATE roadmaps SET support_language='en' WHERE support_language='fr';
ALTER TABLE language_profiles ENABLE TRIGGER immutable_profile_archive;
ALTER TABLE assessment_attempts ENABLE TRIGGER attempt_transition;
ALTER TABLE writing_v2_attempts ENABLE TRIGGER immutable_writing_v2_config;

UPDATE learner_settings SET active_profile_id=NULL WHERE active_profile_id IN (TABLE removed_profiles);
DELETE FROM reading_save_receipts WHERE delivery_id IN (TABLE removed_deliveries);
DELETE FROM reading_submissions WHERE delivery_id IN (TABLE removed_deliveries);
DELETE FROM reading_drafts WHERE delivery_id IN (TABLE removed_deliveries);
DELETE FROM reading_deliveries WHERE id IN (TABLE removed_deliveries);
DELETE FROM reading_modules WHERE language='fr';
DELETE FROM reading_accommodations WHERE profile_id IN (TABLE removed_profiles);
DELETE FROM writing_v2_ai_calls WHERE submission_id IN (TABLE removed_samples);
DELETE FROM writing_v2_evidence WHERE submission_id IN (TABLE removed_samples);
DELETE FROM writing_v2_ratings WHERE submission_id IN (TABLE removed_samples);
DELETE FROM writing_v2_sample_results WHERE submission_id IN (TABLE removed_samples);
DELETE FROM writing_v2_jobs WHERE submission_id IN (TABLE removed_samples);
DELETE FROM writing_v2_submissions WHERE id IN (TABLE removed_samples);
DELETE FROM writing_v2_drafts WHERE assignment_id IN
 (SELECT id FROM writing_v2_assignments WHERE attempt_id IN (TABLE removed_writing));
DELETE FROM writing_v2_assignments WHERE attempt_id IN (TABLE removed_writing);
DELETE FROM writing_v2_reports WHERE attempt_id IN (TABLE removed_writing);
DELETE FROM writing_v2_attempts WHERE id IN (TABLE removed_writing);
DELETE FROM writing_v2_bank WHERE language='fr';
WITH practice AS (DELETE FROM practice_attempts WHERE roadmap_id IN (TABLE removed_maps) RETURNING id)
DELETE FROM learning_operations WHERE roadmap_id IN (TABLE removed_maps) OR practice_id IN (TABLE practice);
DELETE FROM roadmaps WHERE id IN (TABLE removed_maps);
DELETE FROM listening_plays WHERE recording_id IN
 (SELECT id FROM assessment_operations WHERE attempt_id IN (TABLE removed_attempts));
DELETE FROM listening_recordings WHERE id IN
 (SELECT id FROM assessment_operations WHERE attempt_id IN (TABLE removed_attempts));
DELETE FROM assessment_operations WHERE attempt_id IN (TABLE removed_attempts);
WITH evaluations AS (DELETE FROM assessment_evaluations WHERE attempt_id IN (TABLE removed_attempts)),
 responses AS (DELETE FROM assessment_responses WHERE item_id IN
   (SELECT id FROM assessment_items WHERE attempt_id IN (TABLE removed_attempts))),
 items AS (DELETE FROM assessment_items WHERE attempt_id IN (TABLE removed_attempts))
DELETE FROM assessment_attempts WHERE id IN (TABLE removed_attempts);
DELETE FROM diagnostic_reports WHERE diagnostic_id IN
 (SELECT id FROM diagnostics WHERE profile_id IN (TABLE removed_profiles));
DELETE FROM diagnostics WHERE profile_id IN (TABLE removed_profiles);
DELETE FROM language_profiles WHERE id IN (TABLE removed_profiles);

ALTER TABLE language_profiles DROP CONSTRAINT active_languages,
 ADD CONSTRAINT active_languages CHECK (archived_at IS NOT NULL OR
 (learning_language='en' AND support_language='en')),
 ADD CHECK (learning_language<>'fr' AND support_language<>'fr');
ALTER TABLE assessment_attempts ADD CHECK (language='en' AND support_language='en');
ALTER TABLE roadmaps ADD CHECK (language='en' AND support_language='en');
ALTER TABLE writing_v2_attempts ADD CHECK (language='en' AND support_language='en');
ALTER TABLE writing_v2_bank ADD CHECK (language='en');
ALTER TABLE reading_modules ADD CHECK (language='en');
ALTER TABLE reading_deliveries ADD CHECK (language='en');

ALTER TABLE assessment_responses ENABLE TRIGGER immutable_response;
ALTER TABLE assessment_evaluations ENABLE TRIGGER immutable_evaluation;
ALTER TABLE assessment_items ENABLE TRIGGER immutable_item;
ALTER TABLE diagnostic_reports ENABLE TRIGGER immutable_diagnostic_report;
ALTER TABLE reading_modules ENABLE TRIGGER reading_module_guard;
ALTER TABLE reading_deliveries ENABLE TRIGGER reading_delivery_guard;
ALTER TABLE writing_v2_assignments ENABLE TRIGGER immutable_writing_v2_assignment;
ALTER TABLE writing_v2_submissions ENABLE TRIGGER immutable_writing_v2_submission;
ALTER TABLE writing_v2_ratings ENABLE TRIGGER immutable_writing_v2_rating;
ALTER TABLE writing_v2_evidence ENABLE TRIGGER immutable_writing_v2_competency;
ALTER TABLE writing_v2_sample_results ENABLE TRIGGER immutable_writing_v2_sample;
ALTER TABLE writing_v2_reports ENABLE TRIGGER immutable_writing_v2_report;
ALTER TABLE writing_v2_bank ENABLE TRIGGER immutable_writing_v2_bank;
ALTER TABLE reading_drafts ENABLE TRIGGER reading_draft_guard;
ALTER TABLE reading_submissions ENABLE TRIGGER reading_submission_guard;
