"""Bounded reading diagnostics using known fields and evidence coordinates."""

from dataclasses import asdict, dataclass, replace
from enum import StrEnum
from typing import Any

from pydantic import ValidationError

from app.assessment.reading.text import ReadingError

MAX_DEFECTS = 8


class FailureCategory(StrEnum):
    EXECUTION = "execution"
    CONTRACT = "contract"
    STRUCTURAL = "structural"
    EDUCATIONAL = "educational"
    WARNING = "warning"
    BUDGET = "budget"


class Severity(StrEnum):
    BLOCKING = "blocking"
    MAJOR = "major"
    ADVISORY = "advisory"


EXECUTION_CODES = frozenset({
    "timeout", "rate_limit", "connection", "dns_failure", "provider_error", "circuit_open",
    "module_deadline", "quota_exhausted", "promotion_quota_exhausted",
    "payment_required", "invalid_credentials", "configuration", "unsupported_model",
    "unsupported_parameters", "routing_parameters_unsupported", "response_format_unsupported",
    "stage_configuration_changed", "route_busy", "reasoning_only_truncated", "content_truncated",
    "truncated_json", "empty_response", "truncated", "context_window_exhausted",
})
CONTRACT_CODES = frozenset({
    "invalid_json", "schema_validation", "canonical_schema", "contract_version",
    "invalid_reference", "duplicate_reference", "review_coverage",
    "review_missing_evidence", "review_response_evidence", "review_contract",
    "review_provenance_unit", "review_provenance_duplicate",
    "review_unverified_evidence", "review_missing_answer",
    "review_word_limit", "review_extract_evidence", "review_quality",
    "review_option_coverage", "review_synthesis_context",
    "review_quality_consistency", "review_unit_consistency", "review_invalid_answer",
    "finding_leakage_targets", "finding_dependency_targets",
    "finding_severity", "finding_target", "finding_reason", "finding_evidence",
    "difficulty_actionability", "unsubstantiated_difficulty",
    "reference_review_structure",
})
STRUCTURAL_CODES = frozenset({
    "passage_length", "allocation", "passage_count", "scoring_unit_count",
    "duplicate_id", "duplicate_prompt", "duplicate_option", "answer_length",
    "paragraph_count", "synthesis_span", "reference_target", "reference_span",
    "missing_evidence", "invalid_span", "duplicate_span", "table_shape",
    "invalid_target_location", "ambiguous_target_occurrence", "invalid_antecedent_location",
    "duplicate_distractor", "missing_distractor_support", "distractor_missing_from_passage",
})


def categorize(stage: str, code: str) -> FailureCategory:
    """Classify by the operation that failed, never by free-form model text."""
    if code in EXECUTION_CODES or stage == "provider_transport":
        return FailureCategory.EXECUTION
    if code in CONTRACT_CODES or code.startswith("review_quality_") or stage in {
        "draft_schema",
        "json_decoding",
        "canonical_schema",
        "review_assembly",
        "review_contract",
        "review_response_evidence",
    }:
        return FailureCategory.CONTRACT
    if code.startswith("review_") or code in {
        "review_ambiguous",
        "review_unanswerable",
        "review_external_knowledge",
        "review_disagreement",
        "review_clarity",
        "review_competency",
        "review_leakage",
        "review_quality",
        "grammatical_distractor_mismatch", "semantic_distractor_mismatch",
        "implausible_distractor", "unruled_out_distractor", "distractor_difficulty_mismatch",
        "multiple_defensible_antecedents",
    }:
        return FailureCategory.EDUCATIONAL
    if code in STRUCTURAL_CODES or stage in {
        "passage_length_check",
        "educational_validation",
        "reference_resolution",
    }:
        return FailureCategory.STRUCTURAL
    if code in {"call_budget", "budget_exhausted"}:
        return FailureCategory.BUDGET
    return FailureCategory.STRUCTURAL

