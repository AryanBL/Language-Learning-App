"""Canonical model, storage and public contracts for module-based reading."""

from datetime import datetime
from typing import Annotated, Literal
from uuid import UUID

from pydantic import BeforeValidator, Field, StrictBool

from app.assessment.contracts import Band, Contract, Language

RUBRIC = "reading-module-1"
CONTRACT_VERSION = "2.6.0"
BLUEPRINT_VERSION = "2.6.0"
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
    "VOCABULARY_IN_CONTEXT",
    "YES_NO_NOT_GIVEN",
    "MATCHING_INFORMATION",
    "MATCHING_FEATURES",
    "MATCHING_SENTENCE_ENDINGS",
    "SUMMARY_COMPLETION",
    "NOTE_COMPLETION",
    "TABLE_COMPLETION",
    "FLOWCHART_COMPLETION",
]
ExtractiveFamily = Literal[
    "SENTENCE_COMPLETION",
    "SHORT_ANSWER",
    "SUMMARY_COMPLETION",
    "NOTE_COMPLETION",
    "TABLE_COMPLETION",
    "FLOWCHART_COMPLETION",
]
GROUP_GAPS = frozenset(
    ("SUMMARY_COMPLETION", "NOTE_COMPLETION", "TABLE_COMPLETION", "FLOWCHART_COMPLETION")
)
MATCHING = frozenset(
    ("MATCHING_HEADINGS", "MATCHING_INFORMATION", "MATCHING_FEATURES", "MATCHING_SENTENCE_ENDINGS")
)
EXTRACTIVE = GROUP_GAPS | {"SENTENCE_COMPLETION", "SHORT_ANSWER"}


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
    paragraph_id: Id | None = Field(default=None, exclude_if=lambda v: v is None)


class ReferenceResponse(Options):
    expression: Span


class ExtractiveResponse(Contract):
    max_words: int


class Unit(Contract):
    difficulty: Literal["FOUNDATION", "CORE", "STRETCH"] | Band | None = Field(
        default=None, exclude_if=lambda v: v is None
    )
    task_id: Id | None = Field(default=None, exclude_if=lambda v: v is None)
    id: Id
    passage_id: Id
    target_band: Band
    competency: Competency
    prompt: Text


class MultipleChoice(Unit):
    family: Literal["MULTIPLE_CHOICE", "VOCABULARY_IN_CONTEXT"]
    response: Options


class TrueFalseNotGiven(Unit):
    family: Literal["TRUE_FALSE_NOT_GIVEN", "YES_NO_NOT_GIVEN"]
    response: Options


class MatchingHeading(Unit):
    family: Literal[
        "MATCHING_HEADINGS",
        "MATCHING_INFORMATION",
        "MATCHING_FEATURES",
        "MATCHING_SENTENCE_ENDINGS",
    ]
    response: MatchingResponse


class SentenceCompletion(Unit):
    family: Literal[
        "SENTENCE_COMPLETION",
        "SUMMARY_COMPLETION",
        "NOTE_COMPLETION",
        "TABLE_COMPLETION",
        "FLOWCHART_COMPLETION",
    ]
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
    instructions: Text | None = Field(default=None, exclude_if=lambda v: v is None)
    headers: list[Text] = Field(default_factory=list, exclude_if=lambda v: not v)
    id: Id
    passage_id: Id
    reuse_headings: bool
    options: list[Option]


class PublicModule(Contract):
    language: Language
    target_band: Band | None
    blueprint_id: Id
    blueprint_version: str
    passages: list[Passage] = Field(min_length=1, max_length=2)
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
    skill_version: Literal["2.6.0"]
    contract_id: Literal["reading-module-candidate"]
    contract_version: Literal["2.6.0"]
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
    "ambiguity",
    "answerability",
    "reference",
    "synthesis",
    "inference",
    "evidence",
    "dependency",
]

QuestionRelationship = Literal[
    "shared_evidence", "semantic_dependency", "answer_leakage", "question_answer_dependency"
]


def _review_severity(value):
    # Saved v2.6.0 reviews used these two names for the same decisions.
    if value == "critical":
        return "blocking"
    if value == "minor":
        return "advisory"
    return value


ReviewSeverity = Annotated[
    Literal["blocking", "major", "advisory"], BeforeValidator(_review_severity)
]


class ReviewFinding(Contract):
    dimension: ReviewDimension | Literal["difficulty"]
    affected_ids: list[Id]
    reason: Text
    severity: ReviewSeverity
    evidence_ids: list[Id] = Field(default_factory=list)
    scope: Literal["passage", "local", "question"] | None = None
    intended_difficulty: str | None = None
    estimated_difficulty: str | None = None
    reading_operation: str | None = None
    relationship: QuestionRelationship | None = None


