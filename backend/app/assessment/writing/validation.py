"""Check semantics and evidence lineage after validating the skill's JSON contracts."""

import re
import unicodedata
from copy import deepcopy

from app.assessment.writing.skill import Bundle, SkillError, digest


def require(condition, message: str):
    if not condition:
        raise SkillError(message)


def index(rows, field):
    indexed = {row[field]: row for row in rows}
    require(len(indexed) == len(rows), "Duplicate writing evidence or task identifier")
    return indexed


def match(record, **fields):
    require(
        all(record.get(key) == value for key, value in fields.items()),
        "Writing identity or version mismatch",
    )


def normalized(text):
    return " ".join(unicodedata.normalize("NFC", text).casefold().split())


def fingerprint(public):
    return digest(
        [
            normalized(text)
            for text in [
                public["scenario"],
                *public["instructions"],
                *(material["content"] for material in public["materials"]),
            ]
        ]
    )


def prompt_shingles(public):
    """Word triples tolerate punctuation edits in short prompts."""
    text = " ".join(
        [public["scenario"], *public["instructions"], *(m["content"] for m in public["materials"])]
    )
    words = re.findall(r"\w+", normalized(text))
    return set(zip(words, words[1:], words[2:], strict=False))


def near_duplicate(public, originals):
    current = prompt_shingles(public)
    if len(current) < 8:
        return False
    for original in originals:
        other = prompt_shingles(original)
        if len(current & other) / len(current | other) >= 0.8:
            return True
    return False


def task_identity(skill, snapshot, key, family, language, task_id, revision):
    bp, _ = skill.selection(key, family)
    return {
        "task_id": task_id,
        "revision_id": revision,
        "language": language,
        "target_level": bp["target_level"],
        "family_id": family,
        "blueprint_id": bp["id"],
        "blueprint_version": bp["version"],
        "skill_version": snapshot["skill_version"],
        "policy_version": snapshot["policy_version"],
        "rubric_version": snapshot["versions"]["analytic_rubric"],
        "competency_version": snapshot["versions"]["competencies"],
        "taxonomy_version": snapshot["versions"]["task_family"],
    }


def draft_projection(project, operation, identity):
    """Request only authored content. The server owns identifiers and public moves."""
    project = deepcopy(project)
    schema = project["schema"]
    if operation == "refine":
        schema = schema["properties"]["revised_task"]["anyOf"][0]
    fields = schema["properties"]
    for section, omit in (
        (
            "public",
            {
                "schema_version",
                "task_id",
                "revision_id",
                "language",
                "response_length_guidance",
                "instructions",
            },
        ),
        ("private_metadata", {*identity, "schema_version", "intended_use"}),
    ):
        for field in omit:
            del fields[section]["properties"][field]
            fields[section]["required"].remove(field)
    project["instruction"] += (
        "\nReturn the draft subset specified by the response schema. The backend supplies "
        "IDs, versions, language and length guidance. Each requirements[].action becomes "
        "one public instruction VERBATIM: use a direct learner-facing imperative in the "
        "assigned language. Scenario contains background only; never repeat the moves or "
        "word limits there. Explicitly label optional moves. Include every mandatory "
        "competency exactly once. For A1 include a natural W06 linking opportunity. "
        "Omit other supporting opportunities unless clearly elicited. "
        "During repair preserve all public fields outside the finding paths."
    )
    return project


def assemble_draft(output, operation, data, blueprint):
    task = output if operation == "generate" else output["revised_task"]
    if task is None:
        return
    identity = data["identity"]
    public, private = task["public"], task["private_metadata"]
    for key, value in identity.items():
        private.setdefault(key, value)
        if key in ("task_id", "revision_id", "language"):
            public.setdefault(key, value)
    for section in (public, private):
        section.setdefault("schema_version", data["contract_version"])
    private.setdefault("intended_use", data["intended_use"])
    public.setdefault("instructions", [row["action"] for row in private["requirements"]])
    public.setdefault(
        "response_length_guidance",
        {f"{k}_words": v for k, v in blueprint["response"]["recommended_words"].items()},
    )


