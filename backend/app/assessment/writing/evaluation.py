"""Blind rating, scope-specific adjudication and validated evidence projection."""

from copy import deepcopy
from uuid import uuid4

from app.assessment.writing import ai, fixtures, policy, validation


def sample(skill, assignment, decision):
    return policy.Sample(
        assignment["blueprint_key"],
        skill.families[assignment["family"]]["mode"],
        bool(assignment["public"]["materials"]),
        decision["rating"],
        tuple((s["kind"], s["id"]) for s in decision["unresolved"]),
        decision["floor_confirmed"]
        if "task_floor" in decision["rating"]["flags"]
        else decision["independent"],
    )


def evaluate(skill, config, operation, assignment, submission):
    private = assignment["private"]
    text = submission["original"]
    ids = {
        "schema_version": config["contracts_version"],
        "evaluation_kind": "primary" if operation == "evaluate" else "independent",
        "evaluation_id": str(uuid4()),
        "task_id": assignment["task_id"],
        "revision_id": assignment["revision_id"],
        "response_id": str(submission["id"]),
        "language": assignment["language"],
        "rubric_version": private["rubric_version"],
        "competency_version": private["competency_version"],
        "instructions_version": config["evaluation_instructions_version"],
    }
    projected = skill.project(
        operation,
        assignment["language"],
        ids=[x["competency_id"] for x in private["opportunities"]],
    )
    spans = {}

    def check(value):
        validated = validation.rating(
            skill, operation, value, ids, private, text, submission["skipped"]
        )
        spans.update(validated)

    def offline():
        return fixtures.rate(
            skill,
            ids,
            private,
            text,
            submission["skipped"],
            fixture=ai.selected_provider(config, operation) == "fixture",
        )

    if submission["skipped"] or not (text or "").strip():
        value = offline()
        check(value)
        return value, spans, {"provider": "backend", "manifest": projected["manifest"]}
    result = ai.run(
        skill,
        config,
        operation,
        projected,
        {
            "identity": ids,
            "public_task": assignment["public"],
            "approved_requirements": private["requirements"],
            "approved_opportunities": private["opportunities"],
            "opportunity_ceiling": private["target_level"],
            "floor_flag": (
                "For A1 only, task_floor requires recognizable original target-language "
                "fragments and sufficient anchored evidence of a communicative shortfall under "
                "accessible conditions. Rule out misunderstanding, insufficient opportunity and "
                "copied or irrelevant text. It is not a classification."
            ),
            "original_response": text,
        },
        check,
        fixture=offline,
    )
    return result.value, spans, result.provenance


def adjudicate(skill, config, assignment, submission, first, second, scopes):
    ids = {
        "schema_version": config["contracts_version"],
        "task_id": assignment["task_id"],
        "revision_id": assignment["revision_id"],
        "response_id": str(submission["id"]),
        "adjudication_id": str(uuid4()),
        "primary_evaluation_id": first["payload"]["evaluation_id"],
        "independent_evaluation_id": second["payload"]["evaluation_id"],
    }
    competency_ids = {s["id"] for s in scopes if s["kind"] == "competency"}
    for scope in scopes:
        if scope["kind"] == "dimension":
            competency_ids.update(skill.dimensions[scope["id"]]["competencies"])
    private = assignment["private"]
    projected = skill.project(
        "adjudicate",
        assignment["language"],
        scopes=scopes,
        ids=competency_ids & {x["competency_id"] for x in private["opportunities"]},
    )
    allowed = {r["id"] for r in private["requirements"]}
    sources = {r["payload"]["evaluation_id"]: r["spans"] for r in (first, second)}

    def check(value):
        validation.match(value, **ids)
        decisions = value["resolutions"]

        def scope_ids(values):
            return {(s["kind"], s["id"]) for s in values}

        validation.require(
            len(decisions) == len(scopes)
            and scope_ids([x["scope"] for x in decisions]) == scope_ids(scopes),
            "Adjudication scopes did not match",
        )
        for entry in decisions:
            validation.require(
                set(entry["requirement_ids"]) <= allowed
                and all(
                    e["span_id"] in sources.get(e["evaluation_id"], {}) for e in entry["evidence"]
                ),
                "Unverified adjudication evidence",
            )
            if entry["decision"].startswith("uphold"):
                selected = (
                    ids["primary_evaluation_id"]
                    if entry["decision"] == "uphold_primary"
                    else ids["independent_evaluation_id"]
                )
                validation.require(
                    any(e["evaluation_id"] == selected for e in entry["evidence"])
                    or entry["requirement_ids"],
                    "Unanchored adjudication decision",
                )

    result = ai.run(
        skill,
        config,
        "adjudicate",
        projected,
        {
            "identity": ids,
            "disputes": scopes,
            "public_task": assignment["public"],
            "requirements": private["requirements"],
            "opportunities": private["opportunities"],
            "original_response": submission["original"],
            "ratings": [first["payload"], second["payload"]],
        },
        check,
        fixture=lambda: {
            **ids,
            "resolutions": [
                {
                    "scope": scope,
                    "decision": "unresolved",
                    "evidence": [],
                    "requirement_ids": [],
                    "rationale": "Synthetic unresolved dispute.",
                }
                for scope in scopes
            ],
        },
    )
    return result.value, {}, result.provenance


def reconcile(primary, independent, scopes, adjudication):
    verdict = deepcopy(primary["payload"])
    selections = {}
    unresolved = []
    resolutions = (
        {
            (r["scope"]["kind"], r["scope"]["id"]): r["decision"]
            for r in adjudication["payload"]["resolutions"]
        }
        if adjudication
        else {}
    )
    for scope in scopes:
        kind, cid = scope["kind"], scope["id"]
        decision = resolutions.get((kind, cid))
        if decision not in ("uphold_primary", "uphold_independent"):
            unresolved.append(scope)
        if decision != "uphold_independent":
            continue
        alternate = independent["payload"]
        if kind == "sample":
            for key in (
                "sample_level",
                "response_status",
                "sample_sufficiency",
                "sample_performance",
                "uncertainty",
                "flags",
            ):
                verdict[key] = alternate[key]
        else:
            bucket, key = (
                ("competencies", "competency_id")
                if kind == "competency"
                else ("dimensions", "dimension_id")
            )
            verdict[bucket] = [
                next(row for row in alternate[bucket] if row[key] == cid)
                if old[key] == cid
                else old
                for old in verdict[bucket]
            ]
            if kind == "competency" and cid:
                selections[cid] = "independent_evaluation"
    return {
        "rating": verdict,
        "unresolved": unresolved,
        "sources": selections,
        "independent": independent is not None,
        "floor_confirmed": independent is not None
        and all("task_floor" in record["payload"]["flags"] for record in (primary, independent)),
        "adjudication_id": (adjudication["payload"]["adjudication_id"] if adjudication else None),
    }
