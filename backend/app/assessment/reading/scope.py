"""Private deterministic dependencies and a separate, read-only public supplement."""

import re
from typing import Literal, Protocol

from pydantic import Field

from . import draft_contracts_v2 as timed
from .contracts import Contract, ReviewDimension, Text
from .defects import Defect, DraftFailure
from .draft_contracts import DraftFinding, DraftParagraph, Ref


class PassageOnly(Contract):
    slot: Ref
    title: Text
    paragraphs: list[DraftParagraph]


class GroupsOnly(Contract):
    slot: Ref
    groups: list[timed.Group]


class Passage230(Contract):
    passages: list[PassageOnly] = Field(min_length=1, max_length=1)


class Bank230(Contract):
    passages: list[GroupsOnly] = Field(min_length=1, max_length=1)
    questions: list[timed.QuestionDraft]
    rationale: Text


class Generation230(timed.Generation):
    """The slot plan owns immutable labels. The author supplies the reading operations."""


class Refinement230(Generation230):
    """Validated after merging the scoped replacement with the preserved source."""


class Finding230(DraftFinding):
    dimension: ReviewDimension | Literal["difficulty"]


class Review230(timed.Review):
    difficulty_fit: bool
    findings: list[Finding230]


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


def expand(scope, slots):
    for group in slots[0]["groups"]:
        if scope.intersection(group["questions"]):
            scope.update(group["questions"])
    return scope


def packet(details):
    scope = set(details["repair_scope"])
    slot = details["slots"][0]
    prev = details["previous_draft"]
    passage = prev["passages"][0]
    questions = [q for q in prev["questions"] if q["slot"] in scope]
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
    # Judgments require a complete absence/contradiction search.
    full = passage["slot"] in scope or any("judgment" in q for q in questions)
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
    return {
        **details,
        "slots": [plan],
        "previous_content": [],
        "previous_draft": {"passages": [part], "questions": questions},
    }


def combine_review(current, previous, scope):
    units = {u.question: u for u in current.units}
    if set(units) != scope or len(current.units) != len(scope):
        raise DraftFailure(Defect("review", "review_coverage"))
    return current.model_copy(update={"units": [units.get(u.question, u) for u in previous.units]})
