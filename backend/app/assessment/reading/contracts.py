"""Canonical model, storage and public contracts for module-based reading."""

from typing import Annotated, Literal
from uuid import UUID

from pydantic import Field

from app.assessment.contracts import Band, Contract, Language

RUBRIC = "reading-module-1"
CONTRACT_VERSION = "1.0.0"
BLUEPRINT_VERSION = "1.0.0"
Id = Annotated[str, Field(pattern=r"^[a-zA-Z0-9][a-zA-Z0-9_-]{0,79}$")]
Text = Annotated[str, Field(min_length=1, max_length=6000)]
Competency = Literal["R01", "R02", "R03", "R04", "R05", "R06", "R07", "R08", "R09"]
Family = Literal[
    "MULTIPLE_CHOICE",
    "TRUE_FALSE_NOT_GIVEN",
    "MATCHING_HEADINGS",
    "SENTENCE_COMPLETION",
    "SHORT_ANSWER",
    "REFERENCE_IDENTIFICATION",
]
ExtractiveFamily = Literal["SENTENCE_COMPLETION", "SHORT_ANSWER"]
EXTRACTIVE = frozenset(("SENTENCE_COMPLETION", "SHORT_ANSWER"))


class Paragraph(Contract):
    id: Id
    text: Text


class Passage(Contract):
    id: Id
    ordinal: Literal[1, 2]
    target_band: Band
    genre: Id
    topic: Text
    reading_purpose: Id
    title: Text | None
    word_count: int
    paragraphs: list[Paragraph]

    @property
    def text(self):
        return "\n\n".join(paragraph.text for paragraph in self.paragraphs)


class Span(Contract):
    id: Id
    passage_id: Id
    paragraph_id: Id
    start: int
    end: int
    text: Text


class Option(Contract):
    id: Id
    text: Text


class Options(Contract):
    options: list[Option]


class MatchingResponse(Contract):
    group_id: Id
    paragraph_id: Id


class ReferenceResponse(Options):
    expression: Span


class ExtractiveResponse(Contract):
    max_words: int


class Unit(Contract):
    id: Id
    passage_id: Id
    target_band: Band
    competency: Competency
    prompt: Text


class MultipleChoice(Unit):
    family: Literal["MULTIPLE_CHOICE"]
    response: Options


class TrueFalseNotGiven(Unit):
    family: Literal["TRUE_FALSE_NOT_GIVEN"]
    response: Options


class MatchingHeading(Unit):
    family: Literal["MATCHING_HEADINGS"]
    response: MatchingResponse


class SentenceCompletion(Unit):
    family: Literal["SENTENCE_COMPLETION"]
    response: ExtractiveResponse


class ShortAnswer(Unit):
    family: Literal["SHORT_ANSWER"]
    response: ExtractiveResponse


class ReferenceIdentification(Unit):
    family: Literal["REFERENCE_IDENTIFICATION"]
    response: ReferenceResponse


ScoringUnit = Annotated[
    MultipleChoice
    | TrueFalseNotGiven
    | MatchingHeading
    | SentenceCompletion
    | ShortAnswer
    | ReferenceIdentification,
    Field(discriminator="family"),
]


class HeadingGroup(Contract):
    id: Id
    passage_id: Id
    reuse_headings: bool
    options: list[Option]


class PublicModule(Contract):
    language: Language
    target_band: Band | None
    blueprint_id: Id
    blueprint_version: str
    passages: list[Passage]
    scoring_units: list[ScoringUnit]
    groups: list[HeadingGroup]


class Evidence(Contract):
    anchors: list[Span]
    searched_paragraph_ids: list[Id]
    support_absent: Text | None
    contradiction_absent: Text | None


class Normalization(Contract):
    ignore_case: bool
    surrounding_punctuation: str


class PrivateAnswer(Contract):
    unit_id: Id
    answer: Id | list[Text]
    justification: Text
    evidence: Evidence
    normalization: Normalization | None


class GenerationMetadata(Contract):
    replaces_candidate_id: Id | None
    rationale: Text


class Candidate(Contract):
    candidate_id: Id
    skill_version: str
    contract_id: Literal["reading-module-candidate"]
    contract_version: Literal["1.0.0"]
    public: PublicModule
    private_answers: list[PrivateAnswer]
    generation: GenerationMetadata


ReviewDimension = Literal[
    "cefr",
    "competency",
    "distractors",
    "leakage",
    "fairness",
    "topic",
    "writing_burden",
    "external_knowledge",
    "clarity",
    "independence",
    "not_given",
]


class ReviewFinding(Contract):
    dimension: ReviewDimension
    affected_ids: list[Id]
    reason: Text


class ReviewedUnit(Contract):
    unit_id: Id
    answer: Text | None
    evidence: Evidence | None
    ambiguous: bool
    unanswerable: bool
    external_knowledge: bool


class ReviewQuality(Contract):
    cefr_plausible: bool
    competency_fit: bool
    distractors_plausible: bool
    free_of_cross_item_leakage: bool
    fair_and_accessible: bool
    topic_and_genre_fit: bool
    writing_burden_appropriate: bool
    passages_independent: bool


class Review(Contract):
    contract_id: Literal["reading-module-review"]
    contract_version: Literal["1.0.0"]
    units: list[ReviewedUnit]
    quality: ReviewQuality
    findings: list[ReviewFinding]


class Answered(Contract):
    status: Literal["answered"]
    answer: Annotated[str, Field(min_length=1, max_length=300)]


class Skipped(Contract):
    status: Literal["learner_skipped"]


class Missing(Contract):
    status: Literal["technically_missing"]


LearnerResponse = Annotated[Answered | Skipped | Missing, Field(discriminator="status")]


class StageRequest(Contract):
    stage: int = Field(ge=1, le=4)


class StageSubmission(Contract):
    delivery_id: UUID = Field(strict=False)
    responses: Annotated[dict[Id, LearnerResponse], Field(max_length=8)]


Classification = Literal[
    "strong", "strong_unsupported", "supported", "weak", "indeterminate", "screening"
]


class ModuleEvidence(Contract):
    stage: int
    band: Band | None
    passage_bands: list[Band]
    passage_scores: list[int]
    passage_answered: list[int] | None = Field(default=None, exclude_if=lambda value: value is None)
    total_correct: int
    classification: Classification
    supported: bool
    competencies_sampled: list[Competency]
    competencies_correct: list[Competency]
    competency_groups_supported: list[list[Competency]]
    competency_groups_not_supported: list[list[Competency]]


class AssessmentVersions(Contract):
    rubric_version: str
    skill_version: str
    skill_hash: str
    blueprint_version: str
    blueprint_hashes: dict[str, str]
    competency_version: str
    competency_hash: str
    output_contract_version: str
    routing_policy: str
    scoring_policy: str


class ReadingResult(Contract):
    label: Literal["Provisional reading estimate"] = "Provisional reading estimate"
    status: Literal["supported", "below_a1", "inconclusive"]
    level: Band | None
    modules: list[ModuleEvidence]
    reasons: list[str]
    limitation: str
    routing_policy: str
    scoring_policy: str
    assessment_versions: AssessmentVersions | None = Field(
        default=None, exclude_if=lambda value: value is None
    )
    fixture: bool


class ReadingView(Contract):
    stage: int
    state: Literal[
        "ready_to_assign",
        "in_progress",
        "technically_missing",
        "configuration_unavailable",
        "complete",
        "archived",
    ]
    completed_units: int
    max_units: Literal[32] = 32
    delivery_id: UUID | None = None
    module: PublicModule | None = None
    result: ReadingResult | None = None
