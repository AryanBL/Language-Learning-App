"""Synthetic engineering samples, available only with an explicit local/test configuration."""

from app.assessment.contracts import BANDS

TOPICS = {
    "en": ["the library", "the market", "the theatre", "the museum", "the station"],
}
WRITING = {
    "en": [
        "Introduce yourself in a short message to a new neighbour.",
        "Describe a recent visit and say what you enjoyed there.",
        "Write an email about a change of plans and explain your reasons.",
        "Write to a local newspaper defending a proposal and addressing one objection.",
        "Develop a nuanced proposal for two audiences with competing priorities.",
        "Reconcile conflicting accounts in an editorial and qualify your conclusion.",
    ],
}


def simulate(op, c):
    lang, band, n = c["language"], c["band"], c["ordinal"] - 1
    base = {k: c[k] for k in ("language", "skill", "band", "rubric_version")}
    topic = TOPICS[lang][n]
    if c.get("purpose") == "practice":
        topic = c["theme"]
        if c["previous"]:
            topic += f" ({c.get('sample_variant', 1)})"
    else:
        variant = c.get("sample_variant", 0)
        if variant:
            topic += " near the park" + f" ({variant})"
    if op == "evaluate":
        # This rule tests orchestration only. A fixture verdict is never a live AI judgment.
        verdict = "meets" if len(c["answer"].split()) >= 12 else "insufficient"
        note = "This simulated sample verifies only the test workflow."
        return {
            **base,
            "support_language": c["support_language"],
            "verdict": verdict,
            "findings": [
                {
                    "criterion": k,
                    "verdict": verdict,
                    "excerpt": c["answer"].strip()[:100],
                    "explanation": note,
                }
                for k in c["criteria"]
            ],
            "strengths": [],
            "weaknesses": [],
            "limitation": note,
        }
    if c["skill"] == "writing":
        suffix = f" Setting: {topic}."
        return {**base, "prompt": WRITING[lang][BANDS.index(band)] + suffix}
    # Small synthetic examples illustrate the six bands. Live tasks come from the provider.
    passage, question, key, distractors, anchor, criterion = READING[lang][BANDS.index(band)]
    if c["skill"] == "listening":
        idx = BANDS.index(band)
        passage += " " + LISTENING_TAIL[lang][idx]
        criterion = "gist" if criterion == "main_idea" else (
            "inference" if criterion == "argument" else criterion
        )
    passage = passage.format(topic=topic)
    prompt = question.format(topic=topic)
    choices = [key, *distractors]
    offset = n % 4
    return {
        **base,
        "prompt": prompt,
        "passage": passage,
        "choices": choices[-offset:] + choices[:-offset],
        "answer_index": offset,
        "anchor": anchor,
        "criterion": criterion,
    }


READING = {
    "en": [
        (
            "A sign outside {topic} reads: We open at nine this morning.",
            "When does {topic} open?",
            "At nine.",
            ["At noon.", "At six.", "At midnight."],
            "at nine",
            "detail",
        ),
        (
            "Sam will meet his sister near {topic}. She asks him to bring a coat because "
            "rain is expected.",
            "Why should Sam take a coat to {topic}?",
            "Rain is expected.",
            ["It is snowing.", "His coat is new.", "His sister lost her bag."],
            "rain is expected",
            "detail",
        ),
        (
            "When the bus route changed, staff at {topic} noticed fewer evening visitors. "
            "A later bus brought many of them back.",
            "What explains the change in visits to {topic}?",
            "Access depended on the bus timetable.",
            ["Tickets became expensive.", "The building closed.", "Visitors disliked the staff."],
            "A later bus brought many of them back",
            "main_idea",
        ),
        (
            "Managers at {topic} point to shorter queues as proof of success. Residents "
            "counter that some people have stopped trying to enter.",
            "What do residents imply about queues at {topic}?",
            "Short queues may hide unmet demand.",
            ["Demand has been met.", "Entrance is now free.", "Residents prefer long queues."],
            "some people have stopped trying to enter",
            "inference",
        ),
        (
            "A review of {topic} praises its consultation process, then quietly notes "
            "that the final plan predates every public meeting.",
            "What reservation does the review express about {topic}?",
            "The consultation may have had little influence.",
            [
                "Too few meetings were scheduled.",
                "The report supports an immediate closure.",
                "No plan was written.",
            ],
            "the final plan predates every public meeting",
            "argument",
        ),
        (
            "The essay calls {topic} a triumph of openness: its doors, it observes, are "
            "equally wide for everyone who can afford the journey. "
            "The qualification does much of the argumentative work.",
            "How does the essay qualify its praise of {topic}?",
            "Formal access can conceal material exclusion.",
            [
                "Door width determines demand.",
                "Every visitor receives a travel grant.",
                "The building has too few exits.",
            ],
            "everyone who can afford the journey",
            "inference",
        ),
    ],
}


# These synthetic samples exercise stream decoding and controls, not pedagogical calibration.
LISTENING_TAIL = {
    "en": [
        "Please come in and say hello.",
        "They plan to stop for lunch together after they meet.",
        "The evening schedule is especially important to residents who finish work late.",
        "The survey also found that the problem affects residents with small children. "
        "Some only have a short window after work and cannot afford to wait outside.",
        "Critics pointed out that the consultation document did not say how feedback would "
        "affect the decision. The organisers agreed to release a more detailed account.",
        "The author concedes that nobody is deliberately turned away, yet questions whose "
        "absence the management treats as inevitable. That distinction unsettles the public "
        "claim that any remaining imbalance merely reflects personal choice.",
    ],
}
