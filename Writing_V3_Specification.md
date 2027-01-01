# Writing Diagnostic V3 — Consolidated Design Specification

**Project:** Language-Learning-App  
**Assessment language:** English only  
**Proficiency range:** CEFR A1–C2  
**Document status:** Approved offline implementation baseline. Production use requires human-rated calibration, including the orthographic readability safeguard.  
**Scope:** Writing V3 is the only active writing diagnostic, both standalone and in new combined placements. Historical writing records remain separate.

---

## 1. Purpose and assessment philosophy

Writing V3 estimates a learner's demonstrated English writing proficiency and provides useful feedback. It is not an official CEFR certification examination.

The main construct is the learner's actual writing ability, including:

- grammatical choices, accuracy and control;
- vocabulary range, precision, collocations and natural word choices;
- coherence, cohesion and paragraph organization;
- style, tone, register and audience awareness;
- spelling, punctuation and capitalization;
- expressive flexibility, nuance and ability to reformulate ideas.

Scenarios exist to create meaningful opportunities to demonstrate these abilities. Topic knowledge, personal disclosure and familiarity with a specialist subject are not the primary assessment targets.

### 1.1 Foundational principles

1. Generate exactly three tasks together, before evaluating any learner response.
2. Present all three tasks simultaneously. Do not generate a later task adaptively after evaluating an earlier answer.
3. Task difficulty increases from Task 1 to Task 3.
4. **There is no separate Task 0. Task 1 is the foundational writing assessment** and must provide an accessible opportunity to identify basic written English ability, including A1.
5. A task's ceiling limits the level that can be established from that task; it does not award that level automatically.
6. Preserve higher-level linguistic evidence found in easier tasks, even when a task ceiling prevents the same task-level classification.
7. A weak Task 3 response must not automatically downgrade a B2 result supported by another valid task.
8. Do not confuse language weakness with response invalidity. Grammar errors, simple vocabulary or weak organization do not by themselves make a response invalid.
9. Technical or LLM evaluation failures must never be treated as learner failure.
10. There is no maximum assessment word count: evaluate all submitted writing, even when it exceeds the suggested range, subject only to separately documented infrastructure/context limits.
11. Tasks must not require learners to disclose or write about their personal lives.
12. A missing, short, off-topic, padded or predominantly non-English response affects that task's eligibility; it does not automatically invalidate the learner's other task submissions.

## 2. Task structure and difficulty progression

Exactly three tasks are generated in one coordinated generation operation and reviewed as a complete set.

| Task | Intended demand | Overall eligibility ceiling | Offline minimum English words | Suggested range (not a maximum) |
|---|---|---:|---:|---:|
| Task 1 | Basic written communication | A2 | 50 | 50–100 |
| Task 2 | Developed, connected writing | B2 | 240 | 240–420 |
| Task 3 | Advanced, nuanced and analytical writing | C2 | 500 | 500–800 |

The offline build uses these English-word minimums and suggested ranges. Reassess the values during human-rated calibration.

### 2.1 Task 1 — Foundational writing (A1–A2 opportunity)

**Task 1 is the initial/basic writing assessment. A separate Task 0 must not be added.** Its purpose is to determine whether the learner can produce meaningful written English at a foundational level and, if so, to assess how well they do so.

Task 1 must be accessible to a beginner. It should use a familiar or clearly explained, impersonal situation and invite basic written communication, such as a short public notice, a simple information request, a brief message to an organization, or a basic description of a public facility or service.

A learner may demonstrate A1 through simple, grammatically imperfect sentences that communicate basic information. Do not require advanced vocabulary, complex clauses, sophisticated paragraphing or B1-level coherence to recognize A1. Limited proficiency is not the same as insufficient evidence.

Indicators of A1-level writing may include:

- familiar/basic vocabulary and simple expressions;
- simple phrases and elementary sentence structures;
- basic subject–verb relationships, even when errors occur;
- ability to communicate simple information, needs or facts;
- a generally understandable sequence of simple statements.

These are holistic indicators, not five separate mandatory pass conditions. Apply the six-dimensional task-level classification rules. Isolated words or disconnected labels alone do not establish written communication; however, simple sentences with errors may be sufficient. The response must still satisfy the configured minimum English word count, meaningful-writing sufficiency and relevance requirements.

A valid Task 1 response can support A1 or A2, subject to its own evidence and the A2 task ceiling. If Task 1 is the only valid task, the overall diagnostic can establish no higher than A2.

### 2.2 Task 2 — Developed writing

Purpose: examine connected writing, explanations, comparisons, opinions, reasons, recommendations and paragraph development.

Possible genres include a report, proposal, explanation, review or structured response to an impersonal issue.

Task 2 has a B2 overall ceiling.

### 2.3 Task 3 — Advanced writing

Purpose: provide advanced learners with an opportunity to demonstrate sustained argument, nuance, qualification, precise language, rhetorical control and audience-appropriate register.

Possible genres include an analytical report, formal proposal, critical evaluation, policy response or developed argument.

Task 3 has a C2 overall ceiling. Completing Task 3, or receiving a high Task 3 score, does not by itself establish C1/C2 overall.

### 2.4 Topic and privacy policy

**Personal-life topics are prohibited as required task subjects.** Learners must be able to complete the diagnostic without disclosing private experiences, relationships, family circumstances, health, finances, trauma, identity or other personal information.

Prefer impersonal, public, organizational, academic, professional, scientific, technological, environmental, civic or fictional/hypothetical situations.

Suitable topic families include:

- education systems, public learning resources and research;
- public services, urban planning and transportation;
- environmental issues and sustainability;
- science, technology, artificial intelligence and digital privacy;
- organizations, workplace processes and institutional policies;
- public communication, consumer information and community facilities;
- fictional organizations, hypothetical policies and simulated case studies.

Tasks may ask learners to explain, compare, evaluate, recommend, analyze or argue. They must not require specialist knowledge. Provide enough context in the task itself. A learner may express an opinion, but must not be required to reveal a personal experience or private belief.

### 2.5 Scenario quality requirements

The three tasks must:

- have clear communicative purposes, audiences and genres;
- be realistic or clearly framed as hypothetical;
- be distinct in communicative purpose and not merely repeat the same task three times;
- increase in linguistic and rhetorical demand from Task 1 to Task 3;
- avoid unnecessary cultural assumptions, specialist knowledge and ambiguous instructions;
- provide meaningful opportunities to demonstrate writing, not demand artificial use of a particular grammar construction or rare vocabulary;
- avoid personal-life disclosure requirements.

Difficulty must arise from the writing demands, not merely from a more obscure topic or a longer word target.

### 2.6 Generation and admission pipeline

