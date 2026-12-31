"""Plan passage-grounded items and qualify coreference before item writing."""

import re
from collections import Counter
from dataclasses import asdict, dataclass, replace
from dataclasses import field as dataclass_field
from hashlib import sha256
from html import escape
from typing import Annotated, Literal, get_args

from pydantic import Field, StrictBool, StrictInt, ValidationError, model_validator

from app.assessment.contracts import Band, Contract

from . import adjudication
from .allocation import GROUPED, JUDGMENT
from .contracts import EXTRACTIVE, MATCHING, Competency, Family, Text
from .defects import Defect, DraftFailure, FailureCategory
from .draft_contracts import DraftReference, Excerpt, Ref
from .evidence import excerpt_locations, resolve_excerpt, spans_overlap
from .sentences import FrozenPassageIndex
from .skill import COMPATIBLE
from .text import (
    JudgmentRelation,
    judgment_key,
    judgment_label,
    judgment_wording,
    normal,
    resolve_extract,
    word_count,
)
from .validation import judgment_proposition

SUITABILITY = "passage_suitability"
PLANNING = "question_feasibility"
REVIEW = "opportunity_review"
OPPORTUNITY_STAGES = (PLANNING, REVIEW)
STAGES = (SUITABILITY, *OPPORTUNITY_STAGES)
ConceptText = Annotated[str, Field(min_length=1, max_length=500)]
ExplanationText = Annotated[str, Field(min_length=1, max_length=600)]
ReviewText = Annotated[str, Field(min_length=1, max_length=800)]
ScoredBand = Literal["A2", "B1", "B2", "C1", "C2"]
PassageVersion = Annotated[str, Field(pattern=r"^[a-f0-9]{64}$")]
ContextSentences = Annotated[list[Ref], Field(min_length=1, max_length=12)]
MAX_ANTECEDENT_WORDS = 8
DIFFICULTY_EXPECTATIONS = {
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


SUITABILITY_CONCEPT_LIMIT = 20
SuitabilityConcept = Annotated[str, Field(min_length=1, max_length=800)]
SuitabilityJustification = Annotated[str, Field(min_length=1, max_length=1200)]


class CompetencySuitability(Contract):
    competency: Competency
    suitability: Literal["strong", "moderate", "unsuitable"]
    sentence_ids: list[Ref] = Field(description="Distinct supporting IDs from the passage index.")
    potential_concepts: list[SuitabilityConcept] = Field(max_length=SUITABILITY_CONCEPT_LIMIT)
    justification: SuitabilityJustification
    viable_families: list[Family] = Field(max_length=len(COMPATIBLE))


class SuitabilityResponse(Contract):
    passage_version: PassageVersion
    competencies: list[CompetencySuitability] = Field(max_length=len(OPPORTUNITIES))


def suitability_records(response, index, contract, targets):
    """Preserve each independently valid judgment for the current frozen passage."""
    _require_version(response.passage_version, index, SUITABILITY)
    groups = {}
    defects, corrections = [], list(getattr(response, "metadata_errors", ()))
    for pos, original in enumerate(response.competencies):
        row = _raw(original)
        id_ = row.get("competency") if isinstance(row, dict) else None
        if not isinstance(id_, str) or id_ not in targets:
            defects.append(_record_defect(
                index, SUITABILITY, id_ if isinstance(id_, str) else None, row,
                "unexpected_suitability_competency",
                f"Return one object for each requested competency: {', '.join(sorted(targets))}.",
                field=("competency",), actual=id_, contract=True, position=pos,
            ))
            continue
        groups.setdefault(id_, []).append((pos, row))

    valid = {}
    for id_ in sorted(targets):
        entries = groups.get(id_, ())
        if not entries:
            defects.append(_record_defect(
                index, SUITABILITY, id_, None, "missing_suitability_competency",
                "Return one evidence-based record for this competency.",
                field=("competency",), actual="missing", contract=True,
            ))
            continue
        normalized = []
        for pos, original in entries:
            row = {**original}
            for field in ("paragraph_refs", "worthwhile", "reading_scope", "compatible_families"):
                if field in row:
                    corrections.append({
                        "competency": id_, "path": ["competencies", pos, field],
                        "code": "derived_field_removed", "original": row.pop(field),
                    })
            for field in ("sentence_ids", "potential_concepts", "viable_families"):
                values = row.get(field)
                if isinstance(values, list) and all(isinstance(value, str) for value in values):
                    row[field] = list(dict.fromkeys(values))
                    if row[field] != values:
                        corrections.append({"competency": id_, "path": ["competencies", pos, field],
                                            "code": "duplicates_removed", "original": values,
                                            "corrected": row[field]})
            normalized.append(row)

        pos, original = entries[0]
        if any(row != normalized[0] for row in normalized[1:]):
            defects.append(_record_defect(
                index, SUITABILITY, id_, original, "conflicting_suitability_records",
                "Return a single judgment for this competency grounded in the frozen passage.",
                field=("competency",), actual=[row for _, row in entries],
                contract=True, position=pos,
            ))
            continue
        if len(entries) > 1:
            corrections.append({
                "competency": id_, "path": ["competencies"], "code": "identical_records_merged",
                "positions": [i for i, _ in entries],
            })
        try:
            item = CompetencySuitability.model_validate(normalized[0])
        except ValidationError as exc:
            defects.extend(_schema_issues(
                index, SUITABILITY, id_, original, exc, position=pos,
            ))
            continue

        issues = _control_issues(index, SUITABILITY, id_, original, item, position=pos)

        def reject(code, field, expected):
            issues.append(_record_defect(
                index, SUITABILITY, id_, original, code, expected, field=(field,),
                actual=getattr(item, field), contract=True, position=pos,
            ))

        invalid = [ref for ref in item.sentence_ids if ref not in index.sentences]
        if invalid:
            reject("invalid_suitability_evidence", "sentence_ids",
                   f"Replace or remove these unrecognized IDs: {', '.join(invalid)}. "
                   "Use only supporting sentence IDs from the frozen index.")
        allowed = contract["competencies"][id_]["families"]
        if set(item.viable_families) - set(allowed):
            reject("incompatible_suitability_family", "viable_families",
                   f"Suggest only promising families from: {', '.join(allowed)}.")
        if not item.justification.strip():
            reject("empty_suitability_justification", "justification",
                   "Give a brief passage-based justification.")
        if any(not concept.strip() for concept in item.potential_concepts):
            reject("empty_suitability_concept", "potential_concepts", "Use nonblank concepts.")
        if item.suitability == "unsuitable" and item.viable_families:
            reject("inconsistent_suitability", "viable_families",
                   "Use an empty family list for an unsuitable classification, or correct it "
                   "if the passage supports a promising family.")
        if item.suitability == "strong" and not item.viable_families:
            reject("missing_suitability_families", "viable_families",
                   "Name at least one promising family for strong, or revise the classification.")
        if item.suitability == "strong" or item.viable_families:
            if not invalid and (not item.sentence_ids or id_ == "R09" and len(
                _support(index, item.sentence_ids) or ()
            ) < 2):
                reject("insufficient_suitability_evidence", "sentence_ids",
                       "Cite relevant sentence IDs from at least two paragraphs." if id_ == "R09"
                       else "Cite at least one relevant existing sentence ID.")
            if not item.potential_concepts:
                reject("missing_suitability_concepts", "potential_concepts",
                       "Supply at least one specific passage-supported concept.")
        if issues:
            defects.extend(issues)
        else:
            valid[id_] = item
    return valid, defects, corrections


def suitability_findings(index, contract, records):
    """Supply ranked observations alongside every legally available pairing."""
    order = {"strong": 0, "moderate": 1, "unknown": 2, "unsuitable": 3}
    findings = []
    for id_, definition in contract["competencies"].items():
        item = records.get(id_)
        row = item.model_dump() if item else {"competency": id_, "suitability": "unknown"}
        paragraphs = _support(index, item.sentence_ids) if item else None
        findings.append({
            **row, "compatible_families": definition["families"],
            "evidence_paragraph_refs": [
                ref for ref in index.paragraphs if paragraphs and ref in paragraphs
            ],
        })
    return sorted(findings, key=lambda row: order[row["suitability"]])


class Mention(Excerpt):
    sentence_id: Ref
    start: StrictInt | None = None
    end: StrictInt | None = None


class ReferenceTarget(Mention):
    start: StrictInt
    end: StrictInt


class ReferenceRelationship(Contract):
    id: Ref
    slot: Ref
    reference_type: Literal["pronoun", "nominal"]
    target: ReferenceTarget
    antecedent: Mention
    context_sentence_ids: ContextSentences
    grammatical_explanation: Text


class OpportunityRepair(Contract):
    paragraph: Ref
    objective: ExplanationText


def evidence_scope(slot):
    if slot["competency"] in {"R01", "R07", "R09"} or slot["family"] in JUDGMENT:
        return "whole_passage"
    if slot["family"] == "REFERENCE_IDENTIFICATION":
        return "target_and_antecedent"
    if slot["competency"] in {"R03", "R04", "R05", "R06", "R08"}:
        return "contextual"
    return "explicit_detail"


def reading_scope(index, opportunity, *, evidence_ids=None):
    """Derive reading context independently of the answer's decisive evidence."""
    mode = evidence_scope(opportunity.model_dump())
    refs = _support(index, evidence_ids if evidence_ids is not None
                    else opportunity.evidence_sentence_ids) or set()
    return {
        "mode": mode,
        "paragraph_refs": [
            ref for ref in index.paragraphs if mode == "whole_passage" or ref in refs
        ],
    }


def _require_version(version, index, stage):
    if version != index.version:
        raise DraftFailure(Defect(
            stage, "passage_version_mismatch", path=("passage_version",),
            expected=f"Echo the frozen passage version {index.version} exactly.",
            observed=version, actual=version, available_identifiers=tuple(index.sentences),
            category=FailureCategory.CONTRACT,
        ))


def verify_passage(response, index, stage):
    _require_version(response.passage_version, index, stage)
    return response


def verify_discovery(response, index, limit):
    """Check the frozen version and cut an oversized batch down to ``limit`` records."""
    verify_passage(response, index, PLANNING)
    rows = list(response.opportunities)
    if len(rows) <= limit:
        return response
    kept = _fit_opportunities(rows, limit)
    if isinstance(response, PartialResponse):
        return replace(response, opportunities=kept)
    return response.model_copy(update={"opportunities": list(kept)})


def _fit_opportunities(rows, limit):
    """Keep whole task units, one per difficulty band first, then in response order."""
    raw = [_raw(row) for row in rows]
    units = {}
    for pos, row in enumerate(raw):
        content = row if isinstance(row, dict) else {}
        task = content.get("task_id")
        # Judgment rows stay scoreable alone, so their task never binds them together.
        grouped = isinstance(task, str) and str(content.get("family")) not in JUDGMENT
        units.setdefault(task if grouped else pos, []).append(pos)
    # A task with more than four members fails qualification, so it goes last.
    ordered = sorted(units.values(), key=lambda unit: len(unit) > 4)
    kept, covered = set(), set()

    def take(unit):
        if kept.isdisjoint(unit) and len(kept) + len(unit) <= limit:
            kept.update(unit)
            covered.update(
                str(raw[pos].get("difficulty")) for pos in unit if isinstance(raw[pos], dict)
            )

    for band in get_args(Band):
        for unit in ordered:
            if band in covered:
                break
            if len(unit) <= 4 and any(
                isinstance(raw[pos], dict) and raw[pos].get("difficulty") == band for pos in unit
            ):
                take(unit)
    for unit in ordered:
        take(unit)
    return tuple(row for pos, row in enumerate(rows) if pos in kept)


def _support(index, ids):
    if not ids or len(ids) != len(set(ids)) or any(ref not in index.sentences for ref in ids):
        return None
    return {index.sentences[ref].paragraph for ref in ids}


def _occurrences(text, phrase, *, flags=0):
    return list(re.finditer(rf"(?<!\w){re.escape(phrase)}(?!\w)", text, flags))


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
        (start, end) for start, end in excerpt_locations(
            source, mention.text, whole_words=True, start=sentence.start, end=sentence.end,
        ) if source[start:end] == mention.text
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
        and source[start:end] == target.text
        and (start, end) in excerpt_locations(source, target.text, whole_words=True,
                                              start=start, end=end)
    ):
        return start, end
    return None


