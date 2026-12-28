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
    CRITICAL = "critical"
    MAJOR = "major"
    MINOR = "minor"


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
    "review_quality_consistency",
    "finding_severity", "finding_target", "finding_reason", "finding_evidence",
    "difficulty_actionability", "unsubstantiated_difficulty",
})
STRUCTURAL_CODES = frozenset({
    "passage_length", "allocation", "passage_count", "scoring_unit_count",
    "duplicate_id", "duplicate_prompt", "duplicate_option", "answer_length",
    "paragraph_count", "synthesis_span", "reference_target", "reference_span",
    "missing_evidence", "invalid_span", "duplicate_span", "table_shape",
})


def categorize(stage: str, code: str) -> FailureCategory:
    """Classify by the operation that failed, never by free-form model text."""
    if code in EXECUTION_CODES or stage == "provider_transport":
        return FailureCategory.EXECUTION
    if code in CONTRACT_CODES or stage in {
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
    "reference_context": (
        "Edit the expression's paragraph. Start sentence two with the pronoun. Replace other "
        "occurrences with explicit nouns, and refresh citations that depended on those words. "
        "The selected pronoun must appear exactly once in that paragraph; if it is absent, "
        "add it with a concrete antecedent."
    ),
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
    "review_clarity": "Narrow the prompt to one defensible answer from the passage.",
    "review_leakage": "Use independent facts without revealing answers in other prompts.",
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
    "count_variant": "Include the exact standalone count or rewrite to avoid a compound quantity.",
    "extract_not_in_passage": "Quote the answer exactly inside a cited evidence excerpt.",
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
    "refinement_scope": "Keep content, answers and evidence outside scope identical.",
}


@dataclass(frozen=True)
class Defect:
    stage: str
    code: str
    entity: str | None = None
    path: tuple[str | int, ...] = ()
    observed: str | dict[str, Any] | None = None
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

    def classified(self) -> "Defect":
        category = self.category or categorize(self.stage, self.code)
        return replace(self, category=category)

    def record(self) -> dict[str, Any]:
        item = asdict(self)
        for field in ("expected_type", "actual_type", "missing_ids", "expected_count",
                      "actual_count", "invalid_reference", "available_identifiers"):
            if item[field] is None or item[field] == ():
                del item[field]
        item["category"] = (self.category or categorize(self.stage, self.code)).value
        if self.severity is not None:
            item["severity"] = self.severity.value
        item["expected"] = self.expected or GUIDANCE.get(
            self.code, "Conform to the supplied contract and blueprint."
        )
        item["required_correction"] = item["expected"]
        item["immutable_fields"] = (
            ["passage", "question_id", "question", "options"]
            if self.stage.startswith("review") else ["allocation", "unaffected_slots"]
        )
        return item


class DraftFailure(ReadingError):
    def __init__(self, *defects: Defect):
        self.defects = defects[:MAX_DEFECTS]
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


def schema_defects(schema, error: ValidationError, stage: str, *, with_types=False) -> list[Defect]:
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
    for entry in error.errors(include_url=False, include_context=False, include_input=with_types)[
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
            )
        )
    return defects
