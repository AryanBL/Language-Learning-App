"""Resolve a typed reading draft without changing its educational decisions."""

import re
from dataclasses import dataclass, field
from hashlib import sha256
from typing import Any

from app.assessment.reading.contracts import (
    CONTRACT_VERSION,
    Candidate,
    Evidence,
    Review,
)
from app.assessment.reading.defects import Defect, DraftFailure
from app.assessment.reading.draft_contracts import (
    AbsenceEvidence,
    DraftExtractive,
    DraftMatching,
    DraftReference,
    DraftTFNG,
    Excerpt,
    GenerationDraft,
    ReviewDraft,
    ReviewedTFNG,
    TextEvidence,
    UnsolvedQuestion,
)
from app.assessment.reading.skill import Allocation, ReadingSkillContext
from app.assessment.reading.text import ReadingError, normalization, word_count
from app.assessment.reading.validation import validate_evidence
from app.footprints import traced

TFNG_LABELS = {
    "en": {"TRUE": "True", "FALSE": "False", "NOT_GIVEN": "Not given"},
    "fr": {"TRUE": "Vrai", "FALSE": "Faux", "NOT_GIVEN": "Non indiqué"},
}


def slot_table(ctx: ReadingSkillContext, allocations: list[Allocation]) -> list[dict]:
    return [
        {
            "slot": f"passage-{letter}",
            "band": spec.band,
            "genre": allocation.genre,
            "topic": allocation.topic,
            "purpose": spec.genre_purposes[allocation.genre],
            "words": spec.words.model_dump(),
            "questions": [
                {"slot": f"q-{letter}-{index}", "family": family, "competency": competency}
                for index, (family, competency) in enumerate(
                    zip(allocation.families, allocation.competencies, strict=True), 1
                )
            ],
        }
        for letter, spec, allocation in zip("ab", ctx.blueprint.specs, allocations, strict=True)
    ]


def failure(code, *, stage="reference_resolution"):
    return DraftFailure(Defect(stage, code))


def indexed(items, attribute):
    result = {getattr(item, attribute): item for item in items}
    if len(result) != len(items):
        raise failure("duplicate_reference")
    return result


def lookup(mapping, reference):
    if reference not in mapping:
        raise failure("invalid_reference")
    return mapping[reference]


def exact_offset(text: str, excerpt: str) -> tuple[int, int]:
    start = text.find(excerpt)
    if start < 0:
        raise failure("excerpt_not_found")
    if text.find(excerpt, start + 1) >= 0:
        # A standalone pronoun can also occur inside another word ("visit it").
        if excerpt.isalpha():
            matches = list(re.finditer(rf"\b{re.escape(excerpt)}\b", text))
            if len(matches) == 1:
                return matches[0].span()
        raise failure("excerpt_ambiguous")
    return start, start + len(excerpt)


def identifier(namespace: str, role: str, *refs: str) -> str:
    digest = sha256(":".join((namespace, role, *refs)).encode()).hexdigest()[:32]
    return f"{role}-{digest}"


@dataclass
class PassageRefs:
    public: dict
    paragraphs: dict[str, dict]
    groups: dict[str, dict] = field(default_factory=dict)
    headings: dict[str, dict[str, dict]] = field(default_factory=dict)

    def span(self, excerpt: Excerpt, span_id: str) -> dict:
        paragraph = lookup(self.paragraphs, excerpt.paragraph)
        start, end = exact_offset(paragraph["text"], excerpt.text)
        return {
            "id": span_id,
            "passage_id": self.public["id"],
            "paragraph_id": paragraph["id"],
            "start": start,
            "end": end,
            "text": excerpt.text,
        }


@dataclass
class QuestionRefs:
    passage: PassageRefs
    public: dict
    options: dict[str, dict]