def option_value(text):
    return re.sub(r"^(?:a|an|the)\s+", "", " ".join(text.split()).casefold())


def _overlaps_option(label, other):
    return bool(label and other and (_occurrences(label, other) or _occurrences(other, label)))


def _candidate_defect(candidate, code, *path, observed=None, stage=PLANNING):
    return Defect(stage, code, candidate.slot, path=path, observed=observed)


def reference_relationship_defects(candidate, index):
    defects = []
    target = target_location(index, candidate.target)
    antecedent = mention_location(index, candidate.antecedent)
    target_sentence = index.sentences.get(candidate.target.sentence_id)
    if target is None:
        repeated = (
            target_sentence
            and target_sentence.paragraph == candidate.target.paragraph
            and len(excerpt_locations(target_sentence.text, candidate.target.text,
                                      whole_words=True)) > 1
        )
        code = (
            "ambiguous_target_occurrence"
            if repeated and candidate.target.start == candidate.target.end
            else "invalid_target_location"
        )
        defects.append(_candidate_defect(candidate, code, "target"))
    if antecedent is None:
        defects.append(_candidate_defect(candidate, "invalid_antecedent_location", "antecedent"))
    if word_count(candidate.antecedent.text) > MAX_ANTECEDENT_WORDS:
        defects.append(_candidate_defect(candidate, "antecedent_word_limit", "antecedent"))
    ids = candidate.context_sentence_ids
    if not _support(index, ids) or {
        candidate.target.sentence_id,
        candidate.antecedent.sentence_id,
    } - set(ids):
        defects.append(
            _candidate_defect(candidate, "invalid_reference_context", "context_sentence_ids")
        )
    if (
        target and antecedent and candidate.target.paragraph == candidate.antecedent.paragraph
        and spans_overlap(target, antecedent)
    ):
        defects.append(_candidate_defect(candidate, "overlapping_reference_spans", "antecedent"))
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
    return tuple(defects)


def highlight(text, start, end):
    return (
        escape(text[:start], quote=False)
        + "<u>"
        + escape(text[start:end], quote=False)
        + "</u>"
        + escape(text[end:], quote=False)
    )


def reference_prompt(index, candidate):
    target = candidate.target
    occurrences = [start for start, _ in excerpt_locations(
        index.paragraphs[target.paragraph], target.text, whole_words=True,
    )]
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


# Separate discovery from independent passage-based feasibility and item authoring.
INITIAL_OPPORTUNITIES = 24
SUPPLEMENT_OPPORTUNITIES = 10
MAX_OPPORTUNITIES = INITIAL_OPPORTUNITIES + SUPPLEMENT_OPPORTUNITIES
MAX_CONFLICTS = 96
MAX_PASSAGE_REPAIRS = 6
OPPORTUNITY_VERSION = "passage-opportunities-5"
CHOICE = {"MULTIPLE_CHOICE", "VOCABULARY_IN_CONTEXT", "REFERENCE_IDENTIFICATION"}
MAX_EVIDENCE_SENTENCES = 12
EvidenceRefs = Annotated[list[Ref], Field(max_length=MAX_EVIDENCE_SENTENCES)]


class SpanSelection(Contract):
    sentence_id: Ref
    text: ConceptText
    context: ConceptText | None = None

    @model_validator(mode="before")
    @classmethod
    def ignore_model_offsets(cls, data):
        if isinstance(data, dict):
            return {key: value for key, value in data.items() if key not in {"start", "end"}}
        return data


class ReferencePlan(Contract):
    kind: Literal["pronoun", "nominal"]
    target: SpanSelection
    antecedent: SpanSelection | None
    relationship: ExplanationText


class Opportunity(Contract):
    id: Ref
    family: Family
    competency: Competency
    difficulty: ScoredBand
    concept: ConceptText
    reasoning: ExplanationText
    evidence_sentence_ids: EvidenceRefs
    explanation: ExplanationText
    feasibility: Literal["promising", "uncertain"]
    task_id: Ref | None = None
    judgment_proposition: ConceptText | None = None


class FeasibilityResponse(Contract):
    passage_version: PassageVersion
    opportunities: list[Opportunity] = Field(max_length=INITIAL_OPPORTUNITIES)


Rejection = Literal[
    "unsupported_opportunity", "ambiguous_opportunity", "incompatible_task",
    "unnecessary_reasoning", "opportunity_difficulty_mismatch", "duplicate_concept",
    "infeasible_distractors", "invalid_task_package", "invalid_opportunity_evidence",
    "invalid_extractive_span", "invalid_reference_positions",
]


class OpportunityVerdict(Contract):
    id: Ref
    # Field order is the order the model writes: reasoning settles before the key.
    reason: ReviewText
    answer: ConceptText | None = None
    judgment_relation: JudgmentRelation | None = None
    searched_full_passage: StrictBool = False
    evidence_sentence_ids: EvidenceRefs = Field(default_factory=list)
    estimated_difficulty: Band
    quality: Literal["strong", "adequate", "rejected"]
    rejection_code: Rejection | None
    distractors_feasible: StrictBool
    reference: ReferencePlan | None


class ConflictSupport(Contract):
    source: Ref
    clue: ConceptText
    target_text: ConceptText
    sentence_id: Ref | None = None


class OpportunityConflict(Contract):
    left: Ref
    right: Ref
    reason: Literal[
        "duplicate_concept", "duplicate_reasoning", "overlapping_evidence",
        "answer_leakage", "answer_dependency", "no_conflict",
    ]
    explanation: ReviewText
    support: ConflictSupport | None = None


class OpportunityReviewResponse(Contract):
    passage_version: PassageVersion
    verdicts: list[OpportunityVerdict] = Field(max_length=MAX_OPPORTUNITIES)
    conflicts: list[OpportunityConflict] = Field(max_length=MAX_CONFLICTS)
    passage_repairs: list[OpportunityRepair] = Field(max_length=MAX_PASSAGE_REPAIRS)
    passage_issue: ReviewText | None = None


