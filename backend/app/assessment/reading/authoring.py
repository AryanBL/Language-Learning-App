"""Reading authoring contracts and independently solved unit types."""

from typing import Annotated, Literal

from pydantic import BeforeValidator, Field

from . import policy_v6
from .contracts import Contract, Normalization, Text
from .draft_contracts import (
    AbsenceJudgment,
    DraftExtractive,
    DraftMatching,
    DraftMultipleChoice,
    DraftOption,
    DraftParagraph,
    DraftQuestion,
    DraftReference,
    DraftTFNG,
    IndependentAnswer,
    Ref,
    ReviewedChoice,
    ReviewedExtract,
    ReviewedTFNG,
    TextEvidence,
    UnsolvedQuestion,
    normalize_judgment,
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


ClaimJudgment = Annotated[
    Claim | AbsenceJudgment, Field(discriminator="answer"), BeforeValidator(normalize_judgment),
]


class WriterClaim(DraftQuestion):
    family: Literal["YES_NO_NOT_GIVEN"]
    judgment: ClaimJudgment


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


QuestionDraft = Annotated[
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


class Generation(Contract):
    passages: list[PassageDraft] = Field(min_length=1, max_length=1)
    questions: list[QuestionDraft] = Field(
        min_length=policy_v6.MIN_UNITS_PER_PASSAGE, max_length=policy_v6.UNITS_PER_PASSAGE,
    )
    rationale: Text


class ReviewedClaim(IndependentAnswer):
    family: Literal["YES_NO_NOT_GIVEN"]
    question: Ref
    judgment: ClaimJudgment


class ReviewedMatch(IndependentAnswer):
    family: Literal[
        "MATCHING_INFORMATION",
        "MATCHING_FEATURES",
        "MATCHING_SENTENCE_ENDINGS",
        "VOCABULARY_IN_CONTEXT",
    ]
    question: Ref
    answer: Ref
    evidence: TextEvidence


class ReviewedGap(IndependentAnswer):
    family: Literal[
        "NOTE_COMPLETION", "TABLE_COMPLETION", "SUMMARY_COMPLETION", "FLOWCHART_COMPLETION"
    ]
    question: Ref
    answer: Text
    evidence: TextEvidence


class IndependentSolve(Contract):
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
