"""Plan passage-grounded items and qualify coreference before item writing."""

import re
from dataclasses import dataclass
from hashlib import sha256
from html import escape
from typing import Annotated, Literal

from pydantic import Field, StrictBool, StrictInt, model_validator

from app.assessment.contracts import Band, Contract

from .allocation import GROUPED
from .contracts import EXTRACTIVE, MATCHING, Competency, Family, Text
from .defects import Defect, DraftFailure
from .draft_contracts import DraftReference, Excerpt, Ref
from .sentences import FrozenPassageIndex
from .skill import COMPATIBLE
from .text import normal, word_count

SUITABILITY = "passage_suitability"
PLANNING = "question_feasibility"
REVIEW = "opportunity_review"
OPPORTUNITY_STAGES = (PLANNING, REVIEW)
STAGES = (SUITABILITY, *OPPORTUNITY_STAGES)
ShortText = Annotated[str, Field(min_length=1, max_length=180)]
PassageVersion = Annotated[str, Field(pattern=r"^[a-f0-9]{64}$")]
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


class CompetencySuitability(Contract):
    competency: Competency
    suitability: Literal["strong", "moderate", "unsuitable"]
    paragraph_refs: list[Ref] = Field(max_length=9)
    sentence_ids: list[Ref] = Field(max_length=12)
    potential_concepts: list[ShortText] = Field(max_length=4)
    justification: ShortText
    worthwhile: StrictBool
    viable_families: list[Family] = Field(max_length=12)


class SuitabilityResponse(Contract):
    passage_version: PassageVersion
    competencies: list[CompetencySuitability] = Field(max_length=len(OPPORTUNITIES))


def validate_suitability(response, index, contract):
    _require_version(response.passage_version, index, SUITABILITY)
    expected = contract["competencies"]
    rows = {row.competency: row for row in response.competencies}
    if rows.keys() != expected.keys() or len(rows) != len(response.competencies):
        raise DraftFailure(Defect(
            SUITABILITY, "schema_validation", path=("competencies",),
            expected="Return exactly one suitability entry per contract competency.",
            observed={"missing": sorted(expected.keys() - rows.keys()),
                      "unexpected": sorted(rows.keys() - expected.keys())},
        ))
    for row in rows.values():
        paragraphs = set(row.paragraph_refs)
        sentence_paragraphs = _support(index, row.sentence_ids)
        families = set(row.viable_families)
        if (
            len(paragraphs) != len(row.paragraph_refs) or not paragraphs <= index.paragraphs.keys()
            or (row.sentence_ids and sentence_paragraphs != paragraphs)
            or (paragraphs and not row.sentence_ids)
            or len(families) != len(row.viable_families)
            or not families <= set(expected[row.competency]["families"])
            or not row.justification.strip()
            or not all(concept.strip() for concept in row.potential_concepts)
            or (row.suitability == "unsuitable" and (row.worthwhile or families))
            or (row.suitability == "strong" and not row.worthwhile)
            or bool(families) != row.worthwhile
            or (row.worthwhile and (
                not sentence_paragraphs or not row.potential_concepts
                or (row.competency in {"R01", "R09"} and len(paragraphs) < 2)
            ))
        ):
            raise DraftFailure(Defect(
                SUITABILITY, "schema_validation", row.competency, path=("competencies",),
                expected="Use consistent suitability, discoverability, compatible families "
                         "and valid frozen paragraph and sentence IDs.",
                observed=row.model_dump(),
            ))
    return response


def viable_pairs(analysis):
    return {
        row.competency: frozenset(row.viable_families)
        for row in analysis.competencies if row.worthwhile
    }


def suitability_limits(contract, viable):
    """Report only blueprint constraints the judged passage cannot possibly meet."""
    groups = [
        group for group in contract["required_competency_groups"]
        if not any(competency in viable for competency in group)
    ]
    families = {family for options in viable.values() for family in options}
    extracts = sum(contract["family_caps"][family] for family in families & EXTRACTIVE)
    selected = sum(contract["family_caps"][family] for family in families - EXTRACTIVE)
    units = contract["scoring_units"]
    selected_range = contract["selected_units"]
    extractive_range = contract["extractive_units"]
    minimum_extracts = max(extractive_range["min"], units - selected_range["max"],
                           units - selected)
    maximum_extracts = min(extractive_range["max"], units - selected_range["min"], extracts)
    return {
        "unsupported_competency_groups": groups,
        "family_shortfall": max(0, contract["minimum_families"] - len(families)),
        "insufficient_family_capacity": minimum_extracts > maximum_extracts,
    }