class ApprovedOpportunity(Contract):
    proposal: Opportunity
    verdict: OpportunityVerdict
    conflicts: list[Ref]

    @model_validator(mode="after")
    def consistent_verdict(self):
        if (
            self.verdict.id != self.proposal.id
            or (not self.verdict.answer and self.proposal.family not in EXTRACTIVE)
            or self.verdict.rejection_code is not None or self.verdict.quality == "rejected"
        ):
            raise ValueError("An approved opportunity requires a feasible verdict for its ID")
        if self.proposal.judgment_proposition is not None and (
            self.proposal.family not in JUDGMENT
            or not judgment_proposition(self.proposal.judgment_proposition)
            or (relation := self.verdict.judgment_relation) is None
            or self.verdict.answer != judgment_key(self.proposal.family, relation)
            or (relation == "unstated" and (
                self.verdict.evidence_sentence_ids or not self.verdict.searched_full_passage
            ))
            or (relation != "unstated" and not self.verdict.evidence_sentence_ids)
        ):
            raise ValueError("An approved judgment requires a grounded verdict for its proposition")
        return self

    @property
    def families(self):
        return [self.proposal.family]

    def score_for(self, family):
        return 54 if self.verdict.quality == "strong" else 4


def resolve_span(index, selection):
    """Resolve an exact phrase occurring once in the specified sentence."""
    sentence = index.sentences.get(selection.sentence_id)
    if sentence is None:
        return None
    if selection.text != selection.text.strip():
        return None
    source = index.paragraphs[sentence.paragraph]
    locations = resolve_excerpt(
        source, selection.text, start=sentence.start, end=sentence.end,
        context=selection.context, whole_words=True,
    )
    if len(locations) != 1:
        return None
    start, end = locations[0]
    return ReferenceTarget(
        sentence_id=sentence.id, paragraph=sentence.paragraph, text=source[start:end],
        start=start, end=end,
    )


def _resolved_mention(sentence, match):
    return ReferenceTarget(
        sentence_id=sentence.id, paragraph=sentence.paragraph, text=match[0],
        start=sentence.start + match.start(), end=sentence.start + match.end(),
    )


def span_id(index, span):
    return "s-" + sha256(
        f"{index.version}:{span.sentence_id}:{span.start}:{span.end}".encode()
    ).hexdigest()[:30]


def _relationship(verdict, index, slot):
    ref = verdict.reference
    if ref is None or ref.antecedent is None:
        return None
    target, antecedent = resolve_span(index, ref.target), resolve_span(index, ref.antecedent)
    if target is None or antecedent is None:
        return None
    return ReferenceRelationship(
        id=span_id(index, target), slot=slot, reference_type=ref.kind,
        target=target, antecedent=antecedent, context_sentence_ids=list(dict.fromkeys([
            target.sentence_id, antecedent.sentence_id, *verdict.evidence_sentence_ids,
        ]))[:MAX_EVIDENCE_SENTENCES], grammatical_explanation=ref.relationship,
    )


CORRECTIONS = {
    "unsupported_opportunity": (
        "Use a passage-supported concept or drop the competency if enough others are available."
    ),
    "ambiguous_opportunity": "Narrow the concept to one defensible answer or replace it.",
    "incompatible_task": "Use another allowed family that can assess this competency.",
    "unnecessary_reasoning": "Require the reading operation assigned to the competency.",
    "opportunity_difficulty_mismatch": (
        "Independently verify the reading demand and use its supported band."
    ),
    "duplicate_concept": "Keep the stronger opportunity and discover a distinct alternative.",
    "infeasible_distractors": (
        "Identify plausible competing interpretations or revise the concept or family."
    ),
    "invalid_task_package": (
        "Return a complete 2–4 unit package with a fresh shared task_id and one key per member, "
        "or use compatible standalone families."
    ),
    "invalid_opportunity_evidence": (
        "Replace invalid citations with existing sentence IDs that decisively support the answer."
    ),
    "invalid_reference_positions": (
        "Supply exact, uniquely identifiable phrases and their actual sentence IDs. "
        f"The antecedent must identify the complete referent within {MAX_ANTECEDENT_WORDS} words."
    ),
    "invalid_extractive_span": (
        "Locate one exact, unambiguous passage span within the word cap "
        "or use a compatible non-extractive family."
    ),
}


@dataclass(frozen=True)
class PartialResponse:
    passage_version: str
    opportunities: tuple = ()
    verdicts: tuple = ()
    conflicts: tuple = ()
    passage_repairs: tuple = ()
    passage_issue: object = None
    metadata_errors: tuple = ()
    competencies: tuple = ()

    def model_dump(self, *, mode="python"):
        return asdict(self)


def partial_response(schema, payload):
    """Validate the envelope here and defer each child record to passage-aware validation."""
    if not isinstance(payload, dict):
        return schema.model_validate(payload)
    header = {**payload}
    primary = {SuitabilityResponse: "competencies", FeasibilityResponse: "opportunities",
               OpportunityReviewResponse: "verdicts"}[schema]
    if isinstance(header.get(primary), list):
        header[primary] = []
    events = []
    if schema is SuitabilityResponse:
        for field in payload.keys() - {"passage_version", primary}:
            events.append({"code": "unexpected_suitability_metadata_removed",
                           "path": [field], "original": header.pop(field)})
    ancillary = {}
    if schema is OpportunityReviewResponse:
        for field in ("conflicts", "passage_repairs"):
            raw = header.get(field)
            if isinstance(raw, list):
                ancillary[field] = tuple(raw)
            else:
                events.append({"code": "invalid_review_metadata", "field": field, "original": raw})
            header[field] = []
        header["passage_issue"] = None
    schema.model_validate(header)
    return PartialResponse(
        passage_version=payload["passage_version"],
        passage_issue=payload.get("passage_issue"),
        metadata_errors=tuple(events),
        **{primary: tuple(payload[primary]), **ancillary},
    )


def _raw(item):
    if not isinstance(item, Contract):
        return item
    data = item.model_dump()
    # Keep legacy opportunity records stable for cached verdicts and recovery.
    if isinstance(item, Opportunity) and item.judgment_proposition is None:
        data.pop("judgment_proposition")
    if isinstance(item, OpportunityVerdict) and item.judgment_relation is None:
        data.pop("judgment_relation")
        data.pop("searched_full_passage")
    return data


def _task_for(defects):
    raw = defects[0].observed["rejected"]
    ref = raw.get("task_id") if isinstance(raw, dict) else None
    return ref if isinstance(ref, str) else None


def revision_batch(defects, limit):
    packages = {}
    for key, group in defects.items():
        task = _task_for(group)
        packages.setdefault(("task", task) if task else ("item", key), []).append(key)
    selected = {}
    for keys in packages.values():
        if len(selected) + len(keys) <= limit:
            selected.update((key, defects[key]) for key in keys)
    return selected


def _context(index, raw, extra=()):
    raw = raw if isinstance(raw, dict) else {}
    ids = raw.get("evidence_sentence_ids", raw.get("sentence_ids"))
    ids = [ref for ref in ids if isinstance(ref, str)] if isinstance(ids, list) else []
    refs = raw.get("paragraph_refs")
    paragraphs = {ref for ref in refs if isinstance(ref, str)} if isinstance(refs, list) else set()
    cited = set(ids) | set(extra)
    paragraphs.update(index.sentences[ref].paragraph for ref in cited if ref in index.sentences)
    return [
        {"sentence_id": ref, "paragraph": row.paragraph, "text": row.text}
        for ref, row in index.sentences.items() if row.paragraph in paragraphs
    ]


def _record_defect(index, stage, id_, raw, code, rule, *, field, actual, reason=None,
                   verdict=None, contract=False, position=None):
    collection = {REVIEW: "verdicts", PLANNING: "opportunities", SUITABILITY: "competencies"}
    context = _context(index, raw, verdict.evidence_sentence_ids
                       if isinstance(verdict, OpportunityVerdict) else ())
    return Defect(
        stage, code, id_,
        path=(collection[stage], position if position is not None else id_ or "<missing>", *field),
        available_identifiers=tuple(index.sentences),
        category=FailureCategory.CONTRACT if contract else None,
        observed={
            "rejected": raw, "actual": actual, "reason": reason or rule,
            "review_findings": _raw(verdict),
            "evidence": context,
            "immutable_fields": ["passage_version", "blueprint_hash", "assessment_contract"],
        },
        expected=rule,
    )


def _schema_issues(index, stage, id_, original, exc, *, verdict=None, position=None):
    return [
        _record_defect(
            index, stage, id_, original, f"schema_{error['type']}", error["msg"],
            field=error["loc"], actual=error.get("input"), verdict=verdict, contract=True,
            reason=f"Response field violates the schema: {error['msg']}", position=position,
        )
        for error in exc.errors(include_url=False)
    ]


