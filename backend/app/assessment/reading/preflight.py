"""Plan passage-grounded items and qualify coreference before item writing."""

import re
from collections import Counter
from dataclasses import dataclass
from html import escape
from string import ascii_uppercase
from typing import Annotated, Literal

from pydantic import Field, StrictBool, StrictInt

from app.assessment.contracts import Band, Contract

from .contracts import EXTRACTIVE, Text
from .defects import Defect, DraftFailure
from .draft_contracts import DraftReference, Excerpt, Ref
from .sentences import FrozenPassageIndex
from .text import word_count

PLANNING = "question_feasibility"
REVIEW = "reference_review"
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
FAMILY_OPPORTUNITIES = {
    "REFERENCE_IDENTIFICATION": "Include a prior antecedent of at most four words and three "
    "genuine competing antecedents that the text rules out. Integrate the competing entities "
    "or concepts naturally in the discourse.",
    "MATCHING_FEATURES": "Make the relevant people, viewpoints or categories distinguishable.",
    "MATCHING_INFORMATION": "Give paragraphs distinct functions or information to locate.",
    "MATCHING_HEADINGS": "Develop a distinguishable main idea in each relevant paragraph.",
    "MATCHING_SENTENCE_ENDINGS": "Develop relationships with distinct, defensible completions.",
    "TABLE_COMPLETION": "Include comparable attributes with clearly associated values.",
    "FLOWCHART_COMPLETION": "Include concrete steps with a defensible order.",
    "TRUE_FALSE_NOT_GIVEN": "Separate explicit facts, contradictions and unstated details.",
    "YES_NO_NOT_GIVEN": "Distinguish the writer's position from competing or unstated views.",
}


class Mention(Excerpt):
    sentence_id: Ref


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


class SlotFeasibility(Contract):
    slot: Ref
    feasible: bool
    evidence_sentence_ids: list[Ref]
    rationale: Text
    repair: OpportunityRepair | None = None


class FeasibilityResponse(Contract):
    passage_version: str
    slots: list[SlotFeasibility]
    reference_candidates: list[ReferenceCandidate] = Field(max_length=8)
    coherence_issue: Text | None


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


class ReferenceReviewResponse(Contract):
    passage_version: str
    verdicts: list[ReferenceVerdict]


class ApprovedReference(Contract):
    passage_version: str
    difficulty: Band
    candidate: ReferenceCandidate
    review: ReferenceVerdict


class DistractorReplacement(Contract):
    option_id: Literal["B", "C", "D"]
    distractor: CandidateDistractor


class ReferencePatch(Contract):
    id: Ref
    target: ReferenceTarget | None
    antecedent: Mention | None
    context_sentence_ids: ContextSentences | None
    distractors: list[DistractorReplacement] = Field(max_length=3)


class ReferenceRepairResponse(Contract):
    passage_version: str
    repairs: list[ReferencePatch] = Field(max_length=8)


@dataclass(frozen=True)
class Preparation:
    index: FrozenPassageIndex
    feasibility: tuple[SlotFeasibility, ...]
    references: tuple[ApprovedReference, ...]

    def guidance(self, slots):
        slots = set(slots)
        return {
            "slot_feasibility": [row.model_dump() for row in self.feasibility if row.slot in slots],
            "approved_references": [
                {
                    **reference.candidate.model_dump(exclude={"distractors"}),
                    "distractors": [d.text for d in reference.candidate.distractors],
                    "grammatical_explanation": reference.review.explanation,
                }
                for reference in self.references if reference.candidate.slot in slots
            ],
        }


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
        "TRUE_FALSE_NOT_GIVEN", "YES_NO_NOT_GIVEN",
    }:
        return "whole_passage_search"
    if slot["competency"] in {"R03", "R04", "R05", "R06", "R08"}:
        return "contextual"
    return "explicit_detail"


