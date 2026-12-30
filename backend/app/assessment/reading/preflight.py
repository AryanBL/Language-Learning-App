"""Plan passage-grounded items and qualify coreference before item writing."""

import re
from collections import Counter
from dataclasses import asdict, dataclass, replace
from hashlib import sha256
from html import escape
from typing import Annotated, Literal

from pydantic import Field, StrictBool, StrictInt, ValidationError, model_validator

from app.assessment.contracts import Band, Contract

from .allocation import GROUPED
from .contracts import EXTRACTIVE, MATCHING, Competency, Family, Text
from .defects import Defect, DraftFailure, FailureCategory
from .draft_contracts import DraftReference, Excerpt, Ref
from .sentences import FrozenPassageIndex
from .skill import COMPATIBLE
from .text import normal, word_count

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


def reference_relationship_defects(candidate, index):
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
    if word_count(candidate.antecedent.text) > 8:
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


# Separate discovery from independent passage-based feasibility and item authoring.
INITIAL_OPPORTUNITIES = 24
SUPPLEMENT_OPPORTUNITIES = 10
MAX_OPPORTUNITIES = INITIAL_OPPORTUNITIES + SUPPLEMENT_OPPORTUNITIES
MAX_CONFLICTS = 96
MAX_PASSAGE_REPAIRS = 6
OPPORTUNITY_VERSION = "passage-opportunities-4"
CHOICE = {"MULTIPLE_CHOICE", "VOCABULARY_IN_CONTEXT", "REFERENCE_IDENTIFICATION"}
JUDGMENT = {"TRUE_FALSE_NOT_GIVEN", "YES_NO_NOT_GIVEN"}
MAX_EVIDENCE_SENTENCES = 12
EvidenceRefs = Annotated[list[Ref], Field(max_length=MAX_EVIDENCE_SENTENCES)]


class SpanSelection(Contract):
    sentence_id: Ref
    start: StrictInt
    end: StrictInt


class ReferencePlan(Contract):
    kind: Literal["pronoun", "nominal"]
    target: SpanSelection
    antecedent: SpanSelection | None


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
    task_id: Ref | None


class FeasibilityResponse(Contract):
    passage_version: PassageVersion
    opportunities: list[Opportunity] = Field(max_length=INITIAL_OPPORTUNITIES)


Rejection = Literal[
    "unsupported_opportunity", "ambiguous_opportunity", "incompatible_task",
    "unnecessary_reasoning", "opportunity_difficulty_mismatch", "duplicate_concept",
    "infeasible_distractors", "invalid_task_package", "invalid_opportunity_evidence",
    "invalid_extractive_span",
]


class OpportunityVerdict(Contract):
    id: Ref
    answer: ConceptText | None
    evidence_sentence_ids: EvidenceRefs
    estimated_difficulty: Band
    quality: Literal["strong", "adequate", "rejected"]
    rejection_code: Rejection | None
    distractors_feasible: StrictBool
    reference: ReferencePlan | None
    reason: ReviewText