def _control_issues(index, stage, id_, original, record, *, verdict=None, position=None):
    raw = _raw(record)
    found = []

    def scan(value, path):
        if isinstance(value, dict):
            for key, child in value.items():
                scan(child, (*path, key))
        elif isinstance(value, list):
            for pos, child in enumerate(value):
                scan(child, (*path, pos))
        elif isinstance(value, str) and re.search(r"[\x00-\x08\x0b\x0e-\x1f]", value):
            found.append(_record_defect(
                index, stage, id_, original, "schema_invalid_control_character",
                "Use ordinary text without control characters.", field=path, actual=value,
                verdict=verdict, contract=True, position=position,
            ))

    scan(raw, ())
    return found


def _opportunity_defect(index, item, code, rule, *, verdict=None, field=None, actual=None):
    fields = {
        "incompatible_task": "family", "unsuitable_opportunity": "family",
        "unsupported_opportunity": "competency", "unnecessary_reasoning": "reasoning",
        "invalid_task_package": "task_id", "duplicate_concept": "concept",
        "ambiguous_opportunity": "concept", "infeasible_distractors": "distractors_feasible",
        "invalid_extractive_span": "answer", "invalid_judgment_outcome": "answer",
        "opportunity_difficulty_mismatch": "estimated_difficulty",
        "invalid_reference_positions": "reference", "multiple_defensible_antecedents": "reference",
        "incomplete_opportunity": "concept",
    }
    field = field or fields.get(code, "evidence_sentence_ids")
    observed = _raw(verdict if verdict else item)
    if actual is None:
        actual = observed.get(field, _raw(item).get(field))
    return _record_defect(
        index, REVIEW if verdict else PLANNING, item.id, _raw(item), code, rule,
        field=(field,), actual=actual, reason=verdict.reason if verdict else rule,
        verdict=verdict,
    )


def _evidence_issue(item, index, ids, *, allows_absence):
    paragraphs = _support(index, ids)
    if paragraphs is None and (ids or not allows_absence):
        return (
            "invalid_opportunity_evidence",
            f"Cite existing, distinct evidence sentence IDs (up to {MAX_EVIDENCE_SENTENCES}).",
        )
    if item.competency == "R09" and (not paragraphs or len(paragraphs) < 2):
        return (
            "insufficient_distributed_evidence",
            "Cite decisive evidence from two or more paragraphs.",
        )
    return None


def without_derived_context(raw):
    if not isinstance(raw, dict):
        return raw
    return {key: value for key, value in raw.items()
            if key not in {"paragraph_refs", "reading_scope"}}


def qualified_proposals(
    response, index, spec, *, limit=INITIAL_OPPORTUNITIES, existing=(), retained=(),
    require_judgment_proposition=False,
):
    response = verify_discovery(response, index, limit)
    raw = [_raw(item) for item in response.opportunities]
    reserved_ids = {item.id if isinstance(item, Opportunity) else item for item in existing}
    reserved_tasks = {item.task_id for item in (*existing, *retained)
                      if isinstance(item, Opportunity) and item.task_id}
    counts = Counter(row["id"] for row in raw if isinstance(row, dict)
                     and isinstance(row.get("id"), str))
    found, rejected, candidates = {}, {}, list(retained)
    candidate_originals = {}
    broken_tasks = set()
    for pos, original in enumerate(raw):
        content = original if isinstance(original, dict) else {}
        id_ = content.get("id")
        id_ = id_ if isinstance(id_, str) else f"#{pos + 1}"
        task = content.get("task_id")
        try:
            item = Opportunity.model_validate(without_derived_context(original))
        except ValidationError as exc:
            defects = _schema_issues(index, PLANNING, id_, original, exc, position=pos)
        else:
            defects = _control_issues(index, PLANNING, id_, original, item, position=pos)
            defect = None
            if counts[id_] > 1 or id_ in reserved_ids or id_ in {a.id for a in retained}:
                defect = _record_defect(index, PLANNING, id_, original, "invalid_opportunity_id",
                                        "Use one allowed, unique opportunity ID per record.",
                                        field=("id",), actual=id_, contract=True, position=pos)
            if defect is not None:
                defects.append(defect)
            if not defects:
                candidates.append(item)
                candidate_originals[id_] = (pos, original)
                continue
        rejected.setdefault(id_, []).extend(defects)
        family = content.get("family")
        if isinstance(task, str) and (not isinstance(family, str) or family not in JUDGMENT):
            broken_tasks.add(task)

    for item in candidates:
        issue = _evidence_issue(
            item, index, item.evidence_sentence_ids, allows_absence=item.family in JUDGMENT,
        )
        field = None
        if (item.family not in spec.allowed_families
                or item.competency not in spec.allowed_competencies
                or item.competency not in COMPATIBLE[item.family]):
            issue = "incompatible_task", CORRECTIONS["incompatible_task"]
        elif (item.family in GROUPED and not item.task_id) or (
            item.family not in GROUPED | JUDGMENT and item.task_id
        ) or (
            item.task_id in reserved_tasks and item not in retained
        ):
            issue = "invalid_task_package", CORRECTIONS["invalid_task_package"]
        elif item.family in JUDGMENT and (
            item.judgment_proposition is not None or require_judgment_proposition
        ) and not judgment_proposition(item.judgment_proposition or ""):
            issue = "invalid_judgment_proposition", (
                "Supply the exact standalone declarative statement in judgment_proposition."
            )
            field = "judgment_proposition"
        elif item.family not in JUDGMENT and item.judgment_proposition is not None:
            issue = "incompatible_task", "Use judgment_proposition only for judgment families."
            field = "judgment_proposition"
        elif blank := next((name for name in ("concept", "reasoning", "explanation")
                            if not getattr(item, name).strip()), None):
            issue = "incomplete_opportunity", f"Supply a nonblank {blank}."
            field = blank
        if issue:
            defect = _opportunity_defect(index, item, *issue, field=field)
            rejected.setdefault(item.id, []).append(defect)
        else:
            found[item.id] = item

    _prune_tasks(index, candidates, found, rejected, reserved=broken_tasks)
    for id_, errors in rejected.items():
        if id_ in candidate_originals:
            pos, original = candidate_originals[id_]
            rejected[id_] = [
                replace(error, path=(error.path[0], pos, *error.path[2:]),
                        observed={**error.observed, "rejected": original})
                for error in errors
            ]
    return found, rejected


def retain_proposals(approved, source_evidence, revised):
    """Keep proposals with unchanged anchors. Review them again against the revised whole."""
    same = {
        ref for ref, row in revised.sentences.items()
        if source_evidence.get(ref) == {"paragraph": row.paragraph, "text": row.text}
    }
    tasks = {}
    for item in approved:
        proposal = item.proposal
        key = ("task", proposal.task_id) if proposal.task_id else ("item", proposal.id)
        tasks.setdefault(key, []).append(item)
    retained = []
    for members in tasks.values():
        # Leave space for new opportunities, including a complete two-member task.
        if len(retained) + len(members) > INITIAL_OPPORTUNITIES - 2:
            continue
        if all(
            item.verdict.evidence_sentence_ids
            and set(item.verdict.evidence_sentence_ids) <= same
            and set(item.proposal.evidence_sentence_ids) <= same
            for item in members
        ):
            retained.extend(item.proposal for item in members)
    return tuple(retained)


def _prune_tasks(index, proposals, found, rejected, *, reserved=()):
    tasks = {}
    for item in proposals:
        if item.task_id:
            tasks.setdefault(item.task_id, []).append(item)
    for task, members in tasks.items():
        surviving = [item for item in members if item.id in found]
        distinct_concepts = len({normal(item.concept) for item in members}) == len(members)
        complete = (task not in reserved and len(surviving) == len(members)
                    and 2 <= len(members) <= 4 and len({item.family for item in members}) == 1
                    and distinct_concepts)
        correction = CORRECTIONS["invalid_task_package"]
        if not distinct_concepts:
            correction = (
                "Give each member its own specific concept (one stem, claim or target). "
                "Share the task_id and bank across members. " + correction
            )
        elif complete:
            values = [found[item.id] for item in members]
            if isinstance(values[0], ApprovedOpportunity):
                ids = {item.id for item in members}
                if any(ids.intersection(item.conflicts) for item in values):
                    complete = False
                    correction = (
                        "Replace members with dependent or duplicated answers. " + correction
                    )
                elif members[0].family in MATCHING - {"MATCHING_INFORMATION"} and len({
                    normal(item.verdict.answer) for item in values
                }) != len(members):
                    complete = False
                    correction = "Give each member a distinct key in the shared bank. " + correction
        if not complete and all(item.family in JUDGMENT for item in members):
            for item in surviving:
                row = found[item.id]
                proposal = item.model_copy(update={"task_id": None})
                found[item.id] = (row.model_copy(update={"proposal": proposal})
                                  if isinstance(row, ApprovedOpportunity) else proposal)
        elif not complete:
            for item in surviving:
                removed = found.pop(item.id)
                rejected[item.id] = [_opportunity_defect(
                    index, item, "invalid_task_package", correction,
                    verdict=removed.verdict if isinstance(removed, ApprovedOpportunity) else None,
                )]