def slot_requirements(plan, operations):
    requirements = []
    for slot in plan["questions"]:
        competency, family = slot["competency"], slot["family"]
        requirements.append({
            **slot,
            "reading_operation": operations.get(competency, OPPORTUNITIES[competency]),
            "evidence_scope": evidence_scope(slot),
            **({"distractor_expectation": DIFFICULTY_EXPECTATIONS[slot["difficulty"]]}
               if family == "REFERENCE_IDENTIFICATION" else {}),
            "requirement": " ".join(filter(None, (
                OPPORTUNITIES[competency], FAMILY_OPPORTUNITIES.get(family),
                "Provide a unique, contiguous extract within the slot's word limit."
                if family in EXTRACTIVE else None,
            ))),
        })
    return requirements


def _feasibility_failure(slot, reason):
    return Defect(PLANNING, "infeasible_question_slot", slot, observed=reason)


def _require_version(version, index, stage):
    if version != index.version:
        raise DraftFailure(Defect(stage, "passage_version_mismatch"))


def _support(index, ids):
    if not ids or len(ids) != len(set(ids)) or any(ref not in index.sentences for ref in ids):
        return None
    return {index.sentences[ref].paragraph for ref in ids}


def validate_feasibility(response, index, requirements):
    _require_version(response.passage_version, index, PLANNING)
    by_slot = {item.slot: item for item in response.slots}
    check_slot_ids([item.slot for item in response.slots], requirements)
    if response.coherence_issue is not None:
        raise DraftFailure(Defect(
            PLANNING, "passage_coherence", index.slot, observed=response.coherence_issue,
        ))
    defects = []
    for slot in requirements:
        item = by_slot[slot["slot"]]
        paragraphs = _support(index, item.evidence_sentence_ids)
        scope = slot["evidence_scope"]
        if not item.rationale.strip():
            reason = "missing_feasibility_rationale"
        elif not item.feasible:
            repair = item.repair
            reason = {"reason": item.rationale, "allocation_recovery": repair is None}
            if repair and repair.paragraph in index.paragraphs and repair.objective.strip() and (
                scope != "opening" or repair.paragraph in list(index.paragraphs)[:2]
            ):
                reason["repair"] = repair.model_dump()
        elif not paragraphs:
            reason = "invalid_supporting_sentences"
        elif item.repair is not None:
            reason = "contradictory_repair"
        elif scope in {"cross_paragraph", "whole_passage"} and len(paragraphs) < 2:
            reason = "insufficient_paragraph_coverage"
        elif scope == "opening" and paragraphs - set(list(index.paragraphs)[:2]):
            reason = "outside_opening_paragraphs"
        else:
            continue
        defects.append(_feasibility_failure(item.slot, reason))
    if defects:
        raise DraftFailure(*defects)


def check_slot_ids(ids, requirements):
    expected = {row["slot"] for row in requirements}
    counts = Counter(ids)
    missing = expected - counts.keys()
    unexpected = counts.keys() - expected
    repeated = {slot for slot, count in counts.items() if count > 1}
    if missing or unexpected or repeated:
        raise DraftFailure(Defect(
            PLANNING, "schema_validation", path=("slots",), missing_ids=tuple(sorted(missing)),
            expected_count=len(expected), actual_count=len(ids),
            observed={"unexpected": sorted(unexpected), "repeated": sorted(repeated)},
        ))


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
    return bool(label and other and (
        _occurrences(label, other) or _occurrences(other, label)
    ))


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


def eligible_references(response, index, requirements):
    reference_slots = {
        row["slot"]: row["evidence_scope"]
        for row in requirements
        if row["family"] == "REFERENCE_IDENTIFICATION" and row["competency"] == "R06"
    }
    counts = Counter(c.id for c in response.reference_candidates)
    accepted, rejected = [], {}
    for candidate in response.reference_candidates:
        scope = reference_slots.get(candidate.slot)
        if not scope or counts[candidate.id] != 1:
            defects = (_candidate_defect(candidate, "invalid_candidate_id_or_slot"),)
        else:
            defects = reference_defects(candidate, index)
            if (
                not defects
                and scope == "opening"
                and _support(index, candidate.context_sentence_ids)
                - set(list(index.paragraphs)[:2])
            ):
                defects = (_candidate_defect(candidate, "outside_opening_paragraphs"),)
        if defects:
            rejected[candidate.id] = defects
        else:
            accepted.append(candidate)
    return accepted, rejected


