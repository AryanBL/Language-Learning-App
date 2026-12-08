> Historical document. The December diagnostic-first backlog and current project README supersede this material.

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Language Learning Product 

Product use cases with examples | 13 November 2026 

#### **Project introduction** 

A web-based language-learning product combining an adaptive AI tutor, continuous personalized practice, realistic live speaking, and optional human-led classes. The goal is sustained improvement in reading, writing, listening, and speaking through CEFR-aligned learning. 

#### **Languages and learning modes** 

Italian, German, English, Persian, and French are available as both support and learning languages; the two selections may be identical. Learners follow an active course or review completed material. The AI keeps suggesting relevant activities while the learner uses the app, including after C2 completion in review mode. 

#### **Who controls progression?** 

The AI tutor is the only evaluator used for app-wide course readiness and progression. Learners control their study pace, when to take an eligible final exam, and whether to advance after passing. Human tutors provide optional class guidance; their evaluations cannot alter app-wide progression. 

### **Use-case groups** 

01 Account and learning setup 02 Diagnostic assessment and roadmap 03 Level completion and progression 04 Continuous adaptive coaching 05 Vocabulary and exercise practice 06 Speaking and writing practice 07 Class participation 08 Human tutor workflows 09 Progress, notifications, and service support Key terms Technology stack 

UC 01-08 / pp. 4-5 UC 09-16 / pp. 6-7 UC 17-24 / pp. 8-9 UC 25-32 / pp. 10-11 UC 33-40, 73 / pp. 12-13 UC 41-48 / pp. 14-15 UC 49-56 / pp. 16-17 UC 57-64 / pp. 18-19 UC 65-72 / pp. 20-21 

p. 3 pp. 22-23 

Introduction & navigation 

**01 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Progression & trust rules 

These rules apply across the complete use-case catalog. 

#### **Separate the learning records** 

Keep diagnostic proficiency estimates, active course level, AI-validated completed levels, and class-specific labels separate. A course is completed only through the app’s AI-evaluated final-exam process. 

#### **Readiness plus learner choice** 

The AI examines evidence across all four skills against explicit level-specific criteria. The learner chooses when to attempt an eligible final. Neither elapsed time, XP, class completion, nor a tutor’s opinion can replace readiness evidence. 

#### **Fresh exams with comparable standards** 

Every final and retake must be newly generated and checked against that learner’s prior exams for exact or substantive near-duplicates. Rewording the same item is insufficient. Repeated skill targets are allowed; checked questions and tasks must be fresh. If novelty or quality checks fail, regenerate before delivery. 

#### **Passing, reviewing, and C2 completion** 

Apply defined overall and per-skill passing criteria; exact thresholds require later rubric design and calibration. Passing A1-C1 unlocks a choice to advance or review and advance later. Passing C2 leaves only review mode for that language, with demanding new practice and ongoing diagnostics. 

#### **Diagnostics remain available anytime** 

Diagnostics may update skill estimates and recommendations. Working design assumption: initial assessment establishes placement, but later diagnostics do not silently promote, demote, or award completed levels. A lower estimate can lead to remedial review without erasing achievement history. 

#### **Human judgments stay inside classes** 

The app does not verify tutors’ teaching competence or certify their classes. Class labels, grades, and human evaluations apply only to that class and cannot change app-wide progression. Human-authored or edited assessment results require independent AI-controlled evidence before informing readiness. 

#### **Content provenance and trust** 

Clearly label human-created and tutor-edited content as unverified and not endorsed by the product. Learners choose whether to trust or join a class. This is a product non-endorsement policy, not a claim of legal immunity; reporting and moderation remain available. 

#### **AI validation is internal to the product** 

The AI tutor is the sole pedagogical validation authority for the app, but its results are not accredited CEFR certificates. Software enforces the evaluation rules and audit history; administrators recover technical failures without manually awarding levels. 

Progression & trust rules 

**02 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Key terms 

Terms used in the examples 

#### **Optional context and journal entry** 

Optional context is personal material a learner deliberately shares for personalization. A journal entry is a short personal note, such as “I struggled to order lunch today.” Sharing one note does not grant access to all private messages or files. See UC 06 and UC 08. 

#### **Withdraw optional context access** 

The learner revokes permission for future use of the relevant context. Revoking permission and deleting stored material are related but separate actions; the interface must explain both. See UC 08. 

#### **Rubric** 

A predefined scoring guide describing the criteria and what different performance levels mean. For writing, criteria might include grammar, vocabulary, organization, and completing the task. Criteria and score meanings must be defined before evaluation. See UC 11 and UC 22. 

#### **Supporting evidence** 

Observable parts of the learner’s response that support a judgment: a quoted sentence, a correct answer, or a relevant moment in an audio recording. For example, “She go yesterday” supports feedback about past-tense use. A generic comment such as “grammar is weak” does not identify the evidence. 

#### **Diagnostic estimate versus course completion** 

