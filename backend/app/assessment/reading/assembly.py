"""Resolve a typed reading draft without changing its educational decisions."""

import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from hashlib import sha256
from typing import Any

from app.assessment.reading.contracts import (
    Candidate,
    Evidence,
    Review,
    Span,
)
from app.assessment.reading.defects import Defect, DraftFailure
from app.assessment.reading.draft_contracts import (
    AbsenceEvidence,
    DraftExtractive,
    DraftMatching,
    DraftReference,
    DraftTFNG,
    Excerpt,
    ReviewedTFNG,
    TextEvidence,
    UnsolvedQuestion,
)
from app.assessment.reading.evidence import (
    check_span_location,
    excerpt_locations,
    resolve_excerpt,
    span_conflict,
    span_location,
    span_record,
)
from app.assessment.reading.sentences import Sentence, sentence_index
from app.assessment.reading.skill import (
    Allocation,
    PassagePlan,
    ReadingSkillContext,
)
from app.assessment.reading.text import ReadingError, normalization, resolve_extract, word_count
from app.assessment.reading.validation import validate_evidence
from app.footprints import traced

from . import attempt_log, preflight
from . import authoring as author
from .allocation import expand_slots
from .contracts import MATCHING
from .review_contract import Review as ReviewDraft

TFNG_LABELS = {
    "en": {"TRUE": "True", "FALSE": "False", "NOT_GIVEN": "Not given"},
}
def slot_table(
    ctx: ReadingSkillContext, allocations: list[Allocation] | list[PassagePlan],
) -> list[dict]:
    slots: list[dict] = [
        {
            "slot": f"passage-{letter}",
            "band": spec.band,
            "genre": allocation.genre,
            "topic": allocation.topic,
            "purpose": spec.genre_purposes[allocation.genre],
            "words": spec.words.model_dump(),
            "questions": [
                {
                    "slot": f"q-{letter}-{index}", "family": family, "competency": competency,
                    "difficulty": difficulty, "task": task, "opportunity_id": opportunity_id,
                }
                for index, (family, competency, difficulty, task, opportunity_id) in enumerate(
                    zip(allocation.families, allocation.competencies, allocation.difficulties,
                        allocation.task_ids, allocation.opportunity_ids, strict=True), 1
                )
            ] if isinstance(allocation, Allocation) else [],
        }
        for letter, spec, allocation in zip(
            "ab"[: len(allocations)], ctx.blueprint.specs, allocations, strict=True
        )
    ]
    for slot, spec in zip(slots, ctx.blueprint.specs, strict=True):
        assert spec.paragraphs is not None
        count = spec.paragraphs.max
        slot["word_budget"] = [
            (slot["words"]["min"] + count - 1) // count, slot["words"]["max"] // count,
        ]
    return expand_slots(slots, ctx.blueprint)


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
    locations = excerpt_locations(text, excerpt)
    if len(locations) != 1:
        raise failure("excerpt_ambiguous" if locations else "excerpt_not_found")
    return locations[0]


def identifier(namespace: str, role: str, *refs: str) -> str:
    digest = sha256(":".join((namespace, role, *refs)).encode()).hexdigest()[:32]
    return f"{role}-{digest}"