class OpportunityConflict(Contract):
    left: Ref
    right: Ref
    reason: Literal[
        "duplicate_concept", "duplicate_reasoning", "overlapping_evidence", "answer_leakage",
    ]
    explanation: ReviewText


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
            self.verdict.id != self.proposal.id or not self.verdict.answer
            or self.verdict.rejection_code is not None or self.verdict.quality == "rejected"
        ):
            raise ValueError("An approved opportunity requires a feasible verdict for its ID")
        return self

    @property
    def families(self):
        return [self.proposal.family]

    def score_for(self, family):
        return 54 if self.verdict.quality == "strong" else 4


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
        sentence_id=sentence.id, paragraph=sentence.paragraph, text=value, start=start, end=end,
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
        target=target, antecedent=antecedent, context_sentence_ids=verdict.evidence_sentence_ids,
        grammatical_explanation=verdict.reason,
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
        "Repair all members as one 2–4 unit package or use compatible standalone families."
    ),
    "invalid_opportunity_evidence": (
        "Replace invalid citations with existing sentence IDs that decisively support the answer."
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
    return item.model_dump() if isinstance(item, Contract) else item


def _task_for(defects):
    raw = defects[0].observed["rejected"]
    ref = raw.get("task_id") if isinstance(raw, dict) else None
    return ref if isinstance(ref, str) else None


def package_repairs(defects, predicate):
    matched = {key for key, group in defects.items() if any(predicate(d) for d in group)}
    tasks = {_task_for(defects[key]) for key in matched} - {None}
    return {key: group for key, group in defects.items()
            if key in matched or _task_for(group) in tasks}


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
    response, index, spec, *, limit=INITIAL_OPPORTUNITIES, existing=(), previous_approved=(),
    retained=(), allowed_ids=None,
):
    _require_version(response.passage_version, index, PLANNING)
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
            if (counts[id_] > 1 or id_ in reserved_ids or id_ in {a.id for a in retained}
                    or allowed_ids is not None and id_ not in allowed_ids):
                defect = _record_defect(index, PLANNING, id_, original, "invalid_opportunity_id",
                                        "Use one allowed, unique opportunity ID per record.",
                                        field=("id",), actual=id_, contract=True, position=pos)
            elif pos >= limit:
                defect = _record_defect(index, PLANNING, id_, original, "candidate_limit",
                                        f"Return at most {limit} opportunities.",
                                        field=("id",), actual=pos + 1, contract=True, position=pos)
            if defect is not None:
                defects.append(defect)
            if not defects:
                candidates.append(item)
                candidate_originals[id_] = (pos, original)
                continue
        rejected.setdefault(id_, []).extend(defects)
        if isinstance(task, str):
            broken_tasks.add(task)

    concepts = {normal(item.proposal.concept) for item in previous_approved}
    for item in candidates:
        issue = _evidence_issue(
            item, index, item.evidence_sentence_ids, allows_absence=item.family in JUDGMENT,
        )
        field = None
        if (item.family not in spec.family_max_units_per_passage
                or item.competency not in spec.allowed_competencies
                or item.competency not in COMPATIBLE[item.family]):
            issue = "incompatible_task", CORRECTIONS["incompatible_task"]
        elif (item.family in GROUPED) != bool(item.task_id) or (
            item.task_id in reserved_tasks and item not in retained
        ):
            issue = "invalid_task_package", CORRECTIONS["invalid_task_package"]
        elif blank := next((name for name in ("concept", "reasoning", "explanation")
                            if not getattr(item, name).strip()), None):
            issue = "incomplete_opportunity", f"Supply a nonblank {blank}."
            field = blank
        elif normal(item.concept) in concepts:
            issue = "duplicate_concept", CORRECTIONS["duplicate_concept"]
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
        complete = (task not in reserved and len(surviving) == len(members)
                    and 2 <= len(members) <= 4 and len({item.family for item in members}) == 1
                    and len({normal(item.concept) for item in members}) == len(members))
        if complete and members[0].family in MATCHING - {"MATCHING_INFORMATION"}:
            values = [found[item.id] for item in members]
            if isinstance(values[0], ApprovedOpportunity):
                complete = len({normal(item.verdict.answer) for item in values}) == len(members)
        if not complete:
            for item in surviving:
                removed = found.pop(item.id)
                rejected[item.id] = [_opportunity_defect(
                    index, item, "invalid_task_package", CORRECTIONS["invalid_task_package"],
                    verdict=removed.verdict if isinstance(removed, ApprovedOpportunity) else None,
                )]


def blind_opportunities(proposals, index=None):
    rows = []
    for item in proposals.values():
        row = item.model_dump(exclude={"feasibility", "explanation"})
        if index is not None:
            row["reading_scope"] = reading_scope(index, item)
        rows.append(row)
    return rows