A diagnostic estimates present ability and informs placement or practice. A completed level is recorded through the app’s final-exam process. A later diagnostic does not silently award or erase a completed level. See UC 13–15 and UC 22. 

#### **Readiness versus a final-exam pass** 

Readiness means there is sufficient evidence to allow the learner to attempt the final. Passing means the submitted final meets the defined overall and per-skill criteria. Being eligible to take an exam does not mean it has already been passed. See UC 17–23. 

#### **Review mode** 

Continued practice at a completed level. A learner may review before advancing; after C2 completion, review remains available without adding a level above C2. See UC 24 and UC 32. 

#### **Class-local versus app-wide** 

A class grade or tutor-assigned label belongs to that class. App-wide progression belongs to the learner’s independent language-learning record and follows the AI-controlled assessment process. See UC 51, UC 54, and UC 64. 

#### **Content provenance and near-duplicates** 

Provenance means where content came from: AI-generated, human-authored, or tutor-edited. A near-duplicate exam task repeats substantially the same task despite superficial changes, such as changing names. See UC 20 and UC 52. 

**03 / 23** 

Key terms 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Account and learning setup 

Workflow 01 | UC 01-04 

###### **01** 

##### **Create an account / Learner / tutor** 

Register and verify an email address to establish an individual account. Learner and tutor capabilities are separated; registering as a tutor does not imply verified teaching competence. 

**Example:** After registering, a learner opens the verification email and confirms the account. Their progress can now be saved. Someone registering as a tutor gets access to class tools, but registration does not certify their teaching ability. 

**02** 

##### **Sign in and recover access / Learner / tutor** 

Sign in, sign out, reset a forgotten password, and manage active sessions. The system restores saved learning progress after authentication. 

**Example:** A learner forgets their password and resets it through email. Once signed in, they can see their saved decks and completed lessons. They also sign out of a session left open on a shared computer. 

**03** 

##### **Choose the language pair / Learner** 

Choose Italian, German, English, Persian, or French as the support language and learning language. Identical choices, such as English through English, are supported. 

**Example:** A Persian speaker chooses Persian for explanations and English for practice. Later, they switch the support language to English too, so both the exercises and explanations are in English. 

**04** 

##### **Set goals and study preferences / Learner** 

Specify interests, learning purpose, daily time budget, target skills, and correction preferences. The AI coach uses these settings when selecting and generating content. 

**Example:** A learner preparing for a trip selects travel topics, 15 minutes of daily practice, and corrections after speaking. The coach suggests a short hotel conversation and saves its corrections until the conversation ends. 

Account and learning setup 

**04 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Account and learning setup 

Workflow 01 | UC 05-08 

###### **05** 

##### **Manage language-specific profiles / Learner** 

Switch between learning languages while retaining separate diagnostic histories, course levels, roadmaps, and completion records. Completing C2 in one language does not complete another language. 

**Example:** A learner studies English at B1 and German at A1. Switching to German opens the German roadmap and practice history. Returning to English brings back the B1 course; progress in one language does not replace progress in the other. 

**06** 

##### **Share everyday learning context / Learner** 

Provide selected messages, journal entries, topics, or conversation themes for personalization. The system uses only context deliberately submitted or explicitly authorized by the learner. 

**Example:** A learner shares a short personal note: “I couldn’t explain my order at a cafe today.” The coach uses it to suggest ordering practice. This is a journal entry: a note about an experience. The app only uses the note the learner chose to share. 

**07** 

##### **Configure interface and access needs / Learner / tutor** 

Select the interface language and accessible display preferences. Support Persian right-to-left presentation, keyboard operation, readable text, and captions or transcripts where appropriate. 

**Example:** With Persian selected, the menus run right-to-left while an English passage remains left-to-right. A learner enlarges the text and moves between buttons using the keyboard. During listening practice, they can open a transcript if the activity allows it. 

**08** 

##### **Manage personal data and account / Learner / tutor** 

Review privacy permissions, withdraw optional context access, request an export, or delete the account and associated learning history according to the stated retention policy. 

**Example:** A learner previously shared personal notes for lesson suggestions. They turn off permission to use those notes, so future suggestions no longer draw on them. They can separately delete the notes, download their learning records, or request account deletion under the stated retention policy. 

Account and learning setup 

**05 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Diagnostic assessment and roadmap 

Workflow 02 | UC 09-12 

##### **Start the initial diagnostic / Learner** 

**09** Begin an AI-led assessment for the chosen learning language. Reading, writing, listening, and speaking are evaluated without requiring a human tutor or class membership. 

**Example:** On starting French, a learner takes reading, writing, listening, and speaking tasks. The AI uses the answers to estimate their starting level and recommend what to study. Joining a class is not required. 

**10** 

##### **Complete reading and listening assessment / Learner** 

Read passages and listen to audio, then answer comprehension questions. The system records performance and identifies strengths and gaps separately for the two skills. 

