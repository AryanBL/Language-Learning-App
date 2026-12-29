"""Decode and validate archived reference-option records for regression replays."""

import re
from collections import Counter
from string import ascii_uppercase
from typing import Literal

from pydantic import Field, StrictBool

from app.assessment.contracts import Band, Contract
from app.assessment.reading.contracts import Text
from app.assessment.reading.defects import Defect, DraftFailure
from app.assessment.reading.draft_contracts import DraftReference, Excerpt, Ref
from app.assessment.reading.preflight import (
    REVIEW,
    Mention,
    ReferenceRelationship,
    _candidate_defect,
    _occurrences,
    _overlaps_option,
    _support,
    option_value,
    reference_relationship_defects,
)

OPTION_IDS = Literal["A", "B", "C", "D"]


class CandidateDistractor(Contract):
    text: Text
    initial_plausibility: Text
    shared_features: Text
    elimination: Text
    evidence_sentence_ids: list[Ref] = Field(min_length=1, max_length=6)


class ReferenceCandidate(ReferenceRelationship):
    distractors: list[CandidateDistractor] = Field(min_length=3, max_length=3)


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


def reference_defects(candidate, index):
    defects = list(reference_relationship_defects(candidate, index))
    expression = candidate.target.text
    labels = [option_value(candidate.antecedent.text)]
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
