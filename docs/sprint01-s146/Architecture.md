# Listening, placement and personalized learning

## REST API

The account and profile APIs remain in the [foundation guide](../sprint01/Architecture.md). Open the API’s `/docs` or `/openapi.json` for current response models. Unsafe requests require the configured Origin and JSON. Requests use a verified learner’s HttpOnly session cookie. Requests for another learner’s profile, diagnostic, attempt or recording return 404.

| Method | Route | Request and result |
|---|---|---|
| GET / POST | `/api/profiles/{profile}/diagnostics` | List dated snapshots. POST with `request_id` starts a reading, writing and listening group. An identical ID reopens the original. Another active group returns 409. |
| GET | `/api/diagnostics/{diagnostic}` | Child skill states, current evidence summary, versioned placement and stored revisions. Pending placement is computed from saved evidence without writing a report. |
| POST | `/api/diagnostics/{diagnostic}/archive` | Empty JSON. Archive an incomplete group and retain its answers and evidence. |
| GET / POST | `/api/profiles/{profile}/attempts` | Existing independent skill attempts. POST accepts `skill` and `request_id`. These attempts retain their own history and have no combined result. |
| GET | `/api/attempts/{attempt}` | Restore current task, scored evidence and safe operation metadata. |
| POST | `/api/attempts/{attempt}/process` | `operation` is generate or evaluate. Send the expected ordinal. The same endpoint resumes generation, resumes writing evaluation or repairs unavailable audio. |
| POST | `/api/attempts/{attempt}/items/{item}/response` | `answer` is a zero-based choice index as a string, or the original writing. A different answer after acceptance returns 409. |
| POST | `/api/attempts/{attempt}/items/{item}/audio` | JSON `request_id` grants one playback and returns private WAV. Repeat keys or spent quota return 409. Unavailable audio returns 503 and changes the attempt to a recoverable failure. |
| POST | `/api/attempts/{attempt}/items/{item}/audio-error` | Send the failed grant’s `request_id`. The current recording is marked failed and can be prepared again. |
| GET / POST | `/api/profiles/{profile}/roadmaps` | Return versions and up to 40 recent activities. POST with empty JSON generates a first plan or suggests a revision. |
| POST | `/api/profiles/{profile}/roadmaps/{roadmap}/accept` | Empty JSON accepts a current suggestion atomically. Claims based on superseded evidence, preferences or an obsolete active plan return 409. |
| POST | `/api/profiles/{profile}/roadmaps/{roadmap}/practice` | `skill` opens or restores today’s activity for an active version. |
| GET | `/api/practice/{activity}` | Restore the owned activity, public task, original response and accepted feedback. |
| POST | `/api/practice/{activity}/process` | Empty JSON prepares the task or evaluates saved writing. |
| POST | `/api/practice/{activity}/response` | Submit `answer`. An objective activity scores immediately. A writing activity moves to evaluation with its answer saved. |
| GET | `/api/practice/{activity}/audio` | Return the owned practice WAV without counting replays. Listening practice can show its transcript after feedback. |

Invalid fields return 422 and omit submitted values. An expired session returns 401. Invalid browser Origin returns 403. Retrying a processing scope more than three times within five minutes returns 429. Provider failures expose safe status codes. Query inputs use Psycopg parameters.

## Diagnostic and placement policy

- Each skill starts at B1 and has five evaluated tasks. A demonstrated result moves up one band, a below-band result moves down one and insufficient evidence repeats the band. The range is A1–C2. A technical failure pauses processing without counting a task.
- A skill needs two distinct successful tasks at or above the estimate. The lowest failed band caps the estimate one step below it. A failure at A1 can produce a below-A1 evidence status with a null level. Multiple failed or missing tasks cannot supply positive evidence.
- `weakest-demonstrated-band-1` withholds overall placement until reading, writing and listening each have a supported band. A skill has conflicting evidence when a successful task’s band is at or above a failed task’s band. This conflict also withholds overall placement. Example `B2 / B1 / A2 → A2`, and `B2 / insufficient / A2 → withheld`. Evidence diversity is reported. The policy does not infer a statistical confidence value.
- The report carries skill attempts, rubric versions, sampled criterion and band references, status, priorities, and limitations. Opening a step reveals criterion-level feedback from the underlying attempt. Reports are immutable. The schema provides versioned revisions and justifications. No learner-facing endpoint rescores accepted decisions. Retrying an unsuccessful evaluation preserves the original response and the failed call record.
- Completed, conflicting and insufficient-evidence results remain in history. An interrupted group can be resumed or explicitly archived before a fresh diagnostic. Speaking is unassessed. Placement and practice are independent of course completion, active course level, and examination eligibility.