GUIDANCE = {
    "invalid_target_location": "Correct the target's offsets and verify the frozen substring.",
    "ambiguous_target_occurrence": "Select one occurrence and provide its exact offsets.",
    "invalid_antecedent_location": "Correct the antecedent's paragraph and sentence coordinates.",
    "grammatical_distractor_mismatch": "Replace the option with a grammatically compatible phrase.",
    "semantic_distractor_mismatch": "Replace the option with one that can plausibly fill the role.",
    "implausible_distractor": "Choose a competing interpretation that the context can eliminate.",
    "unruled_out_distractor": "Reassess the option and decline the candidate if ambiguity remains.",
    "duplicate_distractor": "Replace the duplicate or overlapping alternative.",
    "multiple_defensible_antecedents": "Reconstruct the question around a unique relation.",
    "distractor_difficulty_mismatch": "Match the allocated CEFR level and retain a unique answer.",
    "reference_context": "Use a validated occurrence and its supporting frozen context.",
    "no_feasible_allocation": "Develop supported opportunities meeting the assessment contract.",
    "insufficient_passage_potential": "Develop a new passage around the missing competencies.",
    "whole_passage_evidence": "Cite different paragraphs for the overall interpretation.",
    "placeholder_option": "Replace each placeholder with a plausible unused matching option.",
    "paragraph_evidence_mismatch": (
        "Your quotation occurs in a different paragraph. Locate it again, correct the "
        "paragraph letter and answer together, and update the justification."
    ),
    "answer_leakage": "Remove the answer from the prompt, including any label before the gap.",
    "table_shape": "Provide two headers and rows like 'Opening time | Doors open at ___.'",
    "paragraph_choice": "Use letter options A, B, ... for all paragraphs. Cite the chosen one.",
    "cross_question_leakage": (
        "Discard the previous answer. Ask about a different detail and cite its sentence. "
        "Choose a unique extract absent from all other prompts and options."
    ),
    "placeholder_prompt": "Replace the placeholder with a complete, answerable question.",
    "review_competency": "Test the assigned reading operation, not a simpler lookup.",
    "review_difficulty": "Adjust the reasoning demand to the assigned difficulty in this slot.",
    "review_clarity": "Narrow the prompt to one defensible answer from the passage.",
    "review_leakage": "Use independent facts without revealing answers in other prompts.",
    "review_dependency": "Make each question answerable on its own from the frozen passage.",
    "synthesis_span": "Cite exact evidence in two different paragraphs for synthesis.",
    "allocation": "Use each supplied slot and its assigned question family exactly once.",
    "invalid_reference": "Select a reference owned by this passage, group, or question.",
    "duplicate_reference": "Give each entity in this scope a distinct reference.",
    "duplicate_span": "Declare each evidence location only once per citation form and question.",
    "excerpt_not_found": "Quote an exact substring of the specified paragraph.",
    "excerpt_ambiguous": "Expand the excerpt until it has exactly one match in the paragraph.",
    "reference_target": "Cite the public expression and the exact text of the chosen option.",
    "not_given_scope": "Record every paragraph reference and explain both absences.",
    "passage_length": (
        "Keep the passage prose within the required word range; the backend computes "
        "word_count from the prose."
    ),
    "extractive_key": "Use a nonempty passage extract within the item's word limit.",
    "count_variant": (
        "For a count-only question, include the exact standalone quantity as an accepted extract. "
        "If the prompt asks for a count and another detail, rewrite it as a single request for "
        "the passage description. Keep only variants that answer that full request."
    ),
    "extract_not_in_passage": "Quote the answer exactly inside a cited evidence excerpt.",
    "invalid_extractive_span": "Use a continuous passage extract within the word cap.",
    "review_extract_variants": (
        "Keep independently confirmed equivalents and cite their source, or narrow the prompt."
    ),
    "invalid_judgment_proposition": (
        "Rewrite the prompt as one standalone declarative proposition the passage can "
        "adjudicate. Use subject–verb statement order and omit the question mark."
    ),
    "review_coverage": "Return one unit for each requested question, including missing_ids.",
    "unexpected_review_unit": "Return only the requested question slots.",
    "duplicate_review_identifier": "Return exactly one unit per requested question.",
    "conflicting_review_identifier": "Use the object key, or the same identifier in question.",
    "invalid_review_unit_type": "Return a unit with an answer and evidence or an UNSOLVED reason.",
    "conflicting_review_metadata": "Return one quality object and one findings array at the root.",
    "conflicting_review_wrapper": "Return only units, quality and findings at the root.",
    "conflicting_review_alias": "Use one canonical field for each value.",
    "review_disagreement": "Recheck the answer and grounding for the affected question.",
    "review_ambiguous": "Revise the item so only one answer is defensible.",
    "review_unanswerable": "Make the question answerable from its assigned passage.",
    "review_missing_evidence": "Supply enough passage evidence to answer the question.",
    "review_external_knowledge": "Make the question answerable using only its assigned passage.",
    "review_ambiguity": "Revise the question so only one answer is defensible.",
    "review_answerability": "Make the question answerable from its assigned passage.",
    "review_reference": "Ask for an unambiguous antecedent supported by the frozen context.",
    "review_synthesis": "Require complementary contributions from different paragraphs.",
    "review_distractors": "Replace weak alternatives with plausible but unsupported readings.",
    "review_distractor": (
        "Replace this option with a plausible alternative the passage rules out as an answer."
    ),
    "review_inference": "Revise the item to test a conclusion licensed by the frozen text.",
    "review_evidence": "Supply exact frozen passages that justify the existing answer.",
    "review_findings": "Ground each finding in the published question and passage.",
    "finding_leakage_targets": "Name both the clue question and the question it helps answer.",
    "refinement_unchanged": "Revise the prompt, options, answer, or evidence causing rejection.",
    "refinement_scope": "Keep content, answers and evidence outside scope identical.",
}


