# Provider prompts, validation and examples

All examples below are synthetic field excerpts. OpenAI calls receive operation-specific full schemas. The model and voice are operator configuration, and the fixture provider identifies its results as test data.

| Operation | Exact template location | Context and stored outcome |
|---|---|---|
| Reading, writing and listening task generation | `assessment/provider.py`, `SYSTEM`, `diagnostic-2` | `assessment.service.process` calls `provider.request` with skill, band, language, rubric and recent material. The input for practice additionally carries a bounded theme and purpose under `learning.practice.process`. The output is stored after envelope, language and task checks. Private keys and scored listening scripts remain server-side. |
| Writing evaluation | `assessment/provider.py`, `SYSTEM`, `diagnostic-2` | An accepted response is already committed. The rubric, task and original answer go to the evaluator with the support language. Findings, excerpt validity and consistent verdicts are checked. Insufficient short responses can be evaluated locally. |
| Independent listening review | `assessment/provider.py`, `LISTENING_REVIEW`, `listening-review-1` | The candidate’s script, question and choices are reviewed independently with the rubric context. Agreeing index and an exact anchor are required. Successful metadata is nested under the generating operation. |
| Audio speech | `assessment/audio.py`, `realtime` instructions, `verbatim-speech-1` | Sends the approved script and language as inert input. The voice and model come from server settings. The adapter verifies the transcript, PCM format, bytes and duration, stores a UUID-based private WAV and logs its provenance in the operation metadata. |
| Roadmap copy | `learning/roadmaps.py`, `SYSTEM`, `roadmap-1` | Sends bounded preferences, supported summaries, selected priorities, planned minutes, prior priorities and recent practice counts. It excludes raw answers and evidence identifiers. Accepted copy is joined to evidence and duration assigned by server policy. Unavailable or stale operations preserve the current plan. |

## Synthetic input and output excerpts

```text
Reading generation
in  {skill: reading, language: en, band: A2, rubric_version: cefr-1}
out {criterion: detail, prompt: "Where does Nina buy bread?",
     choices: ["The market", "The station", "The library", "The park"],
     answer_index: 0, anchor: "at the market"}

Writing task generation
in  {skill: writing, language: fr, band: A2, rubric_version: cefr-1}
out {prompt: "Écrivez un message pour prévenir votre amie de votre retard."}

Writing evaluation
in  {skill: writing, band: A2, support_language: en,
     answer: "Je suis en retard. J’arriverai à quinze heures."}
out {findings: [{criterion: task, verdict: meets,
                 excerpt: "J’arriverai à quinze heures.",
                 explanation: "The message gives a revised arrival time."}]}

Listening task generation and review
in  {skill: listening, language: en, band: A2,
     rubric_version: cefr-listening-2}
out {criterion: detail, prompt: "Which platform should passengers use?",
     passage: "The evening service to Bristol will leave from platform four.
               Passengers should arrive a few minutes before departure.",
     choices: ["Platform four", "Platform one", "Platform two", "Platform five"],
     answer_index: 0, anchor: "platform four"}
review in  {passage: <validated script>, prompt: <question>, choices: <choices>}
review out {valid: true, answer_index: 0, anchor: "platform four"}

Speech synthesis
in  {language: en, script: <validated private script>, voice: <approved voice>}
out {output_audio.delta: "<base64 PCM>", output_audio_transcript.done: "<matching text>"}

Roadmap copy
in  {support_language: en, purpose: travel, placement: A2,
     daily_minutes: 20, priorities: [listening, writing, reading]}
out {summary: "Start with short travel announcements and practical messages.",
     milestones: [{skill: listening, title: "Follow short travel announcements",
                   reason: "Listening is the first study priority in this plan.",
                   objective: "Identify the time and platform in a station notice.",
                   activity: "Listen to a short departure announcement.",
                   completion: "Choose the stated departure time and platform."}, ...]}
```

Successful text usage records only an allowlist of numeric prompt, completion and total tokens and optional provider cost. Audio allows parsed usage fields, plus duration, voice and latency. Errors are stored as safe codes and may lack provider usage fields. Leases and retry windows protect database state from duplicate work. Fixture execution incurred no live provider cost. Approved live billing and latency require real samples.
