"""Resolve a typed reading draft without changing its educational decisions."""

import re
from dataclasses import dataclass, field, replace
from hashlib import sha256
from typing import Any

from app.assessment.reading.contracts import (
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
from app.assessment.reading.profiles import is_weighted
from app.assessment.reading.sentences import Sentence, sentence_index
from app.assessment.reading.skill import (
    ADAPTIVE_SKILLS,
    FLEXIBLE_SKILLS,
    SCOPED_SKILLS,
    Allocation,
    ReadingSkillContext,
)
from app.assessment.reading.text import ReadingError, normalization, word_count
from app.assessment.reading.validation import validate_evidence
from app.footprints import traced

from . import draft_contracts_v2 as timed
from .allocation import expand_slots
from .contracts import MATCHING

TFNG_LABELS = {
    "en": {"TRUE": "True", "FALSE": "False", "NOT_GIVEN": "Not given"},
}
LEADING_ARTICLE = re.compile(r"^(?:(?:a|an|the)\s+)", re.IGNORECASE)


def same_referent(first: str, second: str) -> bool:
    """Match a referent with its option when only a leading article differs."""

    def normalize(text: str) -> str:
        return LEADING_ARTICLE.sub("", " ".join(text.split())).casefold()

    return normalize(first) == normalize(second)


def slot_table(ctx: ReadingSkillContext, allocations: list[Allocation]) -> list[dict]:
    slots: list[dict] = [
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
        for letter, spec, allocation in zip(
            "ab"[: len(allocations)], ctx.blueprint.specs, allocations, strict=True
        )
    ]
    if ctx.skill_version in SCOPED_SKILLS:
        from .policy_v5 import labels

        for slot, spec in zip(slots, ctx.blueprint.specs, strict=True):
            assert spec.paragraphs is not None
            count = spec.paragraphs.max
            slot["word_budget"] = [
                (slot["words"]["min"] + count - 1) // count,
                slot["words"]["max"] // count,
            ]
            questions = slot["questions"]
            difficulties = (
                [spec.difficulty_bands[q["competency"]] for q in questions]
                if is_weighted(ctx.skill_version)
                else labels(slot["band"], questions)
            )
            for question, difficulty in zip(questions, difficulties, strict=True):
                question["difficulty"] = difficulty
    if ctx.skill_version == "2.2.0":
        for slot in slots:
            questions = slot["questions"]
            # Match the most demanding operation to STRETCH even after block shuffling.
            order = ("R02", "R01", "R06", "R03", "R05", "R07", "R04", "R08", "R09")
            ranked = sorted(questions, key=lambda q: order.index(q["competency"]))
            for question in questions:
                question["difficulty"] = "CORE"
            ranked[0]["difficulty"] = "FOUNDATION"
            ranked[-1]["difficulty"] = "STRETCH"
    return expand_slots(slots, ctx.blueprint) if ctx.blueprint_version == "2.0.0" else slots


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
    sentences: dict[str, Sentence] = field(default_factory=dict)
    timed: bool = False

    def span(self, excerpt: Excerpt, span_id: str) -> dict:
        paragraph = lookup(self.paragraphs, excerpt.paragraph)
        if self.timed and word_count(excerpt.text) >= 4 and excerpt.text not in paragraph["text"]:
            # A verbatim sentence can uniquely identify its source even if the
            # model miscounted paragraph letters. Never guess or edit the quote.
            matches = [p for p in self.paragraphs.values() if excerpt.text in p["text"]]
            if len(matches) == 1:
                paragraph = matches[0]
        text = paragraph["text"]
        try:
            start, end = exact_offset(text, excerpt.text)
        except DraftFailure as exc:
            if not self.timed or str(exc) != "excerpt_not_found":
                raise
            # A reviewer may quote an option using its display capitalization
            # while the passage has it mid-sentence. Accept only one exact,
            # whole-word match and store the passage's own casing.
            found = list(
                re.finditer(rf"(?<!\w){re.escape(excerpt.text)}(?!\w)", text, re.IGNORECASE)
            )
            if len(found) != 1:
                raise
            start, end = found[0].span()
            excerpt = Excerpt(paragraph=excerpt.paragraph, text=text[start:end])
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
            elif "options" in response and public["family"] not in (
                "TRUE_FALSE_NOT_GIVEN",
                "YES_NO_NOT_GIVEN",
            ):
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
        if self.candidate.contract_version in ("2.0.0", *ADAPTIVE_SKILLS):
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
        ref: retained_id(
            {"id": identifier(namespace, "option", slot, ref), "text": option.text},
            previous.get(ref),
        )
        for ref, option in indexed(drafts, "ref").items()
    }
    # IDs hash the candidate UUID, slot and ref, independently of the answer.
    # Preserved IDs also keep unaffected options stable across scoped repairs.
    if shuffle:
        return dict(sorted(options.items(), key=lambda pair: pair[1]["id"]))
    return options