1. Load the versioned task-generation policy, CEFR framework, task ceilings, minimum word settings, topic restrictions and task archetypes.
2. Generate all three task descriptions in one operation.
3. Backend validates structural requirements: exactly three tasks, identifiers, required fields, ordering, minimums and configuration consistency.
4. Review the complete task set for realism, clarity, privacy compliance, diversity, accessibility and progression. Independent LLM review of generated task sets is part of the discussed review architecture; whether it is governed by the same independent-review feature flag is an implementation detail to specify.
5. If a task or field is defective, repair the smallest affected scope. If a repair affects task relationships, diversity or progression, review the entire set again.
6. Publish only an accepted set and freeze its text/version for the attempt.

Suggested task fields: task ID, position, scenario/context, audience, purpose, genre, instructions, minimum word count, suggested range, and internal review metadata. Do not expose internal assessment criteria as learner instructions.

---

## 3. Submission processing and response validity

Preserve each original learner response exactly. Do not silently rewrite, normalize or truncate the text used for assessment. Deterministic backend word counting and LLM semantic content assessment are separate operations.

### 3.1 Minimum word count

- Count **English words** deterministically using a documented, versioned tokenizer/counting policy.
- For a predominantly-English response, count the English response. For a mixed-language response, count only the exact English spans identified by the language assessor and verified against the immutable original submission.
- Do not count non-English text, translated text, metadata or task instructions as learner-produced English words.
- If the English word count is below that task's configured minimum, treat the response as empty for assessment. The learner may still submit the diagnostic.
- Preserve the original response, including non-English portions, for audit under the applicable privacy/retention policy; do not rewrite it or use non-English portions as English proficiency evidence.
- A response meeting the minimum is eligible for semantic checks; meeting the minimum does not guarantee validity.

### 3.2 No maximum assessment word count

There is **no maximum word count for assessment**.

- Suggested word ranges are guidance only.
- If a response exceeds the suggested range, do not reject it, truncate it or stop evaluating at the suggested maximum.
- Evaluate the complete response through to its end.
- Do not penalize a learner simply for writing more than the suggested range.
- If infrastructure imposes a context or payload limit, handle that as an explicit technical limitation, not as an assessment maximum. Do not silently omit the end of a response; use a documented safe strategy or mark the evaluation as technically failed and recover.

### 3.3 Meaningful Writing Sufficiency Assessment (MWSA)

Raw word count cannot establish that the learner has produced enough meaningful writing. Add an LLM responsibility called **Meaningful Writing Sufficiency Assessment (MWSA)** after deterministic minimum-word validation and before linguistic proficiency evaluation.

MWSA determines whether the response contains sufficient genuine, meaningful, task-relevant writing to support assessment. It is not a word counter, grammar scorer, plagiarism detector or proficiency classifier.

The LLM examines:

1. **Mechanical repetition:** repeated sentences, clauses, phrases or word sequences that appear to have been inserted mainly to inflate length and have no meaningful communicative function.
2. **Semantic development:** whether the response develops ideas, adds information, explanations, examples, reasons, arguments, qualifications or perspectives.
3. **Communicative contribution:** whether the content contributes to the requested communicative purpose.
4. **Genuine writing sufficiency:** whether enough meaningful writing remains to support linguistic evaluation.
5. **Legitimate repetition:** whether repetition serves cohesion, topic continuity, emphasis, rhetorical effect, clarification or natural reference.

MWSA must not:

- infer padding merely because the learner uses simple vocabulary or simple sentence structures;
- penalize a beginner simply for limited vocabulary;
- require advanced grammar, complex arguments or sophisticated vocabulary for a response to be sufficient;
- require every sentence to introduce a completely new idea;
- use a fixed repetition percentage as an automatic rejection threshold;
- reject a long response merely because it exceeds the suggested range;
- treat repeated topic vocabulary as padding without considering its function;
- use deterministic backend heuristics to decide whether content is meaningful.

A response with language errors, simple vocabulary or weak writing can still be **SUFFICIENT**. A response that reaches the raw minimum mainly through obvious mechanical repetition and contributes almost no meaningful communication can be classified **INSUFFICIENT_CONTENT**. This outcome invalidates only the affected task; preserve and assess the learner's other task submissions independently.

The LLM must cite concrete examples of suspected padding and explain why they add no meaningful contribution. Backend validates the response schema and records the semantic decision; it does not independently decide that repetition is padding.

#### 3.3.1 Suggested MWSA instruction

```text
ROLE:
You are a writing-response adequacy assessor in an English CEFR writing diagnostic.

OBJECTIVE:
Determine whether the learner has provided sufficient genuine, relevant written
content for linguistic evaluation. Distinguish meaningful writing from artificial
word-count inflation.

Evaluate the complete original response. There is no maximum assessment word count.

ASSESS:
1. Mechanical repetition: sentences, clauses, phrases or word sequences repeated
   without a meaningful communicative purpose.
2. Semantic development: whether the learner adds information, explanations,
   examples, arguments, reasons, qualifications or perspectives.
3. Communicative contribution: whether the content contributes to the task.
4. Genuine writing sufficiency: whether sufficient meaningful, relevant writing
   exists to support linguistic evaluation.
5. Legitimate repetition: whether repetition supports cohesion, topic continuity,
   emphasis, rhetoric, clarification or natural reference.

CRITICAL RULES:
- Do not infer padding merely from simple vocabulary, simple grammar or beginner-level
  writing.
- Do not require advanced language or complex arguments for sufficiency.
- Do not require every sentence to introduce a wholly new idea.
- Do not use a fixed repetition percentage as an automatic rejection threshold.
- Do not reject long responses because they exceed a suggested range.
- Do not treat ordinary topic-vocabulary repetition as padding without examining
  communicative function.
- Assess adequacy, not proficiency.

DECISION:
Return SUFFICIENT unless there is clear evidence that mechanical repetition or
artificial padding contributes almost no meaningful communication and leaves
insufficient genuine writing for assessment. In that case return
INSUFFICIENT_CONTENT.

Provide specific excerpts and reasoning for any insufficiency judgment.
```

#### 3.3.2 Suggested structured MWSA result

```json
{
  "status": "SUFFICIENT",
  "mechanical_padding_detected": false,
  "semantic_development": "ADEQUATE",
  "communicative_contribution": "ADEQUATE",
  "genuine_writing_sufficiency": "SUFFICIENT",
  "repetition_evidence": [],
  "explanation": "Repeated topic vocabulary is used naturally; each sentence contributes information."
}
```

For an insufficient response, `status` may be `INSUFFICIENT_CONTENT`; the result should include exact repeated excerpts, occurrence information where useful, and an explanation of why the repetitions do not contribute meaningfully. The backend validates allowed enums, types and required fields, not the semantic correctness of the MWSA judgment.

### 3.4 Task relevance and off-topic responses