class DistractorCheck(Contract):
    ruled_out: StrictBool
    evidence_sentence_ids: list[Id] = Field(max_length=12)
    plausible: StrictBool | None = None
    difficulty_appropriate: StrictBool | None = None
    grammatical: StrictBool | None = None
    semantic: StrictBool | None = None


class OptionEvaluation(Contract):
    option: Text
    support: Literal["supported", "contradicted", "not_mentioned"]
    defensible: bool
    partially_correct: bool
    ambiguous: bool
    explanation: Text
    distractor_check: DistractorCheck | None = None


class SynthesisContribution(Contract):
    paragraph: Id
    contribution: Text


class SynthesisEvaluation(Contract):
    requires_combination: bool
    contributions: list[SynthesisContribution] = Field(min_length=1)
    explanation: Text


class ReviewedUnit(Contract):
    unit_id: Id
    answer: Text | None
    evidence: Evidence | None
    explanation: Text
    equivalent_answers: list[Text] = Field(
        default_factory=list, max_length=7, exclude_if=lambda v: not v,
    )
    confidence: Literal["high", "medium", "low"] | None = None
    unsolved_reason: Literal[
        "ambiguous", "unanswerable", "insufficient_evidence", "external_knowledge"
    ] | None = None
    ambiguous: bool
    unanswerable: bool
    external_knowledge: bool
    option_evaluations: list[OptionEvaluation] = Field(default_factory=list)
    synthesis: SynthesisEvaluation | None = None


class ReviewQuality(Contract):
    cefr_plausible: bool
    competency_fit: bool
    distractors_plausible: bool
    free_of_cross_item_leakage: bool
    fair_and_accessible: bool
    topic_and_genre_fit: bool
    writing_burden_appropriate: bool
    passages_independent: bool


class EvidenceProvenance(Contract):
    unit_id: Id
    source: Literal[
        "reviewer_selected", "reviewer_resolved", "unavailable"
    ]


class Review(Contract):
    contract_id: Literal["reading-module-review"]
    contract_version: Literal["2.6.0"]
    units: list[ReviewedUnit]
    quality: ReviewQuality
    findings: list[ReviewFinding]
    evidence_provenance: list[EvidenceProvenance] = Field(default_factory=list)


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


class ModuleEvidence(Contract):
    passage_totals: list[int] | None = Field(default=None, exclude_if=lambda v: v is None)
    outcomes: dict[str, int] | None = Field(default=None, exclude_if=lambda v: v is None)
    submission_reason: str | None = Field(default=None, exclude_if=lambda v: v is None)
    stage: int
    band: Band | None
    passage_bands: list[Band]
    passage_scores: list[int]
    passage_answered: list[int] | None = Field(default=None, exclude_if=lambda value: value is None)
    total_correct: int
    competencies_sampled: list[Competency]
    competencies_correct: list[Competency]
    competencies_assessed: list[Competency]
    competencies_unassessed: list[Competency]


class AssessmentVersions(Contract):
    timing_policy: str | None = Field(default=None, exclude_if=lambda v: v is None)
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


class DifficultyCount(Contract):
    correct: int
    total: int


class WeightedBandCount(DifficultyCount):
    weight: int


class WeightedEvidence(Contract):
    correct: int
    valid: int
    reason: Literal["manual", "timeout"]
    points: int
    max_points: int
    difficulty: dict[Band, WeightedBandCount]
    placement: Band


class ReadingResult(Contract):
    result_version: Literal[3] = 3
    weighted: WeightedEvidence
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


class Resource(Contract):
    title: Text
    url: Text
    practice: Text


class Feedback(Contract):
    summary: Text
    strengths: list[Text] = Field(max_length=5)
    next_steps: list[Text] = Field(min_length=1, max_length=5)
    resources: list[Resource] = Field(max_length=3)


class ReportView(Contract):
    report_status: Literal["pending", "ready", "failed"] | None = None
    report: Feedback | None = None
    report_error: str | None = None


class ReadingView(ReportView):
    purpose: Literal["base"] = "base"
    waiting_for_content: bool = False
    max_stages: Literal[1] = 1
    version: Literal[5] = 5
    question_count: int = 0
    passage_count: int = 0
    duration_seconds: int | None = None
    started_at: datetime | None = None
    deadline_at: datetime | None = None
    server_now: datetime | None = None
    revision: int = 0
    responses: dict[str, str] = Field(default_factory=dict)
    flagged_unit_ids: list[str] = Field(default_factory=list)
    submission_reason: str | None = None
    stage: int
    state: Literal[
        "ready_to_assign",
        "ready_to_start",
        "evaluating",
        "in_progress",
        "technically_missing",
        "configuration_unavailable",
        "complete",
        "archived",
    ]
    completed_units: int
    max_units: int = 32
    delivery_id: UUID | None = None
    module: PublicModule | dict | None = None
    result: ReadingResult | None = None