def review_records(response, index, proposals, *, known_ids, focus_ids=None):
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
            row = OpportunityVerdict.model_validate(original)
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
    links = []
    for link in ancillary(response.conflicts, OpportunityConflict, "conflicts"):
        if (link.left == link.right or not {link.left, link.right} <= known_ids
                or not {link.left, link.right} & focus_ids or not link.explanation.strip()):
            audit.append({"code": "invalid_conflict", "original": _raw(link)})
        else:
            links.append(link)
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


def approve_opportunities(response, index, proposals, *, previous=(), spec, malformed=None):
    known = proposals.keys() | {item.proposal.id for item in previous}
    if malformed is None:
        records = review_records(response, index, proposals, known_ids=known)
        rows, malformed, links, _, _, _ = records
    else:
        _require_version(response.passage_version, index, REVIEW)
        rows = {row.id: row for row in response.verdicts}
        links = response.conflicts
    conflicts: dict[str, set[str]] = {id_: set() for id_ in known}
    for link in links:
        conflicts[link.left].add(link.right)
        conflicts[link.right].add(link.left)

    approved, rejected = {}, dict(malformed)
    for id_, verdict in rows.items():
        item = proposals[id_]
        issue = _verdict_issue(item, verdict, index, spec)
        if issue:
            rejected[id_] = [_opportunity_defect(index, item, *issue, verdict=verdict)]
        else:
            approved[id_] = ApprovedOpportunity(
                proposal=item, verdict=verdict, conflicts=sorted(conflicts[id_]),
            )
    combined = {
        item.proposal.id: item.model_copy(update={
            "conflicts": sorted(set(item.conflicts) | conflicts[item.proposal.id]),
        }) for item in (*previous, *approved.values())
    }
    by_target = {}
    ambiguous = {}
    for id_, verdict in rows.items():
        ref = verdict.reference
        if (
            proposals[id_].family == "REFERENCE_IDENTIFICATION"
            and verdict.rejection_code == "ambiguous_opportunity" and ref
            and resolve_span(index, ref.target)
        ):
            key = ref.target.sentence_id, ref.target.start, ref.target.end
            ambiguous.setdefault(key, []).append((proposals[id_], verdict))
    for item in combined.values():
        reference = item.verdict.reference
        if reference and reference.antecedent:
            key = reference.target.sentence_id, reference.target.start, reference.target.end
            by_target.setdefault(key, []).append(item)
    for target, items in by_target.items():
        resolutions = {
            (ref.sentence_id, ref.start, ref.end) for item in items
            if (ref := item.verdict.reference.antecedent)
        }
        if len(resolutions) > 1 or target in ambiguous:
            affected = [row for row in items if row.proposal.id in proposals]
            for item in affected:
                combined.pop(item.proposal.id)
            for item, verdict in [
                *((row.proposal, row.verdict) for row in affected), *ambiguous.get(target, ()),
            ]:
                rejected.setdefault(item.id, []).append(_opportunity_defect(
                    index, item, "multiple_defensible_antecedents",
                    "Choose a reference with one independently resolved antecedent occurrence.",
                    verdict=verdict,
                ))
    packages = [*(item.proposal for item in previous), *proposals.values()]
    _prune_tasks(index, packages, combined, rejected)
    prior = {item.proposal.id for item in previous}
    duplicates = {frozenset((link.left, link.right)) for link in links
                  if link.reason == "duplicate_concept"}
    concepts = {}
    for item in sorted(combined.values(), key=lambda row: (
        row.proposal.id not in prior, -row.score_for(row.proposal.family), row.proposal.id,
    )):
        id_, concept = item.proposal.id, normal(item.proposal.concept)
        stronger = next((
            rival for rival in concepts.values()
            if (normal(rival.proposal.concept) == concept
                or frozenset((rival.proposal.id, id_)) in duplicates)
            and (rival.proposal.id in prior
                 or rival.score_for(rival.proposal.family) > item.score_for(item.proposal.family))
        ), None)
        if stronger is not None and id_ not in prior:
            del combined[id_]
            rejected[id_] = [_opportunity_defect(
                index, item.proposal, "duplicate_concept",
                f"Assess a distinct concept from approved opportunity {stronger.proposal.id}.",
                verdict=item.verdict,
            )]
        else:
            concepts[id_] = item
    _prune_tasks(index, packages, combined, rejected)
    return tuple(combined.values()), rejected