def _build_passage(draft, slot, ordinal, namespace, previous, *, shuffle=False):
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
    v3 = isinstance(draft, timed.PassageDraft)
    refs = PassageRefs(passage, paragraphs, timed=v3)
    refs.sentences = sentence_index({label: row["text"] for label, row in paragraphs.items()})
    groups = indexed(draft.groups if v3 else draft.heading_groups, "ref")
    if v3 and groups.keys() != {g["ref"] for g in slot["groups"]}:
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
                group.options if v3 else group.headings,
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
                **({"instructions": group.instructions, "headers": group.headers} if v3 else {}),
                "options": list(headings.values()),
            },
            previous.groups.get(label) if previous else None,
        )
    return refs


def _citation_parts(excerpt, passage):
    """Resolve an abbreviated quote only if each part is exact and in order."""
    if not passage.timed or not re.search(r"\.{3}|…", excerpt.text):
        return [excerpt]
    source = lookup(passage.paragraphs, excerpt.paragraph)["text"]
    if excerpt.text in source:
        return [excerpt]
    end = 0
    result = []
    # A leading/trailing omission marker is not itself a citation.
    fragments = re.split(r"\.{3}|…", excerpt.text)
    if not fragments[0].strip():
        fragments.pop(0)
    if fragments and not fragments[-1].strip():
        fragments.pop()
    if not fragments:
        raise failure("excerpt_not_found")
    for part in fragments:
        part = part.strip()
        if word_count(part) < 3:
            raise failure("excerpt_not_found")
        start, stop = exact_offset(source, part)
        if start < end:
            raise failure("excerpt_not_found")
        result.append(Excerpt(paragraph=excerpt.paragraph, text=part))
        end = stop
    return result


def _evidence(
    draft: TextEvidence | AbsenceEvidence, passage, namespace, label, *, expression=None,
    review_path=None,
):
    if review_path is not None:
        if isinstance(draft, AbsenceEvidence):
            references = [
                (ref, passage.paragraphs, ("searched", index))
                for index, ref in enumerate(draft.searched)
            ] + [
                (excerpt.paragraph, passage.paragraphs, ("nearby", index, "paragraph"))
                for index, excerpt in enumerate(draft.nearby)
            ]
        else:
            references = [
                (ref, passage.sentences, ("sentence_ids", index))
                for index, ref in enumerate(draft.sentence_ids)
            ] + [
                (anchor.paragraph, passage.paragraphs, ("anchors", index, "paragraph"))
                for index, anchor in enumerate(draft.anchors)
            ]
        for ref, available, path in references:
            if ref not in available:
                safe_ref = ref if re.fullmatch(r"[a-z][0-9]{0,3}", ref) else "<invalid>"
                raise DraftFailure(Defect(
                    "review_response_evidence", "invalid_reference", path=(*review_path, *path),
                    invalid_reference=safe_ref,
                ))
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
    anchors = list(draft.anchors)
    for sentence_id in getattr(draft, "sentence_ids", ()):
        try:
            sentence = passage.sentences[sentence_id]
        except KeyError:
            raise failure("invalid_reference", stage="reference_resolution") from None
        anchors.append(Excerpt(paragraph=sentence.paragraph, text=sentence.text))
    quotes = [part for anchor in anchors for part in _citation_parts(anchor, passage)]
    return _positive(
        [
            dict(expression)
            if expression
            and excerpt.text == expression["text"]
            and lookup(passage.paragraphs, excerpt.paragraph)["id"] == expression["paragraph_id"]
            else passage.span(excerpt, identifier(namespace, "span", label, str(i)))
            for i, excerpt in enumerate(quotes)
        ]
    )


def _positive(anchors):
    return {
        "anchors": anchors,
        "searched_paragraph_ids": [],
        "support_absent": None,
        "contradiction_absent": None,
    }