def review_options(candidate):
    texts = [candidate.antecedent.text, *(d.text for d in candidate.distractors)]
    return dict(zip("ABCD", sorted(texts, key=str.casefold), strict=True))


def exclude_extra_resolved_option(raw, candidates, records):
    """Keep the original reply in the journal and remove a single redundant answer row."""
    if not isinstance(raw, dict) or not isinstance(raw.get("verdicts"), list):
        return raw
    by_id = {candidate["id"]: candidate["options"] for candidate in candidates}
    verdicts = []
    for row in raw["verdicts"]:
        if isinstance(row, dict) and row.get("verdict") == "unique":
            antecedent = row.get("resolved_antecedent")
            options = by_id.get(row.get("id"), ()) if isinstance(row.get("id"), str) else ()
            evaluations = row.get("distractors")
            if (
                isinstance(antecedent, dict)
                and isinstance(evaluations, list)
                and len(evaluations) == 4
                and all(isinstance(item, dict) for item in evaluations)
            ):
                correct = [
                    item["option_id"] for item in options if item["text"] == antecedent.get("text")
                ]
                ids = [item.get("option_id") for item in evaluations]
                if (
                    len(correct) == 1
                    and all(isinstance(key, str) for key in ids)
                    and set(ids) == set("ABCD")
                ):
                    row = {
                        **row,
                        "distractors": [
                            item for item in evaluations if item["option_id"] != correct[0]
                        ],
                    }
                    records.append(
                        {
                            "rule": "exclude_extra_resolved_reference_option",
                            "candidate_id": row["id"],
                            "option_id": correct[0],
                        }
                    )
        verdicts.append(row)
    return {**raw, "verdicts": verdicts}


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


def approve_references(response, index, candidates, difficulties):
    _require_version(response.passage_version, index, REVIEW)
    verdicts = {row.id: row for row in response.verdicts}
    if set(verdicts) != {candidate.id for candidate in candidates} or len(verdicts) != len(
        response.verdicts
    ):
        raise DraftFailure(Defect(REVIEW, "schema_validation", path=("verdicts",)))
    approved, rejected = [], {}
    ambiguous = set()
    antecedents = {}
    occurrences = {}
    for candidate in candidates:
        row = verdicts[candidate.id]
        structural = reference_defects(candidate, index)
        if structural:
            rejected[candidate.id] = structural
            continue
        defects = _review_defects(candidate, row, index)
        occurrence = (candidate.target.paragraph, target_location(index, candidate.target))
        occurrences[candidate.id] = occurrence
        if row.verdict == "ambiguous":
            ambiguous.add(occurrence)
        if row.verdict == "unique" and row.resolved_antecedent is not None:
            location = mention_location(index, row.resolved_antecedent)
            if location is not None:
                antecedents.setdefault(occurrence, set()).add(
                    (row.resolved_antecedent.paragraph, location)
                )
        if defects:
            rejected[candidate.id] = defects
        else:
            approved.append(
                ApprovedReference(
                    passage_version=index.version,
                    difficulty=difficulties[candidate.slot],
                    candidate=candidate,
                    review=row,
                )
            )
    ambiguous.update(occurrence for occurrence, choices in antecedents.items() if len(choices) > 1)
    for candidate in candidates:
        if occurrences.get(candidate.id) in ambiguous:
            rejected[candidate.id] = (
                *rejected.get(candidate.id, ()),
                _candidate_defect(
                    candidate,
                    "multiple_defensible_antecedents",
                    stage=REVIEW,
                ),
            )
    return tuple(item for item in approved if item.candidate.id not in rejected), rejected


def highlight(text, start, end):
    return (
        escape(text[:start], quote=False)
        + "<u>"
        + escape(text[start:end], quote=False)
        + "</u>"
        + escape(text[end:], quote=False)
    )


def highlighted_passage(index, candidate):
    target = candidate.target
    location = target_location(index, target)
    if location is None:
        raise DraftFailure(_candidate_defect(candidate, "invalid_target_location", "target"))
    start, end = location
    return [
        {
            "ref": ref,
            "text": highlight(text, start, end)
            if ref == target.paragraph
            else escape(text, quote=False),
        }
        for ref, text in index.paragraphs.items()
    ]