def _verdict_issue(item, verdict, index, spec):
    if verdict.rejection_code:
        return verdict.rejection_code, CORRECTIONS[verdict.rejection_code]
    if verdict.quality == "rejected" or not verdict.reason.strip():
        return "infeasible_opportunity", "Provide a viable concept and a reasoned judgment."
    answer = verdict.answer
    if not answer or not answer.strip():
        return "unsupported_opportunity", CORRECTIONS["unsupported_opportunity"]
    if verdict.estimated_difficulty != item.difficulty:
        return ("opportunity_difficulty_mismatch",
                f"Verify independently assessed band {verdict.estimated_difficulty}; "
                f"proposed {item.difficulty}.")
    if item.family in CHOICE | MATCHING and not verdict.distractors_feasible:
        return "infeasible_distractors", CORRECTIONS["infeasible_distractors"]
    if issue := _evidence_issue(
        item, index, verdict.evidence_sentence_ids,
        allows_absence=item.family in JUDGMENT and answer == "NOT_GIVEN",
    ):
        return issue
    if item.family in JUDGMENT:
        labels = {"TRUE", "FALSE"} if item.family.startswith("TRUE_") else {"YES", "NO"}
        if answer not in labels | {"NOT_GIVEN"}:
            return "invalid_judgment_outcome", "Use the family verdict labels."
        if answer == "NOT_GIVEN" and verdict.evidence_sentence_ids:
            return ("invalid_opportunity_evidence",
                    "Use no decisive sentence IDs for absence. Explain nearby clues in the reason.")
    if item.family == "MATCHING_INFORMATION" and answer not in index.paragraphs:
        return "invalid_opportunity_evidence", "Use the independently supported paragraph ref."
    if item.family in EXTRACTIVE and (
        word_count(answer) > spec.extractive_max_words[item.family]
        or sum(len(_occurrences(index.sentences[ref].text, answer))
               for ref in verdict.evidence_sentence_ids) != 1
    ):
        return ("invalid_extractive_span",
                f"Use an exact extract of at most {spec.extractive_max_words[item.family]} words "
                "within a cited sentence.")
    if item.family == "REFERENCE_IDENTIFICATION":
        relationship = _relationship(verdict, index, item.id)
        if (relationship is None or relationship.antecedent.text != answer
                or reference_relationship_defects(relationship, index)):
            return "invalid_reference_positions", "Resolve the target and antecedent together."
    elif verdict.reference is not None:
        return "incompatible_task", "Use reference coordinates for reference questions."
    return None


