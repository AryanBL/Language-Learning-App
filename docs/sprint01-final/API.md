# Sprint 01 REST API

FastAPI serves the full machine-readable [OpenAPI snapshot](OpenAPI.json) and live Swagger UI at `/docs`. Routes below use JSON unless identified as audio. Path parameters are UUIDs. All mutation requests carry the configured exact `Origin` and `Content-Type: application/json`, except logout which accepts an empty body without JSON. Send the session cookie on protected calls. Developer examples use synthetic data.

| Method and route | Inputs | Successful response |
|---|---|---|
| GET `/health` | None | `{"status":"ok"}` |
| GET `/health/ready` | None | `{"status":"ready"}` after pool query |
| POST `/api/auth/register` | Email and password 12–128 characters | 201 message after the SMTP submission succeeds |
| POST `/api/auth/resend` | `{"email":"learner@example.org"}` | Generic message |
| POST `/api/auth/verify` | `{"token":"<token from email fragment>"}` | Verified message |
| POST `/api/auth/login` | Email and password | Account UUID, email, role, verification time and session cookie |
| POST `/api/auth/logout` | Session cookie if present | Signed-out message, expired cookie |
| GET `/api/auth/me` | Verified session | Session’s account |
| GET `/api/auth/learner` | Verified learner session | Learner access message |
| GET `/api/profiles` | Learner session | Owned profiles, interface locale and active profile ID |
| POST `/api/profiles` | Learning language, support language, optional Preferences | 201 profile with persisted preferences |
| GET `/api/profiles/{profile_id}` | Owned active profile | Profile |
| PATCH `/api/profiles/{profile_id}` | `{"support_language":"en"}` or `fr` | Updated profile |
| PUT `/api/profiles/{profile_id}/preferences` | Purpose, interests, daily minutes, target skills, correction | Saved Preferences |
| PATCH `/api/me/active-profile` | `{"profile_id":"<uuid>"}` | Active profile and interface locale |
| PATCH `/api/me/settings` | `{"interface_language":"fa"}` or `en` | Active profile and interface locale |
| GET `/api/profiles/{profile}/attempts` | Owned profile | Standalone skill attempt summaries |
| POST `/api/profiles/{profile}/attempts` | Skill and request UUID | Started or resumed-by-request standalone Attempt |
| GET `/api/attempts/{attempt}` | Owned attempt | Attempt, public task, history and operation state |
| POST `/api/attempts/{attempt}/process` | `{"operation":"generate","ordinal":1}` or `evaluate` | Attempt after claim, work and state projection |
| POST `/api/attempts/{attempt}/items/{item}/response` | `{"answer":"0"}` or original text | Attempt with saved response or accepted evaluation |
| POST `/api/attempts/{attempt}/items/{item}/audio` | `{"request_id":"<fresh uuid>"}` | Private `audio/wav` for one authorized play |
| POST `/api/attempts/{attempt}/items/{item}/audio-error` | Same grant UUID | Attempt moved to recoverable state |
| GET `/api/profiles/{profile}/diagnostics` | Owned profile | Diagnostic history with dated status and overall placement |
| POST `/api/profiles/{profile}/diagnostics` | `{"request_id":"<fresh uuid>"}` | DiagnosticDetail containing three owned child attempts |
| GET `/api/diagnostics/{diagnostic}` | Owned diagnostic | Group, status, result and report revisions |
| POST `/api/diagnostics/{diagnostic}/archive` | `{}` | Read-only diagnostic with retained saved state |
| GET `/api/profiles/{profile}/roadmaps` | Owned profile | RoadmapWorkspace with versions and saved practice |
| POST `/api/profiles/{profile}/roadmaps` | `{}` | Current or suggested roadmap workspace |
| POST `/api/profiles/{profile}/roadmaps/{roadmap}/accept` | `{}` | Workspace with accepted version active |
| POST `/api/profiles/{profile}/roadmaps/{roadmap}/practice` | `{"skill":"reading"}` | Active plan’s UTC daily PracticeDetail |
| GET `/api/practice/{activity}` | Owned activity | PracticeDetail with safe task, original answer and feedback when available |
| POST `/api/practice/{activity}/process` | `{}` | Prepared or evaluated PracticeDetail |
| POST `/api/practice/{activity}/response` | Choice index as text or original written answer | PracticeDetail after response |
| GET `/api/practice/{activity}/audio` | Owned activity with audio | Private `audio/wav` |

```json
{"learning_language":"fr","support_language":"en",
 "preferences":{"purpose":"travel","interests":["culture"],"daily_minutes":20,
                "target_skills":["listening"],"correction":"selective"}}
```

A new profile returns `id`, its two language codes, creation time and the saved preferences. A learner with an incomplete grouped diagnostic can receive `state: "generating"` with an evaluated-history row whose `verdict` is null and `feedback` is empty. The history count and the learner’s stored answer are still available. Completed reports include an overall band or null, each assessed skill’s status and evidence summaries, `speaking: "unassessed"`, and the policy and rubric versions. Protected listening scripts remain server-side even after scored review.

Errors use a `detail` string. Status 400 covers unusable verification links. Status 401 means missing or expired authentication or invalid credentials. Status 403 covers learner-role, email-verification and origin checks. Status 404 typically hides missing or foreign resources. Status 409 covers state conflicts, duplicates that do not match persisted input, and exhausted audio grants. Status 415 rejects the wrong mutation media type. Status 422 is a sanitized validation error. Status 429 covers retry or auth throttles. Status 503 covers transient database, mail and media dependencies. Scored process endpoints can return 200 with a failure state and an operation error code so retained work can be retried.