def confirmation_targets(contract, analysis, viable, limits):
    """Recheck ambiguous findings only when they could change the preflight decision."""
    uncovered = {c for group in limits["unsupported_competency_groups"] for c in group}
    family_gap = limits["family_shortfall"] or limits["insufficient_family_capacity"]
    available = {family for families in viable.values() for family in families}
    targets = {}
    possible = dict(viable)
    for row in analysis.competencies:
        # A near miss can still have candidate evidence. An unsupported operation
        # with no candidate material gives confirmation nothing concrete to test.
        if row.suitability != "moderate" and not (
            row.suitability == "unsuitable" and (row.sentence_ids or row.potential_concepts)
        ):
            continue
        definition = contract["competencies"][row.competency]
        families = frozenset(definition["families"])
        if row.competency in uncovered or (family_gap and families - available):
            targets[row.competency] = definition
            possible[row.competency] = families
    return {} if any(suitability_limits(contract, possible).values()) else targets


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
    objective: ShortText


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
INITIAL_OPPORTUNITIES = 16
SUPPLEMENT_OPPORTUNITIES = 6
MAX_OPPORTUNITIES = INITIAL_OPPORTUNITIES + SUPPLEMENT_OPPORTUNITIES
OPPORTUNITY_VERSION = "passage-opportunities-2"
CHOICE = {"MULTIPLE_CHOICE", "VOCABULARY_IN_CONTEXT", "REFERENCE_IDENTIFICATION"}
JUDGMENT = {"TRUE_FALSE_NOT_GIVEN", "YES_NO_NOT_GIVEN"}
EvidenceRefs = Annotated[list[Ref], Field(max_length=6)]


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
    difficulty: Band
    concept: ShortText
    reasoning: ShortText
    paragraph_refs: list[Ref] = Field(min_length=1, max_length=9)
    evidence_sentence_ids: EvidenceRefs
    explanation: ShortText
    feasibility: Literal["promising", "uncertain"]
    task_id: Ref | None


class FeasibilityResponse(Contract):
    passage_version: PassageVersion
    opportunities: list[Opportunity] = Field(max_length=INITIAL_OPPORTUNITIES)


Rejection = Literal[
    "unsupported_opportunity", "ambiguous_opportunity", "incompatible_task",
    "unnecessary_reasoning", "opportunity_difficulty_mismatch", "duplicate_concept",
    "infeasible_distractors", "invalid_task_package",
]


class OpportunityVerdict(Contract):
    id: Ref
    answer: ShortText | None
    evidence_sentence_ids: EvidenceRefs
    estimated_difficulty: Band
    quality: Literal["strong", "adequate", "rejected"]
    rejection_code: Rejection | None
    distractors_feasible: StrictBool
    reference: ReferencePlan | None
    reason: ShortText


class OpportunityConflict(Contract):
    left: Ref
    right: Ref
    reason: Literal[
        "duplicate_concept", "duplicate_reasoning", "overlapping_evidence", "answer_leakage",
    ]
    explanation: ShortText


class OpportunityReviewResponse(Contract):
    passage_version: PassageVersion
    verdicts: list[OpportunityVerdict] = Field(max_length=MAX_OPPORTUNITIES)
    conflicts: list[OpportunityConflict] = Field(max_length=32)
    passage_repairs: list[OpportunityRepair] = Field(max_length=3)
    passage_issue: ShortText | None = None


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
    "unsupported_opportunity": "Use a passage-supported concept with sufficient evidence.",
    "ambiguous_opportunity": "Narrow the concept to one defensible answer.",
    "incompatible_task": "Use an allowed family that can assess this competency.",
    "unnecessary_reasoning": "Require the reading operation assigned to the competency.",
    "opportunity_difficulty_mismatch": "Match the reading demand to the intended difficulty.",
    "duplicate_concept": "Assess a different concept.",
    "infeasible_distractors": "Use a concept with credible, eliminable alternatives.",
    "invalid_task_package": "Use 2–4 distinct members of one family that can form a shared task.",
}


def _opportunity_defect(index, item, code, rule, *, verdict=None):
    ids = list(dict.fromkeys([
        *item.evidence_sentence_ids, *(verdict.evidence_sentence_ids if verdict else ()),
    ]))
    return Defect(
        REVIEW if verdict else PLANNING, code, item.id, path=("opportunities", item.id),
        observed={
            "rejected": item.model_dump(),
            "reason": verdict.reason if verdict else rule,
            "review_findings": verdict.model_dump() if verdict else None,
            "evidence": [
                {"sentence_id": ref, "paragraph": index.sentences[ref].paragraph,
                 "text": index.sentences[ref].text}
                for ref in ids if ref in index.sentences
            ],
            "immutable_fields": ["passage_version", "blueprint_hash", "assessment_contract"],
        },
        expected=rule,
    )