def blind_opportunities(proposals, index=None):
    rows = []
    for item in proposals.values():
        excluded = {"feasibility", "explanation"}
        if item.judgment_proposition is not None:
            excluded.update({"concept", "reasoning"})
        row = item.model_dump(exclude=excluded, exclude_none=True)
        if index is not None:
            row["reading_scope"] = reading_scope(index, item)
        rows.append(row)
    return rows


def _substantiated_conflict(link, index, proposals):
    support = link.support
    pair = {link.left, link.right}
    if support is None or support.source not in pair or not pair <= proposals.keys():
        return False
    source = proposals[support.source]
    target_id = link.right if link.left == support.source else link.left
    target = proposals[target_id]
    if not excerpt_locations(target.judgment_proposition or target.concept, support.target_text,
                             whole_words=True):
        return False
    if link.reason == "answer_leakage":
        return support.sentence_id is None and bool(excerpt_locations(
            source.judgment_proposition or source.concept, support.clue, whole_words=True,
        ))
    return (
        support.sentence_id in source.evidence_sentence_ids
        and support.sentence_id in index.sentences
        and bool(excerpt_locations(index.sentences[support.sentence_id].text, support.clue,
                                   whole_words=True))
    )


def review_records(response, index, proposals, *, known_ids, focus_ids=None, compare_to=None):
    _require_version(response.passage_version, index, REVIEW)
    rows, rejected, audit = {}, {}, list(getattr(response, "metadata_errors", ()))
    raw = [_raw(row) for row in response.verdicts]
    counts = Counter(row["id"] for row in raw if isinstance(row, dict)
                     and isinstance(row.get("id"), str))
    for pos, original in enumerate(raw):
        if pos >= MAX_OPPORTUNITIES:
            audit.append({"code": "verdict_limit", "row": pos + 1, "original": original})
            continue
        id_ = original.get("id") if isinstance(original, dict) else None
        if not isinstance(id_, str) or id_ not in proposals:
            audit.append({"code": "unexpected_verdict_id", "row": pos + 1, "original": original})
            continue
        item = proposals[id_]
        if counts[id_] > 1:
            rejected.setdefault(id_, []).append(_record_defect(
                index, REVIEW, id_, _raw(item), "duplicate_verdict_id",
                "Return exactly one verdict per requested ID.", field=("id",),
                actual=counts[id_], verdict=original, contract=True, position=pos,
            ))
            continue
        try:
            data = original
            if item.family == "REFERENCE_IDENTIFICATION":
                data = {**original, "answer": None}
            row = OpportunityVerdict.model_validate(data)
        except ValidationError as exc:
            rejected[id_] = _schema_issues(
                index, REVIEW, id_, _raw(item), exc, verdict=original, position=pos,
            )
        else:
            issues = _control_issues(
                index, REVIEW, id_, _raw(item), row, verdict=original, position=pos,
            )
            if issues:
                rejected[id_] = issues
            else:
                rows[id_] = row
    for id_ in proposals.keys() - rows.keys() - rejected.keys():
        rejected[id_] = [_record_defect(
            index, REVIEW, id_, _raw(proposals[id_]), "missing_verdict",
            "Independently solve the opportunity and return its verdict.", field=("id",),
            actual="missing", contract=True,
        )]

    def ancillary(items, schema, field):
        limit = MAX_CONFLICTS if field == "conflicts" else MAX_PASSAGE_REPAIRS
        for pos, original in enumerate(items):
            raw = _raw(original)
            if pos >= limit:
                audit.append({"code": "review_metadata_limit", "field": field, "original": raw})
                continue
            try:
                yield schema.model_validate(raw)
            except ValidationError as exc:
                audit.append({"code": "schema_validation", "field": field, "row": pos + 1,
                              "original": raw, "errors": exc.errors(include_url=False)})

    focus_ids = proposals.keys() if focus_ids is None else focus_ids
    comparison = (compare_to or {}) | proposals
    by_pair = {}
    for link in ancillary(response.conflicts, OpportunityConflict, "conflicts"):
        pair = tuple(sorted((link.left, link.right)))
        explanation = link.explanation.strip()
        hard = link.reason not in {"overlapping_evidence", "no_conflict"}
        generic = re.fullmatch(
            r"(?:both )?(?:questions |opportunities )?(?:use|share) (?:the )?same "
            r"(?:paragraph|evidence|competency|format)[.!]?", explanation, re.I,
        )
        if (link.left == link.right or not set(pair) <= known_ids or not set(pair) & focus_ids
                or not explanation or hard and (word_count(explanation) < 6 or generic)):
            audit.append({"code": "invalid_conflict", "original": _raw(link)})
        else:
            by_pair.setdefault(pair, []).append(link)
    links = []
    for group in by_pair.values():
        if len({link.reason for link in group}) > 1:
            audit.extend({"code": "contradictory_conflict", "field": "conflicts",
                          "original": _raw(link)} for link in group)
        elif group[0].reason in {"answer_leakage", "answer_dependency"}:
            grounded = [link for link in group if _substantiated_conflict(link, index, comparison)]
            if grounded:
                links.append(grounded[0])
            else:
                audit.extend({"code": "unsubstantiated_conflict", "original": _raw(link)}
                             for link in group)
        else:
            links.append(group[0])
    hints = []
    for hint in ancillary(response.passage_repairs, OpportunityRepair, "passage_repairs"):
        if hint.paragraph in index.paragraphs and hint.objective.strip():
            hints.append(hint)
        else:
            audit.append({"code": "invalid_paragraph_repair", "original": _raw(hint)})
    issue = response.passage_issue
    if issue is not None and (not isinstance(issue, str) or not issue.strip() or len(issue) > 800):
        audit.append({"code": "invalid_passage_issue", "original": issue})
        issue = None
    return rows, rejected, links, hints, issue, audit


def approve_opportunities(
    response, index, proposals, *, previous=(), spec, malformed=None,
    adjudicator: adjudication.Adjudicator | None = None, reserve=0,
):
    known = proposals.keys() | {item.proposal.id for item in previous}
    if malformed is None:
        records = review_records(response, index, proposals, known_ids=known,
                                 compare_to={item.proposal.id: item.proposal for item in previous})
        rows, malformed, links, _, _, _ = records
    else:
        _require_version(response.passage_version, index, REVIEW)
        rows = {row.id: row for row in response.verdicts}
        links = response.conflicts
    rejected = dict(malformed)
    checks = {}
    for id_, verdict in rows.items():
        item = proposals[id_]
        hard = _verdict_hard_issue(item, verdict, index, spec)
        if verdict.rejection_code and verdict.rejection_code not in adjudication.SEMANTIC_RULES[
            REVIEW
        ]:
            hard = verdict.rejection_code, CORRECTIONS[verdict.rejection_code]
        if hard:
            # Preserve the original negative judgment when the record cannot be approved.
            issue = (verdict.rejection_code, CORRECTIONS[verdict.rejection_code]) if (
                verdict.rejection_code
            ) else hard
            missing_answer = issue[0] == "unsupported_opportunity" and not verdict.rejection_code
            rejected[id_] = [_opportunity_defect(
                index, item, *issue, verdict=verdict, field="answer" if missing_answer else None,
            )]
            continue
        checks[id_] = _verdict_cases(item, verdict, index)

    comparison = {item.proposal.id: item.proposal for item in previous} | {
        id_: proposals[id_] for id_ in checks
    }
    conflict_cases = {}
    for link in links:
        if (
            link.reason in {"overlapping_evidence", "no_conflict"}
            or not {link.left, link.right} <= comparison.keys()
        ):
            continue
        left, right = comparison[link.left], comparison[link.right]
        if (
            normal(left.concept) == normal(right.concept)
            and normal(left.reasoning) == normal(right.reasoning)
        ):
            continue
        pair = tuple(sorted((link.left, link.right)))
        conflict_cases[pair] = adjudication.Case(
            Defect("opportunity_conflict", link.reason, "/".join(pair),
                   observed=link.model_dump(),
                   expected="Allocate independently answerable, distinct reading tasks."),
            {"opportunities": [comparison[id_].model_dump() for id_ in pair]},
            tuple(left.evidence_sentence_ids + right.evidence_sentence_ids),
        )
    grants = adjudicator.approve(
        index, [*(case for cases in checks.values() for case in cases), *conflict_cases.values()],
        reserve=reserve,
    ) if adjudicator else set()
    conflicts: dict[str, set[str]] = {id_: set() for id_ in known}
    for link in links:
        if link.reason in {"overlapping_evidence", "no_conflict"}:
            continue
        pair = tuple(sorted((link.left, link.right)))
        case = conflict_cases.get(pair)
        if case is None or case.key not in grants:
            conflicts[link.left].add(link.right)
            conflicts[link.right].add(link.left)

    approved = {}
    for id_, cases in checks.items():
        verdict, item = rows[id_], proposals[id_]
        remaining = [case.defect for case in cases if case.key not in grants]
        if remaining:
            rejected[id_] = remaining
            continue
        if cases:
            verdict = verdict.model_copy(update={
                "rejection_code": None,
                "quality": "adequate" if verdict.quality == "rejected" else verdict.quality,
                "estimated_difficulty": item.difficulty,
                "distractors_feasible": True if item.family in CHOICE | MATCHING else
                verdict.distractors_feasible,
            })
        approved[id_] = ApprovedOpportunity(
            proposal=item, verdict=_canonical_verdict(item, verdict, index),
            conflicts=sorted(conflicts[id_]),
        )
    combined = {
        item.proposal.id: item.model_copy(update={
            "conflicts": sorted(set(item.conflicts) | conflicts[item.proposal.id]),
        }) for item in (*previous, *approved.values())
    }
    def location(selection):
        span = resolve_span(index, selection)
        return (span.sentence_id, span.start, span.end) if span else None

    by_target: dict[tuple, list[tuple[ApprovedOpportunity, tuple | None]]] = {}
    ambiguous: dict[tuple, list[tuple[Opportunity, OpportunityVerdict]]] = {}
    for id_, verdict in rows.items():
        ref = verdict.reference
        if (id_ not in approved and proposals[id_].family == "REFERENCE_IDENTIFICATION"
                and verdict.rejection_code == "ambiguous_opportunity" and ref
                and (key := location(ref.target))):
            ambiguous.setdefault(key, []).append((proposals[id_], verdict))
    for item in combined.values():
        reference = item.verdict.reference
        if reference and reference.antecedent:
            target = location(reference.target)
            if target is not None:
                by_target.setdefault(target, []).append((item, location(reference.antecedent)))
    for target, group in by_target.items():
        items = [item for item, _ in group]
        resolutions = {antecedent for _, antecedent in group}
        if len(resolutions) > 1 or target in ambiguous:
            for item in items:
                combined.pop(item.proposal.id)
            for item, verdict in [
                *((row.proposal, row.verdict) for row in items), *ambiguous.get(target, ()),
            ]:
                rejected.setdefault(item.id, []).append(_opportunity_defect(
                    index, item, "multiple_defensible_antecedents",
                    "Choose a reference with one independently resolved antecedent occurrence.",
                    verdict=verdict,
                ))
        elif len(items) > 1:
            ids = {item.proposal.id for item in items}
            for item in items:
                id_ = item.proposal.id
                combined[id_] = item.model_copy(update={
                    "conflicts": sorted((ids | set(item.conflicts)) - {id_}),
                })
    packages = [*(item.proposal for item in previous), *proposals.values()]
    _prune_tasks(index, packages, combined, rejected)
    return tuple(combined.values()), rejected