def _reference_expression(draft, passage, namespace, slot, old, language, *, flexible=False):
    span_id = identifier(namespace, "expression", slot)
    previous = old.public["response"]["expression"] if old else None
    if passage.timed:
        paragraph = lookup(passage.paragraphs, draft.expression.paragraph)
        source = paragraph["text"]
        occurrences = re.findall(
            rf"(?<!\w){re.escape(draft.expression.text)}(?!\w)", source, re.IGNORECASE
        )
        if len(occurrences) != 1:
            # Only resolve repetitions when we can name that position publicly.
            pronouns = ("It", "They", "He", "She") if flexible else ("It",)
            target = draft.expression.text
            match = re.match(rf"^[^.!?]+[.!?]\s+({re.escape(target)})\b", source)
            if target in pronouns and match:
                expression = {
                    "id": span_id,
                    "passage_id": passage.public["id"],
                    "paragraph_id": paragraph["id"],
                    "start": match.start(1),
                    "end": match.end(1),
                    "text": match.group(1),
                }
                label = draft.expression.paragraph.upper()
                prompt = (
                    f"In paragraph {label}, what does “{target}” at the start of the "
                    "second sentence refer to?"
                )
                return retained_id(expression, previous), prompt
            raise failure("reference_context")
        # The model may echo a mid-sentence pronoun in lowercase even when the
        # passage capitalizes it at a sentence start. Store the passage's own
        # casing so the exact span lookup cannot fail on case alone.
        found = re.search(
            rf"(?<!\w){re.escape(draft.expression.text)}(?!\w)", source, re.IGNORECASE
        )
        assert found is not None
        normalized = Excerpt(
            paragraph=draft.expression.paragraph, text=source[found.start() : found.end()]
        )
        return retained_id(passage.span(normalized, span_id), previous), draft.prompt
    return retained_id(passage.span(draft.expression, span_id), previous), draft.prompt