**Example:** A learner understands a written travel notice but misses the departure time in an audio announcement. The results show that reading is stronger and that listening practice should focus on details such as times and dates. 

**11** 

##### **Complete writing and speaking assessment / Learner** 

Produce written responses and spoken answers to diagnostic tasks. AI evaluates them against defined skill rubrics and records supporting evidence rather than relying only on an overall score. 

**Example:** In a writing task, the learner writes “She go to school yesterday.” The AI checks grammar, vocabulary, clarity, and task completion against a predefined scoring guide, called a rubric. It keeps this sentence as evidence for the grammar feedback. Speaking feedback refers to the learner’s recording in the same way. 

**12** 

##### **Resume or recover an assessment / Learner** 

Resume an interrupted diagnostic when valid saved state exists. Missing audio or incomplete sections are identified; the system does not invent scores for unassessed skills. 

**Example:** The connection drops after the reading section is saved. On returning, the learner continues from the saved answers. The speaking recording never arrived, so that section is shown as incomplete and must be completed before a speaking result can be given. 

Diagnostic assessment and roadmap 

**06 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Diagnostic assessment and roadmap 

Workflow 02 | UC 13-16 

##### **Review diagnostic findings / Learner** 

**13** View estimated CEFR proficiency, four-skill results, confidence or limitations, strengths, and weaknesses. Results are in-app estimates and are not presented as accredited qualifications. 

**Example:** The report estimates B1 overall and shows separate results for all four skills. It also explains that the speaking estimate is less certain because the recording was short. The learner can use the report to plan practice, but it is not an accredited certificate. 

**14** 

##### **Take another diagnostic at any time / Learner** 

Start a fresh diagnostic whenever desired, including during a course or in review mode. Each completed attempt is retained so changes in proficiency can be compared over time. 

**Example:** After a month of practice, a learner takes another diagnostic while continuing the same course. Both attempts remain in their history, so they can see which skills have improved. 

##### **Review reassessment recommendations / Learner** 

**15** 

Compare a new diagnostic with the current learning plan and accept a suggested study adjustment. A diagnostic does not automatically mark a course passed or erase completed levels. 

**Example:** The new diagnostic shows stronger listening but continued difficulty with writing. The learner accepts a plan with more writing practice. Their previously completed levels remain recorded, and the new diagnostic does not count as passing the current course. 

**16** 

##### **Receive and revisit the roadmap / Learner** 

Receive a personalized plan with reading, writing, listening, and speaking milestones. The AI revises priorities using assessments, verified practice evidence, preferences, and the learner’s chosen study mode. 

**Example:** The roadmap includes reading for the main idea, writing connected paragraphs, listening for details, and keeping a conversation going. When the learner repeatedly misses details in audio, the coach gives listening more attention while keeping the other skill goals. 

Diagnostic assessment and roadmap 

**07 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Level completion and progression 

Workflow 03 | UC 17-20 



<!-- Start of picture text -->
17<br><!-- End of picture text -->

##### **View level goals and readiness / Learner** 

Inspect the current course’s four-skill objectives and the AI tutor’s readiness assessment. Remaining weaknesses are explained; time spent, streaks, or XP alone cannot establish readiness. 

**Example:** A learner has practiced every day but still struggles to keep a spoken conversation going. The readiness screen explains this gap and recommends more speaking practice. The daily streak alone is not enough to qualify for the final. 

**18** 

##### **Request readiness reassessment / Learner** 

Ask the AI tutor to reconsider readiness for the final exam. The tutor checks current evidence and may provide targeted assessment tasks where evidence is missing or inconsistent. 

**Example:** After more speaking practice, the learner asks for another readiness check. The AI reviews recent work and gives a short follow-up task where the evidence is still unclear. It then updates the readiness result. 

**19** 

##### **Choose when to take the final / Learner** 

Once the AI readiness requirements are satisfied, choose to start the final exam or continue studying. Reaching the end of a level is individualized, not controlled by a fixed calendar. 

**Example:** The learner is ready for the B1 final but wants more practice first. They choose to continue studying and take the exam later. Another learner may reach readiness at a different time. 

**20** 

##### **Receive a fresh final exam / Learner** 

The AI generates a level-appropriate exam covering all four skills. The system checks it against the learner’s previous exams for exact and near-duplicate tasks and regenerates unsuitable content before release. 

**Example:** A previous exam asked the learner to complain about a hotel booking. A proposed retake changes only the names and dates, so it is rejected as too similar. A different task is generated that tests the same skill at the same level. 

Level completion and progression 

**08 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Level completion and progression 

Workflow 03 | UC 21-24 



<!-- Start of picture text -->
21<br><!-- End of picture text -->

##### **Complete and submit the final / Learner** 

Read the exam conditions, complete all required sections, and submit responses. If a technical interruption invalidates a section, the system explains recovery or replacement rather than awarding an unsupported result. 

**Example:** The learner finishes three sections, but the speaking upload fails. The app keeps the valid submissions and explains how to complete or replace the affected section. A final result is not issued until the required evidence is available. 