A response that is off-topic is rejected entirely and is not linguistically evaluated. Relevance is a semantic LLM judgment based on the complete task and response, not a keyword-overlap heuristic.

Keep these judgments separate:

- **MWSA:** Is there sufficient genuine writing, rather than mechanical padding?
- **Task relevance:** Does the response address the requested subject/purpose?
- **Task fulfillment:** How successfully does the response satisfy the task's communicative requirements?
- **Linguistic proficiency:** How well does the learner use English?

A response may be relevant and sufficient but fulfill the task only partially. Partial fulfillment should be reflected in the task-fulfillment assessment; it must not automatically be mislabeled off-topic. A wholly off-topic response is rejected as agreed.

### 3.5 Language identification and mixed-language responses

Writing V3 assesses English writing. A submission must provide sufficient assessable English content.

Use three semantic language outcomes:

| Outcome | Treatment |
|---|---|
| `PREDOMINANTLY_ENGLISH` | Assess the complete response, subject to the other validity checks. |
| `MIXED_LANGUAGE` | Identify exact English spans and assess only those English portions if they independently meet the task's minimum English word count and provide sufficient relevant writing. |
| `PREDOMINANTLY_NON_ENGLISH` | Reject the affected task as invalid English-writing evidence. |

Rules:

1. Do not translate non-English portions and count the translation as learner-produced English.
2. For mixed-language responses, only verified English text spans contribute to the minimum English word count and English linguistic evaluation.
3. The LLM identifies the language outcome and exact English spans in the original submission. The backend verifies that each cited span exists exactly in the immutable original text and performs deterministic word counting on the verified English spans.
4. Do not invent a fixed 70%, 80% or other language-percentage threshold. The semantic decision must consider the actual distribution and communicative contribution of the languages. Require evidence and an explanation, and route material/rejection decisions through the configured independent review when enabled.
5. If the English portions of a mixed-language response do not independently meet the minimum or are not sufficient/relevant, mark that task invalid. Do not count non-English text toward the English minimum.
6. A predominantly non-English task does not invalidate the learner's other tasks.

### 3.6 Validity outcome table

| Submission condition | Treatment |
|---|---|
| Empty | No evidence; equivalent to empty for scoring |
| Below configured minimum English word count | Treat as empty for scoring |
| Predominantly English, meets minimum, relevant and sufficient | Valid for linguistic evaluation |
| Mixed language, English spans independently meet minimum and are sufficient/relevant | Evaluate verified English spans only |
| Mixed language, English spans do not meet minimum or are insufficient | Invalid for that task |
| Predominantly non-English | Reject that task as invalid English-writing evidence |
| Meets minimum but contains ordinary grammar/vocabulary weaknesses | Valid; assess the weaknesses |
| Meets minimum but is clearly off-topic | Reject that response; no linguistic evaluation |
| Meets minimum mainly through mechanical padding; MWSA says insufficient | `INSUFFICIENT_CONTENT`; invalidate only that task |
| Long response with meaningful content | Evaluate the complete response; no maximum-word penalty |
| Some redundancy but enough genuine content remains | Evaluate; redundancy may affect relevant dimensions/feedback |

A task can be submission-valid while one dimension is `NOT_OBSERVED`. Submission validity and assessment coverage are separate concepts; see Section 4.3.

## 4. Six-dimensional linguistic assessment

Use one common CEFR-informed assessment framework across all tasks, not separate task-specific proficiency rubrics. Evaluate each valid response independently on all six dimensions. Record evidence and limitations for each task/dimension pair.

| Dimension | What to assess | Classification role |
|---|---|---|
| Grammatical competence | Accuracy, range, sentence construction, syntax and control | Core |
| Lexical competence | Range, precision, collocations, naturalness and appropriateness of word choices | Core |
| Coherence and cohesion | Logical progression, paragraphing, connections, reference and transitions | Core |
| Style and register | Tone, audience awareness, formality and genre-appropriate language | Core |
| Orthographic competence | Spelling, punctuation, capitalization and readability | Supporting |
| Expressive flexibility | Nuance, qualification, reformulation, emphasis and rhetorical control | Advanced requirement |

Task fulfillment is assessed separately. Communicative effectiveness informs interpretation of the language evidence but must not be confused with the learner's private-life disclosure or topic knowledge.

### 4.1 CEFR descriptor orientation

| Level | General writing characteristics |
|---|---|
| A1 | Basic words, simple phrases and elementary sentences that communicate simple information about familiar or clearly explained matters; errors are compatible with A1 when meaning can generally be recovered |
| A2 | Simple connected communication, familiar vocabulary and basic linking |
| B1 | Straightforward connected text, understandable explanations and opinions |
| B2 | Clear, detailed writing, developed arguments, relatively broad language range and appropriate register |
| C1 | Well-structured complex writing, precise language, controlled register and nuanced expression |
| C2 | Highly flexible, precise and effective writing with sophisticated organization and stylistic control |

This table is an orientation only. Implementation requires explicit, observable descriptors for every dimension and CEFR level. Do not reward complexity for its own sake. A single error does not automatically establish a lower level; examine patterns, impact, control and context. Distinguish absence of an opportunity to demonstrate a feature from demonstrated inability.

### 4.2 Not Observed — separate from a proficiency level

A dimension must be marked `NOT_OBSERVED` when the task or response does not provide sufficient evidence to assess that dimension. `NOT_OBSERVED` is not a CEFR level, is not equivalent to A1, and must never be treated as a low score or a demonstrated weakness.

Examples:

- A short public notice may provide little opportunity to observe advanced expressive flexibility.
- A task may not elicit enough paragraph development to assess some aspects of extended-text coherence.
- A response may be valid overall while one dimension remains not observed.

The evaluator must distinguish:

- **Demonstrated weakness:** there is sufficient evidence, and it supports a lower CEFR judgment.
- **Not observed:** there is insufficient opportunity/evidence to make a defensible judgment.
- **Evaluation disagreement/failure:** evaluators cannot resolve a material judgment or a technical problem prevents assessment.

For each task-level classification:

1. At least three of the four core dimensions must be observed.
2. At least three observed core dimensions must meet or exceed the candidate CEFR level.
3. No observed core dimension may be more than one CEFR band below the candidate level.
4. A `NOT_OBSERVED` core dimension neither passes nor fails the target-level test. With exactly three observed core dimensions, all three must reach the target level.
5. If fewer than three core dimensions are observed, that task does not have sufficient core-dimension coverage for a holistic task-level CEFR classification. The task submission may remain valid, and its observed dimension evidence must be retained.
6. For C1/C2, expressive flexibility must be directly observed at or above the candidate level in Task 3. `NOT_OBSERVED` cannot satisfy this advanced requirement.
7. Orthography may be `NOT_OBSERVED` where the available response does not support a defensible judgment. This does not itself constrain the level; the serious-readability safeguard applies only when impairment is actually evidenced.

