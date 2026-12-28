"""Private deterministic dependencies and a separate, read-only public supplement."""

import re
from copy import deepcopy
from typing import Protocol

from pydantic import Field

from . import authoring as timed
from .contracts import EXTRACTIVE, Contract, Text
from .draft_contracts import DraftParagraph, Ref
from .profiles import is_modern, is_weighted
from .sentences import annotated_passage


class PassageOnly(Contract):
    slot: Ref
    title: Text
    paragraphs: list[DraftParagraph]


class ParagraphRepair(Contract):
    replacements: list[DraftParagraph] = Field(min_length=1, max_length=9)


class GroupsOnly(Contract):
    slot: Ref
    groups: list[timed.Group]


class PassageResponse(Contract):
    passages: list[PassageOnly] = Field(min_length=1, max_length=1)


class QuestionResponse(Contract):
    passages: list[GroupsOnly] = Field(min_length=1, max_length=1)
    questions: list[timed.QuestionDraft]
    rationale: Text


class GenerationResponse(timed.Generation):
    """The slot plan owns immutable labels. The author supplies the reading operations."""


class RefinementResponse(GenerationResponse):
    """Validated after merging the scoped replacement with the preserved source."""


class Retriever(Protocol):
    def search(self, band: str, query: str): ...


class PublicExamples:
    def __init__(self, db):
        self.db = db

    def search(self, band, query):
        # No writes or shared query cache. Only bank-authored public examples.
        with self.db.transaction():
            rows = self.db.execute(
                """SELECT id, public_module->'passages'->0->>'genre' genre,
                public_module->'passages'->0->>'title' title,
                public_module->'scoring_units'->0->>'prompt' prompt
                FROM reading_modules WHERE status='accepted' AND blueprint_id=%s
                AND NOT coalesce((provenance->>'fixture')::boolean,false)
                ORDER BY accepted_at DESC LIMIT 32""",
                (band,),
            ).fetchall()
        return [(str(r["id"]), f"{r['genre']} {r['title']} {r['prompt']}") for r in rows]


def supplement(source: Retriever, ctx, slots, budget=1400):
    query = " ".join(
        [slots[0]["genre"], slots[0]["topic"], *(q["family"] for q in slots[0]["questions"])]
    )
    try:
        examples = source.search(ctx.blueprint_id, query)
        guidance = [
            (f.sources[0], line)
            for f in ctx.instruction_fragments
            if f.role == "families"
            for line in f.content.splitlines()
            if len(line) > 45
        ]
        words = set(re.findall(r"\w+", query.lower()))
        ranked = sorted(
            examples + guidance,
            key=lambda row: -len(words.intersection(re.findall(r"\w+", row[1].lower()))),
        )
        result = []
        seen = set()
        for key, value in ranked:
            size = len(value.encode()) + len(key) + 32
            if value not in seen and size <= budget:
                budget -= size
                seen.add(value)
                result.append({"source": key, "example": value})
            if len(result) == 3:
                break
        return result
    except Exception:
        return []


def packet(details, *, index=None):
    scope = set(details["repair_scope"])
    slot = details["slots"][0]
    prev = details["previous_draft"]
    passage = prev["passages"][0]
    questions = [q for q in prev["questions"] if q["slot"] in scope]
    planned = [q for q in slot["questions"] if q["slot"] in scope]
    groups = {g["ref"] for g in slot["groups"] if scope.intersection(g["questions"])}

    def refs(value):
        if isinstance(value, dict):
            if "paragraph" in value:
                yield value["paragraph"]
            for v in value.values():
                yield from refs(v)
        elif isinstance(value, list):
            for v in value:
                yield from refs(v)

    needed = set(refs(questions))
    if is_weighted(details.get("skill_version")) and any(
        q["slot"] in scope and q.get("difficulty") == "A1" for q in slot["questions"]
    ):
        needed.update(("a", "b"))
    # Judgments require a complete absence/contradiction search. Synthesis must
    # see every paragraph so its two anchors can come from distinct ones, and
    # repair of a reviewer disagreement needs the full text to recheck the key.
    modern = is_modern(details.get("skill_version"))
    full = (
        modern
        or passage["slot"] in scope
        or any("judgment" in q for q in questions)
        or any(q.get("competency") == "R09" for q in planned)
        or any(q.get("family") == "REFERENCE_IDENTIFICATION" for q in planned)
        or any(
            defect["code"]
            in {
                "reference_context",
                "reference_target",
                "synthesis_span",
                "review_disagreement",
                "duplicate_prompt",
                "difficulty_mix",
            }
            for defect in details.get("defects", ())
        )
    )
    part = {
        **passage,
        "groups": [g for g in passage["groups"] if g["ref"] in groups],
        "paragraphs": [p for p in passage["paragraphs"] if full or p["ref"] in needed],
    }
    plan = {
        **slot,
        "questions": [q for q in slot["questions"] if q["slot"] in scope],
        "groups": [g for g in slot["groups"] if g["ref"] in groups],
    }
    packet = {
        **details,
        "slots": [plan],
        "previous_content": [],
        "previous_draft": {"passages": [part], "questions": questions},
    }
    if modern:
        packet["sentences"] = annotated_passage(
            {p["ref"]: p["text"] for p in part["paragraphs"]},
            index=index.sentences if index is not None else None,
        )
        if index is not None:
            packet.update(index.packet())
    dependencies = [
        row for row in details.get("question_dependencies", ())
        if row["relationship"] != "shared_evidence" and scope.intersection(row["slots"])
    ]
    packet["question_dependencies"] = dependencies
    related = set().union(*(row["slots"] for row in dependencies))
    for defect in details.get("defects", ()):
        if isinstance(observed := defect.get("observed"), dict):
            related.update(observed.get("affected_slots", ()))
    if related - scope:
        fixed = [q for q in prev["questions"] if q["slot"] in related - scope]
        packet["fixed_questions"] = [
            {key: value for key, value in question.items()
             if key in {"slot", "family", "prompt", "options", "group"}}
            for question in fixed
        ]
        fixed_groups = {q.get("group") for q in fixed}
        packet["fixed_group_banks"] = [g for g in passage["groups"] if g["ref"] in fixed_groups]
    if any(q["family"] in EXTRACTIVE for q in plan["questions"]):
        fixed_questions = [q for q in prev["questions"] if q["slot"] not in scope]
        fixed_groups = [g for g in passage["groups"] if g["ref"] not in groups]
        packet["fixed_visible_text"] = list(
            dict.fromkeys(
                [
                    *(q["prompt"] for q in fixed_questions),
                    *(option["text"] for q in fixed_questions for option in q.get("options", ())),
                    *(g["instructions"] for g in fixed_groups if g.get("instructions")),
                    *(header for g in fixed_groups for header in g["headers"]),
                    *(option["text"] for g in fixed_groups for option in g["options"]),
                ]
            )
        )
    return deepcopy(packet)
