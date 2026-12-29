"""Plan passage-grounded items and qualify coreference before item writing."""

import re
from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from html import escape
from string import ascii_uppercase
from typing import Annotated, Literal

from pydantic import Field, StrictBool, StrictInt

from app.assessment.contracts import Band, Contract

from .allocation import GROUPED
from .contracts import EXTRACTIVE, MATCHING, Competency, Family, Text
from .defects import Defect, DraftFailure
from .draft_contracts import DraftReference, Excerpt, Ref
from .sentences import FrozenPassageIndex
from .skill import COMPATIBLE
from .text import normal, word_count

PLANNING = "question_feasibility"
REVIEW = "opportunity_review"
STAGES = (PLANNING, REVIEW)
OPTION_IDS = Literal["A", "B", "C", "D"]
ContextSentences = Annotated[list[Ref], Field(min_length=1, max_length=12)]
DIFFICULTY_EXPECTATIONS = {
    "A1": "Familiar alternatives with direct, explicit elimination.",
    "A2": "Simple, understandable alternatives with clear contextual elimination.",
    "B1": "Reasonable alternatives requiring attention to nearby context.",
    "B2": "Semantically plausible alternatives requiring careful interpretation.",
    "C1": "Strong competing interpretations requiring discourse-level reasoning.",
    "C2": "Subtle alternatives requiring precise linguistic and contextual discrimination.",
}
PRONOUNS = frozenset(
    "he him his himself she her hers herself it its itself they them their theirs themselves "
    "themself this that these those which who whom whose".split()
)
PERSONAL = frozenset(
    "i me my mine myself we us our ours ourselves you your yours yourself yourselves".split()
)
DUMMY_IT = re.compile(
    r"it\s+(?:(?:is|was)\s+(?:raining|snowing)\b|(?:rains|rained|snows|snowed)\b)", re.I
)

OPPORTUNITIES = {
    "R01": "A coherent central message developed across the passage.",
    "R02": "Distinct, explicitly stated information with a clear subject and context.",
    "R03": "A word or phrase whose intended sense is recoverable from surrounding language.",
    "R04": "Complementary textual clues that jointly warrant a conclusion left unstated.",
    "R05": "A discernible function, contrast, qualification or progression in the discourse.",
    "R06": "A referring expression with one defensible antecedent and three credible, "
    "difficulty-appropriate alternatives that passage evidence eliminates.",
    "R07": "A discernible authorial attitude, stance, purpose or claim distinct from other views.",
    "R08": "An identifiable claim and the reason or evidence the writer uses to support it.",
    "R09": "Complementary information in separate paragraphs that must be combined.",
}


class Mention(Excerpt):
    sentence_id: Ref
    start: StrictInt | None = None
    end: StrictInt | None = None


class ReferenceTarget(Mention):
    start: StrictInt
    end: StrictInt


class CandidateDistractor(Contract):
    text: Text
    initial_plausibility: Text
    shared_features: Text
    elimination: Text
    evidence_sentence_ids: list[Ref] = Field(min_length=1, max_length=6)


class ReferenceCandidate(Contract):
    id: Ref
    slot: Ref
    reference_type: Literal["pronoun", "nominal"]
    target: ReferenceTarget
    antecedent: Mention
    context_sentence_ids: ContextSentences
    grammatical_explanation: Text
    distractors: list[CandidateDistractor] = Field(min_length=3, max_length=3)


class OpportunityRepair(Contract):
    paragraph: Ref
    objective: Text


class DistractorVerdict(Contract):
    option_id: OPTION_IDS
    grammatically_compatible: StrictBool
    semantically_compatible: StrictBool
    contextually_plausible: StrictBool
    ruled_out: StrictBool
    difficulty_appropriate: StrictBool
    explanation: Text
    evidence_sentence_ids: list[Ref] = Field(min_length=1, max_length=6)


class ReferenceVerdict(Contract):
    id: Ref
    verdict: Literal["unique", "ambiguous", "unsupported", "insufficient_context"]
    resolved_antecedent: Mention | None
    explanation: Text
    distractors: list[DistractorVerdict] = Field(min_length=3, max_length=3)


class ApprovedReference(Contract):
    passage_version: str
    difficulty: Band
    candidate: ReferenceCandidate
    review: ReferenceVerdict


def evidence_scope(slot):
    if slot["competency"] == "R01":
        return "whole_passage"
    if slot["competency"] == "R09":
        return "cross_paragraph"
    if slot["difficulty"] == "A1":
        return "opening"
    if slot["family"] == "REFERENCE_IDENTIFICATION":
        return "target_and_antecedent"
    if slot["competency"] == "R07" or slot["family"] in {
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN",
    }:
        return "whole_passage_search"
    if slot["competency"] in {"R03", "R04", "R05", "R06", "R08"}:
        return "contextual"
    return "explicit_detail"


def _require_version(version, index, stage):
    if version != index.version:
        raise DraftFailure(Defect(stage, "passage_version_mismatch"))


def _support(index, ids):
    if not ids or len(ids) != len(set(ids)) or any(ref not in index.sentences for ref in ids):
        return None
    return {index.sentences[ref].paragraph for ref in ids}


def _occurrences(text, phrase, *, flags=0):
    return list(re.finditer(rf"(?<!\w){re.escape(phrase)}(?!\w)", text, flags))