def _canonical_verdict(item, verdict, index):
    if item.family == "REFERENCE_IDENTIFICATION":
        relationship = _relationship(verdict, index, item.id)
        return verdict.model_copy(update={
            "answer": relationship.antecedent.text,
            "evidence_sentence_ids": relationship.context_sentence_ids,
        })
    if item.family in EXTRACTIVE and verdict.answer is not None:
        answer = _opportunity_extract(verdict, index)
        return verdict.model_copy(update={"answer": answer})
    if item.family in JUDGMENT:
        relation = verdict.judgment_relation
        answer = (
            judgment_key(item.family, relation) if item.judgment_proposition and relation
            else judgment_label(verdict.answer or "")
        )
        return verdict.model_copy(update={"answer": answer})
    return verdict


def _opportunity_extract(verdict, index):
    # A continuous answer may cross sentence boundaries, but cannot splice separate excerpts.
    paras = {index.sentences[ref].paragraph for ref in verdict.evidence_sentence_ids}
    for ref, source in index.paragraphs.items():
        if ref not in paras:
            continue
        selected = set(verdict.evidence_sentence_ids)
        start = None
        end = None
        for sentence in index.sentences.values():
            if sentence.paragraph != ref:
                continue
            if sentence.id in selected:
                start = sentence.start if start is None else start
                end = sentence.end
            elif start is not None:
                if answer := resolve_extract([source[start:end]], verdict.answer):
                    return answer
                start = None
        if start is not None and (answer := resolve_extract([source[start:end]], verdict.answer)):
            return answer
    return None


def _verdict_hard_issue(item, verdict, index, spec):
    if (
        item.family not in spec.allowed_families
        or item.competency not in spec.allowed_competencies
        or item.competency not in COMPATIBLE[item.family]
    ):
        return "incompatible_task", CORRECTIONS["incompatible_task"]
    if not verdict.reason.strip():
        return "incomplete_opportunity", "Provide a reasoned judgment."
    answer = verdict.answer
    if item.family in JUDGMENT:
        if item.judgment_proposition:
            if not verdict.judgment_relation:
                return "invalid_judgment_outcome", (
                    "Classify the judgment_proposition as supported, contradicted, or unstated."
                )
            answer = judgment_key(item.family, verdict.judgment_relation)
            if answer == "NOT_GIVEN" and not verdict.searched_full_passage:
                return "invalid_judgment_outcome", "Check all paragraphs for both relations."
        else:
            answer = judgment_label(answer or "")
        labels = {"TRUE", "FALSE"} if item.family == "TRUE_FALSE_NOT_GIVEN" else {"YES", "NO"}
        if answer not in labels | {"NOT_GIVEN"}:
            expected_labels = ", ".join([*sorted(labels), "NOT_GIVEN"])
            return "invalid_judgment_outcome", f"Use one of {expected_labels}."
        if answer == "NOT_GIVEN" and verdict.evidence_sentence_ids:
            return ("invalid_opportunity_evidence",
                    "Use no decisive sentence IDs for absence. Explain nearby clues in the reason.")
    elif (item.family not in EXTRACTIVE | {"REFERENCE_IDENTIFICATION"}
            and (not answer or not answer.strip())):
        return "unsupported_opportunity", (
            "Supply the independently solved answer for this single member using its family rule."
        )
    if issue := _evidence_issue(
        item, index, verdict.evidence_sentence_ids,
        allows_absence=(item.family == "REFERENCE_IDENTIFICATION"
                        or item.family in JUDGMENT and answer == "NOT_GIVEN"),
    ):
        return issue
    if item.family == "MATCHING_INFORMATION" and answer not in index.paragraphs:
        return "invalid_opportunity_evidence", "Use the independently supported paragraph ref."
    if item.family in EXTRACTIVE and answer is not None:
        if (word_count(answer) > spec.extractive_max_words[item.family]
                or not _opportunity_extract(verdict, index)):
            return "invalid_extractive_span", CORRECTIONS["invalid_extractive_span"]
    if item.family == "REFERENCE_IDENTIFICATION":
        relationship = _relationship(verdict, index, item.id)
        correction = CORRECTIONS["invalid_reference_positions"]
        if relationship is None:
            reference = verdict.reference
            if reference is None or reference.antecedent is None:
                return "invalid_reference_positions", f"Supply both reference spans. {correction}"
            invalid = [field for field in ("target", "antecedent")
                       if resolve_span(index, getattr(reference, field)) is None]
            return "invalid_reference_positions", (
                f"The {' and '.join(invalid)} did not resolve uniquely. {correction}"
            )
        if defects := [
            row for row in reference_relationship_defects(relationship, index)
            if row.code != "nonreferential_pronoun"
        ]:
            issues = ", ".join(defect.code for defect in defects)
            return ("invalid_reference_positions",
                    f"Reference checks failed ({issues}). {correction}")
    elif verdict.reference is not None:
        return "incompatible_task", "Use a reference relationship only for reference questions."
    return None


def _reference_case(item, index, relationship):
    defect = _opportunity_defect(
        index, item, "nonreferential_pronoun",
        "The exact pronoun occurrence must refer to the selected antecedent.", field="reference",
    )
    return adjudication.Case(
        replace(defect, stage=REVIEW, path=("verdicts", item.id, "reference")),
        {"opportunity": _raw(item), "reference": relationship.model_dump(exclude={"slot"})},
        tuple(relationship.context_sentence_ids),
        tuple(sorted({relationship.target.sentence_id, relationship.antecedent.sentence_id})),
    )


def _verdict_cases(item, verdict, index):
    rules = {}
    if verdict.rejection_code:
        rules[verdict.rejection_code] = CORRECTIONS[verdict.rejection_code]
    elif verdict.quality == "rejected":
        rules["infeasible_opportunity"] = "Provide a viable concept and a reasoned judgment."
    if verdict.estimated_difficulty != item.difficulty:
        rules.setdefault(
            "opportunity_difficulty_mismatch",
            f"Verify independently assessed band {verdict.estimated_difficulty}; "
            f"proposed {item.difficulty}.",
        )
    if item.family in CHOICE | MATCHING and not verdict.distractors_feasible:
        rules.setdefault("infeasible_distractors", CORRECTIONS["infeasible_distractors"])
    cases = [
        adjudication.Case(
            _opportunity_defect(index, item, code, rule, verdict=verdict),
            {"opportunity": _raw(item), "independent_verdict": _raw(verdict)},
            tuple(verdict.evidence_sentence_ids or item.evidence_sentence_ids),
        )
        for code, rule in rules.items()
    ]
    if item.family == "REFERENCE_IDENTIFICATION":
        relationship = _relationship(verdict, index, item.id)
        if any(defect.code == "nonreferential_pronoun"
               for defect in reference_relationship_defects(relationship, index)):
            cases.append(_reference_case(item, index, relationship))
    return cases