def candidate(skill: Bundle, output, identity, key):
    skill.validate("generate", output)
    public, private = output["public"], output["private_metadata"]
    match(private, **identity)
    match(public, **{k: identity[k] for k in ("task_id", "revision_id", "language")})
    bp, family = skill.selection(key, private["family_id"])
    require(
        (private["intended_use"] == "screening") == (key == "screening"),
        "Task use differs from blueprint",
    )
    requirements = index(private["requirements"], "id")
    require(any(x["kind"] == "required" for x in requirements.values()), "Missing required move")
    moves = {normalized(x["action"]) for x in requirements.values()}
    require(
        len(moves) == len(requirements) == len(public["instructions"])
        and moves == {normalized(instruction) for instruction in public["instructions"]},
        "Private requirements must quote the public moves",
    )
    opportunities = index(private["opportunities"], "competency_id")
    index(public["materials"], "id")
    mandatory = {c for c, row in opportunities.items() if row["priority"] == "mandatory"}
    require(mandatory == set(bp["mandatory_competencies"]), "Invalid mandatory opportunity map")
    require(
        opportunities.keys() <= set(bp["supporting_competencies"]) | mandatory
        and opportunities.keys() <= set(family["competencies"]),
        "Unexpected opportunity",
    )
    require(
        all(
            len(set(row["requirement_ids"])) == len(row["requirement_ids"])
            and set(row["requirement_ids"]) <= requirements.keys()
            for row in opportunities.values()
        ),
        "Invalid opportunity references",
    )
    match(
        public["response_length_guidance"],
        **{f"{key}_words": value for key, value in bp["response"]["recommended_words"].items()},
    )
    for text in [
        public["title"],
        public["scenario"],
        public["audience"],
        public["purpose"],
        *public["instructions"],
        *(m["label"] for m in public["materials"]),
        *(m["content"] for m in public["materials"]),
    ]:
        require(
            bool(text.strip()) and not re.search(r"https?://|<\s*/?\w+>", text, re.I),
            "Task must be self-contained, plain text",
        )


def pointer(obj, path):
    if path == "":
        return
    require(path.startswith("/") and not re.search(r"~(?![01])", path), "Invalid review path")
    try:
        for part in path[1:].split("/"):
            part = part.replace("~1", "/").replace("~0", "~")
            obj = obj[int(part)] if isinstance(obj, list) and part.isdecimal() else obj[part]
    except (TypeError, IndexError, KeyError) as exc:
        raise SkillError("Review path did not resolve") from exc


def review(skill, result, public, private, review_id):
    skill.validate("review", result)
    match(result, review_id=review_id, task_id=public["task_id"], revision_id=public["revision_id"])
    findings = index(result["findings"], "id")
    failed = {k for k, v in result["checks"].items() if v == "fail"}
    require(
        failed == {f["check"] for f in findings.values()}
        and bool(failed) == (result["decision"] != "accepted"),
        "Invalid review disposition",
    )
    for f in findings.values():
        pointer(public, f["public_path"])
        require(
            f["severity"] != "blocking" or result["decision"] == "rejected",
            "Blocking finding requires rejection",
        )
    observed = result["observed_competencies"]
    require(
        len(set(observed)) == len(observed) and set(observed) <= skill.competencies.keys(),
        "Invalid observed competencies",
    )
    if result["decision"] == "accepted":
        require(
            result["observed_level"] == private["target_level"]
            and {p["competency_id"] for p in private["opportunities"]} <= set(observed),
            "Independent review did not corroborate declared opportunities",
        )


def refinement(skill, result, original, review, identity, key):
    skill.validate("refine", result)
    match(
        result,
        task_id=identity["task_id"],
        previous_revision_id=original["public"]["revision_id"],
        review_id=review["review_id"],
        new_revision_id=identity["revision_id"],
    )
    changes = index(result["changes"], "finding_id")
    require(changes.keys() == index(review["findings"], "id").keys(), "Incomplete refinement")
    repaired = result["status"] == "revised"
    require(
        repaired == (result["revised_task"] is not None)
        and repaired == all(x["outcome"] == "addressed" for x in changes.values()),
        "Invalid refinement outcome",
    )
    if repaired:
        candidate(skill, result["revised_task"], identity, key)
        paths = {f["public_path"].split("/")[1] for f in review["findings"] if f["public_path"]}
        if all(f["public_path"] for f in review["findings"]):
            for field, value in original["public"].items():
                if field != "revision_id" and field not in paths:
                    require(
                        result["revised_task"]["public"][field] == value,
                        "Refinement changed an unrelated field",
                    )
        match(
            result["revised_task"]["private_metadata"],
            intended_use=original["private_metadata"]["intended_use"],
        )


def anchor_spans(result, text):
    spans = {}
    for key, span in index(result["spans"], "id").items():
        quote = span["quote"]
        require(bool(quote.strip()), "Blank evidence quote")
        hits = [m.start() for m in re.finditer(re.escape(quote), text)]
        occurrence = span["occurrence"]
        if occurrence is None:
            require(len(hits) == 1, "Missing or ambiguous evidence quote")
            occurrence = 1
        require(0 < occurrence <= len(hits), "Evidence occurrence missing")
        start = hits[occurrence - 1]
        spans[key] = {"start": start, "end": start + len(quote), "quote": quote}
    return spans