def _evidence_issue(item, index, ids, *, allows_absence):
    paragraphs = _support(index, ids)
    if paragraphs is None and (ids or not allows_absence):
        return "invalid_opportunity_evidence", "Cite existing, distinct evidence sentence IDs."
    if item.difficulty == "A1" and (not paragraphs or not paragraphs <= {"a", "b"}):
        return "invalid_opening_evidence", "Ground A1 evidence in paragraphs A or B."
    if item.competency in {"R01", "R09"} and (not paragraphs or len(paragraphs) < 2):
        return "insufficient_distributed_evidence", "Use evidence from two or more paragraphs."
    return None


def qualified_proposals(
    response, index, spec, *, limit=INITIAL_OPPORTUNITIES, existing=(), previous_approved=(),
    viable=None, retained=(),
):
    _require_version(response.passage_version, index, PLANNING)
    candidates = [*retained, *response.opportunities]
    ids = {item.id for item in candidates}
    retained_tasks = {item.task_id for item in retained if item.task_id}
    if (len(response.opportunities) > limit or len(ids) != len(candidates)
            or ids.intersection(item.id for item in existing)
            or any(item.task_id in retained_tasks for item in response.opportunities)):
        raise DraftFailure(Defect(
            PLANNING, "schema_validation", path=("opportunities",),
            expected=f"Return at most {limit} opportunities with unused IDs and fresh task IDs.",
        ))
    found, rejected = {}, {}
    concepts = {normal(item.proposal.concept) for item in previous_approved}
    for item in candidates:
        paragraphs = set(item.paragraph_refs)
        cited = _support(index, item.evidence_sentence_ids)
        issue = _evidence_issue(
            item, index, item.evidence_sentence_ids, allows_absence=item.family in JUDGMENT,
        )
        if (item.family not in spec.family_max_units_per_passage
                or item.competency not in spec.allowed_competencies
                or item.competency not in COMPATIBLE[item.family]):
            issue = "incompatible_task", CORRECTIONS["incompatible_task"]
        elif viable is not None and item.family not in viable.get(item.competency, ()):
            issue = "unsuitable_opportunity", "Use a viable competency and family pairing."
        elif (item.family in GROUPED) != bool(item.task_id):
            issue = "invalid_task_package", CORRECTIONS["invalid_task_package"]
        elif (len(paragraphs) != len(item.paragraph_refs)
              or not paragraphs <= index.paragraphs.keys()
              or (cited and not cited <= paragraphs)
              or (item.family in JUDGMENT or item.competency in {"R01", "R07", "R09"})
              and paragraphs != index.paragraphs.keys()):
            issue = "invalid_opportunity_evidence", "Cite valid paragraphs and required scope."
        elif not all(value.strip() for value in (item.concept, item.reasoning, item.explanation)):
            issue = "incomplete_opportunity", "State the concept, reasoning and opportunity."
        elif normal(item.concept) in concepts:
            issue = "duplicate_concept", CORRECTIONS["duplicate_concept"]
        if issue:
            rejected[item.id] = [_opportunity_defect(index, item, *issue)]
        else:
            found[item.id] = item
            concepts.add(normal(item.concept))
    _prune_tasks(index, candidates, found, rejected,
                 reserved={item.task_id for item in existing if item.task_id})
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
                    and 2 <= len(members) <= 4 and len({item.family for item in members}) == 1)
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


def blind_opportunities(proposals):
    return [item.model_dump(exclude={"feasibility", "explanation"}) for item in proposals.values()]


