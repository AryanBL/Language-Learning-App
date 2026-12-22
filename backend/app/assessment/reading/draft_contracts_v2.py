"""Timed release wire types. Cardinality and group ownership come from slots."""

from typing import Annotated, Literal

from pydantic import Field

from .contracts import Contract, Normalization, ReviewQuality, Text
from .draft_contracts import (
    AbsenceJudgment,
    DraftExtractive,
    DraftFinding,
    DraftMatching,
    DraftMultipleChoice,
    DraftOption,
    DraftParagraph,
    DraftQuestion,
    DraftReference,
    DraftTFNG,
    Ref,
    ReviewedChoice,
    ReviewedExtract,
    ReviewedTFNG,
    TextEvidence,
    UnsolvedQuestion,
)


class Group(Contract):
    ref: Ref
    instructions: Text
    headers: list[Text]
    reuse: bool
    options: list[DraftOption]


class PassageDraft(Contract):
    slot: Ref
    title: Text
    paragraphs: list[DraftParagraph]
    groups: list[Group]


class Claim(Contract):
    answer: Literal["YES", "NO"]
    evidence: TextEvidence


class WriterClaim(DraftQuestion):
    family: Literal["YES_NO_NOT_GIVEN"]
    judgment: Claim | AbsenceJudgment


class Vocabulary(DraftQuestion):
    family: Literal["VOCABULARY_IN_CONTEXT"]
    options: Annotated[list[DraftOption], Field(min_length=4, max_length=4)]
    answer: Ref
    evidence: TextEvidence


class Match(DraftQuestion):
    family: Literal["MATCHING_INFORMATION", "MATCHING_FEATURES", "MATCHING_SENTENCE_ENDINGS"]
    group: Ref
    answer: Ref
    evidence: TextEvidence


class Gap(DraftQuestion):
    family: Literal[
        "NOTE_COMPLETION", "TABLE_COMPLETION", "SUMMARY_COMPLETION", "FLOWCHART_COMPLETION"
    ]
    answer: Annotated[
        list[Annotated[str, Field(min_length=1, max_length=300)]], Field(min_length=1, max_length=8)
    ]
    normalization: Normalization
    evidence: TextEvidence


class Generation(Contract):
    passages: list[PassageDraft] = Field(min_length=1, max_length=2)
    questions: list[
        Annotated[
            DraftMultipleChoice
            | DraftReference
            | DraftMatching
            | DraftExtractive
            | DraftTFNG
            | WriterClaim
            | Vocabulary
            | Match
            | Gap,
            Field(discriminator="family"),
        ]
    ]
    rationale: Text


class Refinement(Generation):
    pass


class ReviewedClaim(Contract):
    family: Literal["YES_NO_NOT_GIVEN"]
    question: Ref
    judgment: Claim | AbsenceJudgment


class ReviewedMatch(Contract):
    family: Literal[
        "MATCHING_INFORMATION",
        "MATCHING_FEATURES",
        "MATCHING_SENTENCE_ENDINGS",
        "VOCABULARY_IN_CONTEXT",
    ]
    question: Ref
    answer: Ref
    evidence: TextEvidence


class ReviewedGap(Contract):
    family: Literal[
        "NOTE_COMPLETION", "TABLE_COMPLETION", "SUMMARY_COMPLETION", "FLOWCHART_COMPLETION"
    ]
    question: Ref
    answer: Text
    evidence: TextEvidence


class Review(Contract):
    units: list[
        Annotated[
            ReviewedChoice
            | ReviewedExtract
            | ReviewedTFNG
            | ReviewedClaim
            | ReviewedMatch
            | ReviewedGap
            | UnsolvedQuestion,
            Field(discriminator="family"),
        ]
    ]
    quality: ReviewQuality
    findings: list[DraftFinding]