def pronoun_coordinates(index):
    """Offer exact coordinates for pronouns so the author can copy the chosen occurrence."""
    coordinates = {}
    for sentence in index.sentences.values():
        occurrences = [
            [sentence.start + match.start(), sentence.start + match.end(), match.group()]
            for match in re.finditer(r"\b\w+\b", sentence.text)
            if match.group().casefold() in PRONOUNS
        ]
        if occurrences:
            coordinates[sentence.id] = occurrences
    return coordinates


def mention_location(index, mention):
    sentence = index.sentences.get(mention.sentence_id)
    if sentence is None or sentence.paragraph != mention.paragraph or not mention.text.strip():
        return None
    if mention.start is not None or mention.end is not None:
        if mention.start is None or mention.end is None:
            return None
        return target_location(index, ReferenceTarget(**mention.model_dump()))
    source = index.paragraphs[mention.paragraph]
    matches = [
        match.span()
        for match in _occurrences(source, mention.text)
        if sentence.start <= match.start() < match.end() <= sentence.end
    ]
    return matches[0] if len(matches) == 1 else None


def target_location(index, target):
    sentence = index.sentences.get(target.sentence_id)
    if sentence is None or sentence.paragraph != target.paragraph:
        return None
    start, end = target.start, target.end
    source = index.paragraphs[target.paragraph]
    if (
        sentence.start <= start < end <= sentence.end
        and target.text.strip()
        and source[start:end] == target.text
        and re.compile(rf"(?<!\w){re.escape(target.text)}(?!\w)").match(source, start)
    ):
        return start, end
    return None


def option_value(text):
    return re.sub(r"^(?:a|an|the)\s+", "", " ".join(text.split()).casefold())


def _overlaps_option(label, other):
    return bool(label and other and (_occurrences(label, other) or _occurrences(other, label)))


def _candidate_defect(candidate, code, *path, observed=None, stage=PLANNING):
    return Defect(stage, code, candidate.slot, path=path, observed=observed)


def reference_defects(candidate, index):
    defects = []
    target = target_location(index, candidate.target)
    antecedent = mention_location(index, candidate.antecedent)
    target_sentence = index.sentences.get(candidate.target.sentence_id)
    if target is None:
        repeated = (
            target_sentence
            and target_sentence.paragraph == candidate.target.paragraph
            and len(_occurrences(target_sentence.text, candidate.target.text)) > 1
        )
        code = (
            "ambiguous_target_occurrence"
            if repeated and candidate.target.start == candidate.target.end
            else "invalid_target_location"
        )
        defects.append(_candidate_defect(candidate, code, "target"))
    if antecedent is None:
        defects.append(_candidate_defect(candidate, "invalid_antecedent_location", "antecedent"))
    if word_count(candidate.antecedent.text) > 4:
        defects.append(_candidate_defect(candidate, "antecedent_word_limit", "antecedent"))
    ids = candidate.context_sentence_ids
    if not _support(index, ids) or {
        candidate.target.sentence_id,
        candidate.antecedent.sentence_id,
    } - set(ids):
        defects.append(
            _candidate_defect(candidate, "invalid_reference_context", "context_sentence_ids")
        )
    if target and antecedent:
        positions = {ref: i for i, ref in enumerate(index.paragraphs)}
        if (positions[candidate.antecedent.paragraph], antecedent[1]) > (
            positions[candidate.target.paragraph],
            target[0],
        ):
            defects.append(_candidate_defect(candidate, "antecedent_order", "antecedent"))
    expression = candidate.target.text.casefold()
    if expression in PERSONAL or (candidate.reference_type == "pronoun") != (
        expression in PRONOUNS
    ):
        defects.append(_candidate_defect(candidate, "invalid_reference_type", "target"))
    if (
        target
        and expression == "it"
        and DUMMY_IT.match(target_sentence.text[target[0] - target_sentence.start :])
    ):
        defects.append(_candidate_defect(candidate, "nonreferential_pronoun", "target"))
    if not candidate.grammatical_explanation.strip():
        defects.append(_candidate_defect(candidate, "missing_grammatical_explanation"))

    answer = option_value(candidate.antecedent.text)
    if answer == option_value(expression):
        defects.append(_candidate_defect(candidate, "invalid_reference_type", "antecedent"))
    labels = [answer]
    for number, distractor in enumerate(candidate.distractors, 1):
        option_id = ascii_uppercase[number]
        label = option_value(distractor.text)
        if (
            not label
            or label == option_value(expression)
            or any(_overlaps_option(label, previous) for previous in labels)
        ):
            defects.append(
                _candidate_defect(candidate, "duplicate_distractor", "distractors", option_id)
            )
        else:
            labels.append(label)
        if not any(
            _occurrences(text, distractor.text, flags=re.I) for text in index.paragraphs.values()
        ):
            defects.append(
                _candidate_defect(
                    candidate,
                    "distractor_missing_from_passage",
                    "distractors",
                    option_id,
                )
            )
        if not all(
            value.strip()
            for value in (
                distractor.initial_plausibility,
                distractor.shared_features,
                distractor.elimination,
            )
        ) or not _support(index, distractor.evidence_sentence_ids):
            defects.append(
                _candidate_defect(
                    candidate,
                    "missing_distractor_support",
                    "distractors",
                    option_id,
                )
            )
    return tuple(defects)


def reference_issue(candidate, index):
    defects = reference_defects(candidate, index)
    return defects[0].code if defects else None


def review_options(candidate):
    texts = [candidate.antecedent.text, *(d.text for d in candidate.distractors)]
    return dict(zip("ABCD", sorted(texts, key=str.casefold), strict=True))