**22** 

##### **Receive a pass or remediation outcome / Learner** 

The AI tutor evaluates the final against defined overall and per-skill criteria. A pass records course completion; an unsuccessful attempt produces a targeted improvement plan and reasons. 

**Example:** One learner meets both the overall and each skill’s passing criteria and completes B1. Another meets the overall criterion but falls short in listening. That learner receives a listening improvement plan and an explanation of why the attempt did not pass. 

**23** 

##### **Review weaknesses and retake / Learner** 

Practice the gaps identified in an unsuccessful final and request another readiness check. Every eligible retake receives a newly generated exam under the same level-specific assessment standards. 

**Example:** Following an unsuccessful final, the learner works on the listening problems listed in the feedback. After passing another readiness check, they take a new final with different tasks assessed against the same level requirements. 

**24** 

##### **Choose progression or continued review / Learner** 

After passing A1 through C1, choose the next level or review the completed level and advance later. Passing C2 enables review only for that language, with continued adaptive practice and diagnostics. 

**Example:** After passing B1, the learner chooses to review before moving to B2. They can advance later. After passing C2 in English, they keep practicing in review mode; there is no C3 course. Their German progress remains separate. 

Level completion and progression 

**09 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Continuous adaptive coaching 

Workflow 04 | UC 25-28 



<!-- Start of picture text -->
25<br><!-- End of picture text -->

##### **Start a personalized daily session / Learner** 

Open a study session combining suitable lessons, exercises, and reviews. The AI selects content from the current course or review level, roadmap, preferences, and recent progress. 

**Example:** A learner opens a 15-minute session. It starts with due vocabulary cards, continues with a short listening exercise based on recent mistakes, and finishes with a conversation about an upcoming trip. 

**26** 

##### **Receive suggestions throughout app use / Learner** 

While actively using the app, receive new lesson, exercise, quiz, or challenge suggestions as useful learning opportunities arise. Suggestions continue beyond the initial daily plan without interrupting active exams. 

**Example:** After an exercise, the coach notices repeated mistakes with articles and suggests a short quiz. Later, it offers a related speaking task. Suggestions can appear throughout normal practice, but they do not interrupt a final exam. 

**27** 

##### **Request a specific learning activity / Learner** 

Ask the AI for a lesson or practice activity on a chosen topic, skill, or everyday situation. Content is adapted to the learner’s current proficiency and selected study mode. 

**Example:** The learner asks, “Can we practice explaining that my train is delayed?” The AI creates a suitable scenario and introduces useful phrases at the learner’s current level. 

**28** 

##### **Accept, replace, defer, or dismiss suggestions / Learner** 

Control which recommended activities to undertake and when. Dismissing an optional suggestion does not remove earned progress or force a change of course level. 

**Example:** The coach suggests an airport conversation, but the learner wants restaurant practice instead. They replace the activity and postpone a vocabulary challenge. Their completed work stays recorded. 

Continuous adaptive coaching 

**10 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Continuous adaptive coaching 

Workflow 04 | UC 29-32 

###### **29** 

##### **Adjust the session length / Learner** 

Shorten, extend, pause, or resume a session according to available time. Completed work is preserved and the coach reorganizes remaining activities around the revised time budget. 

**Example:** A learner plans a 20-minute session but has to leave early. They shorten it to five minutes. The app keeps the work already completed, and the coach adjusts what remains. 

**30** 

##### **Get explanations and examples / Learner** 

Ask for meanings, grammar explanations, examples, or a simpler explanation in the support language. The AI adapts its explanation to the learner’s level and the current activity. 

**Example:** The learner asks why “I have lived here for two years” uses the present perfect. The AI explains it with examples. When the explanation is still unclear, the learner asks for a simpler version in their support language. 

**31** 

##### **Complete an optional daily challenge / Learner** 

Receive a varied optional quiz, exam-style task, vocabulary test, or scenario conversation. Successful completion earns extra XP under published rules but never substitutes for a level’s final exam. 

**Example:** The learner accepts an optional daily vocabulary challenge and earns the XP shown in its rules after completing it successfully. The challenge contributes to practice and rewards, but it does not complete a course level. 

**32** 

##### **Continue learning in review mode / Learner** 

Review a completed level or, after C2 completion, maintain proficiency through new lessons, challenges, exercises, and conversations. The AI adjusts practice intensity without creating a level above C2. 

**Example:** After completing C2 English, the learner continues with debates, demanding reading, and writing feedback. The coach adjusts practice to recent performance while keeping the learner in review mode. 

Continuous adaptive coaching 

**11 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Vocabulary and exercise practice 

Workflow 05 | UC 33-36 

###### **33** 

##### **Create and maintain vocabulary decks / Learner** 

Create, rename, edit, or remove personal decks and cards. Each flashcard lists the distinct meanings of its word or phrase, with example sentences for every meaning. 

