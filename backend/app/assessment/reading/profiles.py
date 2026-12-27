"""Explicit, versioned acceptance and recovery policies.

Version strings describe what a module was generated with. Decisions about how to
retry, repair, or accept its content belong here so a newer skill version cannot
accidentally inherit an old pilot relaxation (or be excluded from a newer rule).
"""

from dataclasses import dataclass

from .defects import FailureCategory


@dataclass(frozen=True)
class ValidationProfile:
    skill_version: str
    # Structure
    per_paragraph_word_limits: bool
    require_sentence_ids: bool
    # Review contract
    severity_findings: bool
    independent_evidence: bool
    # Recovery
    preserve_candidate_on_review_failure: bool
    difficulty_requires_finding: bool
    max_review_attempts: int
    max_refinements: int
    repeat_before_regenerate: int


MODERN = ValidationProfile(
    skill_version="2.6.0",
    per_paragraph_word_limits=False,
    require_sentence_ids=True,
    severity_findings=True,
    independent_evidence=True,
    preserve_candidate_on_review_failure=True,
    difficulty_requires_finding=True,
    max_review_attempts=3,
    max_refinements=3,
    repeat_before_regenerate=2,
)

def for_skill(skill_version: str | None) -> ValidationProfile:
    if skill_version != MODERN.skill_version:
        from .text import ReadingError

        raise ReadingError("unsupported_reading_skill_version")
    return MODERN


def is_modern(skill_version: str | None) -> bool:
    return skill_version == MODERN.skill_version


def is_weighted(skill_version: str | None) -> bool:
    return skill_version == MODERN.skill_version


def recovery_for(category: FailureCategory) -> str:
    """The default action for a category. A stage may narrow the scope further."""
    return {
        FailureCategory.EXECUTION: "retry_operation",
        FailureCategory.CONTRACT: "normalize_or_retry_contract",
        FailureCategory.STRUCTURAL: "repair_component",
        FailureCategory.EDUCATIONAL: "repair_component",
        FailureCategory.WARNING: "record_warning",
        FailureCategory.BUDGET: "stop_unverified",
    }[category]