Do not force an LLM to assign a CEFR level to every dimension merely to fill a schema. Dimension results must support either a CEFR level with evidence or `NOT_OBSERVED` with a reason.

### 4.3 Evidence requirements

Each per-task dimension judgment should include:

- dimension and assigned CEFR level, or `NOT_OBSERVED`;
- exact supporting quotation(s) or source spans from the original response when observed;
- explanation of how the evidence matches the descriptor;
- limitations, counterevidence and relevant errors;
- for `NOT_OBSERVED`, an explanation of why the response/task did not provide sufficient evidence;
- distinction between actual errors and optional stylistic improvements.

Never invent learner quotations. Evidence must be traceable to the original text. Independent reviewers must receive the full task and full response, not only isolated excerpts.

## 5. Task ceilings and advanced-level eligibility

| Task | Maximum task-level score / overall eligibility ceiling |
|---|---:|
| Task 1 | A2 |
| Task 2 | B2 |
| Task 3 | C2 |

Rules:

1. Task 1 cannot receive a task-level score above A2.
2. Task 2 cannot receive a task-level score above B2.
3. Task 3 cannot receive a task-level score above C2.
4. C1/C2 overall classification requires all three responses to be valid and relevant, and requires direct advanced evidence from Task 3.
5. Task 3 alone cannot establish C1/C2.
6. Higher-level evidence in easier tasks must be preserved in the dimension profile and feedback, but cannot override task ceilings or advanced-task eligibility.
7. A weak Task 3 must not automatically downgrade a supported B2 result; evaluate all valid evidence together.
8. A ceiling is an upper bound, not an awarded score. If the evidence supports B1 and the ceiling is B2, report B1.

### 5.1 Incomplete-task eligibility — agreed matrix

A valid Task 2 or Task 3 can establish an overall level up to B2 even if Task 1 is missing or invalid. Task 1 alone can establish up to A2. C1/C2 requires all three tasks to be valid and relevant, and Task 3 must directly demonstrate the advanced target level.

| Task 1 | Task 2 | Task 3 | Maximum overall eligibility |
|---|---|---|---|
| Valid | Empty/invalid | Empty/invalid | A2 |
| Empty/invalid | Valid | Empty/invalid | B2 |
| Empty/invalid | Empty/invalid | Valid | B2 |
| Valid | Valid | Empty/invalid | B2 |
| Valid | Empty/invalid | Valid | B2 |
| Empty/invalid | Valid | Valid | B2 |
| Valid | Valid | Valid | C2, with C1/C2 requiring direct Task 3 advanced evidence |
| Empty/invalid | Empty/invalid | Empty/invalid | `INSUFFICIENT` |

“Valid” means the task passed the minimum English word count, language eligibility, meaningful-writing sufficiency and relevance requirements. A valid submission may still have one or more dimensions marked `NOT_OBSERVED`; it must also meet the minimum core-dimension coverage to receive a task-level holistic score.

The ceiling is an upper bound, not an awarded score. A learner with only Task 3 valid is eligible for no higher than B2, even if the Task 3 profile appears C1/C2. A learner with Tasks 1 and 2 valid but Task 3 missing is also capped at B2. A missing/invalid task is not assigned A1 and is not inserted into aggregation as zero.

If a task submission is valid but has fewer than three observed core dimensions, preserve its observed evidence but do not manufacture a holistic task score. The diagnostic may still be classified from another valid task if that task and the overall eligibility matrix support it. If no valid task can produce a defensible holistic score, return `INSUFFICIENT` unless an evaluation failure prevented assessment.

## 6. Cross-task aggregation — highest task-level score with intact task profiles

### 6.1 Rejected aggregation methods

- **Median is rejected.** Because task ceilings are intentionally A2, B2 and C2, the median can systematically cap advanced learners at B2. For example, Task 1=A2, Task 2=B2 and Task 3=C2 would produce B2, defeating the purpose of Task 3.
- **Arithmetic mean is rejected.** CEFR levels are ordered categories, not equal-interval numerical measurements. Averaging their integer encodings is not psychometrically justified.
- **Component-wise maximum across dimensions is rejected.** Taking the highest grammar result from one task, the highest vocabulary result from another, and so on can create a synthetic profile that no single response actually demonstrated.

### 6.2 Agreed aggregation principle

Use a **task-profile-based highest-demonstrated-score model**:

1. Evaluate each valid task independently and retain its complete six-dimensional profile, evidence, limitations and task-fulfillment judgment.
2. Determine one holistic CEFR task score for each valid task by applying the agreed six-dimension classification rules to that task's own profile, then enforce that task's ceiling (Task 1=A2, Task 2=B2, Task 3=C2).
3. Do not combine dimension values from different tasks to manufacture a new profile.
4. The overall writing score is the highest eligible holistic task score among valid tasks, subject to the overall eligibility rules, including the C1/C2 requirement that all three tasks are valid and relevant and that Task 3 directly demonstrates the advanced level.

Let `S_i` be the holistic CEFR score for valid task `i`, after applying that task's own six-dimensional profile and task ceiling. Let `V` be the set of valid, relevant tasks. Then:

```text
if V is empty:
    no CEFR score (INSUFFICIENT, unless an evaluation failure prevented assessment)
else:
    highest_task_score = max(S_i for i in V)
    overall_score = highest eligible level at or below highest_task_score
                    that satisfies the overall eligibility rules
```

In the ordinary case where the eligibility rules permit the highest valid task score:

```text
overall_score = max(valid task-level scores)
```

The maximum-task-score rule is a hard upper bound:

```text
overall_score <= max(valid task-level scores)
```

A task score is not awarded merely because the learner submitted the task. It must be supported by that task's own evidence and dimension profile.

### 6.3 Why task profiles must remain intact

The unit of aggregation is the **whole task profile**, not an individual dimension value.

Example:

| Dimension | Task 1 | Task 2 | Task 3 |
|---|---|---|---|
| Grammar | A2 | B2 | C2 |
| Vocabulary | A2 | B2 | C2 |
| Coherence | A2 | B2 | B1 |
| Style/register | A2 | B2 | C2 |
| Orthography | A2 | B2 | C1 |
| Expressive flexibility | A2 | B2 | C2 |

Do not create a synthetic profile of `C2, C2, B2, C2, C1, C2` and treat it as though one response demonstrated that combination. Instead:

- classify Task 1 from its own six values, with an A2 ceiling;
- classify Task 2 from its own six values, with a B2 ceiling;
- classify Task 3 from its own six values, with a C2 ceiling;
- retain all three profiles for the report and audit trail;
- select the highest eligible holistic task score as the overall score.