**Example:** The card for “light” shows illumination (“Turn on the light.” “A light shone through the window.”) and low weight (“This bag is light.” “The jacket is light enough to pack.”) 

**34** 

##### **Generate a deck from text / Learner** 

Paste or upload supported text and ask the AI to suggest words and phrases. Review each card’s meanings and examples, remove duplicates, and save the cards you want. 

**Example:** In a travel article, “book” means to reserve. The draft card shows that meaning and the noun meaning, a publication, with separate examples for each. 

**35** 

##### **Review spaced-repetition flashcards / Learner** 

Study due cards and reveal the meanings with their examples before rating your recall. The app uses the rating and review history to set the next review date. 

**Example:** The learner remembers “match” as a sports event but forgets that it can also mean a stick used to light a fire. After reading both sets of examples, they mark the card difficult. 

**36** 

##### **Hear and practice pronunciation / Learner** 

Play supported pronunciation audio for words, phrases, or example sentences and repeat them. Playback and practice support learning; listening to an example alone does not count as speaking mastery. 

**Example:** The learner listens to “comfortable” and repeats it aloud several times. Replaying the example helps with practice. Listening to it alone does not show that the learner can pronounce the word correctly. 

Vocabulary and exercise practice 

**12 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Vocabulary and exercise practice 

Workflow 05 | UC 37-40, 73 

###### **37** 

##### **Take mixed quizzes / Learner** 

Answer multiple-choice, fill-in, translation, matching, or sentence-ordering questions at the appropriate difficulty. Receive immediate results with explanations and links to further practice. 

**Example:** A quiz includes a missing-word question, a matching task, and a sentence-ordering task. After an incorrect verb choice, the learner sees an explanation and gets another exercise on the same grammar point. 

**38** 

##### **Practice reading comprehension / Learner** 

Read level-appropriate texts on relevant topics and answer comprehension tasks. The AI explains errors and generates follow-up practice for weak reading skills. 

**Example:** The learner reads a hotel email and answers questions about its purpose and cancellation conditions. They understand the purpose but miss one condition. The AI explains the relevant sentence and provides follow-up practice. 

**39** 

##### **Practice listening comprehension / Learner** 

Listen to level-appropriate audio and complete comprehension or dictation tasks. Replay and transcript options follow the activity’s rules; formal exams can use different assistance settings. 

**Example:** The learner listens to a train announcement and answers questions about the platform and departure time. This practice activity allows replay and a transcript. A formal exam may have different rules for those aids. 

**40** 

##### **Study downloaded cards offline / Learner** 

Review downloaded cards, including their meanings and examples, without a connection. Sync review records when back online. AI generation and live speaking require a connection. 

**Example:** A learner downloads a deck before traveling and reviews it offline. Their results sync when they reconnect. Syncing twice does not count the same review twice. 

**73** 

##### **Generate related words from a flashcard / Learner** 

From an open flashcard, ask the AI for a new set of related words. The app groups the suggestions by meaning and covers every meaning on the card. The learner can save selected suggestions as new cards. 

**Example:** For “light,” the AI suggests “glow” and “beam” under illumination, and “lightweight” and “featherweight” under low weight. The learner saves “glow” to their deck. 

Vocabulary and exercise practice 

**13 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Speaking and writing practice 

Workflow 06 | UC 41-44 

##### **Choose a realistic conversation scenario / Learner** 

**41** Select an AI-suggested situation based on goals and interests or enter a personal topic. The AI establishes the role, communication goal, and suitable difficulty. 

**Example:** The learner selects hotel check-in. The AI plays the receptionist, and the learner’s goal is to confirm a booking and ask about breakfast. The language is adjusted to the learner’s level. 

**42** 

##### **Hold a live voice conversation / Learner** 

Speak with the AI in a multi-turn, real-time scenario. The AI responds to the learner’s contributions and adapts vocabulary and complexity within the intended learning level. 

**Example:** The learner says, “I have a reservation.” The AI receptionist asks for a name, checks the details in the scenario, and responds when the learner asks about breakfast. Each reply follows what was actually said in the conversation. 

**43** 

##### **Control correction and conversation pace / Learner** 

Choose immediate corrections, selective corrections, or end-of-session feedback. Ask the AI to repeat, slow down, or explain during practice without changing formal exam conditions. 

**Example:** The learner chooses corrections at the end of a practice conversation. When a reply is too fast, they ask the AI to repeat it more slowly. These preferences apply to practice; formal exam conditions are set separately. 

**44** 

##### **Recover a speaking session / Learner** 

Resolve microphone or connection problems and resume when possible. Text-based practice may be offered as a fallback, but it cannot satisfy a required speaking assessment. 

**Example:** The microphone stops working halfway through a conversation. The learner restores permission and resumes where possible. They can switch to typing for practice, but typed answers cannot complete a required speaking assessment. 

Speaking and writing practice 

**14 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Speaking and writing practice 

Workflow 06 | UC 45-48 