## Listening and media

The listening rubric `cefr-listening-2` includes gist, explicit detail, inference, vocabulary, and instructions. The approved text provider generates private scripts, one question and four choices. Pydantic verifies the shape and the exact anchor. A separate live-provider review receives the script and choices without the proposed key or anchor. The reviewer must independently agree on the key and cite the script. The speech adapter requests a single verbatim audio response over OpenAI Realtime, validates the normalized returned transcript and accepts mono PCM16 WAV files of 2–120 seconds and at most 6 MiB. The fixture uses eSpeak NG with English and French voices.

`AUDIO_DIRECTORY` holds private files named for UUIDs. The API process owns files created with mode 0600 on Linux. Compose uses a named volume with no static file mount. PostgreSQL retains diagnostic recording revision, provider, voice, duration, byte count and SHA-256. Scoped WAV delivery checks the row, the file and digest. An initial play and one replay are allowed per valid recording. Pause and resume use the buffered bytes in the open browser tab. Refresh retains the number of grants spent. Possession of already delivered audio means application limits govern server grants and the supplied player. The browser reports decoding errors; a storage or decoding failure can permit up to two replacements of a recording on the same unscored task. Playback failures and replacements retain their audit records. A successful answer closes audio access to that diagnostic item. Scripts, keys and listening anchors stay server-side throughout the scored flow.

Normal transaction rollback removes unreferenced files created by the current process. A process crash can strand a UUID file. The development volume retains files and superseded revisions for investigation. There is no automated retention job. Operators should reconcile files against `listening_recordings.id` and `practice_attempts.recording_id` in a quiescent environment before targeted removal, and include the volume in backup and restore checks.

## Roadmap and practice

The planner reads the latest completed report with supported evidence, selected language profile, current roadmap, current preferences, and the most recent 12 completed activities aggregated by skill. It ranks unsupported and weaker skills first, then target skills and fewer recent activities. It allocates a suggested session between 5 and 45 minutes from the stated budget, with more time for higher priorities. It stores the evidence item IDs internally and sends only bounded pedagogical data to the text provider. AI writes milestone copy in the support language. Backend values control scope, evidence, placement, durations, ordering, and speaking status. New suggestions are generated on request and include changes relative to the accepted version. The first roadmap activates on generation. Later versions require acceptance. Practice lives under the version that planned it.

Each UTC day has at most one practice activity for a skill on a roadmap version. Reading, writing and listening reuse the diagnostic task contracts and prompts with the milestone theme, purpose, skill and band. Objective feedback pairs the stored answer and clue with a localized explanation. Writing feedback uses the rubric and exact original response. Open activities remain recoverable after their roadmap is retired. The selected practice response, provider outcome and completion are persisted. No practice completion changes assessed or formal progression data.

## Provider, privacy and limits

The existing text adapter uses Chat Completions structured outputs and validates Pydantic models locally. Text requests use up to 2,600 completion tokens, a 96,000-byte response limit and a 35-second wall-clock budget. Realtime has a 42-second receive deadline and bounded output bytes. A 135-second database lease covers listening generation, review and synthesis. No SQL transaction remains open during external calls. Expired work can be retried and a superseded lease cannot persist a result. A process crash or transport interruption can repeat work at the provider.

Prompt versions and model identifiers are persisted. Begin/end times capture whole operation latency. Available token usage is filtered before storage, with nested reviewed and speech metadata on accepted calls. Credentials, account identifiers, session tokens, raw errors and unrelated private data never enter task or plan prompts. Learner answers sent to the writing grader are scoped to that activity and treated as data. Roadmap input excludes raw answers, protected transcripts, email and evidence IDs. Same-language English and French profiles work. Persian affects only interface labels and direction. The fixture and rubric still require live and pedagogical verification.

[Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) · [Realtime audio events](https://developers.openai.com/api/docs/guides/realtime-conversations)