The report should show the per-task dimension profiles side by side. It may also provide a qualitative cross-task summary of recurring strengths and weaknesses, but must not present a single numerically aggregated dimension profile unless a separately validated method is introduced later.

### 6.4 Examples

| Task 1 | Task 2 | Task 3 | Overall upper bound / likely result if eligible |
|---|---|---|---|
| A1 | B2 | B2 | B2 |
| A2 | B1 | C1 | C1 |
| A2 | B2 | C2 | C2 |
| A1 | A2 | B1 | B1 |
| A2 | B2 | C1 | C1 |
| A2 | B2 | B2 | B2 |

These examples assume each task-level score has already passed its own dimension rules and ceiling. They are not raw scores assigned from task position.

### 6.5 Advanced-level eligibility and weaker tasks

- C1/C2 overall classification requires all three tasks to be valid and relevant.
- Task 3 must independently produce a task-level score of C1 or C2, with direct expressive-flexibility evidence at the corresponding level.
- Tasks 1 and 2 must be valid, but their lower task-level scores do not automatically downgrade a stronger, valid Task 3 result. Their full profiles remain available as corroborating or contradictory evidence and must be considered during review, but the agreed aggregation operator is the highest eligible holistic task score, not the median.
- A weak Task 3 does not automatically downgrade a B2 result supported by Task 2.
- Higher-level dimension evidence from an easier task is retained in that task's profile and feedback, but cannot exceed that task's overall ceiling.

### 6.6 Dimension profile in the final report

Do not claim that a single cross-task dimension level has been mathematically calculated. Report:

1. each task's six-dimensional profile;
2. the overall CEFR result selected by the highest eligible task-level score;
3. qualitative strengths that recur across tasks;
4. weaknesses or inconsistencies observed in particular tasks;
5. any stronger linguistic evidence that was observed but could not raise the overall result because of a task ceiling or eligibility rule.

This keeps the overall score traceable to an actual task response and avoids mixing evidence from different responses into a fictional composite profile.

---

## 7. Overall classification rules

### 7.1 CEFR ordinal representation

For rule comparisons only, labels may be represented as ordered integers:

| CEFR | Value |
|---|---:|
| A1 | 1 |
| A2 | 2 |
| B1 | 3 |
| B2 | 4 |
| C1 | 5 |
| C2 | 6 |

These values are ranks, not equal-interval scores. Do not calculate arithmetic averages of them.

### 7.2 Agreed core-dimension requirements

For each candidate CEFR level `L`, apply the following rules to the current task's four core dimensions: grammar, vocabulary, coherence/cohesion and style/register.

1. At least three core dimensions must be observed.
2. At least three observed core dimensions must be at or above `L`.
3. No observed core dimension may be more than one CEFR band below `L`.
4. `NOT_OBSERVED` is excluded from the count and minimum-level comparison; it is not converted to A1 or any numeric value. With exactly three observed core dimensions, all three must reach the target level.
5. If fewer than three core dimensions are observed, no holistic task-level CEFR score can be assigned from that task.
6. For C1/C2, expressive flexibility must be directly observed at or above the candidate level in Task 3. A `NOT_OBSERVED` result does not satisfy this condition.
7. Orthography is supporting. A lower orthographic CEFR label alone does not impose a ceiling. Only serious readability problems, supported by exact evidence, can constrain classification.
8. The task-level score cannot exceed the current task ceiling.
9. Overall C1/C2 additionally requires all three tasks to be valid and relevant, and Task 3 to demonstrate the corresponding advanced level.

For a candidate level `L`, let `O` be the set of observed core dimensions and `d_i` their CEFR ordinal values:

```text
if len(O) < 3:
    task_level = NOT_CLASSIFIABLE_INSUFFICIENT_CORE_COVERAGE
else:
    require count(d_i >= L for i in O) >= 3
    require min(d_i for i in O) >= L - 1
    if L >= C1:
        require Task 3 expressive_flexibility is observed and >= L
    require L <= current_task_ceiling
```

At A1, there is no lower CEFR band; the one-band-floor condition is therefore automatically satisfied for observed dimensions. A1 still requires at least three observed core dimensions and at least three at A1, together with evidence of basic written communication. Isolated vocabulary items alone are not sufficient.

Apply these requirements independently to each valid task profile to derive that task's holistic CEFR score, subject to its task ceiling. Then select the highest eligible holistic task score as the overall result, subject to Section 5.1 and the C1/C2 requirements.

### 7.3 Orthographic safeguard

Spelling, punctuation and capitalization are evaluated and reported as a supporting dimension. Minor or occasional mistakes do not automatically cap the level. Only serious, evidenced impairment of readability may constrain classification.

The evaluator must provide exact examples and explain how the errors materially interfere with understanding (for example, repeated ambiguity about sentence boundaries or wording that makes intended meaning difficult to recover). A low orthographic level by itself is not enough. Do not invent fixed error counts, percentages or a universal orthographic CEFR cap. The exact operational criteria and any mapping to a classification restriction must be calibrated against human-rated samples. The safeguard must be proportionate to the demonstrated impact and must not automatically invalidate the entire diagnostic.

### 7.4 Worked per-task classification example

Suppose Task 3 has this reviewed profile:

| Dimension | Task 3 level |
|---|---|
| Grammar | C2 |
| Vocabulary | C2 |
| Coherence | B1 |
| Style/register | C2 |
| Orthography | C1, no serious readability impairment |
| Expressive flexibility | C2 |

Testing C2: three core dimensions reach C2, but the weakest core dimension is B1, three bands below C2; C2 fails the one-band floor.

Testing C1: three core dimensions reach C1, but B1 is two bands below C1; C1 also fails.

Testing B2: three core dimensions reach B2, and the weakest core dimension B1 is exactly one band below B2; B2 passes the core rules. Expressive flexibility and orthography do not constrain B2. Task 3's ceiling is C2, so its holistic task-level score is B2.

The same process is performed independently for Task 1 and Task 2 using their own profiles and ceilings. The overall result is then the highest eligible holistic task-level score. Do not combine dimension maxima from different task profiles.

---

## 8. Result status and learner-facing report

### 8.1 Provisional status

A weakness in the learner's writing is not uncertainty. Poor paragraph organization, grammatical errors, limited vocabulary or weak expression are assessable characteristics, not reasons by themselves to label a result provisional.

A task ceiling is an intentional assessment restriction, not uncertainty. If the evidence supports the highest eligible level, report that level as **CONFIRMED**, even if stronger linguistic characteristics are observed above the ceiling. Explain the ceiling and preserve higher-level observations in the profile.