def _review_defects(candidate, row, index):
    def defect(code, *path, observed=None):
        return _candidate_defect(candidate, code, *path, observed=observed, stage=REVIEW)

    if row.verdict != "unique":
        code = "multiple_defensible_antecedents" if row.verdict == "ambiguous" else row.verdict
        if row.resolved_antecedent is not None:
            return (defect("reference_review_structure", "resolved_antecedent"), defect(code))
        return (defect(code, observed=row.explanation),)
    if row.resolved_antecedent != candidate.antecedent:
        return (defect("independent_antecedent_disagreement", "resolved_antecedent"),)
    if row.id != candidate.id or not row.explanation.strip():
        return (defect("reference_review_structure"),)

    author_ids = {
        distractor.text: key
        for key, distractor in zip(
            "BCD",
            candidate.distractors,
            strict=True,
        )
    }
    incorrect = {
        option_id: author_ids[text]
        for option_id, text in review_options(candidate).items()
        if text in author_ids
    }
    if Counter(item.option_id for item in row.distractors) != Counter(incorrect.keys()):
        return (defect("reference_review_structure", "distractors"),)

    defects = []
    for option in row.distractors:
        path = ("distractors", incorrect[option.option_id])
        if not option.explanation.strip() or not _support(index, option.evidence_sentence_ids):
            defects.append(defect("missing_distractor_support", *path))
        for passed, code in (
            (option.grammatically_compatible, "grammatical_distractor_mismatch"),
            (option.semantically_compatible, "semantic_distractor_mismatch"),
            (option.contextually_plausible, "implausible_distractor"),
            (option.ruled_out, "unruled_out_distractor"),
            (option.difficulty_appropriate, "distractor_difficulty_mismatch"),
        ):
            if not passed:
                defects.append(defect(code, *path, observed=option.explanation))
    return tuple(defects)


def approved_reference_issue(item, index, difficulty):
    if item.passage_version != index.version:
        return "passage_version_mismatch"
    if item.difficulty != difficulty:
        return "distractor_difficulty_mismatch"
    defects = reference_defects(item.candidate, index) or _review_defects(
        item.candidate,
        item.review,
        index,
    )
    return defects[0].code if defects else None


def highlight(text, start, end):
    return (
        escape(text[:start], quote=False)
        + "<u>"
        + escape(text[start:end], quote=False)
        + "</u>"
        + escape(text[end:], quote=False)
    )


def select_reference(draft: DraftReference, references):
    answer = next((option.text for option in draft.options if option.ref == draft.answer), None)
    for approved in references:
        candidate = approved.candidate
        if (
            candidate.slot == draft.slot
            and candidate.id == draft.candidate_id
            and draft.expression
            == Excerpt(paragraph=candidate.target.paragraph, text=candidate.target.text)
            and draft.referent
            == Excerpt(paragraph=candidate.antecedent.paragraph, text=candidate.antecedent.text)
            and answer == candidate.antecedent.text
            and Counter(option.text for option in draft.options)
            == Counter([candidate.antecedent.text, *(d.text for d in candidate.distractors)])
            and {option.ref for option in draft.options} == set("abcd")
            and not draft.additional_anchors
        ):
            return approved
    raise DraftFailure(
        Defect(
            "reference_resolution",
            "unapproved_reference",
            draft.slot,
            expected="Copy one approved target, antecedent and set of options for this slot.",
        )
    )


def reference_prompt(index, candidate):
    target = candidate.target
    occurrences = [
        match.start()
        for match in re.finditer(
            rf"(?=(?<!\w){re.escape(target.text)}(?!\w))",
            index.paragraphs[target.paragraph],
            re.I,
        )
    ]
    location = f"In paragraph {target.paragraph.upper()}"
    if len(occurrences) > 1:
        sentence = index.sentences[target.sentence_id]
        ordinal = [s.id for s in index.sentences.values() if s.paragraph == target.paragraph]
        location += f", in sentence {ordinal.index(target.sentence_id) + 1}"
        same_sentence = [start for start in occurrences if sentence.start <= start < sentence.end]
        if len(same_sentence) > 1:
            number = same_sentence.index(target.start) + 1
            return f"{location}, what does occurrence {number} of “{target.text}” refer to?"
    return f"{location}, what does “{target.text}” refer to?"


# Passage-wide discovery and independent qualification use the frozen sentence index.
MAX_OPPORTUNITIES = 32
OPPORTUNITY_VERSION = "passage-opportunities-1"
CHOICE = {"MULTIPLE_CHOICE", "VOCABULARY_IN_CONTEXT", "REFERENCE_IDENTIFICATION"}
JUDGMENT = {"TRUE_FALSE_NOT_GIVEN", "YES_NO_NOT_GIVEN"}
Strategy = Literal[
    "partial_truth",
    "incorrect_attribution",
    "reversed_causality",
    "scope_distortion",
    "contextual_misinterpretation",
    "unsupported_inference",
    "incorrect_reference",
    "nearby_detail",
    "confused_sequence",
    "semantic_neighbour",
]


class SpanSelection(Contract):
    sentence_id: Ref
    start: StrictInt
    end: StrictInt


class DistractorPlan(Contract):
    text: Text | None
    span: SpanSelection | None
    strategy: Strategy
    plausible_misreading: Text
    elimination: Text
    evidence_sentence_ids: ContextSentences


class ReferencePlan(Contract):
    kind: Literal["pronoun", "nominal"]
    target: SpanSelection
    antecedent: SpanSelection


