"""Build the pinned technical summary and safe, report-time learning feedback."""

import re

from app.assessment import provider
from app.assessment.writing import ai, fixtures, policy, validation, views
from app.assessment.writing.skill import SkillError


def stop_reason(decision):
    return (
        decision.reason
        if decision.reason
        in {
            "coverage_met",
            "budget_exhausted",
            "learner_stopped",
            "unresolved_disagreement",
            "affirmative_below_a1",
            "technical_failure",
        }
        else "more_evidence_needed"
    )


def compile_report(skill, attempt, decision, rows, *, detailed_feedback=True):
    config = attempt["config"]
    scope = attempt["support_language"]
    samples = [r for r in rows if r["decision"] and r["blueprint_key"] != "screening"]
    usable = [r for r in samples if not r["decision"]["unresolved"]]
    dimensions = {}
    competencies = {}
    for dimension in skill.dimensions:
        items = [
            next(x for x in r["decision"]["rating"]["dimensions"] if x["dimension_id"] == dimension)
            for r in usable
        ]
        performances = {x["performance"] for x in items} - {"insufficient"}
        performance = (
            "contradictory"
            if ("dimension", dimension) in decision.conflicts
            else "mixed"
            if (
                ("weak" in performances and performances & policy.POSITIVE)
                or "mixed" in performances
            )
            else next(
                (s for s in ("weak", "adequate", "strong") if s in performances), "insufficient"
            )
        )
        dimensions[dimension] = {
            "level": decision.level
            if performance in policy.POSITIVE
            and any(
                policy.band_at_least(x["demonstrated_level"], decision.level)
                for x in items
                if decision.level
            )
            else None,
            "sufficiency": (
                "sufficient"
                if performance in policy.POSITIVE | {"weak"}
                and any(x["sufficiency"] == "sufficient" for x in items)
                else "limited"
                if performances
                else "none"
            ),
            "performance": performance,
        }
    approved = {}
    for cid in skill.competencies:
        observations = [
            (r, x)
            for r in usable
            for x in r["decision"]["rating"]["competencies"]
            if x["competency_id"] == cid
        ]
        states = {x["status"] for _, x in observations}
        state = (
            "contradictory"
            if ("competency", cid) in decision.conflicts
            or {"demonstrated", "not_demonstrated"} <= states
            else "demonstrated"
            if "demonstrated" in states
            else "not_demonstrated"
            if "not_demonstrated" in states
            else "insufficient"
            if states - {"not_elicited"}
            else "not_elicited"
        )
        competencies[cid] = state
        if state == "contradictory" or not observations:
            continue
        # The public feedback operation receives excerpts and observations only.
        for r, observation in observations:
            operation = r["decision"]["sources"].get(cid, "evaluate")
            rating = r["ratings"][operation]
            for field, kind in (("strengths", "strength"), ("weaknesses", "priority")):
                for entry in observation[field][:1]:
                    for span in entry["anchors"]["span_ids"][:1]:
                        if operation == "independent_evaluation":
                            span = r["decision"].get("independent_spans", {}).get(span, span)
                        eid = fixtures.evidence_id(r["submission_id"], operation, cid, span)
                        approved[eid] = {
                            "competency_id": cid,
                            "kind": kind,
                            "observation": entry["feature"],
                            "quote": rating["spans"][span]["quote"],
                        }
    summary = {
        "schema_version": config["contracts_version"],
        "attempt_id": str(attempt["id"]),
        "snapshot_id": str(attempt["id"]),
        "language": attempt["language"],
        "policy_version": config["policy_version"],
        "status": decision.status,
        "level": decision.level,
        "plausible_range": None,
        "uncertainty": (
            "high"
            if decision.status != "supported"
            else "moderate"
            if any(
                r["decision"]["adjudication_id"] or r["decision"]["rating"]["uncertainty"] != "low"
                for r in usable
            )
            or "contradictory" in competencies.values()
            else "low"
        ),
        "assessment_complete": True,
        "reason_codes": [stop_reason(decision)],
        "uncovered_competencies": list(decision.missing),
        "unresolved_scopes": [
            {"kind": k, "id": v}
            for k, v in sorted(decision.conflicts, key=lambda x: (x[0], x[1] or ""))
        ],
        "dimension_profile": dimensions,
        "evidence": [
            {
                "task_id": r["task_id"],
                "revision_id": r["revision_id"],
                "evaluation_id": r["decision"]["rating"]["evaluation_id"],
                "adjudication_id": r["decision"]["adjudication_id"],
            }
            for r in samples
        ],
    }
    skill.validate("summarize", summary)
    safe_feedback, provenance = (
        feedback(skill, attempt, decision, approved, scope) if detailed_feedback else ([], None)
    )
    report = views.Report(
        status=decision.status,
        level=decision.level,
        reason=decision.reason,
        fixture=ai.fixture_report(config),
        findings=safe_feedback,
        competencies=competencies,
        dimensions={k: v["performance"] for k, v in dimensions.items()},
        samples=[
            views.SampleReview(
                ordinal=r["ordinal"],
                title=r["public"]["title"],
                original=r["original"],
                skipped=r["skipped"],
            )
            for r in rows
        ],
    )
    return summary, report.model_dump(mode="json"), provenance


def feedback(skill, attempt, decision, approved, language):
    if not approved:
        return [], None
    relevant = dict(list(approved.items())[:30])
    config = attempt["config"]
    identity = {
        "schema_version": config["contracts_version"],
        "attempt_id": str(attempt["id"]),
        "support_language": language,
    }
    project = skill.project("feedback", language)

    def validate(output):
        validation.match(output, **identity)
        for group, kind in (("strengths", "strength"), ("priorities", "priority")):
            for finding in output[group]:
                refs = finding["verified_evidence_ids"]
                validation.require(
                    bool(refs)
                    and all(
                        eid in relevant
                        and relevant[eid]["competency_id"] == finding["competency_id"]
                        and relevant[eid]["kind"] == kind
                        for eid in refs
                    ),
                    "Unverified learner feedback",
                )
                validation.require(
                    not re.search(
                        r"\b(?:[ABC][12]|IELTS)\b",
                        finding["text"] + " " + finding.get("exercise", ""),
                    ),
                    "Feedback may not classify",
                )

    def fixture():
        eid, evidence = next(iter(relevant.items()))
        strength = {
            "competency_id": evidence["competency_id"],
            "verified_evidence_ids": [eid],
            "text": "The reader can identify a useful detail."
            if language == "en"
            else "Le lecteur peut repérer un détail utile.",
        }
        return {**identity, "strengths": [strength], "priorities": [], "limitations": []}

    try:
        response = ai.run(
            skill,
            config,
            "feedback",
            project,
            {
                "identity": identity,
                "evidence": relevant,
                "summary": {
                    "status": decision.status,
                    "scope": "written production and interaction",
                    "limitations": stop_reason(decision),
                },
            },
            validate,
            fixture=fixture,
        )
    except (provider.ProviderError, SkillError) as exc:
        return [], {
            **getattr(exc, "provenance", {}),
            "error": getattr(exc, "code", "invalid_feedback"),
        }
    findings = []
    for group, kind in (("strengths", "strength"), ("priorities", "priority")):
        for entry in response.value[group]:
            findings.append(
                views.Finding(
                    kind=kind,
                    competency=entry["competency_id"],
                    text=entry["text"],
                    exercise=entry.get("exercise"),
                    examples=[relevant[eid]["quote"] for eid in entry["verified_evidence_ids"]],
                )
            )
    return findings, response.provenance