###### **45** 

##### **Review speaking feedback / Learner** 

Review feedback on intelligibility, pronunciation, grammar, vocabulary, fluency, and task completion, with evidence where available. The AI marks uncertainty instead of treating every speech-recognition error as a learner mistake. 

**Example:** The feedback points to a clear request, several long pauses, and a grammar mistake in the recording. A noisy section is marked uncertain. The learner can see which observations are supported by the audio and which could not be judged reliably. 

**46** 

##### **Repeat a scenario with improvements / Learner** 

Retry a previous situation or receive a variation targeting identified weaknesses. Compare practice outcomes over time; repeated practice is distinct from non-duplicate final examinations. 

**Example:** The learner repeats a restaurant conversation after practicing polite requests. This time, a menu item is unavailable, so they have to ask for an alternative. They compare the new feedback with the earlier attempt. 

**47** 

##### **Submit writing for AI feedback / Learner** 

Write a sentence, paragraph, email, or other level-appropriate response. Compare the original with corrections and receive explanations, strengths, and improvement suggestions. 

**Example:** The learner writes an email to change a booking. The AI shows the original alongside a corrected version and explains changes such as “I want change” to “I would like to change.” It also points out what the learner expressed clearly. 

**48** 

##### **Revise writing and practice recurring errors / Learner** 

Submit a revised version and review changes in performance. The coach proposes targeted exercises for recurring mistakes while preserving earlier submissions and feedback. 

**Example:** The learner revises the booking email and submits it again. Both versions remain available for comparison. Because they often omit “to” after “would like,” the coach suggests a short exercise on that pattern. 

Speaking and writing practice 

**15 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Class participation 

Workflow 07 | UC 49-52 

###### **49** 

##### **Inspect class and tutor information / Learner** 

Review the class description, stated level, content origin, and tutor profile. The interface clearly states that tutor competence, human content, and classes are not certified or endorsed by the app. 

**Example:** Before joining, the learner checks a class’s description, B1 label, tutor profile, and material labels. The page makes clear that the app has not certified the tutor or endorsed the class. 

**50** 

##### **Join an invited class / Learner** 

Use a valid invitation link and class password to join. Membership grants access to that class’s activities without changing app-wide placement or progression authority. 

**Example:** The learner opens an invitation and enters the class password. A valid invitation grants access to class activities; an expired one does not. Joining a class labeled B2 does not change the learner’s personal B1 course. 

**51** 

##### **View the class’s level and study plan / Learner** 

See the CEFR label and learning plan set for the class. Labels and tutor-assigned levels apply only inside that class and are displayed separately from personal app-wide course status. 

**Example:** A class is labeled B2 and follows a weekly discussion plan. The learner’s personal course is B1. Both are shown separately so the class label is not mistaken for a completed or newly awarded app-wide level. 

**52** 

##### **Access class materials and assignments / Learner** 

View assigned lessons, decks, quizzes, exams, and speaking activities, including instructions and deadlines. Distinguish human-authored, AI-generated, and tutor-edited content. 

**Example:** The learner opens an assignment due on Friday. It contains a tutor-written introduction, an AI-generated quiz, and a speaking prompt edited by the tutor. The instructions, deadline, and origin of each item are visible. 

Class participation 

**16 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Class participation 

Workflow 07 | UC 53-56 

###### **53** 

##### **Complete and submit class work / Learner** 

Complete assigned activities and submit responses to the class. The AI provides immediate evaluation when processing succeeds; pending or failed evaluations are clearly identified. 

**Example:** The learner submits a class writing assignment and receives AI feedback when processing succeeds. If the service is unavailable, the submission stays saved and its evaluation is marked pending or failed. 

##### **Review AI and human class feedback / Learner** 

**54** 

Read the AI evaluation alongside tutor comments or class-specific grades. Human judgments remain visibly separate and cannot overwrite the AI’s app-wide progression record. 

**Example:** The learner sees the AI’s rubric feedback beside a tutor’s comment about paragraph structure. A tutor’s class grade is labeled separately and does not replace the learner’s app-wide assessment or completion record. 

**55** 

##### **View weekly class rankings / Learner / tutor** 

Compare weekly XP and assignment scores under disclosed ranking rules. Human-entered class scores can affect class rankings only, not app-wide CEFR completion or readiness decisions. 

**Example:** The learner checks the weekly class leaderboard and the formula used to calculate it. A tutor-entered grade can affect the class ranking under those rules. Coming first does not by itself qualify the learner for a final or complete a level. 

**56** 

##### **Leave a class and manage access / Learner** 

Leave a class and review what class records remain visible under the stated policy. Independent AI learning and app-wide progress remain available after departure. 

**Example:** The learner leaves a class. The app explains which earlier class records remain visible under its policy. The learner can still use the AI coach and continue their personal course. 

Class participation 

**17 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Human tutor workflows 

Workflow 08 | UC 57-60 

###### **57** 