class Opportunity(Contract):
    id: Ref
    families: list[Family] = Field(min_length=1, max_length=4)
    competency: Competency
    difficulty: Band
    concept_key: Ref
    concept: Text
    reasoning: Text
    probe: Text
    evidence_sentence_ids: list[Ref] = Field(max_length=12)
    context_sentence_ids: ContextSentences
    context: Literal["local", "cross_paragraph", "complete"]
    answer: Text  # For reference candidates use the exact antecedent text.
    answer_span: SpanSelection | None
    distractors: list[DistractorPlan] = Field(max_length=8)
    reference: ReferencePlan | None
    task_id: Ref | None
    feasibility: Text
    ambiguity: Text


class FeasibilityResponse(Contract):
    passage_version: str
    opportunities: list[Opportunity] = Field(max_length=MAX_OPPORTUNITIES)


class OpportunityOptionEvaluation(Contract):
    option_id: Ref
    plausible: StrictBool
    ruled_out: StrictBool
    defensible: StrictBool
    difficulty_appropriate: StrictBool
    grammatical: StrictBool
    semantic: StrictBool
    reason: Text
    evidence_sentence_ids: list[Ref] = Field(max_length=6)


class OpportunityVerdict(Contract):
    id: Ref
    eligible_families: list[Family]
    answer: Text | None  # Option ID for banked responses, literal solution otherwise.
    evidence_sentence_ids: list[Ref] = Field(max_length=12)
    alternatives: list[Text] = Field(max_length=8)
    supported: StrictBool
    reasoning_necessary: StrictBool
    competency_met: StrictBool
    estimated_difficulty: Band
    quality: Literal["strong", "adequate", "weak"]
    options: list[OpportunityOptionEvaluation] = Field(max_length=9)
    explanation: Text


class OpportunityConflict(Contract):
    left: Ref
    right: Ref
    reason: Literal["duplicate_concept", "duplicate_reasoning", "answer_leakage"]
    explanation: Text


class OpportunityReviewResponse(Contract):
    passage_version: str
    verdicts: list[OpportunityVerdict] = Field(max_length=MAX_OPPORTUNITIES)
    conflicts: list[OpportunityConflict] = Field(max_length=160)
    passage_repairs: list[OpportunityRepair] = Field(max_length=3)
    passage_issue: Text | None = None


class ApprovedOpportunity(Contract):
    proposal: Opportunity
    verdict: OpportunityVerdict
    families: list[Family]
    conflicts: list[Ref]

    def score_for(self, family):
        # Keep independent quality ahead of format preferences across ten units.
        quality = 50 if self.verdict.quality == "strong" else 0
        return quality + 4 - self.families.index(family)


def resolve_span(index, selection):
    """Use sentence-relative coordinates and extract exact passage characters."""
    sentence = index.sentences.get(selection.sentence_id)
    if sentence is None or not 0 <= selection.start < selection.end <= len(sentence.text):
        return None
    start, end = sentence.start + selection.start, sentence.start + selection.end
    source = index.paragraphs[sentence.paragraph]
    value = source[start:end]
    if value != value.strip() or not re.compile(
        rf"(?<!\w){re.escape(value)}(?!\w)"
    ).match(source, start):
        return None
    return ReferenceTarget(
        sentence_id=sentence.id,
        paragraph=sentence.paragraph,
        text=value,
        start=start,
        end=end,
    )


def candidate_options(item, index):
    values = [item.answer]
    for option in item.distractors:
        text = resolve_span(index, option.span).text if option.span else option.text
        values.append(text)
    # Rotate via candidate content so option position carries no consistent author key.
    ordered = sorted(values, key=lambda value: sha256(f"{item.id}:{value}".encode()).digest())
    return dict(zip("abcdefghi", ordered))


def _reference_candidate(item, index, slot):
    target = resolve_span(index, item.reference.target)
    antecedent = resolve_span(index, item.reference.antecedent)
    return ReferenceCandidate(
        id=item.id,
        slot=slot,
        reference_type=item.reference.kind,
        target=target,
        antecedent=Mention(**antecedent.model_dump()),
        context_sentence_ids=item.evidence_sentence_ids,
        grammatical_explanation=item.reasoning,
        distractors=[
            CandidateDistractor(
                text=resolve_span(index, option.span).text,
                initial_plausibility=option.plausible_misreading,
                shared_features=option.strategy,
                elimination=option.elimination,
                evidence_sentence_ids=option.evidence_sentence_ids,
            )
            for option in item.distractors
        ],
    )


def _opportunity_defect(index, item, code, rule, *, verdict=None, option_id=None, observed=None):
    reviewed = verdict.model_dump() if verdict else None
    option = (
        next((o for o in verdict.options if o.option_id == option_id), None) if verdict else None
    )
    reason = option.reason if option else (verdict.explanation if verdict else rule)
    return Defect(
        REVIEW if verdict else PLANNING,
        code,
        item.id,
        path=("opportunities", item.id, "options", option_id)
        if option_id
        else ("opportunities", item.id),
        observed={
            "rejected": observed if observed is not None else item.model_dump(),
            "violated_rule": rule,
            "reason": reason,
            "review_findings": reviewed,
            "context": [
                {
                    "sentence_id": ref,
                    "paragraph": index.sentences[ref].paragraph,
                    "text": index.sentences[ref].text,
                }
                for ref in item.context_sentence_ids
                if ref in index.sentences
            ],
            "editable_fields": ["opportunity"],
            "immutable_fields": ["passage_version", "assessment_contract"],
        },
        expected=rule,
    )