@dataclass
class Assembly:
    candidate: Candidate
    passages: dict[str, PassageRefs]
    questions: dict[str, QuestionRefs]

    def public_projection(self) -> dict:
        passages = []
        for slot, passage in self.passages.items():
            public = passage.public
            passages.append(
                {
                    "slot": slot,
                    "band": public["target_band"],
                    "genre": public["genre"],
                    "topic": public["topic"],
                    "purpose": public["reading_purpose"],
                    "title": public["title"],
                    "paragraphs": [
                        {"ref": ref, "text": p["text"]} for ref, p in passage.paragraphs.items()
                    ],
                    "heading_groups": [
                        {
                            "ref": ref,
                            "reuse": group["reuse_headings"],
                            "headings": [
                                {"ref": option, "text": value["text"]}
                                for option, value in passage.headings[ref].items()
                            ],
                        }
                        for ref, group in passage.groups.items()
                    ],
                }
            )
        questions = []
        for slot, question in self.questions.items():
            public = question.public
            passage = question.passage
            response = public["response"]
            unit = {
                "slot": slot,
                "family": public["family"],
                "prompt": public["prompt"],
                "competency": public["competency"],
                "passage": next(ref for ref, row in self.passages.items() if row is passage),
            }
            if "group_id" in response:
                unit["group"] = next(
                    ref
                    for ref, group in passage.groups.items()
                    if group["id"] == response["group_id"]
                )
                unit["paragraph"] = self._paragraph_ref(passage, response["paragraph_id"])
            elif "options" in response and public["family"] != "TRUE_FALSE_NOT_GIVEN":
                unit["options"] = [
                    {"ref": ref, "text": item["text"]} for ref, item in question.options.items()
                ]
            if "expression" in response:
                expression = response["expression"]
                unit["expression"] = {
                    "paragraph": self._paragraph_ref(passage, expression["paragraph_id"]),
                    "text": expression["text"],
                }
            if "max_words" in response:
                unit["max_words"] = response["max_words"]
            questions.append(unit)
        return {"passages": passages, "questions": questions}

    @staticmethod
    def _paragraph_ref(passage, paragraph_id):
        return next(ref for ref, row in passage.paragraphs.items() if row["id"] == paragraph_id)

    def entity(self, canonical_id: str | None) -> str | None:
        for slot, question in self.questions.items():
            if question.public["id"] == canonical_id:
                return slot
        for slot, passage in self.passages.items():
            if passage.public["id"] == canonical_id or any(
                entry["id"] == canonical_id
                for entry in (*passage.groups.values(), *passage.paragraphs.values())
            ):
                return slot
        return None


def retained_id(current: dict, previous: dict | None) -> dict:
    if previous is not None and current == previous | {"id": current["id"]}:
        return previous
    return current


def _options(drafts, namespace, slot, previous):
    return {
        ref: retained_id(
            {"id": identifier(namespace, "option", slot, ref), "text": option.text},
            previous.get(ref),
        )
        for ref, option in indexed(drafts, "ref").items()
    }


def _build_passage(draft, slot, ordinal, namespace, previous):
    ref = draft.slot
    paragraphs = {
        label: retained_id(
            {"id": identifier(namespace, "para", ref, label), "text": paragraph.text},
            previous.paragraphs.get(label) if previous else None,
        )
        for label, paragraph in indexed(draft.paragraphs, "ref").items()
    }
    passage = retained_id(
        {
            "id": identifier(namespace, "passage", ref),
            "ordinal": ordinal,
            "target_band": slot["band"],
            "genre": slot["genre"],
            "topic": slot["topic"],
            "reading_purpose": slot["purpose"],
            "title": draft.title,
            "word_count": sum(word_count(para["text"]) for para in paragraphs.values()),
            "paragraphs": list(paragraphs.values()),
        },
        previous.public if previous else None,
    )
    refs = PassageRefs(passage, paragraphs)
    for label, group in indexed(draft.heading_groups, "ref").items():
        headings = _options(
            group.headings,
            namespace,
            f"{ref}:{label}",
            previous.headings.get(label, {}) if previous else {},
        )
        refs.headings[label] = headings
        refs.groups[label] = retained_id(
            {
                "id": identifier(namespace, "group", ref, label),
                "passage_id": passage["id"],
                "reuse_headings": group.reuse,
                "options": list(headings.values()),
            },
            previous.groups.get(label) if previous else None,
        )
    return refs


def _evidence(draft: TextEvidence | AbsenceEvidence, passage, namespace, label):
    if isinstance(draft, AbsenceEvidence):
        return {
            "anchors": [
                passage.span(excerpt, identifier(namespace, "span", label, str(i)))
                for i, excerpt in enumerate(draft.nearby)
            ],
            "searched_paragraph_ids": [
                lookup(passage.paragraphs, ref)["id"] for ref in draft.searched
            ],
            "support_absent": draft.support_absent,
            "contradiction_absent": draft.contradiction_absent,
        }
    return _positive(
        [
            passage.span(excerpt, identifier(namespace, "span", label, str(i)))
            for i, excerpt in enumerate(draft.anchors)
        ]
    )


def _positive(anchors):
    return {
        "anchors": anchors,
        "searched_paragraph_ids": [],
        "support_absent": None,
        "contradiction_absent": None,
    }


def _reference_expression(draft, passage, namespace, slot, old):
    expression = passage.span(draft.expression, identifier(namespace, "expression", slot))
    return retained_id(expression, old.public["response"]["expression"] if old else None)