def passage_requirements(bp, operations):
    (spec,) = bp.specs
    return {
        "scoring_units": bp.scoring_unit_count,
        "difficulty_quota": spec.difficulty_quota,
        "selected_units": bp.selected_units.model_dump(),
        "minimum_distinct_competencies": bp.min_distinct_competencies,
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
        "grouped_families": [
            f for f in spec.family_max_units_per_passage if f in GROUPED
        ],
        "extractive_units": {
            "min": max(bp.extractive_units.min, spec.extractive_units_per_passage.min),
            "max": min(bp.extractive_units.max, spec.extractive_units_per_passage.max),
        },
        "extractive_word_limits": spec.extractive_max_words,
        "evidence_minimum": bp.evidence_minimum.model_dump(),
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
        references = []
        for slot, id_, family in self.selected:
            if family != "REFERENCE_IDENTIFICATION":
                continue
            relationship = _relationship(items[id_].verdict, self.index, slot)
            if relationship is None or reference_relationship_defects(relationship, self.index):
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
                    **reference.model_dump(exclude={"grammatical_explanation"}),
                    "antecedent_span_id": span_id(self.index, reference.antecedent),
                }
                for reference in self.references if reference.slot in slots
            ],
        }

    def reference(self, draft: DraftReference):
        index = self.index
        relation = next((item for item in self.references if item.slot == draft.slot), None)
        if (
            relation is None or draft.candidate_id != relation.id
            or draft.expression != Excerpt(
                paragraph=relation.target.paragraph, text=relation.target.text,
            )
            or draft.referent != Excerpt(
                paragraph=relation.antecedent.paragraph, text=relation.antecedent.text,
            )
            or {option.ref for option in draft.options} != set("abcd")
            or len(draft.options) != 4 or draft.additional_anchors
        ):
            raise DraftFailure(Defect(
                "reference_resolution", "unapproved_reference", draft.slot,
                observed=draft.model_dump(),
                expected="Keep the approved target span ID and exact target and antecedent.",
            ))
        labels = [option_value(relation.antecedent.text)]
        options = {}
        for option in draft.options:
            if option.ref == draft.answer:
                if option.text != relation.antecedent.text:
                    raise DraftFailure(Defect(
                        "reference_resolution", "opportunity_answer_changed", draft.slot,
                        path=("questions", draft.slot, "answer"), observed=option.text,
                        expected="Use the exact antecedent for the keyed option.",
                    ))
                options[option.ref] = relation.antecedent
                continue
            # Resolve verbatim alternatives against the same immutable sentence index.
            spans = (
                resolved for sentence in index.sentences.values()
                for match in _occurrences(sentence.text, option.text)
                if (resolved := resolve_span(index, SpanSelection(
                    sentence_id=sentence.id, start=match.start(), end=match.end(),
                ))) is not None
            )
            span = min(spans, key=lambda row: row.sentence_id not in relation.context_sentence_ids,
                       default=None)
            label = option_value(option.text)
            if span is None:
                code = "distractor_missing_from_passage"
            elif (not label or label == option_value(relation.target.text)
                  or any(_overlaps_option(label, other) for other in labels)):
                code = "duplicate_distractor"
            else:
                options[option.ref] = span
                labels.append(label)
                continue
            raise DraftFailure(Defect(
                "reference_resolution", code, draft.slot,
                path=("questions", draft.slot, "options", option.ref),
                observed={"text": option.text, "target_span_id": relation.id,
                          "evidence": relation.context_sentence_ids},
                expected="Choose a distinct, exact passage phrase with the same grammatical role.",
            ))
        return relation, options

    def check_answers(self, draft):
        items = {item.proposal.id: item for item in self.pool}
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
            if question.family in MATCHING - {"MATCHING_INFORMATION"}:
                group = groups.get(data["group"])
                options = [opt.model_dump() for opt in group.options] if group else []
            if options:
                answer = next((option["text"] for option in options if option["ref"] == answer), "")
            expected_answer = item.verdict.answer
            if (answer != expected_answer if question.family == "REFERENCE_IDENTIFICATION"
                    else normal(answer) != normal(expected_answer)):
                failures.append(Defect(
                    "reference_resolution", "opportunity_answer_changed", question.slot,
                    observed={"opportunity_id": item.proposal.id, "answer": answer,
                              "evidence": item.verdict.evidence_sentence_ids},
                    expected=f"Retain the independently determined answer {expected_answer!r}.",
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
            "content is insufficient. Cite only relevant existing sentence IDs, up to all "
            "distinct sentences in the passage. "
            "Supply up to 20 concepts (800 characters each) and a justification of up to 1200 "
            "characters. These are maximums; prefer a few specific concepts and a brief reason. "
            "List only genuinely promising families from the contract. For grouped families "
            "consider whether the passage could supply a complete package of 2–4 distinct units. "
            "Use an empty family list for unsuitable. A strong finding requires a family, "
            "a concept and evidence. Any promising R09 pairing needs evidence from at least two "
            "paragraphs. For a near miss, explain what the best clues fail to establish. "
            "The backend derives paragraph references and reading scope. Echo passage_version."
        )
    if stage == PLANNING:
        return (
            "Read the entire frozen passage. Prioritize strong findings, investigate moderate and "
            "unknown competencies, and deprioritize unsuitable findings. All contract-compatible "
            "pairings remain available. Challenge any finding when the passage provides contrary "
            "evidence. If all findings are unknown, discover independently across the full "
            "contract. Return only defensible opportunities, within candidate_limit. "
            "Give one family per candidate. Multiple candidates may share a "
            "competency or family when they test distinct concepts. Aim for the blueprint's "
            "distinct competency count and difficulty quotas. An opportunity can use a focused "
            "citation even when solving it requires the whole passage. Cite only decisive "
            "sentence IDs, with separate paragraphs for R09. The backend derives paragraph "
            "references and reading scope. For absence-based judgments, use an empty "
            "evidence list and explain the intended reading operation. For grouped families "
            "give 2–4 distinct concepts with one family and shared task_id; otherwise use null. "
            "Describe concepts and reasoning as answer-neutral reading targets. "
            "Keep explanations concise. Do not write answers or options. With revision_targets, "
            "correct or replace only those records, use the "
            "supplied replacement IDs and fresh task IDs, and repair the entire indicated package "
            "together. Omit records that cannot be repaired. Check overlooked pairings when the "
            "passage provides decisive evidence. With allocation_feedback, use the selectable set, "
            "its deficits and conflicts to discover complementary concepts. Consider swaps to "
            "make room for missing coverage where the partial allocation is full. Avoid "
            "repeating approved or rejected concepts. Use fresh IDs and task IDs for discovery. "
            "Echo passage_version."
        )
    return (
        "Independently evaluate each opportunity against the complete passage and assessment "
        "contract. Infer the defensible answer yourself before checking the proposed evidence. "
        "Use reading_scope to guide context and read the complete passage for global, synthesis, "
        "author-purpose and judgment tasks. Cite only decisive evidence. Check the family, verify "
        "the required competency and reasoning, and estimate difficulty. Reject any "
        "ambiguous, unsupported, mismatched or otherwise unsuitable candidate using the closest "
        "rejection_code and a short actionable reason. For usable candidates return null "
        "rejection_code, strong or adequate quality, the concise answer and its evidence IDs. "
        "Use exact passage words for extracts and the labels TRUE/FALSE, YES/NO or NOT_GIVEN "
        "for judgments. For matching verify the whole group can share a bank. For choices and "
        "matching report only whether credible, difficulty-appropriate, uniquely eliminable "
        "alternatives are feasible. Do not write alternatives. For reference evaluate the target "
        "and antecedent together; return the exact antecedent as answer and give both spans as "
        "sentence IDs with zero-based end-exclusive offsets. If a target is ambiguous, keep its "
        "location and use null antecedent. Use null reference for other families. "
        "Report conflicts between overlapping concepts, substantially overlapping decisive "
        "evidence used for the same reading operation, duplicate reasoning and answer leakage, "
        "including conflicts with earlier approved candidates supplied for comparison. Supply "
        "verdicts only for the current batch, including when a prior response needs correction. "
        "With review_metadata_corrections, repair only the indicated conflicts and paragraph "
        "hints or passage issue. With no requested opportunities, use an empty verdict list. "
        "Report a passage_issue only for a material "
        "coherence problem, and give targeted paragraph repair hints only when the passage "
        "itself needs revision. Echo passage_version."
    )