FAMILY_ANSWERS = {
    "MULTIPLE_CHOICE": (
        "One passage-supported keyed option text. Plan three plausible alternatives."
    ),
    "VOCABULARY_IN_CONTEXT": (
        "One concise keyed sense in the same grammatical role as the expression. "
        "Plan three plausible competing senses."
    ),
    "TRUE_FALSE_NOT_GIVEN": (
        "TRUE for explicit support of a factual proposition, FALSE for contradiction of the "
        "same proposition, or NOT_GIVEN when neither holds anywhere in the passage."
    ),
    "YES_NO_NOT_GIVEN": (
        "YES for the writer's endorsement, NO for an incompatible writer position, or "
        "NOT_GIVEN when the passage establishes neither. Distinguish reported views."
    ),
    "MATCHING_HEADINGS": "One keyed heading text per section in the shared heading bank.",
    "MATCHING_INFORMATION": "One existing lower-case paragraph ref per member. Reuse is allowed.",
    "MATCHING_FEATURES": "One keyed person, group or feature label per member in a shared bank.",
    "MATCHING_SENTENCE_ENDINGS": (
        "One keyed ending per stem in a shared bank. Check that the keyed ending expresses "
        "the intended meaning and is supported; do not reject solely for surface grammar or "
        "an awkward grammatical join."
    ),
    "REFERENCE_IDENTIFICATION": (
        "Use null answer. Supply the reference kind, exact target and exact, complete antecedent "
        f"of up to {MAX_ANTECEDENT_WORDS} words, each with its actual sentence ID. Where a phrase "
        "repeats in its sentence, give an exact enclosing excerpt that singles out the occurrence. "
        "Give the grammatical or discourse link and check three distinct, eliminable alternatives."
    ),
    "SHORT_ANSWER": (
        "One uniquely supported contiguous extract answering a single request. A count question "
        "must accept the exact count alone. For a count and a separate time or other detail, "
        "ask for one coherent passage description or use a compatible selection family."
    ),
    "SENTENCE_COMPLETION": "One contiguous passage extract containing only the words in the gap.",
    "SUMMARY_COMPLETION": "One contiguous passage extract per gap in the connected summary.",
    "NOTE_COMPLETION": "One contiguous passage extract per gap in the shared notes.",
    "TABLE_COMPLETION": "One contiguous passage extract in the last cell of each table row.",
    "FLOWCHART_COMPLETION": "One contiguous passage extract per gap in the shared sequence.",
}


def passage_requirements(bp, operations):
    (spec,) = bp.specs
    return {
        "scoring_units": bp.scoring_unit_count,
        "minimum_scoring_units": bp.scoring_unit_bounds.min,
        "difficulty_ranges": {b: r.model_dump() for b, r in spec.difficulty_ranges.items()},
        "minimum_distinct_competencies": bp.min_distinct_competencies,
        "competencies": {
            c: {
                "operation": operations.get(c, OPPORTUNITIES[c]),
                "families": [f for f in spec.allowed_families if c in COMPATIBLE[f]],
            }
            for c in spec.allowed_competencies
        },
        "max_multiple_choice": bp.max_multiple_choice_units,
        "minimum_families": bp.min_distinct_families,
        "family_answers": {family: FAMILY_ANSWERS[family] for family in spec.allowed_families},
        "grouped_families": [f for f in spec.allowed_families if f in GROUPED],
        "standalone_judgment_families": sorted(JUDGMENT & set(spec.allowed_families)),
        "extractive_units": bp.extractive_units.model_dump(),
        "preferences": {"multiple_choice": 3, "minimum_families": 3,
                        "extractive_units": {"min": 1, "max": 3}},
        "extractive_word_limits": spec.extractive_max_words,
        "evidence_minimum": bp.evidence_minimum.model_dump(),
    }


@dataclass(frozen=True)
class ReferenceOption:
    text: str
    span: Mention | None = None


@dataclass(frozen=True)
class Preparation:
    index: FrozenPassageIndex
    pool: tuple[ApprovedOpportunity, ...]
    selected: tuple[tuple[str, str, str], ...]  # slot, opportunity ID, family
    retired: tuple[str, ...] = ()
    adjudicator: adjudication.Adjudicator | None = dataclass_field(
        default=None, compare=False, repr=False,
    )
    allocation_fallback_reason: str | None = None

    @property
    def references(self):
        items = {item.proposal.id: item for item in self.pool}
        references = []
        for slot, id_, family in self.selected:
            if family != "REFERENCE_IDENTIFICATION":
                continue
            item = items[id_]
            relationship = _relationship(item.verdict, self.index, slot)
            defects = (
                reference_relationship_defects(relationship, self.index) if relationship else ()
            )
            allowed = not defects
            if defects and self.adjudicator and all(
                row.code == "nonreferential_pronoun" for row in defects
            ):
                case = _reference_case(item.proposal, self.index, relationship)
                allowed = case.key in self.adjudicator.approve(
                    self.index, [case], reserve=0, cached_only=True,
                )
            if relationship is None or not allowed:
                raise DraftFailure(Defect(
                    "reference_resolution", "unapproved_reference", slot,
                    observed={"opportunity_id": id_},
                    expected="Use an approved target and antecedent from this frozen passage.",
                ))
            references.append(relationship)
        return tuple(references)

    def guidance(self, slots):
        slots = set(slots)
        items = {item.proposal.id: item for item in self.pool}
        blueprints = []
        for slot, id_, family in self.selected:
            if slot not in slots:
                continue
            item, verdict = items[id_].proposal, items[id_].verdict
            blueprints.append({
                "slot": slot, "opportunity_id": id_, "family": family,
                "competency": item.competency, "difficulty": item.difficulty,
                "tested_concept": item.concept, "required_reasoning": item.reasoning,
                "correct_answer": verdict.answer,
                **({"judgment_proposition": item.judgment_proposition}
                   if item.judgment_proposition is not None else {}),
                "supporting_sentence_ids": verdict.evidence_sentence_ids,
                "reading_scope": reading_scope(
                    self.index, item, evidence_ids=verdict.evidence_sentence_ids,
                ),
                "distractor_difficulty": DIFFICULTY_EXPECTATIONS[item.difficulty],
            })
        return {
            "question_blueprints": blueprints,
            "approved_references": [
                {
                    "id": reference.id, "slot": reference.slot,
                    "target": reference.target.model_dump(exclude={"start", "end"}),
                    "antecedent": reference.antecedent.model_dump(exclude={"start", "end"}),
                }
                for reference in self.references if reference.slot in slots
            ],
        }

    def reference(self, draft: DraftReference):
        index = self.index
        relation = next((item for item in self.references if item.slot == draft.slot), None)
        if (relation is None or draft.candidate_id != relation.id
                or {option.ref for option in draft.options} != set("abcd")
                or len(draft.options) != 4):
            raise DraftFailure(Defect(
                "reference_resolution", "unapproved_reference", draft.slot,
                observed=draft.model_dump(),
                expected="Keep the approved occurrence ID and provide four distinct options.",
            ))
        options = {}
        keys = [option.ref for option in draft.options
                if normal(option.text) == normal(relation.antecedent.text)]
        if len(keys) != 1:
            raise DraftFailure(Defect(
                "reference_resolution", "opportunity_answer_changed", draft.slot,
                path=("questions", draft.slot, "options"),
                observed=[option.text for option in draft.options],
                expected="Include the validated antecedent exactly once in the options.",
            ))
        key = keys[0]
        for option in draft.options:
            if option.ref == key:
                options[option.ref] = ReferenceOption(
                    relation.antecedent.text, relation.antecedent,
                )
                continue
            # Resolve verbatim alternatives against the immutable sentence index.
            # Imperfect distractors are acceptable: keep the authored wording when
            # it is not an exact passage span or repeats another option.
            spans = (
                _resolved_mention(sentence, match) for sentence in index.sentences.values()
                for match in _occurrences(sentence.text, option.text)
            )
            span = min(spans, key=lambda row: row.sentence_id not in relation.context_sentence_ids,
                       default=None)
            options[option.ref] = ReferenceOption(
                span.text if span is not None else option.text, span,
            )
        return relation, options, key

    def check_answers(self, draft, *, reserve=0, cached_only=False):
        """Bind categorical keys to the opportunity before assembling the question."""
        items = {item.proposal.id: item for item in self.pool}
        selected = {slot: items[id_] for slot, id_, _ in self.selected}
        cases = []
        failures = []
        for question in draft.questions:
            if question.family not in JUDGMENT | {"MATCHING_INFORMATION"}:
                continue
            item = selected[question.slot]
            data = question.model_dump()
            answer = data.get("answer") or data["judgment"]["answer"]
            expected = item.verdict.answer
            proposition = item.proposal.judgment_proposition
            if proposition is not None and judgment_wording(question.prompt) != judgment_wording(
                proposition,
            ):
                failures.append(Defect(
                    "reference_resolution", "judgment_proposition_changed", question.slot,
                    path=("questions", question.slot, "prompt"),
                    observed={"prompt": question.prompt, "approved_proposition": proposition},
                    expected="Use the reviewed proposition and key from the blueprint.",
                ))
                continue
            if answer != expected:
                defect = Defect(
                    "opportunity_answer_binding", "opportunity_answer_changed", question.slot,
                    path=("questions", question.slot, "judgment" if question.family in JUDGMENT
                          else "answer"),
                    observed={"opportunity_id": item.proposal.id, "answer": answer,
                              "evidence_identifiers": item.verdict.evidence_sentence_ids},
                    expected=f"Retain the independently determined answer {expected!r}.",
                )
                cases.append(adjudication.Case(
                    defect,
                    {"draft": data, "opportunity": _raw(item.proposal),
                     "independent_verdict": _raw(item.verdict)},
                    tuple(item.verdict.evidence_sentence_ids),
                    judgment_binding=adjudication.JudgmentBinding(
                        question.family, question.prompt, answer, expected,
                    ) if question.family in JUDGMENT else None,
                ))
        grants = self.adjudicator.approve(
            self.index, cases, reserve=reserve, cached_only=cached_only,
        ) if cases and self.adjudicator else set()
        for case in cases:
            if case.key in grants:
                continue
            defect = replace(case.defect, stage="reference_resolution")
            binding = case.judgment_binding
            if binding is None:
                failures.append(defect)
                continue
            if cached_only and self.adjudicator and not case.content["opportunity"].get(
                "judgment_proposition",
            ):
                # Older pending candidates can still use an already saved grant on restore.
                legacy = replace(case, judgment_binding=None)
                if legacy.key in self.adjudicator.approve(
                    self.index, [legacy], reserve=0, cached_only=True,
                ):
                    continue
            review = (
                self.adjudicator.judgment_result(self.index, case) if self.adjudicator else None
            )
            if review and binding.solved_key(review, self.index) == binding.approved_key:
                failures.append(replace(
                    defect, code="judgment_key_changed",
                    observed={
                        "answer": binding.authored_key,
                        "approved_answer": binding.approved_key,
                        "explanation": review.explanation,
                        "evidence_identifiers": [c.sentence_id for c in review.evidence],
                    },
                    expected=(
                        f"Keep the proposition and set the key to {binding.approved_key!r}. "
                        "Use the corroborated evidence and update the justification."
                    ),
                ))
            else:
                failures.append(replace(
                    defect, code="judgment_opportunity_unresolved",
                    expected="Use a different reviewed opportunity for this slot.",
                    category=FailureCategory.EDUCATIONAL,
                ))
        if failures:
            raise DraftFailure(*failures)