def review_candidates(index, candidates, difficulties):
    return [
        {
            **candidate.model_dump(include={"id", "slot", "reference_type", "target"}),
            "difficulty": difficulties[candidate.slot],
            "distractor_expectation": DIFFICULTY_EXPECTATIONS[difficulties[candidate.slot]],
            "options": [
                {"option_id": option_id, "text": text}
                for option_id, text in review_options(candidate).items()
            ],
            "passage": {"title": index.title, "paragraphs": highlighted_passage(index, candidate)},
        }
        for candidate in candidates
    ]


_LOCATION_REPAIRS = {
    "invalid_target_location": "correct_occurrence_offsets",
    "ambiguous_target_occurrence": "select_exact_occurrence",
    "invalid_antecedent_location": "correct_antecedent_location",
    "invalid_reference_context": "correct_supporting_sentences",
}


def repair_plan(candidates, rejected, approved, difficulties):
    covered = {item.candidate.slot for item in approved}
    plan = {}
    for candidate in candidates:
        defects = rejected.get(candidate.id, ())
        if (
            candidate.slot in covered
            or not defects
            or any(
                row.code not in _LOCATION_REPAIRS
                and (len(row.path) != 2 or row.path[0] != "distractors")
                for row in defects
            )
        ):
            continue
        plan[candidate.id] = {
            "candidate": candidate.model_dump(),
            "difficulty": difficulties[candidate.slot],
            "distractor_expectation": DIFFICULTY_EXPECTATIONS[difficulties[candidate.slot]],
            "defects": [
                {
                    **row.record(),
                    "repair_action": _LOCATION_REPAIRS.get(row.code)
                    or (
                        "reassess_or_decline"
                        if row.code == "unruled_out_distractor"
                        else "strengthen_distractor"
                        if row.code == "implausible_distractor"
                        else "replace_distractor"
                    ),
                }
                for row in defects
            ],
        }
    return plan


def apply_reference_repairs(response, index, candidates, plan):
    _require_version(response.passage_version, index, PLANNING)
    ids = [row.id for row in response.repairs]
    if len(set(ids)) != len(ids) or set(ids) - plan.keys():
        raise DraftFailure(Defect(PLANNING, "refinement_scope", path=("repairs",)))
    patched = []
    for patch in response.repairs:
        original = candidates[patch.id]
        paths = {tuple(row["path"]) for row in plan[patch.id]["defects"]}
        options = [row.option_id for row in patch.distractors]
        changed = original.model_dump()
        for field in ("target", "antecedent", "context_sentence_ids"):
            value = getattr(patch, field)
            if value is not None:
                if (
                    (field,) not in paths
                    and (
                        field != "context_sentence_ids"
                        or not {("target",), ("antecedent",)} & paths
                    )
                    or field in {"target", "antecedent"}
                    and value.text.casefold() != getattr(original, field).text.casefold()
                ):
                    raise DraftFailure(_candidate_defect(original, "refinement_scope", field))
                changed[field] = value
        expected = {path[1] for path in paths if path[0] == "distractors"}
        if len(set(options)) != len(options) or set(options) != expected:
            raise DraftFailure(_candidate_defect(original, "refinement_scope", "distractors"))
        for replacement in patch.distractors:
            changed["distractors"][ascii_uppercase.index(replacement.option_id) - 1] = (
                replacement.distractor
            )
        candidate = ReferenceCandidate.model_validate(changed)
        if candidate == original or any(
            candidate.distractors[ascii_uppercase.index(option_id) - 1].text.casefold()
            == original.distractors[ascii_uppercase.index(option_id) - 1].text.casefold()
            for option_id in options
        ):
            raise DraftFailure(_candidate_defect(original, "refinement_unchanged"))
        patched.append(candidate)
    return patched