`PROVISIONAL` is removed from Writing V3. A ceiling-limited result is `CONFIRMED` when the available valid evidence supports that level under the approved eligibility and classification rules. Do not use Provisional merely because a learner leaves a harder task empty, a dimension is `NOT_OBSERVED`, or the learner has a clear weakness. If evidence is insufficient to classify, use `INSUFFICIENT`; if a technical or unresolved evaluation failure prevents assessment, use `EVALUATION_FAILED`.

### 8.2 Outcomes

| Status | Meaning |
|---|---|
| `CONFIRMED` | A CEFR level has been successfully established under the task eligibility, evidence and classification rules. |
| `INSUFFICIENT` | No valid writing evidence supports a CEFR classification. |
| `EVALUATION_FAILED` | Technical failure or unresolved evaluation reliability problem prevents completion. Internal system status, not a proficiency judgment. |

Do not classify an LLM/provider failure as `INSUFFICIENT`. Do not assign a below-A1 level. If valid responses exist but current eligibility rules do not yet define how to classify the combination, handle it as an unresolved policy case rather than silently mislabeling it as no evidence.

### 8.3 Report contents

The learner-facing report should contain:

1. Overall CEFR writing level and status.
2. Assessment coverage: which tasks were valid, empty, below minimum, off-topic or insufficient due to padding.
3. Task-level results, where available.
4. Six-dimension profile with explanations and evidence.
5. Strengths and weaknesses.
6. Exact examples from the learner's writing.
7. Corrections and explanations, distinguishing errors from optional improvements.
8. Explanation of any task ceiling and any stronger linguistic evidence that could not raise the overall result.
9. Recommended learning priorities.

The backend supplies the authoritative CEFR result. An LLM may explain the result but must not change it.

---

## 9. Optional independent LLM review feature flag

Add an environment-controlled option to bypass the independent LLM reviewer without disabling backend validation or recovery/refinement.

Proposed environment variable:

```env
WRITING_INDEPENDENT_REVIEW_ENABLED=true
```

Proposed behavior:

- `true`: run the configured independent review stages.
- `false`: bypass independent LLM review stages governed by this flag.
- Default recommendation: `true`, unless deployment configuration specifies otherwise.

**Important distinction:** Disabling independent review must not disable backend validation or targeted LLM refinement when the backend rejects an output.

| Operation | When independent review is disabled |
|---|---|
| Primary LLM generation/evaluation | Runs |
| Backend schema/type/required-field validation | Always runs |
| Word counting and hard task rules | Always run |
| Evidence-reference/quotation traceability | Always runs |
| Targeted LLM repair after backend rejection | Always runs |
| Revalidation after repair | Always runs |
| Independent LLM review | Skipped |
| Adjudication that depends on an independent review | Not invoked unless another explicit review path requires it |
| Backend classification | Always runs |
| Checkpointing and logging | Always run |

When skipped due to configuration, record `SKIPPED_BY_CONFIGURATION`, not `ACCEPTED` or `PASSED`.

The feature flag must not short-circuit the shared validation/recovery executor. Backend rejection must still create a scoped repair request containing the exact validation error, affected field, original relevant input, rejected output and expected contract. The repaired output must be validated again.

The global switch applies to the independent review of task sets, language identification, MWSA, relevance, linguistic evaluation and narrative reports. Primary judgments, hard backend checks and targeted repairs remain active.

---

## 10. Invalid LLM response handling and shared recovery architecture

Use a shared stage executor/recovery subsystem rather than implementing unrelated retry logic in each diagnostic stage.

### 10.1 Authority boundaries

| Backend hard validation | LLM semantic judgment |
|---|---|
| Parseable output, schema, required fields and types | Scenario realism, clarity and task difficulty |
| Valid enum values and CEFR labels | Task relevance and communicative fulfillment |
| Exactly three generated tasks and identifiers | Meaningful writing sufficiency / mechanical padding |
| Deterministic minimum word count | Grammar, vocabulary, coherence, register and flexibility |
| Exact quotation/span traceability | Whether evidence supports a descriptor |
| Task ceilings, eligibility and classification arithmetic | Whether errors materially impair readability |
| Environment flag and stage execution policy | Quality of feedback and linguistic interpretation |

An LLM cannot override genuine structural violations. Backend heuristics must not make subjective linguistic judgments. A semantic reviewer may identify that a semantic rejection was unjustified, but it cannot override hard invariants such as required fields, exact task count or minimum word count.

### 10.2 Failure categories and recovery

| Failure | Example | Recovery |
|---|---|---|
| Transport failure | Timeout, transient HTTP error | Bounded retry with backoff |
| Malformed output | Broken JSON, truncation | Structured repair or bounded regeneration |
| Schema violation | Missing dimension or invalid type | Scoped schema repair |
| Evidence violation | Quotation does not exist in original text | Repair affected evidence; reassess dependent judgment |
| Semantic error | Incorrect grammar/relevance/descriptor judgment | Independent review/adjudication when enabled; scoped repair |
| Internal contradiction | Feedback contradicts assigned level | Targeted consistency repair and backend validation |
| Reviewer disagreement | Different supported judgments | Adjudicate material disagreement |
| Provider failure | Unavailable/rate-limited model | Approved fallback or deferred execution; provider policy open |
| Exhausted recovery | Repeated invalid output | Save checkpoint, mark stage failed, allow controlled resumption |

### 10.3 Scoped refinement

Every repair request should include:

- exact error code and validation message;
- affected field, evidence item or judgment;
- expected schema/contract;
- relevant original task and learner text when context matters;
- rejected output or affected portion;
- explicit required repair action.

Do not ask the model to blindly agree with the backend. Do not regenerate the entire diagnostic when only one field or evidence item is defective. Revalidate repaired output and invalidate only dependent downstream judgments if upstream content changes.

Example: if the learner wrote `should invest` but the evaluator cites `must invest`, reject the inaccurate quotation, request a corrected evidence item and reassess the affected judgment. Do not discard unrelated valid dimension assessments.

### 10.4 Retry limits and escalation

Allow two transport retries, two structured repairs, two semantic repairs and two adjudication attempts per stage. Cap total dispatches at eight per stage and 80 per attempt. Reserve dispatches across the three parallel sessions atomically and carry the counts forward on resumption. Stop repeated identical failures.

### 10.5 Checkpoints and dependency invalidation

Checkpoint accepted stage outputs with attempt ID, stage version, input identity and validation outcome. Resume from the failed stage, not the beginning. If an upstream repair changes accepted content, invalidate and re-evaluate only dependent downstream artifacts. Preserve immutable learner submissions. Make persistence and stage execution idempotent where possible. Never silently accept invalid output after retry exhaustion.

---

## 11. End-to-end pipeline