def approve_opportunities(response, index, proposals, *, previous=(), spec):
    _require_version(response.passage_version, index, REVIEW)
    rows = {row.id: row for row in response.verdicts}
    ids = set(proposals)
    known = ids | {item.proposal.id for item in previous}
    if (
        set(rows) != ids or len(rows) != len(response.verdicts)
        or any(link.left == link.right or not {link.left, link.right} <= known
               or not {link.left, link.right} & ids or not link.explanation.strip()
               for link in response.conflicts)
    ):
        raise DraftFailure(Defect(
            REVIEW, "schema_validation", path=("verdicts",),
            expected="Return exactly one verdict per requested ID and valid conflict endpoints.",
            observed={
                "missing": sorted(ids - rows.keys()), "unexpected": sorted(rows.keys() - ids),
            },
        ))
    conflicts: dict[str, set[str]] = {id_: set() for id_ in known}
    for link in response.conflicts:
        conflicts[link.left].add(link.right)
        conflicts[link.right].add(link.left)

    approved, rejected = {}, {}
    for id_, item in proposals.items():
        verdict = rows[id_]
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
    _prune_tasks(index, [*(item.proposal for item in previous), *proposals.values()],
                 combined, rejected)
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
        return "opportunity_difficulty_mismatch", CORRECTIONS["opportunity_difficulty_mismatch"]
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
    if item.family == "MATCHING_INFORMATION" and answer not in index.paragraphs:
        return "invalid_opportunity_evidence", "Use the independently supported paragraph ref."
    if item.family in EXTRACTIVE and (
        word_count(answer) > spec.extractive_max_words[item.family]
        or not any(_occurrences(index.sentences[ref].text, answer)
                   for ref in verdict.evidence_sentence_ids)
    ):
        return "invalid_extractive_span", "Use one exact extract within the family word limit."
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
                "contextual_scope": evidence_scope(item.model_dump()),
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


def instruction(stage, *, confirming=False):
    if stage == SUITABILITY:
        if confirming:
            return (
                "Independently recheck only the competencies in assessment_contract.competencies. "
                "Use the frozen sentence index and the initial findings in confirmation_findings. "
                "Does a defensible opportunity genuinely exist for the defined reading operation? "
                "Return one entry per target. Mark worthwhile only when you can identify a "
                "specific concept and cite decisive existing sentence IDs with their paragraph "
                "refs. For R01 and R09 cite at least two paragraphs when worthwhile. List only "
                "compatible families the evidence supports, including a complete package for "
                "grouped families. If the evidence falls short, report unsuitable with false "
                "and no viable families. Never invent an opportunity, question, key or "
                "distractor. Echo passage_version."
            )
        return (
            "Read the entire frozen passage before evaluating the assessment contract. Return "
            "exactly one entry for each competency listed, including alternatives in required "
            "groups and optional competencies. Classify each as strong when clear defensible "
            "opportunities exist, moderate when careful construction is needed, or unsuitable "
            "when the content or evidence is insufficient. Supply the relevant sentence IDs and "
            "their paragraph refs, up to four potential concepts and a brief justification. "
            "For a near miss, cite the most plausible existing clues or concepts and say why "
            "they fall short. Use empty lists where evidence or concepts are absent. "
            "Mark worthwhile only if "
            "further discovery is justified. List only compatible families genuinely workable "
            "for that competency, considering that grouped_families need a complete package "
            "of 2–4 distinct units. Omit families whose format the passage cannot sustain. "
            "For unsuitable "
            "competencies use false and no viable families. For R01 or R09 cite at least two "
            "paragraphs when worthwhile. Do not write questions, keys or distractors. "
            "Echo passage_version."
        )
    if stage == PLANNING:
        return (
            "Scan the complete frozen passage systematically by worthwhile competency, using "
            "competency_suitability as guidance. Use only its viable competency and family "
            "pairings. Treat candidate_limit as a hard cap with no minimum. Return only defensible "
            "opportunities. Give one compatible family per candidate. Multiple candidates "
            "may share a competency or family if they test distinct concepts. Avoid reusing "
            "decisive evidence for the same reading operation. Aim for coverage across competency "
            "groups and difficulty quotas. For A1 cite opening evidence. R01 and R09 need evidence "
            "across paragraphs. With R01, R07, R09 and judgment use all paragraph refs for scope. "
            "For absence in a judgment use an empty evidence list and the full passage scope. "
            "For grouped families give 2–4 distinct concepts with one family and shared task_id; "
            "otherwise use null. Give a brief concept, reasoning operation and evidence IDs. "
            "Do not draft stems, answers, option banks, distractors or explanations for options. "
            "When allocation_feedback is present, work on its target competencies and "
            "allocation gaps. Account for prior approved and rejected opportunities. When "
            "retained_proposals are supplied, discover fresh opportunities to complement them. "
            "Use fresh IDs and task IDs. Echo passage_version."
        )
    return (
        "Independently evaluate each opportunity against the complete passage and assessment "
        "contract. Infer the defensible answer yourself. Check the family, evidence, whether the "
        "specified competency and reasoning are necessary, and estimate difficulty. Reject any "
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
        "verdicts only for the current batch. Report a passage_issue only for a material "
        "coherence problem, and give targeted paragraph repair hints only when the passage "
        "itself needs revision. Echo passage_version."
    )