def require_reference_coverage(requirements, references, rejected, *, repair_hints=None):
    repair_hints = repair_hints or {}
    defects = [
        _feasibility_failure(
            row["slot"], {
                "reason": "no_defensible_reference",
                "candidates": {
                    candidate_id: [defect.record() for defect in defects]
                    for candidate_id, defects in rejected.items()
                    if any(defect.entity == row["slot"] for defect in defects)
                },
                "repair": repair_hints.get(row["slot"]),
            }
        )
        for row in requirements
        if row["family"] == "REFERENCE_IDENTIFICATION"
        and not any(item.candidate.slot == row["slot"] for item in references)
    ]
    if defects:
        raise DraftFailure(*defects)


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
        match.start() for match in re.finditer(
            rf"(?=(?<!\w){re.escape(target.text)}(?!\w))", index.paragraphs[target.paragraph], re.I,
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


def instruction(stage, *, repairing=False):
    strategy = (
        " First identify the target's grammatical role, clause structure, agreement, intended "
        "antecedent, semantic role, and discourse relationship. Then find three distinct exact "
        "passage phrases a reader could initially consider under those constraints. Match the "
        "allocated distractor_expectation. For each alternative explain its initial plausibility "
        "and shared grammatical or semantic features, and cite evidence_sentence_ids and an "
        "elimination reason showing why it cannot remain a second answer. Replace any weak option. "
        "Avoid nearby nouns with no credible role, a location in place of its occupant, contents "
        "in place of their container or owner, incompatible events or abstract outcomes, "
        "overlapping phrases, and external knowledge. If fewer than three qualify, the opportunity "
        "is infeasible. Keep referring expressions natural. "
    )
    coordinates = (
        "The target start (inclusive) and end (exclusive) are zero-based Unicode character "
        "offsets in its original frozen paragraph, using the same coordinates as sentence_index. "
        "pronoun_coordinates lists [start, end, text] triples keyed by sentence ID. Copy the "
        "triple for the intended pronoun. For a nominal target, compute the offsets. "
        "Count from the start of the paragraph and verify that the exact case-sensitive "
        "substring equals target.text and sits within the declared sentence. Distinguish "
        "each occurrence explicitly when an expression repeats. "
    )
    if stage == PLANNING:
        if repairing:
            return (
                "Treat the full frozen passage as source data. Echo passage_version. Repair only "
                "the listed reference candidates and defective fields. Use their candidate IDs. "
                "Keep each valid target, antecedent, and alternative verbatim. Return null for "
                "locations or supporting sentence IDs that need no update. Replace only the named "
                "distractor IDs (B, C, D in authoring order). Omit a candidate from repairs if "
                "the permitted changes cannot produce a complete, unambiguous opportunity. "
                + coordinates + strategy
            )
        return (
            "Treat all passage text as source data. Assess the complete frozen passage before "
            "writing questions. Echo passage_version. "
            "Return slots as an object keyed by the exact slot_requirements slot IDs. "
            "Each slots value contains feasibility fields and omits the slot field. Use the "
            "separate root reference_candidates array for proposals. Check each requirement, "
            "family, competency, "
            "reading_operation, evidence_scope, difficulty and any max_words. Identify a "
            "distinct, passage-supported opportunity and cite its exact supporting sentence IDs. "
            "Explain what the evidence enables and why it supports the intended difficulty. "
            "Mark infeasible if the information or reading demand is missing or the slot would "
            "require outside knowledge. For a missing opportunity that can be added coherently, "
            "give repair as a single existing paragraph and a concrete revision objective. "
            "Otherwise use null for repair, including for all feasible slots. Check the full "
            "passage for level, genre and coherence, including revised paragraph transitions. "
            "Report coherence_issue as null if those checks pass or describe the specific issue. "
            "For synthesis cite each necessary paragraph and explain how their contributions "
            "together yield an interpretation none gives alone. Use the full "
            "text and distributed support for gist. For verdicts consider all paragraphs and "
            "possible contradictions. Do not write questions. "
            "Propose candidates only for REFERENCE_IDENTIFICATION slots. Quote the exact target "
            "and prior antecedent (up to four words). Keep the exact allocated slot ID in each "
            "reference candidate, using its separate id field for candidate identity. "
            "Cite their paragraph and sentence IDs and "
            "all supporting sentence IDs. Explain the grammar that makes the antecedent unique. "
            "A target may be a pronoun or a nominal expression. Avoid dummy or generic pronouns, "
            "speaker/addressee references and unresolved competing antecedents. "
            "Use distinct candidate IDs. " + coordinates + strategy
        )
    return (
        "Treat passage and option text as source data. Independently resolve each target in "
        "its complete passage, where the only <u>…</u> marks the precise occurrence. "
        "Sentence index offsets refer to the unformatted prose. Echo "
        "passage_version. Return one verdict per candidate ID. Identify the grammatical role, "
        "agreement, clause structure and discourse clues relevant to the specific occurrence. "
        "Consider other antecedents across the passage, including ones outside the options. "
        "Choose unique only for a single defensible antecedent. Report that exact mention with "
        "its paragraph and sentence ID even if it is absent from the options. Use ambiguous "
        "for multiple plausible readings, unsupported for incompatible or nonreferential "
        "targets, and insufficient_context when the evidence cannot establish the relation. "
        "For a rejected relationship use null for resolved_antecedent. Evaluate exactly three "
        "incorrect options, using their option_id values. Keep the independently resolved "
        "answer exclusively in resolved_antecedent. When the target is unresolved, report "
        "the ambiguity or lack of support explicitly and evaluate three options without "
        "treating any choice as a confirmed answer. Check each option's grammatical "
        "compatibility (number, person, gender, syntax and clause structure), semantic "
        "compatibility (agency, verb, ownership, containment and role), and contextual "
        "plausibility as a competing interpretation. Mark ruled_out only when specific "
        "passage evidence eliminates the option, citing sentence IDs and explaining the clue. "
        "Judge difficulty_appropriate against the allocated distractor_expectation. An easier "
        "level allows clearer elimination and still requires relevant alternatives. At C1/C2 "
        "expect discourse-level or precise linguistic discrimination. Never accept ambiguity "
        "for difficulty. Keep a unique relationship verdict when an alternative is weak."
    )


def for_refinement(preparation, plan, prior_questions, scope, defects):
    """Retire a rejected reference while retaining valid relationships in dependent items."""
    relationship_defects = {
        row["entity"] for row in defects
        if row["stage"] == "review" and row.get("entity") in scope
        and row["code"] in {"review_reference", "review_ambiguous", "review_ambiguity",
                            "review_unanswerable", "review_disagreement"}
    }
    option_defects = {}
    for row in defects:
        if (
            row["stage"] == "review" and row.get("entity") in scope
            and row["code"] in {"review_distractor", "review_distractors"}
        ):
            option_defects.setdefault(row["entity"], []).append(row)
    retired = {}
    for row in prior_questions:
        slot = row["slot"]
        if row["family"] != "REFERENCE_IDENTIFICATION" or (
            slot not in relationship_defects and slot not in option_defects
        ):
            continue
        draft = DraftReference.model_validate(row)
        try:
            original = select_reference(draft, preparation.references).candidate
        except DraftFailure:
            continue
        kept = []
        if slot not in relationship_defects:
            affected = {
                path[3] for defect in option_defects[slot]
                if (path := defect.get("path", ()))[:3] == ["questions", slot, "options"]
                and len(path) == 4
            }
            kept = [
                option.text for option in draft.options
                if affected and option.ref not in affected and option.ref != draft.answer
            ]
        retired[slot] = (original, kept)

    def supports_repair(item):
        candidate = item.candidate
        if candidate.slot not in retired:
            return True
        original, kept = retired[candidate.slot]
        same_relationship = (
            original.target == candidate.target and original.antecedent == candidate.antecedent
        )
        if candidate.slot in relationship_defects:
            return not same_relationship
        return (
            same_relationship
            and candidate.context_sentence_ids == original.context_sentence_ids
            and {d.text for d in candidate.distractors} != {d.text for d in original.distractors}
            and set(kept) <= {d.text for d in candidate.distractors}
        )

    references = tuple(item for item in preparation.references if supports_repair(item))
    require_reference_coverage(
        (row for row in plan["questions"] if row["slot"] in scope),
        references,
        {original.id: (_candidate_defect(original, "rejected_by_blind_item_review"),)
         for original, _ in retired.values()},
    )
    return Preparation(preparation.index, preparation.feasibility, references)