```mermaid
flowchart TD
 A[Generate exactly three tasks together] --> B[Backend structural validation]
 B --> C[Review complete task set]
 C --> D{Task set accepted?}
 D -- No --> E[Scoped repair and revalidation]
 E --> B
 D -- Yes --> F[Present all tasks simultaneously]
 F --> G[Collect and preserve all responses]
 G --> H[LLM language identification and exact English spans]
 H --> I[Backend verifies spans and counts English words]
 I --> J{Minimum English words met?}
 J -- No --> K[Mark task empty or language-invalid]
 J -- Yes --> L[LLM Meaningful Writing Sufficiency Assessment]
 L --> M{Genuine content sufficient?}
 M -- No --> N[Mark affected task insufficient content]
 M -- Yes --> O[LLM task relevance assessment]
 O --> P{On topic?}
 P -- No --> Q[Reject affected response; no linguistic scoring]
 P -- Yes --> R[Evaluate six dimensions and task fulfillment]
 K --> S[Collect all task outcomes]
 N --> S
 Q --> S
 R --> T[Independent review if enabled]
 T --> U[Evidence validation and adjudication as applicable]
 U --> S
 S --> V{All three settled and a task has a classifiable profile?}
 V -- No --> W[INSUFFICIENT or EVALUATION_FAILED]
 V -- Yes --> X[Preserve intact per-task six-dimensional profiles]
 X --> Y[Classify each task profile independently]
 Y --> Z[Select highest eligible holistic task score]
 Z --> AA[Apply incomplete-task eligibility and C1/C2 rules]
 AA --> AB[Backend assigns authoritative CEFR level]
 AB --> AC[Generate report using backend result]
 AC --> AD[Complete]
```

Every LLM-powered stage uses bounded validation and recovery. The independent-review flag may bypass independent review only; it cannot bypass backend validation, minimum word counting, required MWSA/relevance decisions, scoped repair or classification safeguards.

---

## 12. Suggested architecture and domain artifacts

These are conceptual responsibilities, not claims about existing repository classes or finalized database schemas.

| Component / artifact | Responsibility |
|---|---|
| WritingDiagnosticOrchestrator | Coordinates the V3 attempt and stage lifecycle |
| TaskSetGenerator | Generates all three tasks together |
| TaskSetValidator | Enforces structural and configuration invariants |
| TaskSetReviewer | Reviews realism, privacy, clarity, diversity and progression |
| SubmissionProcessor | Preserves text, verifies LLM-identified English spans and performs deterministic English word count |
| LanguageSpanAssessor | LLM identifies predominantly-English, mixed-language or predominantly-non-English status and exact English spans |
| MeaningfulWritingSufficiencyAssessor | LLM judgment of genuine writing vs padding on eligible English text |
| TaskRelevanceAssessor | LLM judgment of on-topic relevance |
| WritingEvaluator | Per-task six-dimensional assessment and task fulfillment |
| IndependentReviewService | Optional independent review, controlled by environment flag |
| AdjudicationService | Resolves material disagreements when review is enabled/required |
| EvidenceValidator | Verifies quotation/span traceability |
| CrossTaskAggregator | Selects the highest eligible holistic task score while preserving each complete task profile; does not merge dimension values across tasks |
| ClassificationEngine | Applies task ceilings, highest-task upper bound and dimension rules |
| ReportGenerator | Produces feedback without changing backend classification |
| SharedLLMStageExecutor | Shared provider invocation, validation, repair and stage contracts |
| RecoveryManager | Bounded retries, scoped repair and escalation |
| CheckpointRepository | Persists accepted stages and resumable state |
| AttemptLogger | Human-readable trace of calls, errors, repairs and elapsed time |

Suggested domain artifacts:

- `WritingAttempt`: attempt identity, lifecycle and versions.
- `TaskSet` / `WritingTask`: frozen coordinated tasks and metadata.
- `WritingSubmission`: immutable original text, language status, verified English spans, deterministic English word count and submission validity.
- `MWSAAssessment`: meaningful-writing sufficiency decision and evidence.
- `TaskRelevanceAssessment`: relevance judgment and evidence.
- `DimensionAssessment`: per-task dimension judgment (`A1`–`C2` or `NOT_OBSERVED`), evidence and observation rationale.
- `EvidenceSpan`: exact quotation/source location.
- `Review` / `Adjudication`: independent judgment and resolution.
- `TaskResult`: per-task score, dimension profile, fulfillment and ceiling.
- `AggregateProfile`: selected overall task score, source task/profile, eligibility checks and qualitative cross-task observations; no synthetic dimension averages/maxima.
- `Classification`: eligibility, rule outcomes, highest-task bound and authoritative level.
- `DiagnosticReport`: learner-facing feedback and priorities.
- `StageCheckpoint` / `AttemptLog`: recovery state and traceability.

---

## 13. Logging, observability and privacy

Record every LLM call, including rejected responses and repair attempts. Suggested fields:

- local timestamp with timezone;
- attempt ID, stage ID and stage version;
- provider and model;
- request/prompt version and relevant input identity;
- raw response or securely retained response reference;
- schema/validation errors and semantic review outcomes;
- exact repair instruction and repaired output;
- independent-review flag state and `SKIPPED_BY_CONFIGURATION` events;
- retry count, elapsed time and final stage outcome.

Preserve generated tasks and original learner submissions under appropriate access controls. Redact credentials and secrets. Define retention and access policies for learner writing. Logging must not alter classification.

---

## 14. Verification, calibration and test requirements

Before production use, create a human-rated English writing set spanning A1–C2 and diverse task types. Compare model dimension judgments and overall classifications with trained human ratings. Examine adjacent-level disagreements, task effects, systematic bias, inter-rater agreement and classification stability.

Required test families include:

- all task-generation structure, privacy and progression requirements;
- minimum word-count boundaries and tokenizer behavior;
- responses longer than suggested ranges, ensuring the complete text is evaluated;
- meaningful long responses and padded/repetitive responses;
- beginner writing with simple vocabulary and natural topic-word repetition;
- off-topic, partially fulfilled and relevant responses;
- each incomplete-task combination;
- task ceilings and C1/C2 all-three-valid requirement;
- highest-task-score upper-bound cases;
- six-dimension threshold boundaries;
- weak Task 3 with otherwise supported B2;
- evidence quotation mismatch and hallucinated evidence;
- independent review enabled and disabled;
- backend rejection with independent review disabled, confirming targeted repair still runs;
- retry exhaustion, repeated identical failure and checkpoint resumption;
- report generation that must not alter the backend result.

Calibrate minimum word counts, CEFR descriptors, cross-task aggregation, orthographic readability safeguards and classification rules against expert-rated samples. These are verification requirements, not an instruction to run live tests now.

---

## 15. Reference frameworks

The following public frameworks informed the design principles discussed. The exact Writing V3 formulas and policies are project-specific; none of these frameworks supplies the project's three-task aggregation formula or three-of-four rule.

