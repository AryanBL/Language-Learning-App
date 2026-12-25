"""Severity-aware review contract for reading skill 2.6.0.

The solver response is the same independent solve used by earlier versions;
only the finding contract changes. Findings are actionable at the item or
group level and severity is explicit, so the backend never has to infer
blocking status from an overall boolean.
"""

from typing import Annotated, Literal

from pydantic import Field, model_validator

from .contracts import Contract, ReviewDimension, Text
from .draft_contracts import Ref
from .draft_contracts_v2 import Review as SolvedReview

Severity = Literal["critical", "major", "minor"]
DifficultyScope = Literal["passage", "local", "question"]


class Finding(Contract):
    dimension: ReviewDimension | Literal["difficulty"]
    severity: Severity
    affected: list[Ref]
    reason: Text
    evidence: list[Ref] = Field(default_factory=list)
    scope: DifficultyScope | None = None
    intended_difficulty: str | None = None
    estimated_difficulty: str | None = None
    reading_operation: str | None = None

    @model_validator(mode="after")
    def actionable(self):
        if not self.affected:
            raise ValueError("finding must name an affected passage, question, or group")
        # Only a blocking difficulty verdict needs the full structured
        # justification. Minor difficulty notes are advisory warnings and must
        # not turn into contract failures just because they are brief.
        if self.dimension == "difficulty" and self.severity != "minor":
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


class Review(SolvedReview):
    findings: list[Finding]