@dataclass(frozen=True)
class Defect:
    stage: str
    code: str
    entity: str | None = None
    path: tuple[str | int, ...] = ()
    observed: str | list[str] | dict[str, Any] | None = None
    category: FailureCategory | None = None
    severity: Severity | None = None
    expected_type: str | None = None
    actual_type: str | None = None
    missing_ids: tuple[str, ...] = ()
    expected_count: int | None = None
    actual_count: int | None = None
    invalid_reference: str | None = None
    available_identifiers: tuple[str, ...] = ()
    expected: str | None = None
    original: Any = None
    actual: Any = None
    rejection_code: str | None = None
    competency: str | None = None

    def classified(self) -> "Defect":
        category = self.category or categorize(self.stage, self.code)
        return replace(self, category=category)

    def record(self) -> dict[str, Any]:
        item = asdict(self)
        for field in ("expected_type", "actual_type", "missing_ids", "expected_count",
                      "actual_count", "invalid_reference", "available_identifiers"):
            if item[field] is None or item[field] == ():
                del item[field]
        category = self.category or categorize(self.stage, self.code)
        item["category"] = category.value
        if self.severity is not None:
            item["severity"] = self.severity.value
        item["entity"] = self.entity or "module"
        item["path"] = list(self.path or default_path(self.code, item["entity"]))
        item["observed"] = self.observed if self.observed is not None else self.code
        item["expected"] = self.expected or GUIDANCE.get(
            self.code, "Conform to the supplied contract and blueprint."
        )
        item["required_correction"] = item["expected"]
        item["rejection_code"] = self.rejection_code or self.code
        if self.actual is None and self.rejection_code is None and self.original is None:
            item["actual"] = item["observed"]
        item["immutable_fields"] = (
            ["passage", "paragraph_ids", "sentence_ids", "questions", "options"]
            if self.stage.startswith("review") and category == FailureCategory.CONTRACT
            else ["passage", "paragraph_ids", "sentence_ids", "group_banks",
                  "question_ids", "allocation", "unaffected_slots"]
            if (self.entity and self.entity.startswith("q-")) or self.stage == "refinement"
            else ["allocation"]
        )
        item["available_identifiers"] = list(self.available_identifiers)
        item["passage_context"] = {"paragraphs": [], "sentence_ids": []}
        item["recoverability"] = {
            FailureCategory.EXECUTION: "retry_operation",
            FailureCategory.CONTRACT: (
                "retry_review" if self.stage.startswith("review") else "retry_response"
            ),
            FailureCategory.STRUCTURAL: "repair_component",
            FailureCategory.EDUCATIONAL: (
                "refine_question" if item["entity"].startswith("q-") else "outside_question_scope"
            ),
            FailureCategory.WARNING: "record_warning",
            FailureCategory.BUDGET: "terminal",
        }[category]
        return item