- Council of Europe, *CEFR Companion Volume* (2020): https://www.coe.int/en/web/common-european-framework-reference-languages — multidimensional proficiency descriptors and written production scales.
- IELTS scoring: https://ielts.org/take-a-test/how-ielts-is-scored — analytic writing criteria and task weighting.
- Cambridge English Qualifications: https://www.cambridgeenglish.org/exams-and-tests/qualifications/ — content, communicative achievement, organisation and language assessment scales.
- ETS TOEFL Writing: https://www.ets.org/toefl/test-takers/ibt/about/content/writing.html — development, organization and language-use assessment concepts.

These references were discussed in prior design work. A fresh live web search was not completed in preparing this consolidated document; verify current official rubrics and versions before treating any source-specific detail as current.

---

## 16. Decision register

### 16.1 Agreed policies

| Policy | Status |
|---|---|
| English-only Writing V3 for standalone and combined assessments | Agreed |
| Exactly three tasks generated simultaneously and presented together | Agreed |
| No separate Task 0; Task 1 is the foundational A1–A2 writing assessment | Agreed |
| Task difficulty progresses Task 1 → Task 2 → Task 3 | Agreed |
| Task ceilings A2 / B2 / C2 | Agreed |
| Task 1 can identify A1 through simple, meaningful written communication; errors/simple language do not automatically invalidate it | Agreed |
| Any valid Task 2 or Task 3 can establish up to B2 when Task 1 is missing/invalid | Agreed |
| Task 1 alone can establish up to A2 | Agreed |
| C1/C2 requires all three valid, relevant tasks and direct Task 3 advanced evidence | Agreed |
| Preserve higher-level evidence in easier tasks; enforce ceilings | Agreed |
| Weak Task 3 must not automatically downgrade supported B2 | Agreed |
| Strict minimum English word count; below minimum is empty for scoring | Agreed |
| No maximum assessment word count; evaluate through the end | Agreed |
| LLM judges mechanical padding / meaningful writing sufficiency; backend does not use deterministic repetition heuristics | Agreed direction |
| MWSA insufficiency invalidates only the affected task; preserve other tasks | Agreed |
| Off-topic response is rejected entirely for that task and not linguistically evaluated | Agreed |
| Predominantly non-English response is rejected for that task | Agreed |
| Mixed-language response may be assessed using verified English spans if they independently meet minimum and sufficiency/relevance requirements | Agreed |
| Non-English portions are not translated or counted as learner-produced English | Agreed |
| No fixed percentage threshold for predominantly-English vs mixed-language classification | Agreed |
| Six common assessment dimensions | Agreed |
| Four core dimensions: grammar, vocabulary, coherence/cohesion, style/register | Agreed |
| At least three core dimensions must be observed for a task-level classification | Agreed |
| At least three observed core dimensions must reach target; no observed core dimension more than one CEFR band below target | Agreed |
| `NOT_OBSERVED` is separate from CEFR levels and is neither a pass nor a low score | Agreed |
| With exactly three observed core dimensions, all three must reach target | Agreed |
| C1/C2 requires direct expressive-flexibility evidence at target in Task 3; Not Observed does not satisfy it | Agreed |
| Orthography is supporting; only serious, evidenced readability impairment can constrain classification | Agreed |
| Overall score cannot exceed the highest eligible task-level score | Agreed |
| Median and arithmetic-mean cross-task aggregation rejected | Agreed |
| Preserve per-task six-dimensional profiles; do not take component-wise maxima across tasks | Agreed |
| Classify each task from its own intact profile and task ceiling | Agreed |
| Overall score is the highest eligible holistic task-level score, subject to incomplete-task eligibility | Agreed |
| Topics must not require personal-life disclosure | Agreed |
| Independent LLM review can be bypassed by environment flag | Agreed direction; exact stage scope documented as global proposal |
| Backend validation and targeted refinements continue when independent review is disabled | Agreed |
| `PROVISIONAL` removed; use Confirmed, Insufficient or Evaluation Failed as appropriate | Agreed |
| Technical/evaluation failures must not be treated as learner insufficiency | Agreed |
| Submission validity and dimension assessment coverage are separate concepts | Agreed |

### 16.2 Offline settings and contract proposals

| Policy | Current proposal |
|---|---|
| Minimum word counts | Task 1: 50; Task 2: 240; Task 3: 500 English words |
| Suggested ranges | 50–100; 240–420; 500–800 respectively; guidance only, not maximums |
| Independent-review flag default | `true` |
| Independent-review flag scope | Task-set admission, language, MWSA, relevance, linguistic evaluation and narrative reports. Primary judgments, validation and targeted repairs stay active. |
| Retry limits | Two attempts per category, eight dispatches per stage and 80 per attempt |
| Provider outages | Defer on the configured provider/model route |
| Exact MWSA JSON schema and evidence fields | Schema example in Section 3.3.2 |
| Exact language-span output schema | Must return language status, exact source spans, rationale and confidence/evidence; backend verifies spans and counts words |

### 16.3 Production calibration

Calibrate task design, word thresholds, the six-dimensional rubric, language judgments, MWSA boundaries, the orthographic safeguard, and classification outcomes using human-rated samples. For inputs exceeding the configured provider context, preserve the original and record a technical failure. A future chunking strategy requires validation of whole-text coherence and cross-chunk evidence.

## 17. Implementation boundary

The offline build runs in development and test environments only. Keep the production release gated until the readability safeguard and the assessment criteria are calibrated. The offline implementation and its tests use synthetic fixtures and do not require live LLM calls.

## 18. Approved operational decisions

- Start the three task evaluations concurrently after saving the original responses. Give each task a separate API session and task-specific context. A completed session signals its durable outcome and releases its resources. Overall classification and reporting begin once all three jobs have settled. A deferred job keeps the barrier open. A required stage failure records a technical result after all sessions have settled and retains sibling outcomes for controlled recovery.
- Count English with a versioned tokenizer. Count contractions, hyphenated words and decimals as single tokens. The offline thresholds are 50/240/500. Suggested ranges are 50–100, 240–420 and 500–800.
- Allow two retries or repairs per category. Count all dispatches against limits of eight per stage and 80 per attempt across the parallel sessions and resumed runs. Defer transient requests on their configured route.
- Use one primary provider/model pair per diagnostic and one optional reviewer pair. Writing's review flag includes narrative reports. Keep review skips, validation, repairs, dispatches, task completion signals and the final classification in the attempt journal.
- Keep restricted raw audit payloads for 30 days from attempt closure. Keep the metadata journal with the attempt. Learner submissions, accepted evidence and reports follow the attempt's data lifecycle.
- Record evidenced readability impairment in the offline build. Production use requires a calibrated rule before those findings constrain classification.
