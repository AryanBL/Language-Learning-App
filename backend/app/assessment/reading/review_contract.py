"""Current independent review response and educational findings."""

from typing import Literal

from pydantic import Field, model_validator

from .authoring import IndependentSolve
from .contracts import (
    Contract,
    QuestionRelationship,
    ReviewDimension,
    ReviewQuality,
    ReviewSeverity,
    Text,
)
from .draft_contracts import Ref

DifficultyScope = Literal["passage", "local", "question"]


class Finding(Contract):
    dimension: ReviewDimension | Literal["difficulty"]
    severity: ReviewSeverity
    affected: list[Ref]
    reason: Text
    evidence: list[Ref] = Field(default_factory=list)
    scope: DifficultyScope | None = None
    intended_difficulty: str | None = None
    estimated_difficulty: str | None = None
    reading_operation: str | None = None
    relationship: QuestionRelationship | None = None

    @model_validator(mode="after")
    def actionable(self):
        if not self.affected:
            raise ValueError("finding must name an affected passage, question, or group")
        # Only a blocking difficulty verdict needs the full structured
        # justification. Advisory difficulty notes are advisory warnings and must
        # not turn into contract failures just because they are brief.
        if self.dimension == "difficulty" and self.severity != "advisory":
            missing = [
                name
                for name in (
                    "scope",
                    "intended_difficulty",
                    "estimated_difficulty",
                    "reading_operation",
                )
                if getattr(self, name) in (None, "")
            ]
            if missing:
                raise ValueError("difficulty finding lacks " + ",".join(missing))
        return self


class Criticism(Contract):
    quality: ReviewQuality
    findings: list[Finding]


class Review(IndependentSolve, Criticism):
    pass
