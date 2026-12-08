# API and implementation guide

## Session and workspace

| Method | Route | Input and output |
|---|---|---|
| GET | /health, /health/ready | Process status or live database probe. Unavailable database returns 503. |
| POST | /api/auth/register, /api/auth/login | Email and password. Registration issues a fragment-based email link. Login sets an HttpOnly cookie and returns a public account. |
| POST | /api/auth/resend, /api/auth/verify | Email to request a new link, or token to consume one. Returns a message. |
| POST | /api/auth/logout | Revokes the current digest and expires the cookie. |
| GET | /api/auth/me, /api/auth/learner | Verified account or learner role check. |
| GET, POST | /api/profiles | List workspace or create and select a profile. Creation takes learning_language, support_language and optional preferences. |
| GET, PATCH | /api/profiles/{profile} | Read an owned profile or replace its support_language. |
| PUT | /api/profiles/{profile}/preferences | Replace purpose, interests, daily_minutes, target_skills and correction together. |
| PATCH | /api/me/active-profile, /api/me/settings | Send profile_id or interface_language respectively. Returns workspace selection and locale. |
| GET, POST | /api/profiles/{profile}/attempts | List newest first, or start with skill and a client-generated UUID request_id. Same key replays the original attempt. A separate open attempt for that skill returns 409. |
| GET | /api/attempts/{attempt} | Restore a snapshot including current task, submitted answers, accepted feedback, operation provenance and completion state. |
| POST | /api/attempts/{attempt}/items/{item}/response | Send answer as a string. Reading uses a zero-based choice index. Writing accepts 1–6000 characters and preserves the original. |
| POST | /api/attempts/{attempt}/process | Send operation (generate or evaluate) and expected ordinal (1–5). Returns a current snapshot after one operation. Stale requests read back current state. |

Open the running server's `/docs` or `/openapi.json` for request fields, enums and typed public models. Unsafe requests require the configured Origin and JSON (logout also accepts an empty body). Registration returns 201, profile creation returns 201, diagnostic commands return 200. Validation errors return 422, invalid credentials or expired sessions 401, unverified login or forbidden origins 403, foreign IDs 404 and conflicting writes 409. Auth throttling and the diagnostic retry limit return 429. SMTP or database failure returns 503. A failed provider operation returns the persisted generation_failed or evaluation_failed state and a safe code, so a client can recover the same attempt.

## Execution

The server component for /dashboard forwards the session cookie to the profile endpoint. The client workspace restores locale and selection, mounts a new diagnostic component for each profile and retrieves its saved attempts. Each mutation carries the cookie. The owner comes only from the verified session. The response whitelist excludes the key and anchor of pending reading items.

The pool supports eight concurrent connections, checks liveness on checkout, waits four seconds for a connection and applies a ten-second statement timeout. Single statements use autocommit. The service locks an attempt before deciding whether a command is valid. A writing answer commits before any provider request. Processing releases its claim connection, calls the provider, then obtains a new transaction to check the lease and finish the operation. Competing requests see the running ticket. After 90 seconds another request can retire an abandoned ticket; late responses cannot overwrite a newer decision. A network interruption can incur a second provider charge on recovery. Database effects remain idempotent.

Fresh migrations create 13 application and infrastructure tables. A skill result lives on its attempt and refers to a final evaluation from that same attempt. Each evaluation links to an immutable response and an item belonging to that attempt. Criteria, descriptors, variable feedback and optional usage use JSONB. Participants, responses, ordering, state, ownership and result references are relational. The rubric, task, original response and accepted evaluation are immutable. Failed calls retain audit rows separately. A database trigger validates the state machine, snapshots and five-evaluation completion condition.

## Evidence and adaptation

Each skill starts at B1 and ends after five evaluated items. One success raises the next item by one band. A below-band decision lowers the next by one. Insufficient evidence repeats the band with another task. Difficulty is clamped at A1 and C2. Reading compares the chosen index with the stored key. A reading judgment records the criterion, selected text and a passage anchor. Writing grades the submitted response against seven criteria. Every finding needs an exact nonempty excerpt. Any insufficient criterion makes the task insufficient; otherwise any below criterion makes it below. The evaluator supplies explanations in the support language.

The highest provisional band requires two distinct successes at or above it. The lowest observed failure caps the estimate one band below that failure. With fewer than two successes or a failure at A1, the result is insufficient evidence. Example: passes at B1 and B2 followed by a failure at C1 give B1 until a second B2-or-higher success. This conservative policy handles conflicting evidence and never turns a percentage into a band. Five selected items have limited coverage. The difficulty, rubric and policy need calibration with representative learners. Reading estimates are especially sensitive to lucky guesses. Listening and speaking display as unassessed. A result cannot advance a course.

## Provider

The adapter uses the editable system prompt in provider.py and an explicitly configured structured-output OpenAI model. It sends the skill, languages, band, task ordinal, relevant descriptor and criteria. Generation includes past prompts/passages to discourage repetition. Writing evaluation sends just the stored task and exact answer as untrusted user data alongside the rubric. It sends no account identifiers, email, cookies or profile preferences. Output undergoes Pydantic validation, context checks, language/script checks and exact-evidence matching. Language identification is heuristic. Structural checks cannot verify subtle semantic errors, ambiguity or whether a quotation supports the explanation.

Provider requests have bounded time, 2,600 completion tokens and a 96,000-byte response ceiling. There are no hidden automatic retries. A learner may reprocess the same operation up to three times per five-minute window, counting the original call. A configured model identifier is saved before the call; success stores the provider-returned model and numeric token/cost fields when supplied. PostgreSQL start and finish times support latency measurement. The adapter records neither raw provider errors nor prompts in logs. The test provider uses labelled synthetic material and a simple length rule for writing. The UI shows its provenance explicitly.

The rubric descriptors are original operational summaries informed by the Council of Europe framework. They are experimental product measures. Sources and implementation references: [CEFR descriptor framework](https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-descriptors), [structured output API](https://developers.openai.com/api/docs/guides/structured-outputs).