def _proposal_issue(item, index, spec):
    distinct = set(item.families)
    if (
        len(distinct) != len(item.families)
        or any(
            family not in spec.family_max_units_per_passage
            or item.competency not in COMPATIBLE[family]
            for family in distinct
        )
        or item.competency not in spec.allowed_competencies
    ):
        return "incompatible_task", "Use a permitted family that can assess this competency."
    if (item.task_id and len(distinct) != 1) or any(
        (f in GROUPED) != bool(item.task_id) for f in distinct
    ):
        return "invalid_task_package", "Supply the task ID only for a complete grouped task."
    if distinct & JUDGMENT:
        expected = {"TRUE", "FALSE"} if "TRUE_FALSE_NOT_GIVEN" in distinct else {"YES", "NO"}
        if item.answer not in expected | {"NOT_GIVEN"} or item.distractors:
            return "invalid_judgment_outcome", "Use the family verdict labels and the full passage."
    if item.reference is not None and distinct != {"REFERENCE_IDENTIFICATION"}:
        return (
            "incompatible_task",
            "Use exact reference positions only for reference identification.",
        )
    context = _support(index, item.context_sentence_ids)
    evidence = _support(index, item.evidence_sentence_ids)
    absence = item.answer == "NOT_GIVEN" and distinct <= JUDGMENT
    if (
        context is None
        or (not evidence and not absence)
        or not set(item.evidence_sentence_ids) <= set(item.context_sentence_ids)
        or (absence and item.evidence_sentence_ids and not evidence)
    ):
        return "invalid_opportunity_evidence", "Cite valid, distinct sentence IDs in context."
    if item.difficulty == "A1" and (not evidence or not evidence <= {"a", "b"}):
        return "invalid_opening_evidence", "Ground A1 evidence in paragraphs A or B."
    if item.competency in {"R01", "R09"} and (not evidence or len(evidence) < 2):
        return "insufficient_distributed_evidence", "Use evidence from two or more paragraphs."
    if (
        (item.competency in {"R01", "R07", "R09"} or distinct & JUDGMENT)
        and item.context != "complete"
    ):
        return "insufficient_context", "Include the complete passage or all required paragraphs."
    if item.context == "local" and len(context) != 1:
        return (
            "insufficient_context",
            "Use cross-paragraph context for evidence spanning paragraphs.",
        )
    if distinct & EXTRACTIVE:
        answer = resolve_span(index, item.answer_span) if item.answer_span else None
        if (
            answer is None
            or answer.text != item.answer
            or answer.sentence_id not in item.evidence_sentence_ids
            or any(
                word_count(answer.text) > spec.extractive_max_words[f]
                for f in distinct & EXTRACTIVE
            )
        ):
            return (
                "invalid_extractive_span",
                "Select an exact contiguous answer within the word limit.",
            )
    if not all(
        x.strip()
        for x in (
            item.answer,
            item.probe,
            item.concept,
            item.reasoning,
            item.feasibility,
            item.ambiguity,
        )
    ):
        return (
            "incomplete_opportunity",
            "Explain the concept, reasoning, feasibility and ambiguity.",
        )
    for option in item.distractors:
        if (
            not all(field.strip() for field in (option.plausible_misreading, option.elimination))
            or not _support(index, option.evidence_sentence_ids)
            or (option.span is None and (not option.text or not option.text.strip()))
            or (
                option.span is not None
                and (
                    option.text is not None
                    or not resolve_span(index, option.span)
                    or option.span.sentence_id not in item.context_sentence_ids
                )
            )
        ):
            return (
                "invalid_distractor_plan",
                "Identify a realistic error and cite how to eliminate it.",
            )
    options = candidate_options(item, index)
    if len(set(map(option_value, options.values()))) != len(options):
        return "duplicate_distractor", "Use distinct correct and incorrect alternatives."
    if distinct & CHOICE and len(options) != 4:
        return "missing_distractor", "Provide a correct answer and three meaningful alternatives."
    if "REFERENCE_IDENTIFICATION" in distinct:
        ref = item.reference
        if (
            ref is None
            or not resolve_span(index, ref.target)
            or not (antecedent := resolve_span(index, ref.antecedent))
            or antecedent.text != item.answer
            or {ref.target.sentence_id, ref.antecedent.sentence_id}
            - set(item.evidence_sentence_ids)
            or any(not option.span for option in item.distractors)
        ):
            return (
                "invalid_reference_positions",
                "Select valid passage coordinates for all four options.",
            )
        if issues := reference_defects(_reference_candidate(item, index, item.id), index):
            return issues[
                0
            ].code, "Select a unique, grounded reference and three credible antecedents."
    return None