##### **Create and configure a class / Tutor** 

Create a class with a description, learning language, class-specific CEFR label, and participation settings. Publishing a class does not create an app-certified course or verified tutor status. 

**Example:** A tutor creates an A2 German conversation class, adds a description, and chooses participation settings. The class page displays these details without presenting the tutor or course as certified by the app. 

**58** 

##### **Manage invitations and membership / Tutor** 

Issue or revoke invitation links, change the class password, and manage enrolled students. Access is restricted to authorized class members and tutors. 

**Example:** An invitation link has been shared outside the intended group. The tutor revokes it, changes the password, and creates a new invitation. The old link can no longer be used to join. 

**59** 

##### **Create or import human-authored materials / Tutor** 

Write or import lessons, decks, quizzes, and other class content. Materials retain their human origin and are not represented as app-approved or AI-validated merely because they were uploaded. 

**Example:** A tutor uploads a lesson they wrote about restaurant vocabulary. It is marked as human-authored, so learners know where it came from. Uploading the lesson does not mean the app has approved its content. 

**60** 

##### **Generate class materials with AI / Tutor** 

Request lessons, exercises, exams, quizzes, decks, or scenarios for a specified topic and CEFR difficulty. AI-generated drafts remain distinct from personal level-completion exams. 

**Example:** A tutor asks for an A2 German restaurant quiz with eight questions. The AI creates a draft for the tutor to review. This class quiz remains separate from the learner’s personal level-completion exam. 

Human tutor workflows 

**18 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

# Human tutor workflows 

Workflow 08 | UC 61-64 

##### **Review, edit, and publish materials / Tutor** 

**61** Inspect generated or authored content, make edits, and publish a selected version. Tutor changes are identified; prior AI review does not automatically validate later edits. 

**Example:** A tutor finds an ambiguous question in an AI-generated quiz, edits it, and publishes the revised version. The quiz is marked as tutor-edited. Any check of the original draft does not automatically cover the new wording. 

**62** 

##### **Assign work and manage deadlines / Tutor** 

Assign published activities to selected students or the entire class, set deadlines, and revise or withdraw assignments. Learners can identify the active version and completion requirements. 

**Example:** A tutor assigns a listening activity to selected learners with a Friday deadline. When the deadline is extended, the assignment shows the new date and the current completion instructions. 

**63** 

##### **Monitor student learning progress / Tutor** 

View authorized students’ submissions, activity, four-skill progress, strengths, and weaknesses within permitted scope. Private communications and unrelated sensitive context are not exposed by default. 

**Example:** The tutor opens the dashboard for their class and sees that several learners miss details in listening tasks. They can review the permitted submissions and progress information. Private journal notes and unrelated conversations are not included by default. 

**64** 

##### **Comment, grade locally, and request AI review / Tutor** 

Add guidance or class-only grades and flag an AI evaluation for re-examination. The AI tutor remains the sole progression evaluator; a human comment, score, or review request cannot promote a learner. 

**Example:** A tutor thinks the AI misunderstood an answer. They add a class comment and request AI re-evaluation. They may give a class-only grade, but they cannot use that grade to promote the learner in the app-wide course. 

Human tutor workflows 

**19 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

## Progress, notifications, and service support 

Workflow 09 | UC 65-68 

###### **65** 

##### **View personal progress and history / Learner** 

Inspect skill trends, completed levels, active course, review mode, diagnostic estimates, final-exam attempts, vocabulary growth, accuracy, and study time. Class-local results are visibly separated from app-wide records. 

**Example:** The progress page shows A2 as completed and B1 as the active course, alongside diagnostic results, exam attempts, vocabulary growth, and study time. Class results are displayed separately from the personal course history. 

**66** 

##### **Track goals, streaks, and earned XP / Learner** 

View daily goals, streaks, and XP earned from eligible activities and challenges. Duplicate submissions do not create repeated rewards, and gamification never establishes CEFR proficiency by itself. 

**Example:** The learner finishes an activity, but a connection problem sends the completion request twice. XP is awarded once. The daily goal and streak update, while course readiness continues to depend on skill evidence. 

**67** 

##### **Configure and receive daily email reminders / Learner** 

Choose reminder time, time zone, and notification preferences. Receive a daily practice reminder when enabled and pause or unsubscribe without losing account access or learning progress. 

**Example:** The learner chooses a daily reminder at 19:00 in their timezone. During a holiday, they pause the emails and turn them back on later. Pausing reminders does not remove learning progress. 

**68** 

##### **Receive assignment and result notifications / Learner / tutor** 

Receive enabled notices for new assignments, deadlines, feedback, and completed assessment results. Sensitive content is kept out of email previews unless explicitly appropriate to the user’s settings. 

**Example:** An email tells the learner that a new assignment or assessment result is available. They sign in to read the details. Private writing excerpts are not automatically included in the email preview. 

Progress, notifications, and service support 

**20 / 23** 

**LANGUAGE LEARNING PRODUCT** 