def _build_question(
    draft, slot, passage, passage_spec, namespace, language, old, *, flexible=False, phased=False
):
    ref = draft.slot
    prompt = draft.prompt
    options: dict[str, dict] = {}
    rules = None
    if isinstance(draft, DraftTFNG | timed.WriterClaim):
        answer: str | list[str] = draft.judgment.answer
        labels = TFNG_LABELS["en"]
        if isinstance(draft, timed.WriterClaim):
            labels = {"YES": "Yes", "NO": "No", "NOT_GIVEN": "Not given"}
        options = {code: {"id": code, "text": title} for code, title in labels.items()}
        response: dict = {"options": list(options.values())}
        evidence = _evidence(draft.judgment.evidence, passage, namespace, ref)
    elif isinstance(draft, DraftExtractive | timed.Gap):
        # Freeze keys using the same declared rules as learner and reviewer responses.
        answer = [normalization(value, draft.normalization) for value in draft.answer]
        limit = passage_spec.extractive_max_words[draft.family]
        if phased:
            # The learner cannot submit variants outside the response limit.
            # Retain the original for validation if none is within the limit.
            answer = [value for value in answer if 0 < word_count(value) <= limit] or answer
        response = {"max_words": limit}
        rules = draft.normalization.model_dump()
        evidence = _evidence(draft.evidence, passage, namespace, ref)
    elif isinstance(draft, DraftMatching | timed.Match):
        if "group" in slot and draft.group != slot["group"]:
            raise failure("allocation")
        if passage.timed:
            # Some providers append the wire identifier to the learner's prompt.
            prompt = re.sub(rf"\s*\(Group {re.escape(draft.group)}\)$", "", prompt)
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
        options = _options(
            draft.options, namespace, ref, old.options if old else {}, shuffle=flexible
        )
        selected = lookup(options, draft.answer)
        answer = selected["id"]
        response = {"options": list(options.values())}
        if isinstance(draft, DraftReference):
            expression, prompt = _reference_expression(
                draft, passage, namespace, ref, old, language, flexible=flexible
            )
            referent_excerpt = draft.referent
            if flexible and not same_referent(referent_excerpt.text, selected["text"]):
                pass
            elif flexible and referent_excerpt.text != selected["text"]:
                # The model selected the right option but dropped a leading
                # article in its referent. Prefer the option's exact wording
                # only when that wording occurs uniquely in the cited paragraph.
                source = lookup(passage.paragraphs, referent_excerpt.paragraph)["text"]
                found = list(
                    re.finditer(
                        rf"(?<!\w){re.escape(selected['text'])}(?!\w)", source, re.IGNORECASE
                    )
                )
                if len(found) == 1:
                    match = found[0]
                    referent_excerpt = Excerpt(
                        paragraph=referent_excerpt.paragraph,
                        text=source[match.start() : match.end()],
                    )
            referent = passage.span(referent_excerpt, answer)
            if selected["text"] != referent["text"] and (
                not passage.timed or selected["text"].casefold() != referent["text"].casefold()
            ):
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
            **({"task_id": lookup(passage.groups, slot["group"])["id"]} if "group" in slot else {}),
            "competency": slot["competency"],
            **({"difficulty": slot["difficulty"]} if phased else {}),
            "prompt": prompt,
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
        attributes = ("family", "group") if isinstance(question, DraftMatching | timed.Match) else (
            "family",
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
    draft: GenerationDraft,
    ctx: ReadingSkillContext,
    slots: list[dict],
    candidate_id: str,
    *,
    previous: Assembly | None = None,
    previous_draft: GenerationDraft | None = None,
    replaces: str | None = None,
) -> Assembly:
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
                candidate_id,
                previous.passages.get(ref) if previous else None,
                shuffle=ctx.skill_version in FLEXIBLE_SKILLS,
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
                    candidate_id,
                    ctx.language,
                    previous.questions.get(qref) if previous else None,
                    phased=ctx.skill_version in SCOPED_SKILLS,
                    flexible=ctx.skill_version in FLEXIBLE_SKILLS,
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
            "contract_version": ctx.skill_version
            if ctx.skill_version in ADAPTIVE_SKILLS
            else ctx.blueprint_version,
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
    if question.passage.timed:
        # A reviewer may quote a whole sentence containing both spans. Narrow
        # only within their exact citations, using their selected public option.
        spans = []
        for text, expected in ((expression["text"], expression), (answer["text"], None)):
            found = {}
            for anchor in anchors:
                for match in re.finditer(
                    rf"(?<!\w){re.escape(text)}(?!\w)", anchor["text"], re.IGNORECASE
                ):
                    start = anchor["start"] + match.start()
                    if expected and (anchor["paragraph_id"], start) != (
                        expected["paragraph_id"],
                        expected["start"],
                    ):
                        continue
                    found[anchor["paragraph_id"], start] = {
                        **anchor,
                        "start": start,
                        "end": anchor["start"] + match.end(),
                        "text": anchor["text"][match.start() : match.end()],
                    }
            if len(found) != 1:
                raise failure("reference_target")
            spans.append(next(iter(found.values())))
        anchors[:] = spans
    same_span = expression.keys() - {"id"}
    expressions = [
        anchor for anchor in anchors if all(anchor[key] == expression[key] for key in same_span)
    ]
    targets = [
        anchor
        for anchor in anchors
        if anchor not in expressions
        and (
            anchor["text"] == answer["text"]
            or question.passage.timed
            and anchor["text"].casefold() == answer["text"].casefold()
        )
    ]
    if len(expressions) != 1 or len(targets) != 1:
        raise failure("reference_target")
    expressions[0]["id"] = expression["id"]
    targets[0]["id"] = answer["id"]


def _finding_record(finding, entities):
    data = finding.model_dump()
    record = {
        "dimension": finding.dimension,
        "reason": finding.reason,
        "affected_ids": [lookup(entities, ref) for ref in finding.affected],
    }
    for name in (
        "severity", "scope", "intended_difficulty", "estimated_difficulty",
        "reading_operation",
    ):
        if data.get(name) is not None:
            record[name] = data[name]
    if data.get("evidence"):
        record["evidence_ids"] = [entities.get(ref, ref) for ref in data["evidence"]]
    return record


