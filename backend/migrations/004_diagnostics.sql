CREATE TABLE rubrics (
 version text NOT NULL, skill text NOT NULL CHECK(skill IN ('reading','writing','listening')),
 criteria jsonb NOT NULL, bands jsonb NOT NULL, PRIMARY KEY(version,skill)
);
INSERT INTO rubrics VALUES
('cefr-1','reading',
 '{"main_idea":"Identify the central message. Evidence is the selected interpretation and its passage anchor.","detail":"Locate stated facts and distinguish qualifying details using the passage.","vocabulary":"Infer the intended sense of an expression from nearby language.","inference":"Connect textual clues to an unstated implication or stance.","argument":"Trace a claim, its support, or a qualification through a complex text."}',
 '{"A1":"Recognise a familiar word or simple fact in a notice.","A2":"Locate a practical detail or topic in a short everyday message.","B1":"Follow the main point and supporting details of a connected factual account.","B2":"Distinguish arguments and infer a viewpoint in a sustained discussion.","C1":"Interpret implicit attitudes, qualifications and relationships in a complex text.","C2":"Resolve subtle implications, irony or competing interpretations in dense prose."}'),
('cefr-1','writing',
 '{"grammar":"Control of forms and sentence patterns. Quote a representative use or error.","vocabulary":"Precision and range of words for the task. Quote a lexical choice.","cohesion":"Logical links and sequencing. Quote a connection or transition.","clarity":"How readily the intended meaning can be recovered. Quote an intelligible or unclear phrase.","task":"Coverage of the communicative purpose. Relate a quoted idea to the prompt.","register":"Fit to audience and situation. Quote a tone or form of address.","complexity":"Range of structures appropriate to this band. Quote a clause or phrase."}',
 '{"A1":"Give basic personal information in short familiar phrases.","A2":"Link simple sentences about routine events or needs.","B1":"Write a connected account and give reasons on a familiar topic.","B2":"Develop a clear argument or formal message with relevant supporting detail.","C1":"Structure a complex argument flexibly and adapt style to a specific reader.","C2":"Handle fine distinctions with precise, fluent language and nuanced organisation."}'),
('cefr-1','listening',
 '{"gist":"Identify the speakers purpose with a matching segment.","detail":"Locate a specific detail in the recording.","inference":"Infer attitude from contextual and spoken cues."}',
 '{"A1":"Recognise familiar information in slow clear speech.","A2":"Follow short predictable announcements.","B1":"Follow the main points of clear connected speech.","B2":"Track arguments in extended standard speech.","C1":"Infer unstated links and attitudes in complex discourse.","C2":"Interpret subtle meaning at natural speed across registers."}');
CREATE TABLE assessment_attempts (
 id uuid PRIMARY KEY, profile_id uuid NOT NULL REFERENCES language_profiles(id),
 request_id uuid NOT NULL, skill text NOT NULL CHECK(skill IN ('reading','writing')),
 language text NOT NULL CHECK(language IN ('en','fr')),
 support_language text NOT NULL CHECK(support_language IN ('en','fr')),
 rubric_version text NOT NULL, state text NOT NULL CHECK(state IN
 ('generating','awaiting_answer','evaluating','generation_failed','evaluation_failed','complete')),
 result_level text CHECK(result_level IN ('A1','A2','B1','B2','C1','C2')),
 final_evidence_id uuid, created_at timestamptz NOT NULL DEFAULT now(),
 UNIQUE(profile_id,request_id), FOREIGN KEY(rubric_version,skill) REFERENCES rubrics(version,skill),
 CHECK((state='complete')=(final_evidence_id IS NOT NULL)), CHECK(state='complete' OR result_level IS NULL)
);
CREATE UNIQUE INDEX one_open_diagnostic ON assessment_attempts(profile_id,skill) WHERE state <> 'complete';
CREATE INDEX attempts_profile_time ON assessment_attempts(profile_id,created_at DESC);
CREATE TABLE assessment_items (
 id uuid PRIMARY KEY, attempt_id uuid NOT NULL REFERENCES assessment_attempts(id),
 ordinal smallint NOT NULL CHECK(ordinal BETWEEN 1 AND 5), band text NOT NULL CHECK(band IN ('A1','A2','B1','B2','C1','C2')),
 prompt text NOT NULL, passage text, choices text[], answer_index smallint, anchor text, criterion text,
 UNIQUE(attempt_id,ordinal), UNIQUE(attempt_id,id),
 CHECK((passage IS NULL AND choices IS NULL AND answer_index IS NULL AND anchor IS NULL AND criterion IS NULL)
 OR (passage IS NOT NULL AND choices IS NOT NULL AND cardinality(choices)=4 AND answer_index IS NOT NULL AND answer_index BETWEEN 0 AND 3 AND anchor IS NOT NULL AND criterion IS NOT NULL))
);
CREATE TABLE assessment_responses (
 item_id uuid PRIMARY KEY REFERENCES assessment_items(id), answer text NOT NULL CHECK(length(answer) BETWEEN 1 AND 6000),
 submitted_at timestamptz NOT NULL DEFAULT now()
);
CREATE FUNCTION protect_evidence() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN RAISE EXCEPTION 'Immutable diagnostic evidence'; END $$;
CREATE TRIGGER immutable_response BEFORE UPDATE OR DELETE ON assessment_responses FOR EACH ROW EXECUTE FUNCTION protect_evidence();
CREATE TABLE assessment_evaluations (
 id uuid PRIMARY KEY, attempt_id uuid NOT NULL, item_id uuid NOT NULL UNIQUE REFERENCES assessment_responses(item_id),
 verdict text NOT NULL CHECK(verdict IN ('meets','below','insufficient')),
 feedback jsonb NOT NULL, created_at timestamptz NOT NULL DEFAULT now(), UNIQUE(attempt_id,id),
 FOREIGN KEY(attempt_id,item_id) REFERENCES assessment_items(attempt_id,id)
);
CREATE TRIGGER immutable_evaluation BEFORE UPDATE OR DELETE ON assessment_evaluations FOR EACH ROW EXECUTE FUNCTION protect_evidence();
ALTER TABLE assessment_attempts ADD FOREIGN KEY (id,final_evidence_id) REFERENCES assessment_evaluations(attempt_id,id);
CREATE TABLE assessment_operations (
 id uuid PRIMARY KEY, attempt_id uuid NOT NULL REFERENCES assessment_attempts(id), ordinal smallint NOT NULL CHECK(ordinal BETWEEN 1 AND 5),
 operation text NOT NULL CHECK(operation IN ('generate','evaluate')), provider text NOT NULL, model text NOT NULL,
 prompt_version text NOT NULL, started_at timestamptz NOT NULL DEFAULT now(), finished_at timestamptz,
 status text NOT NULL CHECK(status IN ('running','ok','failed')), error_code text, usage jsonb,
 CHECK((status='running')=(finished_at IS NULL)), CHECK((status='failed')=(error_code IS NOT NULL))
);
CREATE UNIQUE INDEX one_running_operation ON assessment_operations(attempt_id) WHERE status='running';
CREATE INDEX operations_attempt ON assessment_operations(attempt_id,started_at);
CREATE TRIGGER immutable_item BEFORE UPDATE OR DELETE ON assessment_items FOR EACH ROW EXECUTE FUNCTION protect_evidence();
CREATE TRIGGER immutable_rubric BEFORE UPDATE OR DELETE ON rubrics FOR EACH ROW EXECUTE FUNCTION protect_evidence();