def qualified_proposals(response, index, spec):
    _require_version(response.passage_version, index, PLANNING)
    if len({item.id for item in response.opportunities}) != len(response.opportunities):
        raise DraftFailure(Defect(PLANNING, "schema_validation", path=("opportunities",)))
    found, rejected = {}, {}
    for item in response.opportunities:
        if issue := _proposal_issue(item, index, spec):
            rejected[item.id] = [_opportunity_defect(index, item, *issue)]
        else:
            found[item.id] = item
    tasks = {}
    for item in response.opportunities:
        if item.task_id:
            tasks.setdefault(item.task_id, []).append(item)
    for task in tasks.values():
        members = [item for item in task if item.id in found]
        complete = len(members) == len(task) and 2 <= len(task) <= 4
        if complete:
            families = set.intersection(*(set(item.families) for item in members))
            banked = families & MATCHING
            if banked:
                banks = [set(candidate_options(item, index).values()) for item in members]
                if banked == {"MATCHING_INFORMATION"}:
                    complete = all(bank == set(index.paragraphs) for bank in banks)
                else:
                    complete = (
                        all(bank == banks[0] for bank in banks)
                        and len(banks[0]) > len(members)
                        and len({item.answer for item in members}) == len(members)
                    )
            complete = (
                complete
                and bool(families)
                and all(set(item.families) == families for item in members)
            )
        if not complete:
            for item in members:
                found.pop(item.id)
                rejected[item.id] = [
                    _opportunity_defect(
                        index,
                        item,
                        "invalid_task_package",
                        "Propose 2–4 members of one family with a compatible task and bank.",
                    )
                ]
    return found, rejected


def blind_opportunities(index, proposals):
    rows = []
    for item in proposals.values():
        if item.families[0] in JUDGMENT:
            codes = ("TRUE", "FALSE") if item.families[0].startswith("TRUE_") else ("YES", "NO")
            options = {k: v for k, v in zip("abc", (*codes, "NOT_GIVEN"), strict=True)}
        elif item.distractors:
            options = candidate_options(item, index)
        else:
            options = {}
        row = dict(
            id=item.id,
            allowed_families=item.families,
            competency=item.competency,
            intended_difficulty=item.difficulty,
            task_id=item.task_id,
            probe=item.probe,
            options=[{"id": k, "text": v} for k, v in options.items()],
        )
        if item.reference:
            target = resolve_span(index, item.reference.target)
            sentence = index.sentences[target.sentence_id]
            row["target"] = {
                **item.reference.target.model_dump(),
                "highlighted_sentence": highlight(
                    sentence.text,
                    target.start - sentence.start,
                    target.end - sentence.start,
                ),
            }
        rows.append(row)
    return rows


def approve_opportunities(response, index, proposals):
    _require_version(response.passage_version, index, REVIEW)
    rows = {row.id: row for row in response.verdicts}
    if (
        set(rows) != set(proposals)
        or len(rows) != len(response.verdicts)
        or any(
            link.left == link.right or not {link.left, link.right} <= set(proposals)
            for link in response.conflicts
        )
    ):
        raise DraftFailure(Defect(
            REVIEW, "schema_validation", path=("verdicts",),
            expected="Return one verdict per opportunity ID and use valid conflict IDs.",
            observed={
                "missing": sorted(set(proposals) - set(rows)),
                "unexpected": sorted(set(rows) - set(proposals)),
            },
        ))
    blind = {row["id"]: row for row in blind_opportunities(index, proposals)}
    approved, rejected = [], {}
    for id_, item in proposals.items():
        verdict = rows[id_]
        defects = []

        def reject(code, rule, **kwargs):
            defects.append(_opportunity_defect(index, item, code, rule, verdict=verdict, **kwargs))

        options = {row["id"]: row["text"] for row in blind[id_]["options"]}
        answer = options.get(verdict.answer) if options else verdict.answer
        if verdict.alternatives:
            reject(
                "ambiguous_opportunity",
                "Design a probe admitting one independently defensible answer.",
            )
        if answer is None or normal(answer) != normal(item.answer):
            reject(
                "independent_opportunity_disagreement", "Use a concept with a defensible answer."
            )
        evidence = _support(index, verdict.evidence_sentence_ids)
        if not verdict.supported or (not evidence and item.answer != "NOT_GIVEN"):
            reject(
                "unsupported_opportunity",
                "Provide sufficient, independently identifiable passage evidence.",
            )
        elif verdict.evidence_sentence_ids and evidence is None:
            reject("invalid_opportunity_evidence", "Cite only existing sentence IDs.")
        elif item.competency in {"R01", "R09"} and (not evidence or len(evidence) < 2):
            reject(
                "insufficient_distributed_evidence",
                "Require independently verified evidence across paragraphs.",
            )
        if item.difficulty == "A1" and (not evidence or not evidence <= {"a", "b"}):
            reject("invalid_opening_evidence", "Support the A1 answer with opening evidence.")
        if not verdict.reasoning_necessary or not verdict.competency_met:
            reject(
                "unnecessary_reasoning", "Require the reading operation assigned to the competency."
            )
        if verdict.estimated_difficulty != item.difficulty:
            reject(
                "opportunity_difficulty_mismatch",
                "Match the reading demand to the intended difficulty.",
            )
        families = [
            family for family in dict.fromkeys(verdict.eligible_families) if family in item.families
        ]
        if not families or verdict.quality == "weak":
            reject(
                "infeasible_opportunity", "Use an independently viable response format and probe."
            )

        evaluations = {option.option_id: option for option in verdict.options}
        if set(options) != set(evaluations) or len(evaluations) != len(verdict.options):
            reject("opportunity_option_coverage", "Independently evaluate every option once.")
        for option_id, option in evaluations.items():
            text = options.get(option_id)
            if option.defensible != bool(text and text == item.answer):
                reject(
                    "ambiguous_opportunity",
                    "Rule out every competing option.",
                    option_id=option_id,
                    observed=text,
                )
            if text == item.answer:
                continue
            if not option.ruled_out or (
                item.answer != "NOT_GIVEN"
                and not _support(
                    index,
                    option.evidence_sentence_ids,
                )
            ):
                reject(
                    "unruled_out_distractor",
                    "Cite passage evidence that rules out the option.",
                    option_id=option_id,
                    observed=text,
                )
            if item.families[0] not in JUDGMENT:
                if not option.plausible:
                    reject(
                        "implausible_distractor",
                        "Use a plausible misunderstanding of this passage.",
                        option_id=option_id,
                        observed=text,
                    )
                if not option.difficulty_appropriate:
                    reject(
                        "distractor_difficulty_mismatch",
                        "Match the learner's intended reading demand.",
                        option_id=option_id,
                        observed=text,
                    )
                if item.reference and not (option.grammatical and option.semantic):
                    reject(
                        "incompatible_antecedent",
                        "Select a grammatically and semantically plausible span.",
                        option_id=option_id,
                        observed=text,
                    )
        if defects:
            rejected[id_] = defects
        else:
            approved.append(
                ApprovedOpportunity(
                    proposal=item,
                    verdict=verdict,
                    families=families,
                    conflicts=sorted(
                        {
                            link.right if link.left == id_ else link.left
                            for link in response.conflicts
                            if id_ in (link.left, link.right)
                        }
                    ),
                )
            )
    reference_results = {}
    for id_, item in proposals.items():
        if item.reference:
            reference_results.setdefault(item.reference.target.model_dump_json(), []).append(id_)
    for related in reference_results.values():
        answers = set()
        for id_ in related:
            verdict = rows[id_]
            options = {o["id"]: o["text"] for o in blind[id_]["options"]}
            if verdict.answer in options:
                answers.add(option_value(options[verdict.answer]))
            answers.update(
                option_value(options.get(answer, answer)) for answer in verdict.alternatives
            )
        if len(answers) > 1 or any(rows[id_].alternatives for id_ in related):
            for id_ in related:
                rejected.setdefault(id_, []).append(
                    _opportunity_defect(
                        index,
                        proposals[id_],
                        "multiple_defensible_antecedents",
                        "Choose a target with one defensible antecedent across candidates.",
                        verdict=rows[id_],
                    )
                )
    approved = [item for item in approved if item.proposal.id not in rejected]
    rejected_tasks = {proposals[id_].task_id for id_ in rejected} - {None}
    activated = []
    for item in approved:
        if item.proposal.task_id in rejected_tasks:
            rejected[item.proposal.id] = [
                _opportunity_defect(
                    index,
                    item.proposal,
                    "rejected_task_member",
                    "Use only complete approved tasks.",
                )
            ]
        else:
            activated.append(item)
    return tuple(activated), rejected