@traced
def assemble_review(
    draft: ReviewDraft,
    assembly: Assembly,
    *,
    strict_evidence: bool = False,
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
                answer = (
                    item.judgment.answer
                    if isinstance(item, ReviewedTFNG | timed.ReviewedClaim)
                    else item.answer
                )
                chosen = None
                if item.family in MATCHING | {
                    "VOCABULARY_IN_CONTEXT",
                    "MULTIPLE_CHOICE",
                    "MATCHING_HEADINGS",
                    "REFERENCE_IDENTIFICATION",
                }:
                    chosen = lookup(question.options, answer)
                    answer = chosen["id"]
                unit = units[question.public["id"]]
                limit = question.public["response"].get("max_words")
                if limit and not 0 < word_count(answer) <= limit:
                    raise failure("review_word_limit", stage="review_response_evidence")
                # Citations in the advisory review are formatting evidence, not
                # the candidate's frozen key. A free reviewer may paraphrase,
                # mix paragraph letters or cite only one paragraph for R09.
                # When a citation is unusable, retain the reviewer's answer and
                # fall back to the already validated key evidence so the
                # independent answer comparison still decides the review.
                citation_defects = {
                    "excerpt_not_found",
                    "excerpt_ambiguous",
                    "invalid_reference",
                    "paragraph_evidence_mismatch",
                    "synthesis_span",
                    "reference_target",
                    "reference_span",
                    "missing_evidence",
                    "invalid_span",
                    "duplicate_span",
                }
                try:
                    evidence_path: tuple[str, ...]
                    if isinstance(item, ReviewedTFNG | timed.ReviewedClaim):
                        evidence_draft = item.judgment.evidence
                        evidence_path = ("judgment", "evidence")
                    else:
                        evidence_draft = item.evidence
                        evidence_path = ("evidence",)
                    evidence = _evidence(
                        evidence_draft,
                        question.passage,
                        assembly.candidate.candidate_id,
                        "review:" + ref,
                        expression=(
                            question.public["response"].get("expression")
                            if question.passage.timed
                            else None
                        ),
                        review_path=evidence_path if strict_evidence else None,
                    )
                    if item.family == "REFERENCE_IDENTIFICATION":
                        _review_reference(evidence, question, chosen)
                    try:
                        validate_evidence(
                            Evidence.model_validate(evidence),
                            answer,
                            unit,
                            passages[unit.passage_id],
                        )
                    except ReadingError as exc:
                        raise failure(str(exc), stage="review_response_evidence") from None
                except DraftFailure as exc:
                    code = str(exc)
                    if strict_evidence:
                        if code in citation_defects:
                            raise DraftFailure(
                                *(replace(defect, stage="review_response_evidence")
                                  for defect in exc.defects)
                            ) from None
                        raise
                    key = next(
                        row for row in assembly.candidate.private_answers
                        if row.unit_id == question.public["id"]
                    )
                    disagrees_on_absence = (
                        code == "not_given_scope"
                        and isinstance(key.answer, str)
                        and key.answer != answer
                    )
                    if code not in citation_defects and not disagrees_on_absence:
                        raise
                    evidence = key.evidence.model_dump()
                    provenance[question.public["id"]] = "generator_fallback"
                else:
                    provenance[question.public["id"]] = (
                        "reviewer_resolved"
                        if getattr(evidence_draft, "sentence_ids", ())
                        else "reviewer_selected"
                    )
                result.update(answer=answer, evidence=evidence)
        except DraftFailure as exc:
            raise exc.at(ref) from None
        # An unsolved or unanswered unit has no reviewer evidence. Record that
        # explicitly instead of silently omitting its provenance.
        provenance.setdefault(question.public["id"], "unavailable")
        reviewed.append(result)
    entities = {ref: row.public["id"] for ref, row in assembly.passages.items()}
    entities.update({ref: row.public["id"] for ref, row in assembly.questions.items()})
    return Review.model_validate(
        {
            "contract_id": "reading-module-review",
            "contract_version": assembly.candidate.contract_version,
            "units": reviewed,
            "quality": draft.quality.model_dump(),
            "findings": [_finding_record(finding, entities) for finding in draft.findings],
            "evidence_provenance": [
                {"unit_id": unit_id, "source": source}
                for unit_id, source in provenance.items()
            ],
        }
    )


@traced
def repair_scope(
    defects: list[Defect], slots: list[dict], *, keep_reference_passage=False
) -> set[str]:
    affected = {defect.entity for defect in defects}
    # Include the passage and its dependants when the question needs new source text.
    contexts = {d.entity for d in defects if d.code == "reference_context"}
    missing = {d.entity for d in defects if d.code in {"excerpt_not_found", "excerpt_ambiguous"}}
    group_codes = {
        "missing_distractor",
        "heading_group",
        "group_members",
        "group_reuse",
        "group_headers",
        "group_options",
        "review_distractors",
    }
    grouped = {
        question
        for defect in defects
        if defect.code in group_codes
        for question in (defect.entity,)
    }
    for passage in slots:
        for group in passage.get("groups", ()):
            if (
                group.get("family") in MATCHING
                and grouped.intersection(group.get("questions", ()))
            ):
                affected.add(passage["slot"])
        if any(
            not keep_reference_passage
            and (
                q["slot"] in contexts
                or (q["slot"] in missing and q["family"] == "REFERENCE_IDENTIFICATION")
            )
            for q in passage["questions"]
        ):
            affected.add(passage["slot"])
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
