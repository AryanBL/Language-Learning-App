ALTER TABLE language_profiles ADD COLUMN archived_at timestamptz;
UPDATE language_profiles SET archived_at = now()
WHERE learning_language NOT IN ('en','fr') OR support_language NOT IN ('en','fr');
ALTER TABLE language_profiles DROP CONSTRAINT uq_profiles_owner_language,
  ADD CONSTRAINT active_languages CHECK (archived_at IS NOT NULL OR
    (learning_language IN ('en','fr') AND support_language IN ('en','fr')));
CREATE UNIQUE INDEX uq_live_profile ON language_profiles(owner_id, learning_language) WHERE archived_at IS NULL;
UPDATE learner_settings SET active_profile_id = NULL WHERE active_profile_id IN
  (SELECT id FROM language_profiles WHERE archived_at IS NOT NULL);
-- Preserve historical roles while enforcing learner-only creation from this revision forward.
ALTER TABLE accounts ADD CONSTRAINT new_learner_role CHECK (role='learner') NOT VALID;
CREATE FUNCTION guard_profile_archive() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF NEW.archived_at IS NOT NULL OR (TG_OP='UPDATE' AND OLD.archived_at IS NOT NULL) THEN
   RAISE EXCEPTION 'Archived profiles are read-only';
 END IF;
 RETURN NEW;
END $$;
CREATE TRIGGER immutable_profile_archive BEFORE INSERT OR UPDATE ON language_profiles
 FOR EACH ROW EXECUTE FUNCTION guard_profile_archive();