def passage_requirements(bp, operations):
    (spec,) = bp.specs
    return {
        "scoring_units": bp.scoring_unit_count,
        "difficulty_quota": spec.difficulty_quota,
        "selected_units": bp.selected_units.model_dump(),
        "required_competency_groups": bp.module_competency_groups + bp.groups(spec.band),
        "competencies": {
            c: {
                "operation": operations.get(c, OPPORTUNITIES[c]),
                "families": [f for f in spec.family_max_units_per_passage if c in COMPATIBLE[f]],
            }
            for c in spec.allowed_competencies
        },
        "family_caps": {
            f: min(n, bp.max_multiple_choice_units) if f == "MULTIPLE_CHOICE" else n
            for f, n in spec.family_max_units_per_passage.items()
        },
        "minimum_families": bp.min_distinct_families,
        "extractive_units": {
            "min": max(bp.extractive_units.min, spec.extractive_units_per_passage.min),
            "max": min(bp.extractive_units.max, spec.extractive_units_per_passage.max),
        },
        "extractive_word_limits": spec.extractive_max_words,
    }


@dataclass(frozen=True)
class Preparation:
    index: FrozenPassageIndex
    pool: tuple[ApprovedOpportunity, ...]
    selected: tuple[tuple[str, str, str], ...]  # slot, opportunity ID, family
    retired: tuple[str, ...] = ()

    @property
    def references(self):
        items = {item.proposal.id: item for item in self.pool}
        result = []
        for slot, id_, family in self.selected:
            if family != "REFERENCE_IDENTIFICATION":
                continue
            item = items[id_]
            candidate = _reference_candidate(item.proposal, self.index, slot)
            authored = {value: key for key, value in review_options(candidate).items()}
            options = candidate_options(item.proposal, self.index)
            result.append(
                ApprovedReference(
                    passage_version=self.index.version,
                    difficulty=item.proposal.difficulty,
                    candidate=candidate,
                    review=ReferenceVerdict(
                        id=id_,
                        verdict="unique",
                        resolved_antecedent=candidate.antecedent,
                        explanation=item.verdict.explanation,
                        distractors=[
                            DistractorVerdict(
                                option_id=authored[options[row.option_id]],
                                grammatically_compatible=row.grammatical,
                                semantically_compatible=row.semantic,
                                contextually_plausible=row.plausible,
                                ruled_out=row.ruled_out,
                                difficulty_appropriate=row.difficulty_appropriate,
                                explanation=row.reason,
                                evidence_sentence_ids=row.evidence_sentence_ids,
                            )
                            for row in item.verdict.options
                            if options[row.option_id] != item.proposal.answer
                        ],
                    ),
                )
            )
        return tuple(result)

    def guidance(self, slots):
        slots = set(slots)
        items = {item.proposal.id: item for item in self.pool}
        blueprints = []
        for slot, id_, family in self.selected:
            if slot not in slots:
                continue
            item = items[id_].proposal
            blueprints.append(
                {
                    "slot": slot,
                    "opportunity_id": id_,
                    "family": family,
                    "competency": item.competency,
                    "difficulty": item.difficulty,
                    "tested_concept": item.concept,
                    "required_reasoning": item.reasoning,
                    "probe": item.probe,
                    "correct_answer": item.answer,
                    "supporting_sentence_ids": item.evidence_sentence_ids,
                    "supporting_paragraph_refs": list(dict.fromkeys(
                        self.index.sentences[ref].paragraph for ref in item.evidence_sentence_ids
                    )),
                    "context": item.context,
                    "context_sentence_ids": item.context_sentence_ids,
                    "distractor_requirements": [
                        {
                            **option.model_dump(exclude={"span"}),
                            "text": resolve_span(self.index, option.span).text
                            if option.span
                            else option.text,
                        }
                        for option in item.distractors
                    ],
                    "distractor_difficulty": DIFFICULTY_EXPECTATIONS[item.difficulty],
                    "wording_constraints": "Keep the approved concept, operation and unique "
                    "answer. Require comprehension of the cited context.",
                }
            )
        return {
            "question_blueprints": blueprints,
            "approved_references": [
                {
                    **reference.candidate.model_dump(exclude={"distractors"}),
                    "distractors": [d.text for d in reference.candidate.distractors],
                }
                for reference in self.references
                if reference.candidate.slot in slots
            ],
        }

    def check_answers(self, draft):
        items = {item.proposal.id: item.proposal for item in self.pool}
        selected = {slot: items[id_] for slot, id_, _ in self.selected}
        groups = {g.ref: g for passage in draft.passages for g in passage.groups}
        failures = []
        for question in draft.questions:
            item = selected[question.slot]
            data = question.model_dump()
            answer = data.get("answer") or data["judgment"]["answer"]
            if isinstance(answer, list):
                answer = answer[0]
            options = data.get("options", ())
            if question.family in MATCHING and question.family != "MATCHING_INFORMATION":
                group = groups.get(data["group"])
                options = [opt.model_dump() for opt in group.options] if group else []
                bank = set(candidate_options(item, self.index).values())
                if {row["text"] for row in options} != bank:
                    failures.append(
                        Defect(
                            "reference_resolution",
                            "opportunity_bank_changed",
                            question.slot,
                            observed={"opportunity_id": item.id, "options": options},
                            expected="Use the independently approved shared matching option bank.",
                        )
                    )
            if options:
                answer = next((option["text"] for option in options if option["ref"] == answer), "")
            if normal(answer) != normal(item.answer):
                failures.append(
                    Defect(
                        "reference_resolution",
                        "opportunity_answer_changed",
                        question.slot,
                        observed={"opportunity_id": item.id, "answer": answer},
                        expected=f"Retain the approved correct answer {item.answer!r}.",
                    )
                )
        if failures:
            raise DraftFailure(*failures)