def default_path(code, entity):
    field = {
        "reference_context": "expression",
        "reference_target": "referent",
        "reference_span": "evidence",
        "unapproved_reference": "referent",
        "duplicate_span": "evidence",
        "synthesis_span": "evidence",
        "review_synthesis": "evidence",
        "review_disagreement": "answer",
        "review_ambiguous": "prompt",
        "review_unanswerable": "prompt",
        "review_external_knowledge": "prompt",
        "duplicate_prompt": "prompt",
        "invalid_judgment_proposition": "prompt",
        "duplicate_option": "options",
    }.get(code)
    if entity.startswith("q-"):
        return ("questions", entity, field) if field else ("questions", entity)
    return ("passages", entity) if entity.startswith("passage-") else ("module",)


def feedback_records(defects, passages, questions, *, index=None):
    """Attach frozen source context. Pass only the blind projection for review retries."""
    from .sentences import sentence_index

    by_slot = {q["slot"]: q for q in questions}
    by_passage = {p["slot"]: p for p in passages}
    records = []
    for defect in defects:
        record = defect.record()
        records.append(record)
        question = by_slot.get(defect.entity, {})
        passage = by_passage.get(question.get("passage", defect.entity))
        if passage is None and len(passages) == 1:
            passage = passages[0]
        if passage is None:
            continue
        paragraphs = {p["ref"]: p["text"] for p in passage["paragraphs"]}
        sentences = index.sentences if index is not None and index.slot == passage["slot"] else (
            sentence_index(paragraphs)
        )
        record["available_identifiers"] = list(dict.fromkeys([
            *record["available_identifiers"], *paragraphs, *sentences,
        ]))
        observed = defect.observed if isinstance(defect.observed, dict) else {}
        source = defect.original if isinstance(defect.original, dict) else {}
        judgment = source.get("judgment")
        judgment_evidence = judgment.get("evidence") if isinstance(judgment, dict) else None
        evidence = (source.get("evidence") or judgment_evidence or question.get("evidence")
                    or (question.get("judgment") or {}).get("evidence") or {})
        if not isinstance(evidence, dict):
            evidence = {}
        anchors = evidence.get("anchors")
        refs = {
            row["paragraph"] for row in anchors
            if isinstance(row, dict) and isinstance(row.get("paragraph"), str)
        } if isinstance(anchors, list) else set()
        ids = evidence.get("sentence_ids")
        cited = {ref for ref in ids if isinstance(ref, str)} if isinstance(ids, list) else set()
        cited.update(observed.get("evidence_identifiers", ()))
        refs.update(sentences[ref].paragraph for ref in cited if ref in sentences)
        refs.update(ref for ref in cited if ref in paragraphs)
        refs.update(observed.get("matching_paragraph_refs", ()))
        refs.update(
            anchor["paragraph_ref"] for anchor in observed.get("anchors", ())
            if "paragraph_ref" in anchor
        )
        if defect.invalid_reference in paragraphs:
            refs.add(defect.invalid_reference)
        if defect.invalid_reference in sentences:
            refs.add(sentences[defect.invalid_reference].paragraph)
        for side in observed.get("conflicts", ()):
            if ref := side.get("span", {}).get("paragraph_ref"):
                refs.add(ref)
        context = {"passage": passage["slot"], "question_prompt": question.get("prompt")}
        if question.get("family") == "REFERENCE_IDENTIFICATION":
            context["expression"] = observed.get("expression") or question.get("expression")
            context["proposed_antecedent"] = (
                observed.get("referent") or observed.get("selected_option_text")
                or question.get("referent")
            )
            for field in ("expression", "proposed_antecedent"):
                value = context[field]
                if isinstance(value, dict):
                    refs.add(value.get("paragraph_ref") or value.get("paragraph"))
                elif isinstance(value, str) and value:
                    refs.update(
                        ref for ref, text in paragraphs.items()
                        if value.casefold() in text.casefold()
                    )
        if defect.code in {"synthesis_span", "whole_passage_evidence", "review_synthesis"}:
            refs = set(paragraphs)
        context["paragraphs"] = [
            {"ref": ref, "text": text} for ref, text in paragraphs.items() if ref in refs
        ]
        context["sentence_ids"] = [s.id for s in sentences.values() if s.paragraph in refs]
        if not refs and record.get("original") is not None:
            context["paragraphs"] = [
                {"ref": ref, "text": text} for ref, text in paragraphs.items()
            ]
            context["sentence_ids"] = list(sentences)
        context["full_passage_in_packet"] = True
        record["passage_context"] = context
    return records