def rating(skill: Bundle, operation, result, ids, private, text, skipped):
    skill.validate(operation, result)
    match(result, **ids)
    spans = anchor_spans(result, text or "")
    blank = skipped or not (text or "").strip()
    if blank:
        match(result, response_status="skipped" if skipped else "empty")
        require(not spans, "Blank sample with spans")
    else:
        require(result["response_status"] not in ("skipped", "empty"), "Incorrect response status")
    interpretable = result["response_status"] in ("usable", "partial")
    require("wrong_language" not in result["flags"] or not interpretable, "Wrong language rated")
    require(
        "off_topic" not in result["flags"] or result["response_status"] != "usable",
        "Off-topic evidence cannot support the core communicative demand",
    )
    ceiling = private["target_level"]
    requirements = index(private["requirements"], "id")
    competencies = index(result["competencies"], "competency_id")
    dimensions = index(result["dimensions"], "dimension_id")
    require(
        dimensions.keys() == skill.dimensions.keys()
        and competencies.keys() == index(private["opportunities"], "competency_id").keys(),
        "Evidence coverage differs from approved opportunities",
    )

    def check_anchors(anchors):
        span_ids, req_ids = anchors["span_ids"], anchors["requirement_ids"]
        require(
            set(span_ids) <= spans.keys()
            and set(req_ids) <= requirements.keys()
            and len(set(span_ids)) == len(span_ids),
            "Unknown or repeated evidence reference",
        )
        return [spans[x] for x in span_ids]

    def check_level(level, sufficiency, anchored, performance):
        if level is not None:
            # Individual cues can exceed the task's ceiling. The policy constrains aggregation.
            require(
                interpretable
                and sufficiency == "sufficient"
                and anchored
                and performance in ("strong", "adequate", "mixed"),
                "Unsupported level cue",
            )

    for cid, row in competencies.items():
        status = row["status"]
        if not interpretable or status in ("not_elicited", "insufficient"):
            match(row, demonstrated_level=None, performance="insufficient")
        if status == "not_demonstrated":
            require(
                interpretable
                and row["demonstrated_level"] is None
                and row["weaknesses"]
                and row["performance"] in ("weak", "mixed"),
                "Unfounded competency shortfall",
            )
        if status == "demonstrated":
            require(interpretable and row["strengths"], "Unfounded competency strength")
        if not interpretable or status == "not_elicited":
            require(not (row["strengths"] or row["weaknesses"]), "Unobservable competency finding")
        grounded = False
        for observation in [*row["strengths"], *row["weaknesses"]]:
            found = check_anchors(observation["anchors"])
            grounded |= bool(found)
            omission = (
                observation in row["weaknesses"]
                and spans
                and any(
                    requirements[k]["kind"] == "required"
                    for k in observation["anchors"]["requirement_ids"]
                )
            )
            require(found or omission, "Ungrounded competency finding")
            if observation.get("frequency") in ("recurring", "systematic"):
                ordered = sorted(found, key=lambda span: span["start"])
                require(
                    len(ordered) >= 2
                    and all(a["end"] <= b["start"] for a, b in zip(ordered, ordered[1:])),
                    "Unverified recurring finding",
                )
        check_level(row["demonstrated_level"], row["sufficiency"], grounded, row["performance"])
        require(cid in skill.competencies, "Unknown competency")

    for dimension, row in dimensions.items():
        found = check_anchors(row["anchors"])
        for side in ("strength", "weakness"):
            require(
                all(
                    cid in competencies
                    and skill.competencies[cid]["dimension"] == dimension
                    and competencies[cid][f"{side}es" if side == "weakness" else "strengths"]
                    for cid in row[f"{side}_competencies"]
                ),
                "Dimension links the wrong evidence",
            )
        if not interpretable:
            match(row, demonstrated_level=None, performance="insufficient", sufficiency="none")
        if row["performance"] != "insufficient":
            require(
                found or (spans and row["anchors"]["requirement_ids"]),
                "Dimension lacks original evidence",
            )
        check_level(row["demonstrated_level"], row["sufficiency"], found, row["performance"])
    if not interpretable:
        match(
            result, sample_level=None, sample_performance="insufficient", sample_sufficiency="none"
        )
    if "task_floor" in result["flags"]:
        task_dim = dimensions["task_communication"]
        require(
            ceiling == "A1"
            and interpretable
            and result["sample_performance"] == "weak"
            and result["sample_sufficiency"] == "sufficient"
            and task_dim["performance"] == "weak"
            and task_dim["sufficiency"] == "sufficient"
            and bool(check_anchors(task_dim["anchors"]))
            and any(
                row["status"] == "demonstrated" and row["strengths"]
                for cid, row in competencies.items()
                if cid in {"W07", "W09", "W10"}
            ),
            "Below-A1 cue lacks affirmative fragment and communicative-shortfall evidence",
        )
    if result["sample_level"] is not None:
        from app.assessment.contracts import BANDS

        require(
            result["sample_level"] in BANDS[: BANDS.index(ceiling) + 1],
            "Sample exceeds task opportunity ceiling",
        )
    check_level(
        result["sample_level"], result["sample_sufficiency"], spans, result["sample_performance"]
    )
    if result["sample_performance"] != "insufficient":
        require(bool(spans), "Sample judgment lacks original evidence")
    return spans