@dataclass
class PassageRefs:
    public: dict
    paragraphs: dict[str, dict]
    groups: dict[str, dict] = field(default_factory=dict)
    headings: dict[str, dict[str, dict]] = field(default_factory=dict)
    sentences: Mapping[str, Sentence] = field(default_factory=dict)

    def excerpt_paragraph(self, ref: str, stage: str, path: tuple[str | int, ...]) -> dict:
        paragraph = self.paragraphs.get(ref)
        if paragraph is None:
            raise DraftFailure(Defect(
                stage, "invalid_reference", path=(*path, "paragraph"),
                invalid_reference=ref, available_identifiers=tuple(self.paragraphs),
                observed={"classification": "missing_paragraph_identifier",
                          "passage_id": self.public["id"]},
            ))
        return paragraph

    def span(
        self, excerpt: Excerpt, span_id: str, *, stage: str, path: tuple[str | int, ...],
        cited_sentences=(),
    ) -> dict:
        paragraph = self.excerpt_paragraph(excerpt.paragraph, stage, path)
        sentence = self.sentences.get(excerpt.sentence_id) if excerpt.sentence_id else None
        if excerpt.sentence_id and (sentence is None or sentence.paragraph != excerpt.paragraph):
            raise DraftFailure(Defect(
                stage, "invalid_reference", path=(*path, "sentence_id"),
                invalid_reference=excerpt.sentence_id,
                available_identifiers=tuple(
                    ref for ref, row in self.sentences.items() if row.paragraph == excerpt.paragraph
                ),
                expected="Cite a sentence ID from the selected paragraph.",
            ))
        if sentence and (
            sentence.id != excerpt.sentence_id
            or not 0 <= sentence.start < sentence.end <= len(paragraph["text"])
            or paragraph["text"][sentence.start:sentence.end] != sentence.text
        ):
            raise DraftFailure(Defect(
                stage, "invalid_span", path=(*path, "sentence_id"),
                invalid_reference=excerpt.sentence_id,
                observed={"classification": "passage_version_mismatch",
                          "paragraph_ref": excerpt.paragraph},
                expected="Use an identifier from the current frozen passage index.",
            ))
        locations = resolve_excerpt(
            paragraph["text"], excerpt.text, start=sentence.start if sentence else 0,
            end=sentence.end if sentence else None, context=excerpt.context,
        )
        if not locations and sentence and stage == "review_response_evidence":
            # Prefer the named sentence when only optional context is inconsistent.
            scoped = excerpt_locations(
                paragraph["text"], excerpt.text, start=sentence.start, end=sentence.end,
            )
            if not scoped and cited_sentences:
                # The review may have put the wrong sentence ID on an anchor while
                # citing its exact source separately. Every sentence touched by the
                # replacement span must already be in the reviewer's citations.
                allowed = set(cited_sentences)
                scoped = [
                    (start, end) for start, end in excerpt_locations(
                        paragraph["text"], excerpt.text,
                    )
                    if self._cited_location(excerpt.paragraph, start, end, allowed)
                ]
            if len(scoped) == 1:
                locations = scoped
                attempt_log.record(stage, "excerpt-resolved-by-sentence", data={
                    "paragraph": excerpt.paragraph, "supplied_sentence_id": sentence.id,
                    "text": excerpt.text,
                })
        if len(locations) > 1 and sentence is None and excerpt.context is None:
            cited = [
                self.sentences[ref] for ref in cited_sentences if ref in self.sentences
                and self.sentences[ref].paragraph == excerpt.paragraph
            ]
            grounded = [
                (start, end) for start, end in locations
                if any(row.start <= start < end <= row.end for row in cited)
            ]
            if grounded:
                locations = grounded
        if len(locations) != 1:
            other_paragraphs = [
                ref for ref, row in self.paragraphs.items()
                if ref != excerpt.paragraph and excerpt_locations(row["text"], excerpt.text)
            ]
            if locations:
                code, classification = "excerpt_ambiguous", "ambiguous_excerpt"
            elif not excerpt.sentence_id and not excerpt.context and other_paragraphs:
                code, classification = "paragraph_evidence_mismatch", "wrong_paragraph"
            else:
                code, classification = "excerpt_not_found", "text_mismatch"
            raise DraftFailure(Defect(
                stage, code, path=(*path, "text"), invalid_reference=excerpt.paragraph,
                available_identifiers=tuple(self.paragraphs),
                observed={
                    "classification": classification,
                    "passage_id": self.public["id"],
                    "paragraph_id": paragraph["id"],
                    "matching_paragraph_refs": other_paragraphs,
                    "matching_sentence_ids": [
                        ref for ref, row in self.sentences.items()
                        if row.paragraph == excerpt.paragraph
                        and excerpt_locations(row.text, excerpt.text)
                    ],
                    "locations": [list(location) for location in locations],
                },
                expected="Cite the correct paragraph and sentence ID. If the excerpt repeats "
                         "within that sentence, include a longer unique exact context quotation.",
            ))
        start, end = locations[0]
        resolved = self.resolved_span(paragraph, span_id, start, end)
        if resolved["text"] != excerpt.text:
            attempt_log.record(stage, "excerpt-case-resolved", data={
                "paragraph": excerpt.paragraph, "authored": excerpt.text, "span": resolved,
            })
        return resolved

    def _cited_location(self, paragraph, start, end, cited_sentences):
        overlapping = {
            row.id for row in self.sentences.values()
            if row.paragraph == paragraph and row.start < end and start < row.end
        }
        return bool(overlapping) and overlapping <= cited_sentences

    def resolved_span(self, paragraph: dict, span_id: str, start: int, end: int) -> dict:
        return {
            "id": span_id,
            "passage_id": self.public["id"],
            "paragraph_id": paragraph["id"],
            "start": start,
            "end": end,
            "text": paragraph["text"][start:end],
        }

    def describe_span(self, span: Span) -> dict:
        paragraph_ref = next(ref for ref, row in self.paragraphs.items()
                             if row["id"] == span.paragraph_id)
        return span_record(span, self.sentences.values(), paragraph_ref)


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
    preparation: preflight.Preparation | None = None

    def sentence_indexes(self):
        return {passage.public["id"]: passage.sentences for passage in self.passages.values()}

    def public_projection(self) -> dict:
        passages = []
        for slot, passage in self.passages.items():
            public = passage.public
            passages.append(
                {
                    "id": public["id"],
                    "slot": slot,
                    "band": public["target_band"],
                    "genre": public["genre"],
                    "topic": public["topic"],
                    "purpose": public["reading_purpose"],
                    "title": public["title"],
                    "paragraphs": [
                        {"id": p["id"], "ref": ref, "text": p["text"]}
                        for ref, p in passage.paragraphs.items()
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
                "id": public["id"],
                "slot": slot,
                "family": public["family"],
                "prompt": public["prompt"],
                "competency": public["competency"],
                "passage": next(ref for ref, row in self.passages.items() if row is passage),
            }
            if "difficulty" in public:
                unit["difficulty"] = public["difficulty"]
            if "task_id" in public:
                unit["group"] = next(
                    ref for ref, g in passage.groups.items() if g["id"] == public["task_id"]
                )
            if "group_id" in response:
                unit["group"] = next(
                    ref
                    for ref, group in passage.groups.items()
                    if group["id"] == response["group_id"]
                )
                if "paragraph_id" in response:
                    unit["paragraph"] = self._paragraph_ref(passage, response["paragraph_id"])
            elif "options" in response:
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
        if self.candidate.contract_version in ("2.6.0",):
            for row in passages:
                row["groups"] = row.pop("heading_groups")
                for group in row["groups"]:
                    source = self.passages[row["slot"]].groups[group["ref"]]
                    group.update(
                        options=group.pop("headings"),
                        instructions=source["instructions"],
                        headers=source["headers"],
                    )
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


def _options(drafts, namespace, slot, previous, *, shuffle=False):
    options = {
        ref: {
            "id": previous[ref]["id"] if ref in previous
            else identifier(namespace, "option", slot, ref),
            "text": option.text,
        }
        for ref, option in indexed(drafts, "ref").items()
    }
    # IDs hash the candidate UUID, slot and ref, independently of the answer.
    # Preserved IDs also keep unaffected options stable across scoped repairs.
    if shuffle:
        return dict(sorted(options.items(), key=lambda pair: pair[1]["id"]))
    return options


def _build_passage(draft, slot, ordinal, namespace, previous, *, shuffle=False, index=None):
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
    if index is not None:
        if not index.matches(draft.model_dump()):
            raise failure("passage_version_mismatch")
        refs.sentences = index.sentences
    else:
        refs.sentences = sentence_index({label: row["text"] for label, row in paragraphs.items()})
    groups = indexed(draft.groups, "ref")
    if groups.keys() != {g["ref"] for g in slot["groups"]}:
        raise failure("group_coverage")
    for label, group in groups.items():
        family = next((g["family"] for g in slot.get("groups", []) if g["ref"] == label), None)
        if family == "MATCHING_INFORMATION":
            # Paragraph-label banks are fully determined by the passage. Ignore
            # degenerate model labels instead of rejecting a correct question
            # because the boilerplate bank repeated a ref or used a heading text.
            headings = {
                para_ref: retained_id(
                    {
                        "id": identifier(namespace, "option", f"{ref}:{label}", para_ref),
                        "text": para_ref.upper(),
                    },
                    previous.headings.get(label, {}).get(para_ref) if previous else None,
                )
                for para_ref in paragraphs
            }
        else:
            headings = _options(
                group.options,
                namespace,
                f"{ref}:{label}",
                previous.headings.get(label, {}) if previous else {},
                shuffle=shuffle and family != "MATCHING_INFORMATION",
            )
        refs.headings[label] = headings
        refs.groups[label] = retained_id(
            {
                "id": identifier(namespace, "group", ref, label),
                "passage_id": passage["id"],
                "reuse_headings": group.reuse,
                "instructions": group.instructions, "headers": group.headers,
                "options": list(headings.values()),
            },
            previous.groups.get(label) if previous else None,
        )
    return refs


def _canonical_anchors(citations, passage, question_id, stage):
    by_id = {}
    resolved = {}
    for data, reference in citations:
        span = Span.model_validate(data)
        location = span_location(span)
        first_span, first_reference = by_id.setdefault(span.id, (span, reference))
        if span != first_span:
            raise DraftFailure(Defect(
                stage, "conflicting_span", question_id, path=reference["path"],
                observed=span_conflict(
                    question_id,
                    (first_reference, passage.describe_span(first_span)),
                    (reference, passage.describe_span(span)),
                    classification="conflicting_span_id", rule="one_location_per_span_id",
                ),
            ))
        if location in resolved:
            attempt_log.record(stage, "evidence-deduplicated", data={
                "question": question_id, "reference": reference, "span": data,
            })
        resolved.setdefault(location, data)
    return list(resolved.values())


def _excerpt_reference(excerpt, path):
    return {"path": path, **excerpt.model_dump(exclude_none=True)}


def _evidence(
    draft: TextEvidence | AbsenceEvidence, passage, namespace, question_id, *, expression=None,
    stage="reference_resolution", root=("evidence",),
):
    span_label = f"review:{question_id}" if stage == "review_response_evidence" else question_id

    def reference(ref, available, path, identifier_kind):
        if ref not in available:
            raise DraftFailure(Defect(
                stage, "invalid_reference", path=(*root, *path),
                invalid_reference=ref,
                available_identifiers=tuple(available),
                observed={"classification": f"missing_{identifier_kind}_identifier",
                          "passage_id": passage.public["id"]},
            ))
        return available[ref]

    excerpts = draft.nearby if isinstance(draft, AbsenceEvidence) else draft.anchors
    field = "nearby" if isinstance(draft, AbsenceEvidence) else "anchors"
    citations = []
    for index, excerpt in enumerate(excerpts):
        path = (*root, field, index)
        paragraph = passage.paragraphs.get(excerpt.paragraph)
        if (
            expression and paragraph and paragraph["id"] == expression["paragraph_id"]
            and excerpt.text.casefold() == expression["text"].casefold()
            and excerpt.sentence_id is None and excerpt.context is None
        ):
            span = dict(expression)
            try:
                check_span_location(
                    Span.model_validate(span), passage.public["id"], paragraph["text"],
                )
            except ReadingError as exc:
                raise DraftFailure(Defect(
                    stage, str(exc), path=path, observed=exc.observed,
                )) from None
        else:
            span = passage.span(
                excerpt, identifier(namespace, "span", span_label, str(index)),
                stage=stage, path=path, cited_sentences=getattr(draft, "sentence_ids", ()),
            )
        citations.append((span, _excerpt_reference(excerpt, path)))

    if isinstance(draft, AbsenceEvidence):
        return {
            "anchors": _canonical_anchors(citations, passage, question_id, stage),
            "searched_paragraph_ids": [
                reference(ref, passage.paragraphs, ("searched", index), "paragraph")["id"]
                for index, ref in enumerate(draft.searched)
            ],
            "support_absent": draft.support_absent,
            "contradiction_absent": draft.contradiction_absent,
        }

    for index, ref in enumerate(draft.sentence_ids):
        path = ("sentence_ids", index)
        sentence = reference(ref, passage.sentences, path, "sentence")
        paragraph = passage.paragraphs.get(sentence.paragraph)
        if (
            sentence.id != ref or paragraph is None
            or not 0 <= sentence.start < sentence.end <= len(paragraph["text"])
            or paragraph["text"][sentence.start:sentence.end] != sentence.text
        ):
            raise DraftFailure(Defect(
                stage, "invalid_span", path=(*root, *path), invalid_reference=ref,
                observed={
                    "classification": "passage_version_mismatch",
                    "passage_id": passage.public["id"],
                    "paragraph_ref": sentence.paragraph,
                    "sentence_id": ref, "start": sentence.start, "end": sentence.end,
                },
            ))
        span = passage.resolved_span(
            paragraph, identifier(namespace, "span", span_label, ref), sentence.start, sentence.end,
        )
        citations.append((span, {"path": (*root, *path), "sentence_id": ref}))
    return _positive(_canonical_anchors(
        citations, passage, question_id, stage,
    ))


def _positive(anchors):
    return {
        "anchors": anchors,
        "searched_paragraph_ids": [],
        "support_absent": None,
        "contradiction_absent": None,
    }


def _approved_reference(draft, passage, namespace, old, answer, preparation, candidate):
    index = preparation.index
    expression = passage.resolved_span(
        passage.paragraphs[candidate.target.paragraph],
        identifier(namespace, "expression", draft.slot),
        *preflight.target_location(index, candidate.target),
    )
    expression = retained_id(expression, old.public["response"]["expression"] if old else None)
    antecedent = passage.resolved_span(
        passage.paragraphs[candidate.antecedent.paragraph], answer,
        *preflight.mention_location(index, candidate.antecedent),
    )
    context = _evidence(
        TextEvidence(sentence_ids=candidate.context_sentence_ids), passage, namespace, draft.slot,
    )["anchors"]
    anchors = [expression, antecedent, *(
        span for span in context
        if not any(
            span["paragraph_id"] == anchor["paragraph_id"]
            and span["start"] <= anchor["start"] < anchor["end"] <= span["end"]
            for anchor in (expression, antecedent)
        )
    )]
    prompt = preflight.reference_prompt(index, candidate)
    return expression, prompt, _positive(anchors)


def _build_question(
    draft, slot, passage, passage_spec, namespace, old, preparation=None,
):
    ref = draft.slot
    prompt = draft.prompt
    justification = draft.justification
    options: dict[str, dict] = {}
    rules = None
    if isinstance(draft, DraftTFNG | author.WriterClaim):
        answer: str | list[str] = draft.judgment.answer
        labels = TFNG_LABELS["en"]
        if isinstance(draft, author.WriterClaim):
            labels = {"YES": "Yes", "NO": "No", "NOT_GIVEN": "Not given"}
        options = {code: {"id": code, "text": title} for code, title in labels.items()}
        response: dict = {"options": list(options.values())}
        evidence = _evidence(
            draft.judgment.evidence, passage, namespace, ref, root=("judgment", "evidence"),
        )
    elif isinstance(draft, DraftExtractive | author.Gap):
        limit = passage_spec.extractive_max_words[draft.family]
        response = {"max_words": limit}
        rules = draft.normalization.model_dump()
        evidence = _evidence(draft.evidence, passage, namespace, ref)
        sources = [span["text"] for span in evidence["anchors"]]
        canonical = {}
        for value in draft.answer:
            exact = resolve_extract(sources, value)
            if exact is None or not 0 < word_count(exact) <= limit:
                raise DraftFailure(Defect(
                    "reference_resolution", "invalid_extractive_span", ref, path=("answer",),
                    observed={"answer": value, "limit": limit, "evidence": sources},
                    expected="Use a complete, contiguous extract within the supported word limit.",
                ))
            canonical.setdefault(normalization(exact, draft.normalization), exact)
        answer = list(canonical.values())
    elif isinstance(draft, DraftMatching | author.Match):
        if "group" in slot and draft.group != slot["group"]:
            raise failure("allocation")
        options = lookup(passage.headings, draft.group)
        answer = lookup(options, draft.answer)["id"]
        response = {
            "group_id": lookup(passage.groups, draft.group)["id"],
        }
        if isinstance(draft, DraftMatching):
            response["paragraph_id"] = lookup(passage.paragraphs, draft.paragraph)["id"]
        if draft.family == "MATCHING_INFORMATION":
            if list(options) != list(passage.paragraphs) or not any(
                a.paragraph == draft.answer for a in draft.evidence.anchors
            ):
                raise failure("paragraph_choice")
            for label, option in options.items():
                letter = label.upper()
                if option["text"] not in (
                    label,
                    letter,
                    f"Paragraph {letter}",
                ):
                    raise failure("paragraph_choice")
                option["text"] = letter
        evidence = _evidence(draft.evidence, passage, namespace, ref)
        if draft.family == "MATCHING_INFORMATION" and not any(
            a["paragraph_id"] == passage.paragraphs[draft.answer]["id"] for a in evidence["anchors"]
        ):
            raise failure("paragraph_evidence_mismatch")
    else:
        authored_options = draft.options
        if isinstance(draft, DraftReference):
            if preparation is None:
                raise failure("unapproved_reference")
            relation, resolved_options, selected_ref = preparation.reference(draft)
            authored_options = [
                option.model_copy(update={"text": resolved_options[option.ref].text})
                for option in draft.options
            ]
            attempt_log.record("reference_resolution", "reference-spans", data={
                "slot": ref, "opportunity_id": slot["opportunity_id"],
                "target_span_id": relation.id,
                "options": {
                    option: (
                        {"span_id": preflight.span_id(preparation.index, resolved.span),
                         **resolved.span.model_dump()}
                        if resolved.span is not None else
                        {"span_id": None, "text": resolved.text}
                    )
                    for option, resolved in resolved_options.items()
                },
            }, section="Question generation")
        else:
            selected_ref = draft.answer
        options = _options(
            authored_options, namespace, ref, old.options if old else {}, shuffle=True
        )
        selected = lookup(options, selected_ref)
        answer = selected["id"]
        response = {"options": list(options.values())}
        if isinstance(draft, DraftReference):
            expression, prompt, evidence = _approved_reference(
                draft, passage, namespace, old, answer, preparation, relation,
            )
            response["expression"] = expression
        else:
            evidence = _evidence(draft.evidence, passage, namespace, ref)
    public = {
        "id": old.public["id"] if old else identifier(namespace, "unit", ref),
        "passage_id": passage.public["id"],
        "target_band": passage.public["target_band"],
        "family": draft.family,
        **({"task_id": lookup(passage.groups, slot["group"])["id"]} if "group" in slot else {}),
        "competency": slot["competency"],
        "difficulty": slot["difficulty"],
        "prompt": prompt,
        "response": response,
    }
    return QuestionRefs(passage, public, options), {
        "unit_id": public["id"],
        "answer": answer,
        "justification": justification,
        "evidence": evidence,
        "normalization": rules,
    }


def check_draft_allocation(draft, slots):
    """Resolve the response against the allocation, independent of wire order."""
    raw_passages = indexed(draft.passages, "slot")
    raw_questions = indexed(draft.questions, "slot")
    expected_questions = {q["slot"]: q for s in slots for q in s["questions"]}
    for collection, actual, expected in (
        ("passages", raw_passages, {s["slot"] for s in slots}),
        ("questions", raw_questions, expected_questions.keys()),
    ):
        if actual.keys() != expected:
            missing = sorted(expected - actual.keys())
            raise DraftFailure(Defect(
                "reference_resolution", "allocation", missing[0] if missing else None,
                path=(collection,), observed="slot_set",
            ))
    for ref, spec in expected_questions.items():
        question = raw_questions[ref]
        attributes = (
            ("family", "group")
            if isinstance(question, DraftMatching | author.Match)
            else ("family",)
        )
        for attribute in attributes:
            if attribute in spec and getattr(question, attribute, None) != spec[attribute]:
                raise DraftFailure(Defect(
                    "reference_resolution", "allocation", ref, path=("questions", ref, attribute),
                    observed=f"wrong_{attribute}",
                ))
    return raw_passages, raw_questions


@traced
def assemble(
    draft: author.Generation,
    ctx: ReadingSkillContext,
    slots: list[dict],
    candidate_id: str,
    *,
    previous: Assembly | None = None,
    previous_draft: author.Generation | None = None,
    replaces: str | None = None,
    identifier_namespace: str | None = None,
    preparation: preflight.Preparation | None = None,
) -> Assembly:
    namespace = identifier_namespace or candidate_id
    raw_passages, raw_questions = check_draft_allocation(draft, slots)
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
                namespace,
                previous.passages.get(ref) if previous else None,
                shuffle=True,
                index=preparation.index if preparation else None,
            )
        except DraftFailure as exc:
            defects.extend(exc.at(ref).defects)
            continue
        passages[ref] = passage
        for definition in slot["questions"]:
            qref = definition["slot"]
            try:
                question = raw_questions[qref]
                built, key = _build_question(
                    question,
                    definition,
                    passage,
                    spec,
                    namespace,
                    previous.questions.get(qref) if previous else None,
                    preparation,
                )
                if "difficulty" in definition:
                    built.public["difficulty"] = definition["difficulty"]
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
            "contract_version": ctx.skill_version,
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
    return Assembly(candidate, passages, questions, preparation)


def verify_restored_references(draft, assembly):
    preparation = assembly.preparation
    keys = {key.unit_id: key for key in assembly.candidate.private_answers}
    references = {item.slot: item for item in draft.questions if isinstance(item, DraftReference)}
    if set(references) != {
        slot for slot, question in assembly.questions.items()
        if question.public["family"] == "REFERENCE_IDENTIFICATION"
    }:
        raise failure("unapproved_reference")
    for slot, item in references.items():
        question = assembly.questions[slot]
        key = keys[question.public["id"]]
        relation, resolved_options, selected_ref = preparation.reference(item)
        answer = question.options[selected_ref]["id"]
        expression, prompt, evidence = _approved_reference(
            item, question.passage, assembly.candidate.candidate_id, question, answer, preparation,
            relation,
        )
        expected_spans = [span_location(Span.model_validate(span)) for span in evidence["anchors"]]
        if (
            answer != key.answer or expression != question.public["response"]["expression"]
            or prompt != question.public["prompt"] or item.justification != key.justification
            or {ref: option.text for ref, option in resolved_options.items()} != {
                ref: option["text"] for ref, option in question.options.items()
            }
            or expected_spans != [span_location(span) for span in key.evidence.anchors]
        ):
            raise failure("unapproved_reference")


def _review_reference(evidence, question, answer):
    anchors = evidence["anchors"]
    expression = question.public["response"]["expression"]
    passage = question.passage
    expression_span = Span.model_validate(expression)
    source = next(
        (p["text"] for p in passage.paragraphs.values() if p["id"] == expression_span.paragraph_id),
        None,
    )
    check_span_location(expression_span, passage.public["id"], source)

    def contains(anchor, span):
        return (
            anchor["passage_id"] == span["passage_id"]
            and anchor["paragraph_id"] == span["paragraph_id"]
            and anchor["start"] <= span["start"] < span["end"] <= anchor["end"]
        )

    def rejected(reason, count):
        return ReadingError("reference_target", observed={
            "classification": "invalid_semantic_reference", "reason": reason,
            "selected_option_id": answer["id"], "selected_option_text": answer["text"],
            "target_match_count": count,
            "expression": passage.describe_span(expression_span),
        })

    if not any(contains(anchor, expression) for anchor in anchors):
        raise rejected("public_expression_not_cited", 0)
    if answer["text"].casefold() == expression["text"].casefold():
        raise rejected("selected_option_is_expression", 0)

    # Match against the frozen paragraph so a clipped excerpt cannot create a
    # word boundary. Count only occurrences covered by the reviewer's citations.
    targets = []
    pattern = re.compile(rf"(?<!\w){re.escape(answer['text'])}(?!\w)", re.IGNORECASE)
    cited_paragraphs = {anchor["paragraph_id"] for anchor in anchors}
    for paragraph in passage.paragraphs.values():
        if paragraph["id"] not in cited_paragraphs:
            continue
        for match in pattern.finditer(paragraph["text"]):
            target = passage.resolved_span(paragraph, answer["id"], *match.span())
            if any(contains(anchor, target) for anchor in anchors):
                targets.append(target)
    explicit = [
        target for target in targets
        if any(span_location(Span.model_validate(anchor)) ==
               span_location(Span.model_validate(target)) for anchor in anchors)
    ]
    if explicit:
        targets = explicit
    if len(targets) != 1:
        raise rejected("ambiguous_antecedent" if targets else "antecedent_not_cited", len(targets))

    spans = [dict(expression), targets[0]]
    anchors[:] = spans + [anchor for anchor in anchors
                          if not any(contains(anchor, span) for span in spans)]


def _finding_record(finding, entities, evidence_entities, question_slots, index):
    def resolve(field, refs, available, code):
        seen = set()
        for position, ref in enumerate(refs):
            if ref not in available or ref in seen:
                raise DraftFailure(Defect(
                    "review_contract", code, path=("findings", index, field, position),
                    invalid_reference=ref, available_identifiers=tuple(available),
                    observed={"reference": ref, "duplicate": ref in seen},
                ))
            seen.add(ref)
        return [available[ref] for ref in refs]

    if finding.dimension == "leakage" and len(set(finding.affected) & question_slots) < 2:
        raise DraftFailure(Defect(
            "review_contract", "finding_leakage_targets", path=("findings", index, "affected"),
            observed={"affected": finding.affected}, available_identifiers=tuple(question_slots),
        ))
    return {
        **finding.model_dump(exclude={"affected", "evidence"}),
        "affected_ids": resolve("affected", finding.affected, entities, "finding_target"),
        "evidence_ids": resolve(
            "evidence", finding.evidence, evidence_entities, "finding_evidence",
        ),
    }


@traced
def assemble_review(
    draft: ReviewDraft,
    assembly: Assembly,
    *,
    evidence_provenance: dict[str, str] | None = None,
) -> Review:
    by_slot = indexed(draft.units, "question")
    if by_slot.keys() != assembly.questions.keys():
        raise failure("review_coverage")
    reviewed = []
    provenance = evidence_provenance if evidence_provenance is not None else {}
    units = {unit.id: unit for unit in assembly.candidate.public.scoring_units}
    passages = {passage.id: passage for passage in assembly.candidate.public.passages}
    for ref, question in assembly.questions.items():
        item = by_slot[ref]
        result: dict[str, Any] = {
            "unit_id": question.public["id"],
            "answer": None,
            "evidence": None,
            "explanation": item.explanation,
            "confidence": item.confidence,
            "ambiguous": False,
            "unanswerable": False,
            "external_knowledge": False,
        }
        try:
            evaluations = []
            for evaluation in item.option_evaluations:
                if evaluation.option not in question.options:
                    raise DraftFailure(Defect(
                        "review_contract", "review_option_coverage",
                        path=("option_evaluations",),
                        invalid_reference=evaluation.option,
                        available_identifiers=tuple(question.options),
                    ))
                if assembly.preparation is not None and not isinstance(item, UnsolvedQuestion):
                    is_judgment = isinstance(item, ReviewedTFNG | author.ReviewedClaim)
                    chosen = item.judgment.answer if is_judgment else item.answer
                    if chosen in question.options and evaluation.option != chosen:
                        check = evaluation.distractor_check
                        refs = check.evidence_sentence_ids if check else []
                        if (
                            check is None or (not refs and chosen != "NOT_GIVEN")
                            or len(refs) != len(set(refs))
                            or not set(refs) <= question.passage.sentences.keys()
                        ):
                            raise DraftFailure(Defect(
                                "review_contract", "review_option_coverage",
                                path=("option_evaluations", evaluation.option, "distractor_check"),
                                expected="Evaluate the distractor and cite sentence IDs.",
                                invalid_reference=evaluation.option,
                            ))
                evaluations.append(evaluation.model_copy(
                    update={"option": question.options[evaluation.option]["id"]},
                ))
            result["option_evaluations"] = evaluations
            if item.synthesis is not None:
                contributions = []
                for entry in item.synthesis.contributions:
                    if entry.paragraph not in question.passage.paragraphs:
                        raise DraftFailure(Defect(
                            "review_contract", "review_synthesis_context",
                            path=("synthesis", "contributions"),
                            invalid_reference=entry.paragraph,
                            available_identifiers=tuple(question.passage.paragraphs),
                        ))
                    contributions.append(entry.model_copy(update={
                        "paragraph": question.passage.paragraphs[entry.paragraph]["id"],
                    }))
                result["synthesis"] = item.synthesis.model_copy(
                    update={"contributions": contributions},
                )
            if isinstance(item, UnsolvedQuestion):
                reason = "unanswerable" if item.reason == "insufficient_evidence" else item.reason
                result[reason] = True
                result["unsolved_reason"] = item.reason
            else:
                if item.family != question.public["family"]:
                    raise failure("allocation")
                answer = (
                    item.judgment.answer
                    if isinstance(item, ReviewedTFNG | author.ReviewedClaim)
                    else item.answer
                )
                chosen = None
                if item.family in MATCHING | {
                    "VOCABULARY_IN_CONTEXT",
                    "MULTIPLE_CHOICE",
                    "MATCHING_HEADINGS",
                    "REFERENCE_IDENTIFICATION",
                }:
                    if answer not in question.options:
                        raise DraftFailure(Defect(
                            "review_response_evidence", "invalid_reference", ref, path=("answer",),
                            invalid_reference=answer, available_identifiers=tuple(question.options),
                        ))
                    chosen = question.options[answer]
                    answer = chosen["id"]
                unit = units[question.public["id"]]
                limit = question.public["response"].get("max_words")
                if limit and not 0 < word_count(answer) <= limit:
                    raise failure("review_word_limit", stage="review_response_evidence")
                evidence_path: tuple[str, ...]
                if isinstance(item, ReviewedTFNG | author.ReviewedClaim):
                    evidence_draft = item.judgment.evidence
                    evidence_path = ("judgment", "evidence")
                else:
                    evidence_draft = item.evidence
                    evidence_path = ("evidence",)
                evidence = _evidence(
                    evidence_draft, question.passage, assembly.candidate.candidate_id,
                    ref, expression=question.public["response"].get("expression"),
                    stage="review_response_evidence", root=evidence_path,
                )
                try:
                    if item.family == "REFERENCE_IDENTIFICATION":
                        _review_reference(evidence, question, chosen)
                    if item.family == "MATCHING_INFORMATION":
                        paragraph = question.passage.paragraphs[item.answer]
                        if not any(
                            anchor["paragraph_id"] == paragraph["id"]
                            for anchor in evidence["anchors"]
                        ):
                            raise ReadingError("paragraph_evidence_mismatch")
                    validate_evidence(
                        Evidence.model_validate(evidence), answer, unit, passages[unit.passage_id],
                        index=question.passage.sentences if assembly.preparation else None,
                        require_synthesis_span=(
                            item.synthesis is None or item.synthesis.requires_combination
                        ),
                    )
                except ReadingError as exc:
                    raise DraftFailure(Defect(
                        "review_response_evidence", str(exc), path=evidence_path,
                        observed=exc.observed,
                        available_identifiers=tuple(question.passage.paragraphs),
                    )) from None
                provenance[question.public["id"]] = (
                    "reviewer_resolved" if getattr(evidence_draft, "sentence_ids", ())
                    else "reviewer_selected"
                )
                if limit:
                    sources = [span["text"] for span in evidence["anchors"]]
                    exact_answer = resolve_extract(sources, answer)
                    if exact_answer is None or not 0 < word_count(exact_answer) <= limit:
                        raise failure("review_extract_evidence", stage="review_response_evidence")
                    resolved = []
                    for value in getattr(item, "equivalent_answers", ()):
                        exact = resolve_extract(sources, value)
                        if exact is None or not 0 < word_count(exact) <= limit:
                            attempt_log.record("review", "unverified-equivalent-extract", data={
                                "question": ref, "value": value,
                            })
                        else:
                            resolved.append(exact)
                    answer, result["equivalent_answers"] = exact_answer, resolved
                result.update(answer=answer, evidence=evidence)
        except DraftFailure as exc:
            raise exc.at(ref) from None
        # An unsolved or unanswered unit has no reviewer evidence. Record that
        # explicitly instead of silently omitting its provenance.
        provenance.setdefault(question.public["id"], "unavailable")
        reviewed.append(result)
    entities = {ref: row.public["id"] for ref, row in assembly.passages.items()}
    entities.update({ref: row.public["id"] for ref, row in assembly.questions.items()})
    entities.update({
        ref: group["id"] for passage in assembly.passages.values()
        for ref, group in passage.groups.items()
    })
    evidence_entities = entities | {
        ref: paragraph["id"] for passage in assembly.passages.values()
        for ref, paragraph in passage.paragraphs.items()
    } | {ref: ref for passage in assembly.passages.values() for ref in passage.sentences}
    return Review.model_validate(
        {
            "contract_id": "reading-module-review",
            "contract_version": assembly.candidate.contract_version,
            "units": reviewed,
            "quality": draft.quality.model_dump(),
            "findings": [
                _finding_record(finding, entities, evidence_entities, assembly.questions.keys(), i)
                for i, finding in enumerate(draft.findings)
            ],
            "evidence_provenance": [
                {"unit_id": unit_id, "source": source} for unit_id, source in provenance.items()
            ],
        }
    )


@traced
def repair_scope(defects: list[Defect], slots: list[dict]) -> set[str]:
    affected = {defect.entity for defect in defects}
    if "module" in affected:
        return {passage["slot"] for passage in slots}
    for defect in defects:
        if defect.code in {"review_leakage", "review_dependency"} and isinstance(
            defect.observed, dict,
        ):
            affected.update(defect.observed.get("affected_slots", ()))
    return {
        ref
        for passage in slots
        for ref in [passage["slot"], *(question["slot"] for question in passage["questions"])]
        if ref in affected
    }


@traced
def enforce_preservation(
    previous: author.Generation, successor: author.Generation, scope: set[str]
):
    for old, new in (
        (previous.passages, successor.passages),
        (previous.questions, successor.questions),
    ):
        old_refs, new_refs = [indexed(part, "slot") for part in (old, new)]
        if list(old_refs) != list(new_refs):
            raise DraftFailure(Defect("refinement", "refinement_scope", path=("slots",)))
        for slot in old_refs.keys() - scope:
            if old_refs.get(slot) != new_refs.get(slot):
                raise DraftFailure(Defect("refinement", "refinement_scope", slot))