def instruction(stage):
    if stage == SUITABILITY:
        return (
            "Read the entire frozen passage. Return one entry per requested competency; "
            "on a repair, return only target_competencies and leave retained_records "
            "unchanged. Classify each as strong when clear defensible opportunities exist, "
            "moderate when careful construction is needed, or unsuitable when evidence or "
            "content is insufficient. Keep workable but borderline leads as moderate when "
            "ordinary item writing could make them usable. Cite relevant existing sentence IDs, "
            "up to all distinct sentences in the passage. "
            "Supply up to 20 concepts (800 characters each) and a justification of up to 1200 "
            "characters. These are maximums; prefer a few specific concepts and a brief reason. "
            "List only genuinely promising families from the contract. For grouped families "
            "consider whether the passage could supply a complete package of 2–4 distinct units. "
            "Use an empty family list for unsuitable. A strong finding requires a family, "
            "a concept and evidence. Any promising R09 pairing needs evidence from at least two "
            "paragraphs. For a near miss, explain what the best clues fail to establish. "
            "The backend derives paragraph references and reading scope. Echo passage_version."
        )
    family_contract = (
        "Use assessment_contract.family_answers for the answer format of every allowed family, "
        "competencies for the permitted family and competency combinations, and "
        "extractive_word_limits for each extractive family. Use decisive, distinct existing "
        "sentence IDs. R09 needs decisive evidence in two different paragraphs. For NOT_GIVEN, "
        "search every paragraph for support and contradiction of the exact proposition. Use an "
        "empty decisive evidence list and discuss nearby context in the rationale. Each grouped "
        "task needs 2–4 same-family members with one scoring unit per row and a shared task_id. "
        "Write a distinct concept for each row naming its own stem, claim or target. Keep the "
        "shared task directions out of the member concept. "
        "Matching needs one shared, plausible option bank, one defensible key per member, and "
        "different keys unless the family allows reuse. Check for dependence between members. "
    )
    if stage == PLANNING:
        return (
            "Read the entire frozen passage. Use suitability findings as leads and challenge "
            "them with the text. Include workable opportunities even if their difficulty is "
            "approximate or the final wording still needs polishing. Return at most "
            "candidate_limit new opportunities total, counting "
            "every revised and grouped member separately. Use the assessment contract to meet the "
            "scoring-unit count, coverage, difficulty and format limits. "
            "Without allocation_feedback, propose at least two candidates at every difficulty "
            "band that has a minimum in assessment_contract.difficulty_ranges, including the "
            "easiest and hardest, because review may discard one. "
            + family_contract
            + "For each judgment candidate put the exact learner-facing declarative statement "
            "in judgment_proposition, with all negation, attribution and scope included. Use a "
            "statement rather than a topic or a question. For other families omit this field. "
            "Omit task_id for standalone candidates. Keep the key out of the reviewer-visible "
            "concept and reasoning. For an extract, first verify that the intended response can "
            "be copied as a single passage span within the word cap. Propose the shortest span "
            "that "
            "completely answers the single request; the word cap is a limit, not a target, so "
            "leave out clauses and details the request does not need. For sentence completion, "
            "count only the words in the gap. If the intended answer is a paraphrase, inference or "
            "needs disconnected excerpts, narrow the question or use a compatible selection "
            "family. "
            "Use revision_targets and allocation_feedback together. Preserve approved candidates. "
            "Repair or replace rejected ones using the supplied replacement IDs, or omit them when "
            "unsuitable. Return complete replacement packages for the targeted broken task IDs. "
            "Use fresh IDs and prioritize the exact remaining shortages and feasible options in "
            "allocation_feedback. Echo passage_version."
        )
    return (
        "Independently evaluate every requested opportunity against the complete frozen passage. "
        "Determine the defensible reading before checking the proposal's citations. Check the "
        "family, competency, reasoning and difficulty. For approved candidates use strong or "
        "adequate quality and null rejection_code. Accept adequate concepts with a unique, "
        "grounded answer when concerns are limited to wording, adjacent difficulty bands or "
        "alternatives that can be improved during authoring. Reject material errors in support, "
        "uniqueness, required competency or family with an actionable reason. "
        "Settle any trimming or correction of an answer or reference in reason, then write that "
        "final value in answer or reference. "
        + family_contract
        + "For a judgment, evaluate the exact judgment_proposition, including its polarity and "
        "attribution. Return judgment_relation as supported if the full statement follows, "
        "contradicted if the passage establishes an incompatible statement, or unstated if "
        "neither follows. For example, evidence that a reply does not prove the plan wrong "
        "contradicts 'The reply proves the plan wrong.' For unstated, search all paragraphs "
        "for both relations and set searched_full_passage to true. Leave answer null for "
        "judgments. The backend derives the label. Supply the independently solved key in "
        "answer for each matching or choice member. "
        "Options are written later, so none are supplied: state the correct answer as option "
        "text in your own words, except MATCHING_INFORMATION uses the paragraph ref. Never "
        "leave answer null for an approved matching or choice member. "
        "Check the complete package before approving its members. For an "
        "extract, give the exact contiguous words in the cited passage. Put explanations in "
        "reason. Use null only when the concept can yield a valid exact extract and the final stem "
        "has yet to establish its boundaries, or for reference as required by its family. "
        "Reject paraphrased or over-limit extractive keys. Trim an approved extract to the "
        "shortest span that completely answers the request; when the request needs every item "
        "of a list, keep the whole list. For an ambiguous reference with an "
        "identifiable target, supply that target and a null antecedent. Use null reference for "
        "other families. Report at most one conflict per pair. For duplication name the exact "
        "duplicated fact or reading operation. For answer_leakage or answer_dependency include "
        "support with source (the revealing opportunity ID), target_text (an exact excerpt of "
        "the affected opportunity's judgment_proposition or concept), and clue. For leakage "
        "the clue is exact learner-facing text from the source judgment_proposition or concept "
        "and sentence_id is null. For dependency the "
        "clue is an exact premise from a cited sentence of the source opportunity, and sentence_id "
        "identifies that sentence. Explain how the clue reveals the answer or which indispensable "
        "premise is supplied by solving the other opportunity. Use overlapping_evidence for a "
        "shared paragraph, broad theme or general interpretive overlap. "
        "Compare with previous candidates, but return verdicts only for the current batch. "
        "When asked for review_metadata_corrections, repair the specified metadata. Use an empty "
        "verdict list if no opportunities were requested. Report a passage_issue only for a "
        "specific material textual deficiency, and name the affected paragraph and correction. "
        "Echo passage_version."
    )
