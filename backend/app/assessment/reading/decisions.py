"""Deterministic review acceptance and refinement decisions."""

from collections.abc import Iterable
from dataclasses import dataclass, field


@dataclass(frozen=True)
class FindingRef:
    code: str
    target: str | None = None
    severity: str | None = None

    @property
    def blocking(self) -> bool:
        return self.severity in {"critical", "major"}


def blocking_findings(findings: Iterable[FindingRef]) -> list[FindingRef]:
    return [finding for finding in findings if finding.blocking]


def warnings(findings: Iterable[FindingRef]) -> list[str]:
    return [finding.code for finding in findings if finding.severity == "minor"]


def review_quality_issues(quality: dict, findings: Iterable[dict]) -> list[str]:
    """Require every negative quality summary to be explained by a finding.

    Structured findings are authoritative. A false quality boolean with no
    matching dimension finding is an unexplained reviewer contradiction, so it
    is a recoverable review-contract failure rather than an educational
    rejection or an advisory warning. A negative flag explained by a minor
    finding remains non-blocking.
    """
    dimensions = {
        "cefr_plausible": "cefr",
        "competency_fit": "competency",
        "distractors_plausible": "distractors",
        "free_of_cross_item_leakage": "leakage",
        "fair_and_accessible": "fairness",
        "topic_and_genre_fit": "topic",
        "writing_burden_appropriate": "writing_burden",
        "passages_independent": "independence",
    }
    recorded = list(findings)
    issues = []
    for name, dimension in dimensions.items():
        if quality.get(name) is not False:
            continue
        explained = any(
            finding.get("dimension") == dimension
            and str(finding.get("reason", "")).strip()
            and (finding.get("affected") or finding.get("affected_ids"))
            for finding in recorded
        )
        if not explained:
            issues.append(f"review_quality_{name}")
    return issues


def review_contract_issues(findings: Iterable[dict]) -> list[str]:
    """Things that make a review unusable, rather than educationally negative.

    This is deliberately mechanical. The reviewer may be strict; it may not omit
    the explanation needed to act on a blocking verdict.
    """
    issues = []
    for finding in findings:
        severity = finding.get("severity")
        if severity not in {"critical", "major", "minor"}:
            issues.append("finding_severity")
        if not finding.get("affected_ids") and not finding.get("affected"):
            issues.append("finding_target")
        if finding.get("dimension") == "difficulty" and severity != "minor":
            required = (
                "scope",
                "intended_difficulty",
                "estimated_difficulty",
                "reading_operation",
            )
            if any(not finding.get(name) for name in required):
                issues.append("difficulty_actionability")
        if severity in {"critical", "major", "minor"} and not str(
            finding.get("reason", "")
        ).strip():
            issues.append("finding_reason")
    return list(dict.fromkeys(issues))


def difficulty_verdict_issue(difficulty_fit: bool | None, findings: Iterable[dict]) -> str | None:
    """A negative boolean without a structured difficulty finding is unusable.

    Older contracts expose only this boolean. Treat the contradiction as a review
    contract failure so the reviewer can explain itself; never turn it directly
    into an educational rejection.
    """
    if difficulty_fit is not False:
        return None
    for finding in findings:
        if finding.get("dimension") != "difficulty":
            continue
        severity = finding.get("severity")
        if severity == "minor":
            continue
        if severity is not None and severity not in {"critical", "major"}:
            continue
        if not str(finding.get("reason", "")).strip():
            continue
        if not (finding.get("affected") or finding.get("affected_ids")):
            continue
        if severity is not None and any(
            not finding.get(name)
            for name in (
                "scope",
                "intended_difficulty",
                "estimated_difficulty",
                "reading_operation",
            )
        ):
            continue
        return None
    return "unsubstantiated_difficulty"


def requires_independent_evidence(provenance: dict[str, str], unit_id: str) -> bool:
    return provenance.get(unit_id) not in {"reviewer_selected", "reviewer_resolved"}


def acceptance(
    findings: Iterable[FindingRef], *, evidence_sources: dict[str, str] | None = None,
) -> dict:
    items = list(findings)
    blocking = blocking_findings(items)
    warnings_ = warnings(items)
    codes = [finding.code for finding in blocking]
    result = {
        "accepted": not blocking,
        "blocking": codes,
        "warnings": warnings_,
    }
    if evidence_sources and any(
        source not in {"reviewer_selected", "reviewer_resolved"}
        for source in evidence_sources.values()
    ):
        result["accepted"] = False
        codes.append("unverified_evidence")
    return result


@dataclass
class ProgressTracker:
    """Stop repeating the same wording-only repair."""

    repeat_before_regenerate: int = 2
    seen: dict[tuple, int] = field(default_factory=dict)

    def observe(self, signature: tuple) -> bool:
        """Return True when refinement should regenerate instead of edit again."""
        self.seen[signature] = self.seen.get(signature, 0) + 1
        return self.seen[signature] > self.repeat_before_regenerate

    def reset(self, targets: Iterable[str] = ()) -> None:
        keep = set(targets)
        self.seen = {
            key: count
            for key, count in self.seen.items()
            if keep.intersection(str(part) for part in key)
        }
