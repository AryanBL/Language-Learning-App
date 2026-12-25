"""Private wire contracts for reading content creation and blind review."""

from typing import Annotated, Literal

from pydantic import Field, model_validator

from app.assessment.contracts import Contract
from app.assessment.reading.contracts import Normalization, ReviewDimension, ReviewQuality, Text

DRAFT_VERSION = "1.0.0"
Ref = Annotated[str, Field(pattern=r"^[a-z][a-z0-9-]{0,31}$")]
ChoiceCode = Literal["TRUE", "FALSE"]
DraftExtract = Annotated[str, Field(min_length=1, max_length=300)]


class Excerpt(Contract):
    paragraph: Ref
    text: Text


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


TFNGJudgment = Annotated[TextJudgment | AbsenceJudgment, Field(discriminator="answer")]


class DraftOption(Contract):
    ref: Ref
    text: Text


class DraftParagraph(Contract):
    ref: Ref
    text: Text


class DraftHeadingGroup(Contract):
    ref: Ref
    reuse: bool
    headings: Annotated[list[DraftOption], Field(min_length=2)]


class DraftPassage(Contract):
    slot: Ref
    title: Text | None
    paragraphs: Annotated[list[DraftParagraph], Field(min_length=1)]
    heading_groups: list[DraftHeadingGroup]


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
    options: Annotated[list[DraftOption], Field(min_length=2)]
    answer: Ref
    expression: Excerpt
    referent: Excerpt
    additional_anchors: list[Excerpt]


Question = Annotated[
    DraftMultipleChoice | DraftTFNG | DraftMatching | DraftExtractive | DraftReference,
    Field(discriminator="family"),
]


class GenerationDraft(Contract):
    passages: Annotated[list[DraftPassage], Field(min_length=2, max_length=2)]
    questions: Annotated[list[Question], Field(min_length=8, max_length=8)]
    rationale: Text


class RefinementDraft(GenerationDraft):
    """A complete draft in the same backend-owned slots as its predecessor."""


class ReviewedChoice(Contract):
    family: Literal["MULTIPLE_CHOICE", "MATCHING_HEADINGS", "REFERENCE_IDENTIFICATION"]
    question: Ref
    answer: Ref
    evidence: TextEvidence


class ReviewedTFNG(Contract):
    family: Literal["TRUE_FALSE_NOT_GIVEN"]
    question: Ref
    judgment: TFNGJudgment


class ReviewedExtract(Contract):
    family: Literal["SENTENCE_COMPLETION", "SHORT_ANSWER"]
    question: Ref
    answer: DraftExtract
    evidence: TextEvidence


class UnsolvedQuestion(Contract):
    family: Literal["UNSOLVED"]
    question: Ref
    reason: Literal["ambiguous", "unanswerable", "insufficient_evidence", "external_knowledge"]


ReviewItem = Annotated[
    ReviewedChoice | ReviewedTFNG | ReviewedExtract | UnsolvedQuestion,
    Field(discriminator="family"),
]


class DraftFinding(Contract):
    dimension: ReviewDimension
    affected: list[Ref]
    reason: Text


class ReviewDraft(Contract):
    units: Annotated[list[ReviewItem], Field(min_length=8, max_length=8)]
    quality: ReviewQuality
    findings: list[DraftFinding]
