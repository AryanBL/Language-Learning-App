"""Private provider contracts. The public projection never serializes a provider item."""

import re
from typing import Literal

from langdetect import DetectorFactory, LangDetectException, detect
from pydantic import BaseModel, ConfigDict, Field, model_validator

DetectorFactory.seed = 0
Language = Literal["en", "fr"]
Skill = Literal["reading", "writing", "listening"]
Band = Literal["A1", "A2", "B1", "B2", "C1", "C2"]
Verdict = Literal["meets", "below", "insufficient"]
LISTENING_RUBRIC = "cefr-listening-2"
BANDS: tuple[Band, ...] = ("A1", "A2", "B1", "B2", "C1", "C2")


class Contract(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class Envelope(Contract):
    skill: Skill
    language: Language
    band: Band
    rubric_version: Literal["cefr-1", "cefr-listening-2"]


class ChoiceTask(Envelope):
    prompt: str = Field(min_length=8, max_length=700)
    passage: str = Field(min_length=28, max_length=3600)
    choices: list[str] = Field(min_length=4, max_length=4)
    answer_index: int = Field(ge=0, le=3)
    anchor: str = Field(min_length=2, max_length=600)

    @model_validator(mode="after")
    def unambiguous_shape(self):
        if (
            self.anchor not in self.passage
            or len({s.strip().casefold() for s in self.choices}) != 4
        ):
            raise ValueError("Missing passage anchor or duplicate choice")
        if any(not s.strip() or len(s) > 400 for s in self.choices):
            raise ValueError("Invalid choice")
        return self


class Reading(ChoiceTask):
    skill: Literal["reading"]
    criterion: Literal["main_idea", "detail", "vocabulary", "inference", "argument"]


LISTENING_WORDS = {
    "A1": (10, 35), "A2": (15, 55), "B1": (22, 90),
    "B2": (35, 115), "C1": (45, 145), "C2": (55, 170),
}


class Listening(ChoiceTask):
    skill: Literal["listening"]
    criterion: Literal["gist", "detail", "inference", "vocabulary", "instructions"]

    @model_validator(mode="after")
    def listening_shape(self):
        low, high = LISTENING_WORDS[self.band]
        if not low <= len(self.passage.split()) <= high:
            raise ValueError("Script length outside the listening band")
        if self.anchor.casefold() in self.prompt.casefold() or any(
            self.passage.casefold() in option.casefold() for option in self.choices
        ):
            raise ValueError("Question reveals the supporting segment")
        check_language(self.passage, self.language)
        return self


class ListeningReview(Contract):
    valid: bool
    answer_index: int = Field(ge=-1, le=3)
    anchor: str = Field(max_length=600)


class Writing(Envelope):
    skill: Literal["writing"]
    prompt: str = Field(min_length=24, max_length=1000)


class Finding(Contract):
    criterion: str
    verdict: Verdict
    excerpt: str = Field(min_length=1, max_length=600)
    explanation: str = Field(min_length=5, max_length=600)


class Evaluation(Envelope):
    skill: Literal["writing"]
    support_language: Language
    verdict: Verdict
    findings: list[Finding] = Field(min_length=1, max_length=7)
    strengths: list[str] = Field(max_length=5)
    weaknesses: list[str] = Field(max_length=5)
    limitation: str = Field(min_length=8, max_length=500)


def check_language(text: str, language: str):
    try:
        if re.search(r"[\u0600-\u06ff]", text) or detect(text) != language:
            raise ValueError("Output language mismatch")
    except LangDetectException:
        raise ValueError("Unrecognisable language") from None


def validate(output, ctx):
    if any(getattr(output, k) != ctx[k] for k in ("language", "skill", "band", "rubric_version")):
        raise ValueError("Incorrect assessment context")
    if isinstance(output, Evaluation):
        if output.support_language != ctx["support_language"]:
            raise ValueError("Incorrect feedback language")
        found = {f.criterion for f in output.findings}
        if found != set(ctx["criteria"]) or len(found) != len(output.findings):
            raise ValueError("Incomplete criterion set")
        if any(not f.excerpt.strip() or f.excerpt not in ctx["answer"] for f in output.findings):
            raise ValueError("Unanchored evidence")
        if output.verdict != "insufficient":
            if len(ctx["answer"].split()) < 4:
                raise ValueError("Too little language for a supported judgment")
            check_language(ctx["answer"], output.language)
        verdicts = [f.verdict for f in output.findings]
        # Conservative rule. Every criterion must be demonstrated to confirm a band.
        expected = (
            "insufficient"
            if "insufficient" in verdicts
            else ("below" if "below" in verdicts else "meets")
        )
        if output.verdict != expected:
            raise ValueError("Contradictory verdict")
        check_language(
            " ".join(
                [
                    output.limitation,
                    *output.strengths,
                    *output.weaknesses,
                    *(f.explanation for f in output.findings),
                ]
            ),
            output.support_language,
        )
    else:
        text = output.prompt
        if isinstance(output, ChoiceTask):
            text += " " + output.passage + " " + " ".join(output.choices)
        check_language(text, output.language)
        if output.prompt in ctx["previous"] or (
            isinstance(output, ChoiceTask) and output.passage in ctx["previous"]
        ):
            raise ValueError("Repeated material")


class Start(Contract):
    skill: Skill
    request_id: str = Field(pattern=r"^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$")


class Submission(Contract):
    answer: str = Field(min_length=1, max_length=6000)