class DraftFailure(ReadingError):
    def __init__(self, *defects: Defect, complete=False):
        self.defects = defects if complete else defects[:MAX_DEFECTS]
        super().__init__(self.defects[0].code)

    def at(self, entity: str) -> "DraftFailure":
        return DraftFailure(
            *(
                replace(defect, entity=entity) if defect.entity is None else defect
                for defect in self.defects
            )
        )


# Known schema/metadata field names can be named in diagnostics. Arbitrary
# untrusted field names stay masked so free-form model text never leaks.
DIAGNOSTIC_FIELDS = frozenset({
    "metadata",
    "evidence",
    "word_count",
    "definition",
    "questions",
    "operation",
    "previous_content",
    "segment",
    "skill_version",
    "blueprint_id",
    "draft_version",
})


def json_type(value):
    return {
        dict: "object", list: "array", str: "string", bool: "boolean",
        type(None): "null", int: "number", float: "number",
    }.get(type(value), "unknown")


def schema_defects(
    schema, error: ValidationError, stage: str, *, with_types=False, detailed=False,
) -> list[Defect]:
    known: set[str] = set()

    def visit(value):
        if isinstance(value, dict):
            for key, child in value.items():
                if key in {"properties", "$defs"}:
                    known.update(child)
                if key in {"literal", "const"} and isinstance(child, str):
                    known.add(child)
                if with_types and key == "discriminator":
                    known.update(child.get("mapping", ()))
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)

    visit(schema.model_json_schema())
    defects = []
    for entry in error.errors(include_url=False, include_input=with_types or detailed)[
        :MAX_DEFECTS
    ]:
        location = list(entry["loc"])
        if entry["type"] == "extra_forbidden":
            named = location[-1] if location else None
            location = location if named in DIAGNOSTIC_FIELDS or (
                with_types and named in known
            ) else location[:-1]
        expected_type = None
        actual_type = None
        issue_type = entry["type"]
        if with_types:
            expected_type = {
                "dict_type": "object", "model_type": "object", "list_type": "array",
                "string_type": "string", "bool_type": "boolean",
            }.get(entry["type"])
            if entry["type"] == "missing" and location and isinstance(location[-1], str):
                expected_type = {
                    "units": "object", "quality": "object", "findings": "array",
                    "question": "string", "answer": "string", "reason": "string",
                    "evidence": "object", "judgment": "object",
                }.get(location[-1])
                if location[0] == "quality" and len(location) == 2:
                    expected_type = "boolean"
                actual_type = "missing"
            elif expected_type:
                actual_type = json_type(entry.get("input"))
                if location == ["units"]:
                    expected_type = "object"
                    issue_type = "invalid_type"
        defects.append(
            Defect(
                stage,
                "schema_validation",
                path=tuple(
                    part if isinstance(part, int) or part in known else "<field>"
                    for part in location[:12]
                ),
                observed=issue_type,
                expected_type=expected_type,
                actual_type=actual_type,
                rejection_code=entry["type"] if detailed else None,
                expected=entry["msg"] if detailed else None,
                actual=("missing" if entry["type"] == "missing" else entry.get("input"))
                if detailed else None,
            )
        )
    return defects