USE-CASE CATALOG 

## Progress, notifications, and service support 

Workflow 09 | UC 69-72 

##### **Report incorrect AI content or assessment / Learner / tutor** 

**69** Flag an explanation, exercise, or AI score and request an AI re-evaluation. Preserve the original and revised outcomes with reasons; no human class grade becomes an app-wide level override. 

**Example:** The learner reports that a valid answer was marked incorrect. The AI re-evaluates it. If the result changes, the app keeps the original result, the revised result, and an explanation of the change. 

**70** 

##### **Report problematic human content / Learner / tutor** 

Report class materials or conduct and leave an untrusted class. Administrators may restrict access or remove content; moderation is separate from validating teaching competence or CEFR attainment. 

**Example:** A learner reports offensive class material and leaves the class. An administrator reviews the report and may remove the material or restrict access. The review concerns the reported content; it does not certify the class’s teaching quality. 

**71** 

##### **Manage accounts, access, and content reports / Administrator** 

Manage roles, suspended accounts, access problems, and reported content. Administration does not grant a mechanism to manually certify tutors or award learner CEFR progression. 

**Example:** An administrator investigates a login problem and restores the user’s appropriate access. They can also deal with suspended accounts and content reports. These account controls do not include manually awarding a completed language level. 

**72** 

##### **Monitor AI service quality and recover failures / Administrator** 

Inspect generation failures, cost, latency, duplicate-exam checks, and evaluation audit records. Restore technical service or trigger AI reprocessing without manually substituting a pedagogical progression decision. 

**Example:** A speech-service outage leaves several evaluations unfinished. After service is restored, an administrator requests reprocessing of the saved submissions. The AI evaluates them through the usual process, and the administrator can inspect the results and failure records. 

Progress, notifications, and service support 

**21 / 23** 

**LANGUAGE LEARNING PRODUCT** 

TECHNOLOGY STACK 

# Technology stack 

Application and data 

#### **Application structure | Modular monolith** 

Flashcards, assessments and tutor classes will be separate modules in one backend. A module can call another directly in Python. We can release the backend together and run grading workers separately. 

#### **Web client | Next.js, React and TypeScript** 

One site serves learners on phones and computers. The interface supports right-to-left Persian alongside left-to-right study material. A service worker and IndexedDB let learners review downloaded cards offline and sync their reviews later. 

#### **Backend | Python, FastAPI and Pydantic** 

FastAPI can serve other requests while it waits for the AI provider. It also publishes an OpenAPI description for the frontend. Pydantic checks that requests and AI responses contain the expected fields and types. A valid response can still be wrong about the language. 

#### **Database | PostgreSQL, SQLAlchemy and Alembic** 

PostgreSQL stores exam results and can save a passing result and level completion in one transaction. SQLAlchemy lets Python read and write those records. Alembic tracks changes to the tables so every environment gets the same updates. Flexible feedback, such as example corrections, can go in a JSONB field. 

#### **Files and semantic search | Object storage and pgvector** 

Uploaded texts and any audio we retain go in S3-compatible storage. PostgreSQL keeps the file reference and owner. When we build the exam duplicate check, pgvector can find older prompts with similar meanings in the same database. A separate check decides whether to reject a prompt. 

##### **Technical references** 

Next.js PWA · FastAPI · PostgreSQL transactions · PostgreSQL JSONB SQLAlchemy · Alembic · S3 object storage · pgvector 

Technology stack 

**22 / 23** 

**LANGUAGE LEARNING PRODUCT** 

TECHNOLOGY STACK 

# Technology stack 

APIs, live voice, and background work 

#### **Application API | REST and server-sent events** 

The website uses REST to save a deck, join a class or submit an exam. If the tutor is writing an explanation, server-sent events (SSE) let the learner start reading before the answer is complete. The backend modules can call each other directly, so there is no need for gRPC between them. 

#### **AI services | OpenAI text and Realtime APIs** 

The text API drafts lessons, suggests vocabulary and evaluates submitted work against a rubric. The Realtime API handles spoken practice. We keep the provider code in one place and check the returned data before saving it. The backend applies the passing rules and updates course progress. 

#### **Live speaking | WebRTC and a server-side WebSocket** 

FastAPI authorizes the session, then the browser sends and receives audio over WebRTC directly with the voice provider. If the tutor needs to look up a learner’s due cards during the call, the backend can use a separate WebSocket to handle that request. 

#### **Background jobs and caching | Celery and Redis** 

A learner can leave the exam page while a Celery worker grades the submission. Redis carries the job to the worker and can also cache a generic explanation that several learners ask for. PostgreSQL keeps the job status and final result. 

#### **AI tools | Function calling** 

For now, the tutor asks the backend to run a function such as “get due cards.” The backend checks whose cards it may return. 

##### **Technical references** 

Server-sent events · Structured Outputs · WebRTC · Server-side controls Celery and Redis 

Technology stack 

**23 / 23** 

