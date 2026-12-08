-- Profile snapshots are captured once. An accepted result needs all five scored responses.
CREATE FUNCTION check_attempt_transition() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF TG_OP='INSERT' THEN
   IF NEW.state <> 'generating' OR NOT EXISTS (
     SELECT 1 FROM language_profiles WHERE id=NEW.profile_id AND archived_at IS NULL
       AND learning_language=NEW.language AND support_language=NEW.support_language
   ) THEN RAISE EXCEPTION 'Invalid diagnostic profile or initial state'; END IF;
   RETURN NEW;
 END IF;
 IF ROW(OLD.id,OLD.profile_id,OLD.request_id,OLD.skill,OLD.language,OLD.support_language,OLD.rubric_version)
    IS DISTINCT FROM ROW(NEW.id,NEW.profile_id,NEW.request_id,NEW.skill,NEW.language,NEW.support_language,NEW.rubric_version)
    OR OLD.state='complete' THEN RAISE EXCEPTION 'Diagnostic identity and final results are immutable'; END IF;
 IF OLD.state <> NEW.state AND NOT (
    (OLD.state='generating' AND NEW.state IN ('awaiting_answer','generation_failed')) OR
    (OLD.state='generation_failed' AND NEW.state='generating') OR
    (OLD.state='awaiting_answer' AND NEW.state='evaluating' AND OLD.skill='writing') OR
    (OLD.state='awaiting_answer' AND NEW.state IN ('generating','complete') AND OLD.skill='reading') OR
    (OLD.state='evaluating' AND NEW.state IN ('generating','complete','evaluation_failed')) OR
    (OLD.state='evaluation_failed' AND NEW.state='evaluating')
 ) THEN RAISE EXCEPTION 'Invalid diagnostic transition'; END IF;
 IF NEW.state='complete' AND (SELECT count(*) FROM assessment_evaluations WHERE attempt_id=NEW.id)<>5
 THEN RAISE EXCEPTION 'Missing diagnostic evidence'; END IF;
 RETURN NEW;
END $$;
CREATE TRIGGER attempt_transition BEFORE INSERT OR UPDATE ON assessment_attempts
 FOR EACH ROW EXECUTE FUNCTION check_attempt_transition();
