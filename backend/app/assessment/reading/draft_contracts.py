"""Private wire contracts for reading content creation and blind review."""

from typing import Annotated, Literal

from pydantic import BeforeValidator, Field, ValidationError, field_validator, model_validator
from pydantic.json_schema import SkipJsonSchema

from app.assessment.contracts import Contract
from app.assessment.reading.contracts import (
    Normalization,
    OptionEvaluation,
    SynthesisEvaluation,
    Text,
)

from .text import judgment_label

Ref = Annotated[str, Field(pattern=r"^[a-z][a-z0-9-]{0,31}$")]
ChoiceCode = Literal["TRUE", "FALSE"]
DraftExtract = Annotated[str, Field(min_length=1, max_length=300)]


class Excerpt(Contract):
    paragraph: Ref
    text: Text
    sentence_id: Ref | None = None
    context: Text | None = None


class TextEvidence(Contract):
    kind: Literal["text"] = "text"
    anchors: list[Excerpt] = Field(default_factory=list)
    sentence_ids: list[Ref] = Field(default_factory=list)

    @model_validator(mode="after")
    def has_support(self):
        if not self.anchors and not self.sentence_ids:
            raise ValueError("evidence needs anchors or sentence_ids")
        return self


class AbsenceEvidence(Contract):
    kind: Literal["not_given"]
    searched: Annotated[list[Ref], Field(min_length=1)]
    support_absent: Text
    contradiction_absent: Text
    nearby: list[Excerpt]


class TextJudgment(Contract):
    answer: ChoiceCode
    evidence: TextEvidence


class AbsenceJudgment(Contract):
    answer: Literal["NOT_GIVEN"]
    evidence: AbsenceEvidence


def normalize_judgment(value):
    if isinstance(value, dict) and isinstance(value.get("answer"), str):
        return {**value, "answer": judgment_label(value["answer"])}
    return value


TFNGJudgment = Annotated[
    TextJudgment | AbsenceJudgment,
    Field(discriminator="answer"),
    BeforeValidator(normalize_judgment),
]


class DraftOption(Contract):
    ref: Ref
    text: Text


class DraftParagraph(Contract):
    ref: Ref
    text: Text


class DraftQuestion(Contract):
    slot: Ref
    prompt: Text
    justification: Text


class DraftMultipleChoice(DraftQuestion):
    family: Literal["MULTIPLE_CHOICE"]
    options: Annotated[list[DraftOption], Field(min_length=4, max_length=4)]
    answer: Ref
    evidence: TextEvidence


class DraftTFNG(DraftQuestion):
    family: Literal["TRUE_FALSE_NOT_GIVEN"]
    judgment: TFNGJudgment


class DraftMatching(DraftQuestion):
    family: Literal["MATCHING_HEADINGS"]
    group: Ref
    paragraph: Ref
    answer: Ref
    evidence: TextEvidence


class DraftExtractive(DraftQuestion):
    family: Literal["SENTENCE_COMPLETION", "SHORT_ANSWER"]
    answer: Annotated[list[DraftExtract], Field(min_length=1, max_length=8)]
    normalization: Normalization
    evidence: TextEvidence


class DraftReference(DraftQuestion):
    family: Literal["REFERENCE_IDENTIFICATION"]
    candidate_id: Ref
    options: Annotated[list[DraftOption], Field(min_length=4, max_length=4)]
    # Offline fixture annotations do not participate in authoring or key resolution.
    answer: SkipJsonSchema[Ref | None] = None
    expression: SkipJsonSchema[Excerpt | None] = None
    referent: SkipJsonSchema[Excerpt | None] = None
    additional_anchors: SkipJsonSchema[list[Excerpt]] = Field(default_factory=list)

    @field_validator("answer", "expression", "referent", "additional_anchors", mode="wrap")
    @classmethod
    def ignore_malformed_annotations(cls, value, handler, info):
        try:
            return handler(value)
        except ValidationError:
            return [] if info.field_name == "additional_anchors" else None


class IndependentAnswer(Contract):
    explanation: Text
    confidence: Literal["high", "medium", "low"] | None = None
    option_evaluations: list[OptionEvaluation] = Field(default_factory=list)
    synthesis: SynthesisEvaluation | None = None


class ReviewedChoice(IndependentAnswer):
    family: Literal["MULTIPLE_CHOICE", "MATCHING_HEADINGS", "REFERENCE_IDENTIFICATION"]
    question: Ref
    answer: Ref
    evidence: TextEvidence


class ReviewedTFNG(IndependentAnswer):
    family: Literal["TRUE_FALSE_NOT_GIVEN"]
    question: Ref
    judgment: TFNGJudgment


class ReviewedExtract(IndependentAnswer):
    family: Literal["SENTENCE_COMPLETION", "SHORT_ANSWER"]
    question: Ref
    answer: DraftExtract
    equivalent_answers: list[DraftExtract] = Field(default_factory=list, max_length=7)
    evidence: TextEvidence


class UnsolvedQuestion(IndependentAnswer):
    family: Literal["UNSOLVED"]
    question: Ref
    reason: Literal["ambiguous", "unanswerable", "insufficient_evidence", "external_knowledge"]