def instruction(stage):
    if stage == PLANNING:
        return (
            "Discover passage-wide question opportunities from the complete frozen passage. "
            "Aim for 18–24 genuine candidates with alternatives for each difficulty and required "
            "competency. Return fewer when warranted. Find distinct concepts and necessary reading "
            "operations. Passage level and item difficulty are separate. A1 uses distinct opening "
            "facts. R01, R07 and judgment tasks need complete context. R09 must require "
            "contributions "
            "from separate paragraphs. For each proposal give a neutral probe or statement that "
            "can be solved independently, canonical concept_key (reuse it for the same concept), "
            "evidence and context sentence IDs, answer, and feasibility and ambiguity findings. "
            "Give plausible misconceptions, what attracts learners and precise "
            "elimination evidence. "
            "Use difficulty-appropriate partial truth, attribution, scope, consequence, context or "
            "other supported errors. Avoid unrelated alternatives and answer clues. "
            "For reference, select the target and all competing antecedents together. Select "
            "sentence IDs and zero-based, end-exclusive character offsets relative to "
            "sentence text. "
            "Use span and null text for reference options. The backend extracts exact "
            "text. Provide "
            "exact answer spans for extractive formats. For grouped formats propose entire groups "
            "of 2–4 distinct items with the same task_id, same families and shared "
            "option bank when "
            "matching. The correct options must be distinct for non-reusable banks. For matching "
            "information the bank contains all paragraph refs. Give alternatives as separate "
            "opportunities when their probe or options need to differ. Echo passage_version."
        )
    return (
        "Independently solve the neutral probes using the complete passage and all "
        "supplied options. "
        "Check each candidate's evidence, required reading operation and competency. Estimate item "
        "difficulty using the supplied scale. Identify every reasonably defensible alternative. "
        "For banked responses independently choose an option ID. For extracts return the passage "
        "words. For reference use the exact target offsets, then evaluate the "
        "candidate antecedents "
        "for agreement, semantic fit and contextual plausibility. Evaluate every available option, "
        "including the correct one, and cite how the passage rules out each "
        "competitor. Judge appeal "
        "relative to difficulty. Identify concept duplicates, duplicated reasoning and cross-item "
        "answer leakage using pairwise conflicts. Rank eligible_families by fit for the competency "
        "with the strongest format first. Confirm grouped tasks can share a bank. Suggest "
        "up to three targeted "
        "paragraph revisions when the passage lacks coverage. Report a passage_issue for a "
        "material contradiction or coherence defect across the text. Echo passage_version."
    )