def _build_question(draft, slot, passage, passage_spec, namespace, language, old):
    ref = draft.slot
    options: dict[str, dict] = {}
    rules = None
    if isinstance(draft, DraftTFNG):
        answer: str | list[str] = draft.judgment.answer
        options = {
            code: {"id": code, "text": title} for code, title in TFNG_LABELS[language].items()
        }
        response: dict = {"options": list(options.values())}
        evidence = _evidence(draft.judgment.evidence, passage, namespace, ref)
    elif isinstance(draft, DraftExtractive):
        # Freeze keys using the same declared rules as learner and reviewer responses.
        answer = [normalization(value, draft.normalization) for value in draft.answer]
        response = {"max_words": passage_spec.extractive_max_words[draft.family]}
        rules = draft.normalization.model_dump()
        evidence = _evidence(draft.evidence, passage, namespace, ref)
    elif isinstance(draft, DraftMatching):
        options = lookup(passage.headings, draft.group)
        answer = lookup(options, draft.answer)["id"]
        response = {
            "group_id": lookup(passage.groups, draft.group)["id"],
            "paragraph_id": lookup(passage.paragraphs, draft.paragraph)["id"],
        }
        evidence = _evidence(draft.evidence, passage, namespace, ref)
    else:
        options = _options(draft.options, namespace, ref, old.options if old else {})
        selected = lookup(options, draft.answer)
        answer = selected["id"]
        response = {"options": list(options.values())}
        if isinstance(draft, DraftReference):
            expression = _reference_expression(draft, passage, namespace, ref, old)
            referent = passage.span(draft.referent, answer)
            if selected["text"] != referent["text"]:
                raise failure("reference_target")
            response["expression"] = expression
            evidence = _positive(
                [
                    expression,
                    referent,
                    *(
                        passage.span(excerpt, identifier(namespace, "span", ref, str(i)))
                        for i, excerpt in enumerate(draft.additional_anchors)
                    ),
                ]
            )
        else:
            evidence = _evidence(draft.evidence, passage, namespace, ref)
    public = retained_id(
        {
            "id": identifier(namespace, "unit", ref),
            "passage_id": passage.public["id"],
            "target_band": passage.public["target_band"],
            "family": draft.family,
            "competency": slot["competency"],
            "prompt": draft.prompt,
            "response": response,
        },
        old.public if old else None,
    )
    return QuestionRefs(passage, public, options), {
        "unit_id": public["id"],
        "answer": answer,
        "justification": draft.justification,
        "evidence": evidence,
        "normalization": rules,
    }


@traced
def assemble(
    draft: GenerationDraft,
    ctx: ReadingSkillContext,
    slots: list[dict],
    candidate_id: str,
    *,
    previous: Assembly | None = None,
    previous_draft: GenerationDraft | None = None,
    replaces: str | None = None,
) -> Assembly:
    raw_passages = indexed(draft.passages, "slot")
    raw_questions = indexed(draft.questions, "slot")
    if raw_passages.keys() != {s["slot"] for s in slots} or raw_questions.keys() != {
        q["slot"] for s in slots for q in s["questions"]
    }:
        raise failure("allocation")
    passages: dict[str, PassageRefs] = {}
    questions: dict[str, QuestionRefs] = {}
    keys = []
    defects: list[Defect] = []
    old_questions = indexed(previous_draft.questions, "slot") if previous_draft else {}
    old_keys = {key.unit_id: key for key in previous.candidate.private_answers} if previous else {}
    for ordinal, (slot, spec) in enumerate(zip(slots, ctx.blueprint.specs, strict=True), 1):
        ref = slot["slot"]
        try:
            passage = _build_passage(
                raw_passages[ref],
                slot,
                ordinal,
                candidate_id,
                previous.passages.get(ref) if previous else None,
            )
        except DraftFailure as exc:
            defects.extend(exc.at(ref).defects)
            continue
        passages[ref] = passage
        count = passage.public["word_count"]
        if not spec.words.includes(count):
            defects.append(
                Defect(
                    "educational_validation",
                    "passage_length",
                    ref,
                    observed=f"{count} words; target {spec.words.target} "
                    f"({spec.words.min}-{spec.words.max})",
                )
            )
        for definition in slot["questions"]:
            qref = definition["slot"]
            try:
                question = raw_questions[qref]
                if question.family != definition["family"]:
                    raise failure("allocation")
                built, key = _build_question(
                    question,
                    definition,
                    passage,
                    spec,
                    candidate_id,
                    ctx.language,
                    previous.questions.get(qref) if previous else None,
                )
                questions[qref] = built
                prior_key = old_keys.get(built.public["id"])
                keys.append(
                    prior_key.model_dump()
                    if prior_key and old_questions.get(qref) == question
                    else key
                )
            except DraftFailure as exc:
                defects.extend(exc.at(qref).defects)
    if defects:
        raise DraftFailure(*defects)
    candidate = Candidate.model_validate(
        {
            "candidate_id": candidate_id,
            "skill_version": ctx.skill_version,
            "contract_id": "reading-module-candidate",
            "contract_version": CONTRACT_VERSION,
            "public": {
                "language": ctx.language,
                "target_band": ctx.blueprint.target_band,
                "blueprint_id": ctx.blueprint_id,
                "blueprint_version": ctx.blueprint_version,
                "passages": [p.public for p in passages.values()],
                "scoring_units": [q.public for q in questions.values()],
                "groups": [group for p in passages.values() for group in p.groups.values()],
            },
            "private_answers": keys,
            "generation": {"rationale": draft.rationale, "replaces_candidate_id": replaces},
        }
    )
    return Assembly(candidate, passages, questions)


def _review_reference(evidence, question, answer):
    anchors = evidence["anchors"]
    expression = question.public["response"]["expression"]
    same_span = expression.keys() - {"id"}
    expressions = [
        anchor for anchor in anchors if all(anchor[key] == expression[key] for key in same_span)
    ]
    targets = [
        anchor
        for anchor in anchors
        if anchor not in expressions and anchor["text"] == answer["text"]
    ]
    if len(expressions) != 1 or len(targets) != 1:
        raise failure("reference_target")
    expressions[0]["id"] = expression["id"]
    targets[0]["id"] = answer["id"]


@traced
def assemble_review(draft: ReviewDraft, assembly: Assembly) -> Review:
    by_slot = indexed(draft.units, "question")
    if by_slot.keys() != assembly.questions.keys():
        raise failure("review_coverage")
    reviewed = []
    units = {unit.id: unit for unit in assembly.candidate.public.scoring_units}
    passages = {passage.id: passage for passage in assembly.candidate.public.passages}
    for ref, question in assembly.questions.items():
        item = by_slot[ref]
        result: dict[str, Any] = {
            "unit_id": question.public["id"],
            "answer": None,
            "evidence": None,
            "ambiguous": False,
            "unanswerable": False,
            "external_knowledge": False,
        }
        try:
            if isinstance(item, UnsolvedQuestion):
                if item.reason != "insufficient_evidence":
                    result[item.reason] = True
            else:
                if item.family != question.public["family"]:
                    raise failure("allocation")
                answer = item.judgment.answer if isinstance(item, ReviewedTFNG) else item.answer
                evidence = _evidence(
                    item.judgment.evidence if isinstance(item, ReviewedTFNG) else item.evidence,
                    question.passage,
                    assembly.candidate.candidate_id,
                    "review:" + ref,
                )
                if item.family in {
                    "MULTIPLE_CHOICE",
                    "MATCHING_HEADINGS",
                    "REFERENCE_IDENTIFICATION",
                }:
                    chosen = lookup(question.options, answer)
                    answer = chosen["id"]
                    if item.family == "REFERENCE_IDENTIFICATION":
                        _review_reference(evidence, question, chosen)
                unit = units[question.public["id"]]
                try:
                    validate_evidence(
                        Evidence.model_validate(evidence), answer, unit, passages[unit.passage_id]
                    )
                except ReadingError as exc:
                    raise failure(str(exc), stage="review_response_evidence") from None
                result.update(answer=answer, evidence=evidence)
        except DraftFailure as exc:
            raise exc.at(ref) from None
        reviewed.append(result)
    entities = {ref: row.public["id"] for ref, row in assembly.passages.items()}
    entities.update({ref: row.public["id"] for ref, row in assembly.questions.items()})
    return Review.model_validate(
        {
            "contract_id": "reading-module-review",
            "contract_version": CONTRACT_VERSION,
            "units": reviewed,
            "quality": draft.quality.model_dump(),
            "findings": [
                {
                    "dimension": finding.dimension,
                    "reason": finding.reason,
                    "affected_ids": [lookup(entities, ref) for ref in finding.affected],
                }
                for finding in draft.findings
            ],
        }
    )


@traced
def repair_scope(defects: list[Defect], slots: list[dict]) -> set[str]:
    affected = {defect.entity for defect in defects}
    return {
        ref
        for passage in slots
        for ref in [passage["slot"], *(question["slot"] for question in passage["questions"])]
        if ref in affected or passage["slot"] in affected or "module" in affected
    }


@traced
def enforce_preservation(previous: GenerationDraft, successor: GenerationDraft, scope: set[str]):
    for old, new in (
        (previous.passages, successor.passages),
        (previous.questions, successor.questions),
    ):
        old_refs, new_refs = [indexed(part, "slot") for part in (old, new)]
        for slot in (old_refs.keys() | new_refs.keys()) - scope:
            if old_refs.get(slot) != new_refs.get(slot):
                raise DraftFailure(Defect("refinement", "refinement_scope", slot))
