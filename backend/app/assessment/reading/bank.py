"""Pre-generate, independently review, and freeze modules outside learner requests."""

import json
import re
from collections import Counter
from concurrent.futures import CancelledError
from contextlib import nullcontext
from copy import deepcopy
from dataclasses import asdict, dataclass, replace
from datetime import UTC, datetime, timedelta
from hashlib import sha256
from random import uniform
from string import ascii_lowercase
from time import monotonic, sleep
from typing import Any, Protocol
from uuid import uuid4

from fastapi import HTTPException
from psycopg import Error as DatabaseError
from psycopg.types.json import Jsonb
from pydantic import ValidationError

from app.assessment import llm_log
from app.assessment.reading import (
    adjudication,
    bank_comparison,
    configuration,
    ledger,
    preflight,
    refinement,
    reliability,
    semantic_review,
)
from app.assessment.reading import review_contract as reviewed
from app.assessment.reading.assembly import (
    Assembly,
    PassageRefs,
    QuestionRefs,
    assemble,
    assemble_review,
    enforce_preservation,
    repair_scope,
    slot_table,
    verify_restored_references,
)
from app.assessment.reading.contracts import (
    EXTRACTIVE,
    MATCHING,
    RUBRIC,
    Candidate,
    PublicModule,
    Review,
)
from app.assessment.reading.decisions import (
    REJECTING_SEVERITIES,
    review_contract_issues,
    review_quality_issues,
)
from app.assessment.reading.defects import (
    Defect,
    DraftFailure,
    FailureCategory,
    Severity,
    feedback_records,
    json_type,
    schema_defects,
)
from app.assessment.reading.duplicates import (
    DuplicateRejection,
    SemanticProvider,
    check_duplicates,
    content_hash,
)
from app.assessment.reading.fixtures import ReadingFixture
from app.assessment.reading.profiles import for_skill, recovery_for
from app.assessment.reading.sentences import FrozenPassageIndex, annotated_passage, sentence_index
from app.assessment.reading.skill import (
    Allocation,
    Operation,
    PassagePlan,
)
from app.assessment.reading.skill import load_blueprint_contexts as load_blueprint_contexts
from app.assessment.reading.text import ReadingError, matches, options_for, require, word_count
from app.assessment.reading.validation import (
    UNSOLVED_FLAGS,
    approve_short_answer_variants,
    independent_review_issues,
    normalize_count_variants,
    passage_length_ok,
    review_prompt_issues,
    validate_candidate,
    validate_passage_text,
    validate_review,
    validate_review_contract,
)
from app.assessment.text_ai import transport
from app.assessment.text_ai.configuration import (
    PERMANENT_ERRORS,
    ProviderError,
    credential_secrets,
    reading_providers,
    resolve_reading,
)
from app.assessment.text_ai.usage import summarize
from app.config import get_settings
from app.footprints import footprint, traced

from . import attempt_log
from . import authoring as timed
from . import draft_contracts as drafts
from . import scope as scoped
from .allocation import allocation_for, passage_plan, select_opportunities, validate_revision

# Passage, discovery, qualification, question writing and blind review are required.
GENERATION_OPERATIONS = 5
DISCOVERY_RESERVE = GENERATION_OPERATIONS - 1
ALLOCATION_RECOVERY_RESERVE = 3  # Authoring, semantic review, blind solve.
REFINEMENT_RESERVE = 3  # Refinement, semantic review, blind solve.
SCHEMA_IDS = dict(
    generate="reading-module-candidate",
    refine="reading-module-candidate",
    review="reading-module-review",
)

# Retry the same operation before attempting another candidate.
TRANSIENT_ERRORS = frozenset(
    {"rate_limit", "timeout", "connection", "dns_failure", "provider_error"}
)
IMMEDIATE_RETRIES = TRANSIENT_ERRORS - {"rate_limit"}

def _safe_word_aim(words: dict) -> int:
    return words["target"]


def _passage_metrics(passages):
    counts = []
    if isinstance(passages, dict):
        passages = list(passages.values())
    for passage in passages if isinstance(passages, list) else ():
        if not isinstance(passage, dict):
            continue
        paragraphs = passage.get("paragraphs")
        if isinstance(paragraphs, dict):
            paragraphs = list(paragraphs.values())
        for paragraph in paragraphs if isinstance(paragraphs, list) else ():
            text = paragraph.get("text") if isinstance(paragraph, dict) else paragraph
            if isinstance(text, str):
                counts.append(word_count(text))
    return {"paragraph_words": counts, "passage_words": sum(counts) if counts else None}


def _retry_delay(exc: ProviderError, attempt: int, base: float = 15) -> float:
    """Seconds to wait before repeating a transient request.

    Honor both numeric and HTTP-date Retry-After within the overall module deadline.
    """
    hinted = reliability.retry_after(exc.metadata.get("retry_after"))
    return max(min(60.0, base * 2.0**attempt) + uniform(0.0, 1.0), hinted)


def _request_charge(call, reserved):
    """Unknown and interrupted requests consume their reservation, without fake telemetry."""
    actual = call.get("http_attempts")
    journaled = len(call.get("inference_attempts", ()))
    confirmed = actual if type(actual) is int and actual >= 0 else None
    if call.get("outcome") == "interrupted":
        return max(reserved, confirmed or 0, journaled)
    if confirmed is not None or journaled:
        return max(confirmed or 0, journaled, int(call.get("request_attempted") is True))
    if call.get("request_attempted") is False:
        return 0
    return reserved


def _operation_charge(call):
    # Preserve the existing logical budget exemption for rejected admissions.
    code = call.get("outcome")
    return int(
        code not in reliability.ROUTE_BLOCKED | {"promotion_quota_exhausted", "quota_exhausted"}
        and not (code == "rate_limit" and call.get("http_status", 429) == 429)
    )


def _record_payload_sizes(call, context, data, raw):
    call["truncated"] = call.get("finish_reason") == "length" or call.get("outcome") in {
        "truncated_json", "content_truncated", "reasoning_only_truncated", "truncated",
    }
    if "request_bytes" not in call:
        packet = {**{k: v for k, v in data.items() if not k.startswith("_")}, **_config(context)}
        call["request_bytes"] = len(json.dumps(
            packet, ensure_ascii=False, default=str,
        ).encode("utf-8", errors="replace"))
    if raw is not None and "output_bytes" not in call:
        call["output_bytes"] = len(json.dumps(
            raw, ensure_ascii=False, default=str,
        ).encode("utf-8", errors="replace"))


def _provider_failure(exc):
    stage = (
        "json_decoding" if exc.code in {"invalid_json", "duplicate_json_member", "truncated_json"}
        else "provider_transport"
    )
    return DraftFailure(Defect(stage, exc.code))


class ContentProvider(Protocol):
    def complete(self, schema, operation, data, system) -> tuple[dict, str, dict]: ...


def structured_schema(model):
    return _strict_schema(model.model_json_schema())


def _schema_refs(node) -> set[str]:
    found: set[str] = set()

    def walk(value):
        if isinstance(value, dict):
            for key, child in value.items():
                if key == "$ref" and isinstance(child, str):
                    found.add(child.rsplit("/", 1)[-1])
                else:
                    walk(child)
        elif isinstance(value, list):
            for item in value:
                walk(item)

    walk(node)
    return found


def _reachable_defs(definitions, names):
    pending = set(names)
    while pending:
        name = pending.pop()
        refs = _schema_refs(definitions.get(name)) - names
        names.update(refs)
        pending.update(refs)
    return names


def _prune_defs(schema):
    definitions = schema.pop("$defs", {})
    names = _reachable_defs(definitions, _schema_refs(schema))
    if names:
        schema["$defs"] = {name: value for name, value in definitions.items() if name in names}
    return schema


def _union_reachable_defs(schema) -> set[str]:
    """Names of `$defs` a top-level `anyOf` can select from, transitively."""

    union_defs: set[str] = set()

    def walk(value):
        if isinstance(value, dict):
            for key, child in value.items():
                if key in {"anyOf", "oneOf"} and isinstance(child, list):
                    for branch in child:
                        if isinstance(branch, dict):
                            union_defs.update(_schema_refs(branch))
                        walk(branch)
                else:
                    walk(child)
        elif isinstance(value, list):
            for item in value:
                walk(item)

    walk(schema)
    return _reachable_defs(schema.get("$defs", {}), union_defs)


def _paragraph_schema(props, definitions, passage, letters, *, word_pattern):
    bounds = passage["paragraphs"]
    high = bounds["max"]
    low = bounds.get("min", high)
    paragraph = deepcopy(definitions["DraftParagraph"])
    paragraph["properties"]["ref"] = {"type": "string", "enum": letters[:high]}
    props["paragraphs"].update(items=paragraph)
    if passage.get("word_budget"):
        # The blueprint owns a paragraph-count range, not only an upper bound.
        props["paragraphs"].update(minItems=low, maxItems=high)
        if word_pattern:
            low_words, high_words = passage["word_budget"]
            # Use one grammar constraint for prose. The draft model still checks its length.
            paragraph["properties"]["text"] = {
                "type": "string",
                "pattern": rf"^\S+( \S+){{{low_words - 1},{high_words - 1}}}$",
            }


def _slot_schema(
    schema,
    questions,
    *,
    review,
    passages=(),
    public_passages=(),
    approved_references=(),
    segment=None,
    word_pattern=True,
    flat_bank=False,
):
    """Require one object per allocated slot, including an independent UNSOLVED path."""
    schema = deepcopy(schema)

    definitions = schema["$defs"]
    if segment in ("passage", "length_repair"):
        passage = passages[0]
        slot = passage["slot"]
        item = definitions.pop("PassageOnly")
        props = item["properties"]
        props["slot"] = {"type": "string", "enum": [slot]}
        _paragraph_schema(
            props, definitions, passage, list(ascii_lowercase), word_pattern=word_pattern
        )
        schema["properties"]["passages"] = {
            "type": "object",
            "properties": {slot: item},
            "required": [slot],
            "additionalProperties": False,
        }
        return _prune_defs(schema)
    field = "units" if review else "questions"
    mapping = schema["properties"][field]["items"]["discriminator"]["mapping"]

    def branch(family, slot):
        item = deepcopy(definitions[mapping[family].split("/")[-1]])
        props = item["properties"]
        if review:
            del props["question"]
            item["required"].remove("question")
        else:
            props["slot"] = {"type": "string", "enum": [slot]}
        props["family"] = {"type": "string", "enum": [family]}
        return item

    # Matching options live on the public group. Group refs are local to a passage.
    group_options = {
        (p["slot"], group["ref"]): group["options"]
        for p in public_passages
        for group in p.get("groups", ())
    }
    fields = {}
    for q in questions:
        slot = q["slot"]
        item = branch(q["family"], slot)
        if review:
            options = q.get("options")
            if not options and q["family"] in MATCHING:
                options = group_options.get((q.get("passage"), q.get("group")))
            unsolved = branch("UNSOLVED", slot)
            if options and "answer" in item["properties"]:
                item["properties"]["answer"] = {
                    "type": "string",
                    "enum": [o["ref"] for o in options],
                }
            for schema_branch in (item, unsolved):
                if options:
                    schema_branch["required"].append("option_evaluations")
                    schema_branch["properties"]["option_evaluations"].update(
                        minItems=len(options), maxItems=len(options),
                    )
            if q.get("competency") == "R09":
                item["required"].append("synthesis")
                item["properties"]["synthesis"] = {"$ref": "#/$defs/SynthesisEvaluation"}
            item = {"anyOf": [item, unsolved]}
        fields[slot] = item
    schema["properties"][field] = {
        "type": "object",
        "properties": fields,
        "required": list(fields),
        "additionalProperties": False,
    }
    for ref in set(mapping.values()):
        del definitions[ref.split("/")[-1]]
    if passages:
        passage_fields = {}
        bank_only = segment == "questions"
        definitions["Normalization"]["properties"]["ignore_case"] = {
            "type": "boolean", "enum": [True],
        }
        definitions["Normalization"]["properties"]["surrounding_punctuation"] = {
            "type": "string",
            "enum": [""],
        }
        # A citation belongs to one paragraph. Ranges such as "a-d" cannot
        # be resolved, even when a main-idea question spans the whole text.
        longest = max(p["paragraphs"]["max"] for p in passages)
        letters = list("abcdefghijklmnopqrstuvwxyz"[:longest])
        definitions["Excerpt"]["properties"]["paragraph"] = {"type": "string", "enum": letters}
        searched = definitions["AbsenceEvidence"]["properties"]["searched"]
        searched["items"] = {"type": "string", "enum": letters}
        template = definitions.pop("GroupsOnly" if bank_only else "PassageDraft")
        for passage in passages:
            slot = passage["slot"]
            item = deepcopy(template)
            props = item["properties"]
            props["slot"] = {"type": "string", "enum": [slot]}
            count = passage["paragraphs"]["max"]
            if not bank_only:
                _paragraph_schema(
                    props, definitions, passage, letters, word_pattern=word_pattern
                )
            for q in passage["questions"]:
                question_props = fields[q["slot"]]["properties"]
                if "options" in question_props and "answer" in question_props:
                    question_props["answer"] = {"type": "string", "enum": list("abcd")}
                elif q["family"] == "MATCHING_INFORMATION":
                    question_props["answer"] = {
                        "type": "string",
                        "enum": letters[:count],
                    }
                if "max_words" in q:
                    question_props["answer"]["items"] = {
                        "type": "string",
                        "pattern": rf"^\s*\S+(\s+\S+){{0,{q['max_words'] - 1}}}\s*$",
                    }
                if "group" in question_props:
                    question_props["group"] = {"type": "string", "enum": [q["group"]]}
                if q["family"].endswith("_COMPLETION"):
                    label = r"[^|_]{1,120}[|]" if q["family"] == "TABLE_COMPLETION" else ""
                    if label:
                        label = r"([^|_]{1,60}[|]){1,3}"
                    question_props["prompt"] = {
                        "type": "string",
                        "pattern": "^" + label + r"[^|_]{0,400}___[^|_]{0,400}$",
                    }
                if q["family"] == "REFERENCE_IDENTIFICATION":
                    approved = [row for row in approved_references if row["slot"] == q["slot"]]
                    if approved:
                        question_props["candidate_id"] = {
                            "type": "string", "enum": [row["id"] for row in approved],
                        }
            groups = {}
            for spec in passage["groups"]:
                group = deepcopy(definitions["Group"])
                group_props = group["properties"]
                group_props["ref"] = {"type": "string", "enum": [spec["ref"]]}
                family = spec["family"]
                headers = 2 if family == "TABLE_COMPLETION" else 0
                group_props["headers"].update(
                    minItems=headers, maxItems=4 if headers else 0
                )
                options = group_props["options"]
                if family == "MATCHING_INFORMATION":
                    group_props["reuse"] = {"type": "boolean", "enum": [True]}
                    options.update(minItems=0, maxItems=count)
                elif family in MATCHING:
                    options.update(minItems=len(spec["questions"]) + 1)
                    group_props["reuse"] = {"type": "boolean", "enum": [False]}
                else:
                    options.update(minItems=0, maxItems=0)
                groups[spec["ref"]] = group
            if groups:
                props["groups"] = {
                    "type": "object",
                    "properties": groups,
                    "required": list(groups),
                    "additionalProperties": False,
                }
            else:
                props["groups"].update(minItems=0, maxItems=0)
            passage_fields[slot] = item
        if flat_bank:
            passage = passage_fields[passages[0]["slot"]]
            schema["properties"].pop("passages")
            schema["properties"]["groups"] = passage["properties"]["groups"]
            schema["required"] = list(schema["properties"])
        else:
            schema["properties"]["passages"] = {
                "type": "object",
                "properties": passage_fields,
                "required": list(passage_fields),
                "additionalProperties": False,
            }
    return _prune_defs(schema) if segment == "questions" else schema


_QUESTION_MODEL_FIELDS = {}
for _families, _model in (
    (("MULTIPLE_CHOICE",), drafts.DraftMultipleChoice),
    (("TRUE_FALSE_NOT_GIVEN",), drafts.DraftTFNG),
    (("MATCHING_HEADINGS",), drafts.DraftMatching),
    (("SENTENCE_COMPLETION", "SHORT_ANSWER"), drafts.DraftExtractive),
    (("REFERENCE_IDENTIFICATION",), drafts.DraftReference),
    (("YES_NO_NOT_GIVEN",), timed.WriterClaim),
    (("VOCABULARY_IN_CONTEXT",), timed.Vocabulary),
    (
        ("MATCHING_INFORMATION", "MATCHING_FEATURES", "MATCHING_SENTENCE_ENDINGS"),
        timed.Match,
    ),
    (
        ("NOTE_COMPLETION", "TABLE_COMPLETION", "SUMMARY_COMPLETION", "FLOWCHART_COMPLETION"),
        timed.Gap,
    ),
):
    _fields = set(_model.model_fields)
    for _family in _families:
        _QUESTION_MODEL_FIELDS[_family] = _fields
_KNOWN_QUESTION_FIELDS = set().union(*_QUESTION_MODEL_FIELDS.values())
_EVIDENCE_FIELDS = {"kind", "anchors", "sentence_ids", "searched", "support_absent",
                    "contradiction_absent", "nearby"}
_ANCHOR_FIELDS = {"paragraph", "text", "sentence_id", "context"}


def _drop_unknown(value, allowed, *, slot, records, location):
    if not isinstance(value, dict):
        return value
    dropped = sorted(set(value) - allowed)
    if not dropped:
        return value
    for key in dropped:
        if records is not None:
            records.append({"code": "question_extra_removed", "slot": slot,
                            "location": location, "field": key})
    return {key: item for key, item in value.items() if key in allowed}


def _clean_evidence(evidence, *, slot, records, location):
    if not isinstance(evidence, dict):
        return evidence
    result = _drop_unknown(
        evidence, _EVIDENCE_FIELDS, slot=slot, records=records, location=location,
    )
    for field in ("anchors", "nearby"):
        rows = result.get(field)
        if isinstance(rows, list):
            result = {**result, field: [
                _drop_unknown(row, _ANCHOR_FIELDS, slot=slot, records=records,
                              location=f"{location}.{field}")
                if isinstance(row, dict) else row
                for row in rows
            ]}
    return result


def _sanitize_question_item(item, family, slot, records):
    """Drop non-contract metadata while leaving semantic forbidden fields to validation."""
    if not isinstance(item, dict):
        return item
    allowed = _QUESTION_MODEL_FIELDS.get(family)
    if allowed is not None:
        result = dict(item)
        for key in sorted(set(result) - allowed):
            if key not in _KNOWN_QUESTION_FIELDS:
                result.pop(key)
                if records is not None:
                    records.append({"code": "question_extra_removed", "slot": slot,
                                    "location": "question", "field": key})
    else:
        result = dict(item)
    options = result.get("options")
    if isinstance(options, list):
        result["options"] = [
            _drop_unknown(option, {"ref", "text"}, slot=slot, records=records,
                          location="option")
            if isinstance(option, dict) else option
            for option in options
        ]
    if "evidence" in result:
        result["evidence"] = _clean_evidence(
            result.get("evidence"), slot=slot, records=records, location="evidence",
        )
    judgment = result.get("judgment")
    if isinstance(judgment, dict):
        judgment = _drop_unknown(
            judgment, {"answer", "evidence"}, slot=slot, records=records,
            location="judgment",
        )
        if "evidence" in judgment:
            judgment = {**judgment, "evidence": _clean_evidence(
                judgment.get("evidence"), slot=slot, records=records,
                location="judgment.evidence",
            )}
        result["judgment"] = judgment
    if isinstance(result.get("normalization"), dict):
        result["normalization"] = _drop_unknown(
            result["normalization"], {"ignore_case", "surrounding_punctuation"},
            slot=slot, records=records, location="normalization",
        )
    return result


def _unpack_slots(raw, field, slots, ref, *, records=None):
    if not isinstance(raw, dict) or not isinstance(raw.get(field), dict):
        return raw
    original_items = raw[field]
    items = {
        key: deepcopy(value) if isinstance(value, dict) else value
        for key, value in original_items.items()
    }
    expected = [entry["slot"] for entry in slots]
    expected_set = set(expected)
    families = {
        entry["slot"]: entry.get("family") for entry in slots if isinstance(entry, dict)
    }
    if set(items) != expected_set:
        missing = [slot for slot in expected if slot not in items]

        # Models sometimes nest one or more allocated slots inside another slot.
        # Lift them back to siblings before rejecting an otherwise complete map.
        def lift(node, owner):
            for child in list(node):
                nested = node[child]
                if child in missing and child not in items:
                    node.pop(child)
                    items[child] = nested
                    missing.remove(child)
                    if records is not None:
                        records.append({"code": "nested_slot_lifted",
                                        "field": field, "slot": child,
                                        "from": owner})
                    if isinstance(nested, dict):
                        lift(nested, child)
                elif isinstance(nested, dict) and child not in expected_set:
                    lift(nested, owner)

        for owner in list(items):
            value = items.get(owner)
            if isinstance(value, dict):
                lift(value, owner)
                if owner not in expected_set and not value:
                    items.pop(owner, None)
        unexpected = sorted(key for key in items if key not in expected_set)
        # Models often place module metadata such as rationale/groups beside the
        # slot map. Recover that shape instead of rejecting a complete response.
        for key in list(unexpected):
            value = items.get(key)
            if key not in items:
                continue
            if field == "questions" and key in {"rationale", "groups", "passages"}:
                if key == "rationale":
                    if isinstance(value, str) and value.strip() and not raw.get("rationale"):
                        raw = {**raw, "rationale": value}
                    elif not raw.get("rationale"):
                        raw = {**raw, "rationale": "Authoring notes omitted."}
                elif key == "groups":
                    if isinstance(value, dict):
                        groups = list(value.values())
                    elif isinstance(value, list):
                        groups = value
                    else:
                        groups = []
                    if not raw.get("groups"):
                        raw = {**raw, "groups": groups}
                elif key == "passages" and value is not None and not raw.get("passages"):
                    raw = {**raw, "passages": value}
                items.pop(key)
                unexpected.remove(key)
                if records is not None:
                    records.append({"code": "auxiliary_slot_metadata_removed",
                                    "field": field, "key": key})
        # Drop non-slot metadata keys rather than treating them as questions.
        for key in list(unexpected):
            items.pop(key, None)
            if records is not None:
                records.append({"code": "unexpected_slot_removed",
                                "field": field, "key": key})
        if missing:
            observed = {"expected_keys": expected, "missing_keys": missing,
                        "unexpected_keys": sorted(original_items.keys() - expected_set)}
            correction = f"Return exactly these {field} keys: {', '.join(expected) or '(none)'}."
            if field == "questions" and (nested := [
                {"slot": slot, "inside": owner}
                for owner, item in original_items.items() if isinstance(item, dict)
                for slot in missing if slot in item
            ]):
                observed["nested_keys"] = nested
                correction += " Put every question slot directly under questions as a sibling."
            raise DraftFailure(Defect(
                "draft_schema", "allocation", path=(field,),
                missing_ids=tuple(missing),
                expected_count=len(expected), actual_count=len(original_items),
                observed=observed, expected=correction,
            ))
    bound = []
    for slot in expected:
        item = items[slot]
        if not isinstance(item, dict):
            raise DraftFailure(Defect(
                "draft_schema", "invalid_reference", slot, path=(field, slot),
                observed=json_type(item),
                expected=f"Return an object for {slot!r}. If supplied, its {ref} must be {slot!r}.",
            ))
        if item.get(ref, slot) != slot:
            raise DraftFailure(Defect(
                "draft_schema", "invalid_reference", slot, path=(field, slot),
                observed={ref: item.get(ref)},
                expected=f"Return an object for {slot!r}. If supplied, its {ref} must be {slot!r}.",
            ))
        if field == "questions":
            family = families.get(slot) or item.get("family")
            item = _sanitize_question_item(item, family, slot, records)
        bound.append({**item, ref: slot})
    return {**raw, field: bound}

def _unpack_generation_slots(raw, slots, *, passage_only=False, records):
    fields = [("passages", slots)]
    if not passage_only:
        fields.insert(0, ("questions", [q for p in slots for q in p["questions"]]))
    for field, allocated in fields:
        unpacked = _unpack_slots(raw, field, allocated, "slot", records=records)
        if unpacked is not raw:
            records.append(f"unpack_{field}")
            raw = unpacked
    return raw


def _patch_schema(schema, scope):
    """Only request replacements. The source draft remains authoritative elsewhere."""
    props = schema["properties"]
    del props["rationale"]
    for field in ("questions", "passages"):
        block = props[field]
        selected = {k: v for k, v in block["properties"].items() if k in scope}
        if selected:
            block.update(properties=selected, required=list(selected))
        else:
            del props[field]
    schema["required"] = list(props)
    return schema


def _merge_patch(raw, previous, scope, *, records=None, plan=None, defects=()):
    """Apply a slot-keyed question patch to the frozen source."""
    if not isinstance(raw, dict) or set(raw) != {"questions"}:
        raise DraftFailure(Defect("refinement", "refinement_scope", path=("questions",)))
    changes = raw["questions"]
    if not isinstance(changes, dict):
        raise DraftFailure(Defect("refinement", "refinement_scope", path=("questions",)))
    scope = set(scope)
    ignored_keys = sorted(key for key in changes if key not in scope)
    if ignored_keys and records is not None:
        records.append({"code": "refinement_ignored_slots", "slots": ignored_keys})
    planned = {q["slot"]: q for passage in plan or () for q in passage["questions"]}
    merged = []
    for item in previous["questions"]:
        slot = item["slot"]
        if slot not in scope or slot not in changes:
            merged.append(item)
            continue
        proposed = changes[slot]
        if not isinstance(proposed, dict):
            if records is not None:
                records.append({"code": "refinement_ignored_non_object",
                                "slot": slot, "actual_type": json_type(proposed)})
            merged.append(item)
            continue
        safe = dict(proposed)
        expected_source = planned.get(slot, item)
        for field in ("slot", "family", "group"):
            expected = slot if field == "slot" else expected_source.get(field, item.get(field))
            actual = safe.get(field, item.get(field))
            if actual == expected:
                continue
            if records is not None:
                records.append({"code": "refinement_ignored_identity_field",
                                "slot": slot, "field": field,
                                "from": actual, "to": expected})
            if expected is None:
                safe.pop(field, None)
            else:
                safe[field] = expected
        merged.append({**item, **safe, "slot": slot})
    draft = {**previous, "questions": merged}
    return refinement.project_edit_scope(
        previous, draft, scope, defects, records=records,
    )


def _extract_choices(source, slot, sentences, limit):
    """Offer verbatim spans that don't appear in other learner-visible text."""
    visible = [
        text
        for q in source["questions"]
        if q["slot"] != slot
        for text in [q["prompt"], *(o["text"] for o in q.get("options", []))]
    ]
    visible.extend(
        text
        for passage in source["passages"]
        for group in passage["groups"]
        for text in [
            group["instructions"],
            *group["headers"],
            *(o["text"] for o in group["options"]),
        ]
    )
    excluded = "\n".join(visible).casefold()
    choices: dict[str, None] = {}
    for sentence in sentences:
        words = sentence.split()
        for i in range(len(words)):
            for size in range(1, min(limit, len(words) - i) + 1):
                value = " ".join(words[i : i + size]).strip('.,!?;:"“”()')
                if value and value in sentence and value.casefold() not in excluded:
                    choices[value] = None
    # Keep strict schemas bounded even on long advanced passages.
    # An incomplete enum can force the decoder to choose an unrelated answer.
    # Fall back to the bounded extract schema and validate passage membership.
    return list(choices) if len(choices) <= 400 else []


def _available_matches(questions, source, slots, scope):
    """Reserve non-reusable choices already assigned outside a scoped patch."""
    previous = {q["slot"]: q for q in source["questions"]}
    passages = {p["slot"]: p for p in source["passages"]}
    for spec in slots:
        if spec["slot"] in scope:
            continue
        for group in passages[spec["slot"]]["groups"]:
            members = [
                q["slot"]
                for q in spec["questions"]
                if q.get("group") == group["ref"] and q["family"] in MATCHING
            ]
            reserved = {
                previous[k]["answer"] for k in members if k not in scope and not group["reuse"]
            }
            refs = [o["ref"] for o in group["options"] if o["ref"] not in reserved]
            for key in members:
                if key in questions and refs:
                    questions[key]["properties"]["answer"] = {"type": "string", "enum": refs}


def _ground_retry(schema, data):
    """Constrain failed quotations to sentences from the unchanged public passage."""
    review = "public" in data
    source = data["public"] if review else data["previous_draft"]
    passages = {p["slot"]: p for p in source["passages"]}
    questions = (
        schema["properties"].get("units" if review else "questions", {}).get("properties", {})
    )
    if not review:
        _available_matches(questions, source, data["slots"], data["repair_scope"])
    for defect in data.get("defects", ()):
        if defect["code"] not in {
            "excerpt_not_found",
            "excerpt_ambiguous",
            "invalid_reference",
            "extract_not_in_passage",
            "cross_question_leakage",
            "answer_leakage",
            "extractive_key",
            "review_extract_evidence",
            "paragraph_evidence_mismatch",
            "synthesis_span",
        }:
            continue
        slot = defect["entity"]
        if slot not in questions:
            continue
        if review:
            question = next(q for q in source["questions"] if q["slot"] == slot)
            owner = question["passage"]
            branch = questions[slot]["anyOf"][0]
        else:
            owner = next(
                p["slot"] for p in data["slots"] if any(q["slot"] == slot for q in p["questions"])
            )
            if owner in data["repair_scope"]:
                continue
            branch = questions[slot]
        props = branch["properties"]
        if "evidence" not in props or props["family"]["enum"] == ["REFERENCE_IDENTIFICATION"]:
            continue
        paragraphs = passages[owner]["paragraphs"]
        choices = list(dict.fromkeys(
            row["text"] for row in data.get("sentence_index", ())
            for p in paragraphs
            if row["paragraph"] == p["ref"] and p["text"].count(row["text"]) == 1
        ))
        if not choices:
            continue
        evidence = deepcopy(schema["$defs"]["TextEvidence"])
        # Keep each quotation paired with its source paragraph during decoding.
        branches = []
        for paragraph in paragraphs:
            local = [s for s in choices if paragraph["text"].count(s) == 1]
            if local:
                branches.append(
                    {
                        "type": "object",
                        "additionalProperties": False,
                        "properties": {
                            "paragraph": {"type": "string", "enum": [paragraph["ref"]]},
                            "text": {"type": "string", "enum": local},
                        },
                    }
                )
        evidence["properties"]["anchors"]["items"] = {"anyOf": branches}
        name = "Evidence_" + owner.replace("-", "_")
        if defect["code"] == "synthesis_span":
            name += "_synthesis"
        schema["$defs"][name] = evidence
        props["evidence"] = {"$ref": f"#/$defs/{name}"}


def _review_scope(data):
    return {item["slot"]: item for item in data["public"]["questions"]}


def _normalize_review(raw, data, records):
    """Project the fixed slot-keyed wire object into the internal review model."""
    if not isinstance(raw, dict) or not isinstance(raw.get("units"), dict):
        return raw
    units = []
    expected = _review_scope(data)
    raw_units = raw["units"]
    for slot, item in raw_units.items():
        if slot not in expected:
            # Review metadata is sometimes nested beside the unit map. Move it
            # back to the top level instead of rejecting an otherwise complete review.
            if slot in {
                "quality", "findings", "review", "contract_id", "contract_version",
                "evidence_provenance",
            }:
                if raw.get(slot) is None:
                    raw = {**raw, slot: item}
                records.append({"code": "review_auxiliary_moved", "field": slot})
                continue
            raise DraftFailure(Defect(
                "draft_schema", "unexpected_review_unit", path=("units", "<unexpected>"),
                available_identifiers=tuple(expected),
            ))
        if not isinstance(item, dict):
            raise DraftFailure(Defect(
                "draft_schema", "invalid_review_unit_type", slot, path=("units", slot),
                expected_type="object", actual_type=json_type(item),
            ))
        if "question" in item and item["question"] != slot:
            raise DraftFailure(Defect(
                "draft_schema", "conflicting_review_identifier", slot,
                path=("units", slot, "question"),
            ))
        units.append({**item, "question": slot})
    records.append("unpack_review_slots")
    return {**raw, "units": units}


def _response_records(exc, raw, data, *, passage_response=False):
    """Attach the rejected record and its assigned reading operation to response defects."""
    plan = _review_scope(data) if "public" in data else {
        row["slot"]: row for slot in data.get("slots", ()) for row in slot["questions"]
    }
    defects = []
    for defect in exc.defects:
        if passage_response and defect.code == "schema_validation" and len(defect.path) <= 1:
            # Envelope errors have no passage record to repair. The journal holds the raw reply.
            defects.append(replace(defect, actual=None))
            continue
        original, entity = raw, defect.entity
        if defect.path and isinstance(raw, dict):
            field, *location = defect.path
            collection = raw.get(field)
            if isinstance(collection, list) and location and isinstance(location[0], int):
                if location[0] < len(collection):
                    original = collection[location[0]]
            elif isinstance(collection, dict) and location:
                original = collection.get(location[0], collection)
            elif field in raw:
                original = collection
        if isinstance(original, dict):
            ref = original.get("question", original.get("slot"))
            if isinstance(ref, str) and ref in plan:
                entity = ref
            elif isinstance(affected := original.get("affected"), list):
                entity = next((ref for ref in affected if isinstance(ref, str) and ref in plan),
                              entity)
        actual = defect.actual
        if defect.rejection_code in {None, "slot_plan"} and actual is None:
            actual = raw
            for part in defect.path:
                if isinstance(actual, dict):
                    actual = actual.get(part, "missing")
                elif isinstance(actual, list) and isinstance(part, int) and part < len(actual):
                    actual = actual[part]
                else:
                    actual = defect.observed
                    break
        defects.append(replace(
            defect, original=defect.original if defect.original is not None else original,
            actual=actual, entity=entity,
            competency=plan.get(entity, {}).get("competency") or defect.competency,
        ))
    return DraftFailure(*defects, complete=True)


def _author_feedback(defects, data):
    passages = data.get("frozen_passages", data.get("previous_passages", ()))
    slots = [q for p in data.get("slots", ()) for q in p["questions"]]
    records = feedback_records(defects, passages, slots)
    for record in records:
        if (record["rejection_code"] == "extra_forbidden"
                and record["path"][-2:] == ["REFERENCE_IDENTIFICATION", "evidence"]):
            record["required_correction"] = (
                "Remove the evidence field from this reference question. The backend derives "
                "reference evidence from the approved occurrence."
            )
        if data.get("sentence_index"):
            record["available_identifiers"] = [s["id"] for s in data["sentence_index"]]
            record["passage_context"]["full_passage_in_packet"] = True
        record["retained_records"] = [row["slot"] for row in slots
                                      if row["slot"] != record["entity"]]
        if repair := data.get("passage_repair"):
            targets = {row["ref"] for row in repair["paragraphs"]}
            record["retained_records"] = [
                p["ref"] for passage in passages for p in passage["paragraphs"]
                if p["ref"] not in targets
            ]
        elif data.get("retained_proposals") or data.get("compare_to"):
            retained = (*data.get("retained_proposals", ()), *data.get("compare_to", ()))
            record["retained_records"] = [row["id"] for row in retained]
    return records


def _review_feedback(defects, projection, *, index=None):
    records = feedback_records(
        defects, projection["passages"], projection["questions"], index=index,
    )
    for item in records:
        if item["category"] == FailureCategory.CONTRACT:
            item["immutable_fields"] = [
                "passage", "paragraph_ids", "sentence_ids", "questions", "options"
            ]
            item["recoverability"] = "retry_review"
            item["retained_records"] = [
                row["slot"] for row in projection["questions"] if row["slot"] != item["entity"]
            ]
    return records


def _validate_review_response(raw, data, records, *, audit=None):
    try:
        normalized = _normalize_review(raw, data, records)
    except DraftFailure as exc:
        raise _response_records(exc, raw, data) from None
    if isinstance(normalized, dict) and isinstance(normalized.get("findings"), list):
        aliases = {"critical": "blocking", "minor": "advisory"}
        findings = []
        for index, item in enumerate(normalized["findings"]):
            severity = item.get("severity") if isinstance(item, dict) else None
            if isinstance(severity, str) and severity in aliases:
                records.append({
                    "code": "review_severity_alias", "from": severity, "to": aliases[severity],
                })
                item = {**item, "severity": aliases[severity]}
            if isinstance(item, dict) and "distractor_check" in item:
                # This field belongs to per-option evaluations. Keep the finding itself.
                item = {key: value for key, value in item.items() if key != "distractor_check"}
                records.append({"code": "review_finding_extra_removed", "index": index,
                                "field": "distractor_check"})
            if (isinstance(item, dict) and item.get("severity") == "major"
                    and item.get("dimension") in ("cefr", "distractors")):
                # Calibration and distractor quality alone do not invalidate a key.
                item = {**item, "severity": "advisory"}
                records.append({"code": "review_quality_finding_advisory", "index": index,
                                "dimension": item["dimension"]})
            findings.append(item)
        normalized = {**normalized, "findings": findings}
    attempt_log.record("review", "normalized-response", data=normalized, section="Reviews")
    expected = _review_scope(data)
    try:
        draft = _validate_response(
            reviewed.Review, normalized, records=records, review_feedback=True,
        )
    except DraftFailure as exc:
        defects = []
        for defect in exc.defects:
            if len(defect.path) > 1 and defect.path[0] == "units" and isinstance(
                defect.path[1], int
            ):
                unit = normalized["units"][defect.path[1]]
                slot = unit.get("question") if isinstance(unit, dict) else None
                if isinstance(slot, str) and slot in expected:
                    defect = replace(defect, entity=slot)
            defects.append(defect)
        raise _response_records(DraftFailure(*defects), normalized, data) from None
    if audit is not None:
        audit["schema_valid"] = True
    flags = draft.quality.model_dump()
    findings = [finding.model_dump() for finding in draft.findings]
    for code in review_quality_issues(flags, findings):
        flag = code.removeprefix("review_quality_")
        flags[flag] = not flags[flag]
        records.append({"code": "review_quality_reconciled", "flag": flag,
                        "value": flags[flag], "validation_passed": True})
    draft = draft.model_copy(update={"quality": draft.quality.model_copy(update=flags)})
    seen = set()
    for index, unit in enumerate(draft.units):
        slot = unit.question
        path = ("units", index, "question")
        if slot not in expected:
            raise DraftFailure(Defect("draft_schema", "unexpected_review_unit", path=path))
        if slot in seen:
            raise DraftFailure(Defect(
                "draft_schema", "duplicate_review_identifier", slot, path=path,
            ))
        seen.add(slot)
        if unit.family not in {expected[slot]["family"], "UNSOLVED"}:
            raise DraftFailure(Defect(
                "draft_schema", "allocation", slot, path=("units", index, "family"),
            ))
    if missing := tuple(slot for slot in expected if slot not in seen):
        raise DraftFailure(Defect(
            "draft_schema", "review_coverage", path=("units",), missing_ids=missing,
            expected_count=len(expected), actual_count=len(seen),
        ))
    return draft


def _strict_schema(schema, *, keep_constraints=False, require_all=True):
    """Adapt Pydantic's discriminated unions to the strict transport subset.

    With ``keep_constraints`` the value keywords survive outside union members:
    Google's strict JSON-schema mode accepts and guides on ``minItems`` at the
    array level, which is what stops a model from padding a draft with half the
    allocated questions. Inside ``anyOf`` branches the same keywords poison
    branch selection — the guided decoder then pins every item to the first
    branch — so union-reachable definitions stay constraint-free. OpenAI-style
    strict modes reject the keywords outright, hence the default.
    """
    always = {"discriminator", "title", "default"}
    value_keywords = {
        "pattern",
        "minLength",
        "maxLength",
        "minimum",
        "maximum",
        "minItems",
        "maxItems",
    }
    union_defs = _union_reachable_defs(schema) if keep_constraints else set()

    def adapt(value, strip=False):
        if isinstance(value, list):
            return [adapt(item, strip) for item in value]
        if not isinstance(value, dict):
            return value
        omit = always if keep_constraints and not strip else always | value_keywords
        result = {
            ("anyOf" if key == "oneOf" else key): adapt(child, strip)
            for key, child in value.items()
            if key not in omit and key != "const"
        }
        branches = value.get("anyOf") or value.get("oneOf")
        if isinstance(branches, list):
            # Branch bodies must stay constraint-free for guided selection.
            result["anyOf"] = [adapt(branch, True) for branch in branches]
        # Property and definition names are data, even when named like schema keywords.
        if "properties" in value:
            result["properties"] = {
                field: adapt(child, strip) for field, child in value["properties"].items()
            }
            if require_all and value.get("type") == "object":
                result["required"] = list(result["properties"])
        if "$defs" in value:
            result["$defs"] = {
                name: adapt(child, strip or name in union_defs)
                for name, child in value["$defs"].items()
            }
        if "const" in value:
            result["enum"] = [value["const"]]
        return result

    return adapt(schema)


def _english_slot_guidance(questions):
    """Keep authoring instructions specific to the allocated tasks."""
    families = {q["family"] for q in questions}
    lines = []
    if any(q.get("competency") == "R05" for q in questions):
        lines.append(
            "R05 tests text organization. Ask where the writer introduces a problem, "
            "contrasts explanations or qualifies a claim. Locating a fact alone tests R02."
        )
    if "MATCHING_HEADINGS" in families:
        lines.append("Assign each section a different heading letter. Check for repeated keys.")
    if "MATCHING_SENTENCE_ENDINGS" in families:
        lines.append(
            "Read each stem together with its keyed ending. Check attribution, intended "
            "meaning and direct support for the keyed ending; do not reject solely for "
            "surface grammar or an awkward join."
        )
    if families & EXTRACTIVE:
        limits = ", ".join(f"{q['slot']}: {q['max_words']}" for q in questions if "max_words" in q)
        lines.append(
            "Reserve a separate fact for each extract. Copy each answer as a continuous phrase "
            "from one cited excerpt. In sentence completion, copy only the words needed in "
            "the gap. The completed sentence carries the approved meaning. Keep each extract "
            "out of all question and option text. Include additional variants only if each "
            "one independently answers the prompt, occurs verbatim and fits the word limit."
        )
        if limits:
            lines.append(f"Maximum words per answer variant by slot: {limits}.")
    return "".join("\n" + line for line in lines)


REFERENCE_INSTRUCTIONS = (
    "Copy the approved reference ID for this slot into candidate_id. Include the exact "
    "antecedent once in the four-option set. For each of the three other options, copy one "
    "contiguous, whole-word span from a single indexed sentence, preserving spelling, case, "
    "punctuation and word order. Check that the copied text appears exactly in that sentence "
    "and is a plausible antecedent ruled out by the context. Give options distinct refs a–d. "
    "Use only the reference fields in the schema. The backend derives the key, evidence, "
    "final prompt and highlighted occurrence."
)

def _segment_prompt(segment, data):
    plan = data["slots"][0]
    if segment == "questions":
        instructions = (
            "\nUse the supplied frozen passage as the sole source. Quote only from this "
            "passage. Follow question_blueprints. Preserve each approved concept, operation, "
            "difficulty and independently determined answer when supplied. For a deferred "
            "extract, narrow the question to one contiguous passage answer or choose a more "
            "suitable opportunity during discovery. Design each distractor for the concept "
            "and reading operation. "
            "Use realistic, difficulty-appropriate learner misunderstandings grounded in the "
            "passage where applicable. Keep every option relevant and clearly eliminable without "
            "creating another defensible answer. Give matching groups a cohesive shared bank "
            "with credible spare options and unique keys where options cannot be reused. For R09 "
            "make the cited paragraphs necessary. For R01 ask about the overall passage and cite "
            "its decisive support. Write every allocated question and a brief rationale. Groups "
            "need ref, instructions, headers, reuse and options. Always write reuse as "
            "a JSON boolean, including false when options cannot be reused. Use empty headers "
            "outside tables. Each choice question has four options with refs a–d. "
            "For true/false and writer-claim questions, put answer and evidence inside "
            "judgment. Write one standalone declarative proposition in subject–verb order. "
            "The interrogative “Does the passage claim that the library scheme was the only "
            "cause?” is invalid. The declarative “The passage claims that the library scheme "
            "was the only cause.” is valid. "
            "Use evidence.kind=text with anchors for TRUE, FALSE, YES and NO. "
            "For NOT_GIVEN use evidence.kind=not_given with searched (all paragraph refs, in any "
            "order), support_absent, contradiction_absent and nearby (an array of excerpts). "
            "Leave anchors out of NOT_GIVEN evidence. Give one short justification per "
            "question. Copy each exact "
            "evidence excerpt from its single cited paragraph. Use separate facts, and keep "
            "extractive answers out of all prompts and options. For gaps set "
            "surrounding_punctuation to the empty string."
        )
        families = {q["family"] for q in plan["questions"]}
        if "SHORT_ANSWER" in families:
            instructions += (
                "\nFor SHORT_ANSWER ask one question. When the stem asks ‘how many’, the exact "
                "count from the passage must work as a complete answer by itself. To elicit a "
                "longer extract describing a proposal or change, ask for that whole description "
                "in one prompt. Avoid asking separately for a count and a time in the same item."
            )
        if "REFERENCE_IDENTIFICATION" in families:
            instructions += "\n" + REFERENCE_INSTRUCTIONS
        instructions += (
            "\nThe supplied sentence_index lists stable sentence IDs for the passage. "
            "Prefer sentence_ids for ordinary supporting evidence; the backend resolves "
            "them to exact passage text. Use exact anchors only when a span itself matters."
        )
        return instructions
    words = plan["words"]
    if segment == "length_repair":
        repair = data["passage_repair"]
        if repair.get("mode") == "opportunity":
            return (
                "\nRevise only the listed paragraphs to add the missing reading opportunities. "
                "Use the complete source passage and opportunity blueprint. Preserve facts, "
                "voice, genre, level and transitions to untouched paragraphs. Keep the existing "
                f"opportunities and the assembled passage within {words['min']}–{words['max']} "
                "words. Use the existing paragraph lengths as targets. Return only complete "
                "paragraph replacements with their original refs. Do not write questions."
            )
        action = "Expand" if repair["target_words"] > repair["original_words"] else "Compress"
        distance = "shortfall" if action == "Expand" else "excess"
        return (
            f"\n{action} only the listed paragraph refs in the supplied {plan['genre']}. "
            f"The passage has {repair['original_words']} words. Aim for "
            f"{repair['target_words']} after assembly ({words['min']}–{words['max']} required). "
            f"The exact {distance} is {repair['minimum_change']} words. "
            f"{action} by at least that amount to enter the range, "
            f"and aim for a net change of {abs(repair['target_change'])} words. "
            "For each listed ref, write a complete paragraph of about target_words prose "
            "words. Count each replacement before returning. All unlisted paragraphs stay "
            "in place and their total is included in unchanged_words. Use the prior attempt's "
            "measured result if supplied. Follow each paragraph's development objective. "
            "Preserve the argument, meaning, structure, important evidence, voice and transitions. "
            "Keep existing sentences where possible and make the change naturally in place. "
            "Maintain the assigned level and required competency coverage. "
            f"{plan['complexity']} "
            "For compression, combine redundant explanations and preserve details needed "
            "for the reading operations in assessment_contract. Develop existing ideas "
            "with concrete context, examples or consequences. Avoid filler and invented claims. "
            "Return only replacements, each with ref and complete replacement text."
        )
    bounds = plan["paragraphs"]
    count = (bounds["min"] + bounds["max"]) // 2
    advisory = data.get("passage_plan") or _development_plan(plan, count)
    return (
        f"\nWrite an English {plan['genre']} about {plan['topic']}. "
        f"The reading purpose is {plan['purpose']}. {plan['complexity']} "
        f"Write {words['min']}–{words['max']} prose words excluding the title. "
        f"Aim for {advisory['target_words']} words. Use the per-paragraph advisory_words "
        "budgets in passage_plan, adapting the objectives to your situation. Before returning, "
        "estimate each paragraph's count and sum the prose words. Develop the text further "
        "if the total is below the minimum, or tighten it if it exceeds the maximum. "
        f"The allowed paragraph count is {plan['paragraphs']['min']}–{plan['paragraphs']['max']}. "
        "Develop complete prose, including explanations, examples, qualifications or consequences "
        "that advance the passage. Avoid summaries, outlines, lists, filler, invented statistics "
        "and citations. Use a fresh title. Return only passages with slot, title and paragraphs. "
        "Each paragraph has consecutive ref and text. Develop distinct concepts across the "
        "passage. Include accessible concrete details and material for more demanding reading. "
        "Where synthesis is required, distribute complementary evidence across paragraphs. "
        "Make author and attributed viewpoints distinguishable. Use the content plan's "
        "competency guidance where it naturally develops the subject. Give each concept a "
        "purpose in the passage. Avoid manufacturing sentences "
        "for assessment or forcing every competency or family into the text. "
        "When a revised plan identifies gaps, write fresh prose that develops the target "
        "range of competencies, concepts and difficulty bands suggested by the allocation gaps. "
        "Retain previously approved reading opportunities where their evidence still fits "
        "the new passage. Treat unavailable families as diagnostics. "
        "Do not write questions or keys."
    )


def _development_plan(plan, count):
    genre = plan["genre"].lower()
    if any(term in genre for term in ("narrative", "story", "memoir", "account")):
        opening, middle, closing = (
            "Establish the setting, viewpoint and stakes",
            (
                "Show the initial situation through a concrete detail",
                "Develop an event and its cause",
                "Show a character's choice through action",
                "Develop the consequences of that choice",
                "Complicate the situation with a new constraint",
                "Connect the turning point to earlier clues",
            ),
            "Resolve the sequence and show what changed",
        )
    elif any(term in genre for term in ("argument", "opinion", "editorial", "essay")):
        opening, middle, closing = (
            "Frame the question and establish the writer's position",
            (
                "Explain the background and competing interests",
                "Develop the first reason and its basis",
                "Show how a concrete example supports the reason",
                "Develop an alternative view fairly",
                "Qualify the claim in light of a limitation",
                "Compare the implications of the two views",
            ),
            "Draw a qualified conclusion from the preceding reasons",
        )
    else:
        opening, middle, closing = (
            "Introduce the subject through a specific situation",
            (
                "Explain the relevant background",
                "Explain how the central process works",
                "Make that explanation concrete with an example",
                "Compare another case or perspective",
                "Explain a constraint, exception or complication",
                "Connect earlier details to an implication",
            ),
            "Explain the wider significance using the details already developed",
        )
    objectives = [opening, *middle[: count - 2], closing]
    for _ in range(count - len(objectives)):
        objectives.insert(-1, "Develop a distinct, relevant implication or contrasting example")
    target = plan["words"]["target"]
    base, remainder = divmod(target, count)
    return {
        "target_words": target,
        "paragraphs": [
            {
                "ref": ref,
                "objective": objective,
                "advisory_words": base + (i < remainder),
            }
            for i, (ref, objective) in enumerate(zip(ascii_lowercase, objectives))
        ],
    }


def _competency_content_plan(contract, feedback):
    guidance = {
        **preflight.OPPORTUNITIES,
        "R06": "Natural links between referring expressions and clear antecedents in context.",
    }
    plan = {
        "minimum_distinct_competencies": contract["minimum_distinct_competencies"],
        "content_options": {c: guidance[c] for c in contract["competencies"]},
        "direction": "Develop the topics and relationships that serve the genre and argument. "
                     "Use the alternatives flexibly and leave room for distinct reading demands.",
    }
    if feedback:
        plan["target_competencies"] = feedback["target_competencies"]
        plan["revision"] = feedback
    return plan


def _repair_plan(plan, passage, counts):
    paragraphs = passage["paragraphs"]
    rows = _development_plan(plan, len(paragraphs))
    words = plan["words"]
    current = counts["passage_words"]
    shortfall = max(0, words["min"] - current)
    excess = max(0, current - words["max"])
    minimum_change = shortfall + excess
    target = rows["target_words"]
    if 0 < minimum_change <= 20:
        # A near miss only needs a small edit and a modest buffer.
        target = min(target, words["min"] + 10) if shortfall else max(target, words["max"] - 10)
    expand = current < target
    remaining = abs(target - current)
    eligible = []
    for row, paragraph, actual in zip(
        rows["paragraphs"], paragraphs, counts["paragraph_words"], strict=True
    ):
        difference = row["advisory_words"] - actual
        capacity = max(0, difference if expand else -difference)
        if capacity:
            eligible.append((capacity, row | {"ref": paragraph["ref"]}, actual))
    eligible.sort(key=lambda entry: -entry[0])
    if 0 < minimum_change <= 20 and (expand or eligible[0][2] >= 2 * remaining):
        eligible = eligible[:1]
    capacity_left = sum(capacity for capacity, _, _ in eligible)
    selected = []
    for capacity, row, actual in eligible:
        amount = round(remaining * capacity / capacity_left)
        capacity_left -= capacity
        if not amount:
            continue
        change = amount if expand else -amount
        selected.append(
            {
                "ref": row["ref"], "objective": row["objective"],
                "original_words": actual, "change": change, "target_words": actual + change,
            }
        )
        remaining -= amount
    return {
        "original_words": current,
        "target_words": target,
        "target_change": target - current,
        "minimum_change": minimum_change,
        "unchanged_words": current - sum(row["original_words"] for row in selected),
        "paragraphs": sorted(selected, key=lambda row: row["ref"]),
    }


def _apply_passage_repair(passage, patch, data):
    expected = {row["ref"] for row in data["passage_repair"]["paragraphs"]}
    replacements = {p.ref: p for p in patch.replacements}
    if expected != replacements.keys() or len(replacements) != len(patch.replacements):
        raise DraftFailure(
            Defect(
                "draft_schema",
                "schema_validation",
                path=("replacements",),
                observed="repair_scope",
            )
        )
    original = passage.passages[0]
    repaired = scoped.PassageResponse(
        passages=[
            scoped.PassageOnly(
                slot=original.slot,
                title=original.title,
                paragraphs=[replacements.get(p.ref, p) for p in original.paragraphs],
            )
        ]
    )
    _check_segment_slots(repaired, data)
    return repaired


def _check_segment_slots(output, data):
    """Apply the keyed shape to JSON arrays as well as schema-guided objects."""
    plan = data["slots"][0]
    passage = output.passages[0]
    path: tuple[str | int, ...] = ("passages", 0, "slot")
    if passage.slot == plan["slot"]:
        if data["segment"] == "questions":
            groups = {g.ref for g in passage.groups}
            questions = {q.slot: q.family for q in output.questions}
            if groups != {g["ref"] for g in plan["groups"]} or len(groups) != len(passage.groups):
                path = ("passages", 0, "groups")
            elif questions != {q["slot"]: q["family"] for q in plan["questions"]} or len(
                questions
            ) != len(output.questions):
                path = ("questions",)
            else:
                return
        else:
            refs = [p.ref for p in passage.paragraphs]
            bounds = plan["paragraphs"]
            low = bounds.get("min", bounds["max"])
            high = bounds["max"]
            allowed = set(ascii_lowercase[:high])
            # Paragraph refs must be contiguous (a, b, c, ...) with no gaps,
            # and the count must fall within the blueprint range.
            if (
                low <= len(refs) <= high
                and set(refs) <= allowed
                and refs == list(ascii_lowercase[: len(refs)])
                and all(p.text.strip() for p in passage.paragraphs)
            ):
                return
            path = ("passages", 0, "paragraphs")
    field = path[-1]
    if field == "slot":
        expected = f"Use the exact passage slot {plan['slot']}."
    elif field == "groups":
        expected = f"Return exactly the allocated groups: {[g['ref'] for g in plan['groups']]}."
    elif field == "questions":
        allocated = [(q["slot"], q["family"]) for q in plan["questions"]]
        expected = f"Return exactly the allocated slot and family pairs: {allocated}."
    else:
        expected = (f"Use {low}–{high} nonblank paragraphs with contiguous lowercase references "
                    "starting at a.")
    raise DraftFailure(Defect(
        "draft_schema", "schema_validation", path=path, observed="slot_plan",
        rejection_code="slot_plan", expected=expected,
    ))



def _passage_verdicts(
    slots,
    *,
    outcome,
    defects=(),
    result=None,
    draft=None,
    warnings=(),
    stages=None,
):
    """Build an acceptance or rejection verdict for each passage slot.

    Defects are attributed to a passage when their entity names that passage, its
    canonical id, one of its question slots, or one of its canonical question ids.
    Module-wide defects are attached to every passage so no verdict is unexplained.
    """
    slots = list(slots or ())
    if not slots:
        return []
    ref_to_passage = {}
    for slot in slots:
        ref = slot["slot"]
        ref_to_passage[ref] = ref
        for question in slot.get("questions", ()):
            ref_to_passage[question["slot"]] = ref
    passage_ids = {}
    canonical_to_slot = {}
    if result is not None:
        for ref, row in getattr(result, "passages", {}).items():
            public = getattr(row, "public", None) or {}
            if isinstance(public, dict) and public.get("id"):
                passage_ids[ref] = public["id"]
                canonical_to_slot[public["id"]] = ref
        for ref, row in getattr(result, "questions", {}).items():
            public = getattr(row, "public", None) or {}
            if isinstance(public, dict) and public.get("id"):
                canonical_to_slot[public["id"]] = ref_to_passage.get(ref, ref)
    ref_to_passage.update(canonical_to_slot)
    candidate_passages = {}
    if result is not None:
        for index, passage in enumerate(getattr(result.candidate.public, "passages", ())):
            if index < len(slots):
                candidate_passages[slots[index]["slot"]] = (
                    passage.model_dump() if hasattr(passage, "model_dump") else passage
                )
    draft_passages = {}
    for passage in getattr(draft, "passages", ()) if draft is not None else ():
        if hasattr(passage, "model_dump"):
            data = passage.model_dump()
        elif isinstance(passage, dict):
            data = passage
        else:
            continue
        if data.get("slot"):
            draft_passages[data["slot"]] = data
    records = [
        defect.record() if hasattr(defect, "record") else dict(defect) for defect in (defects or ())
    ]
    verdicts = []
    for slot in slots:
        slot_name = slot["slot"]
        public = candidate_passages.get(slot_name) or {}
        raw_draft = draft_passages.get(slot_name) or {}
        words = public.get("word_count")
        paragraphs = public.get("paragraphs")
        if not paragraphs:
            paragraphs = raw_draft.get("paragraphs") or []
        if words is None and paragraphs:
            texts = [
                paragraph.get("text") if isinstance(paragraph, dict) else paragraph
                for paragraph in paragraphs
            ]
            words = sum(word_count(text) for text in texts if isinstance(text, str))
        reasons = []
        for record in records:
            entity = record.get("entity")
            target = ref_to_passage.get(entity) if entity else None
            if target == slot_name or entity in {slot_name, passage_ids.get(slot_name)}:
                reasons.append({**record, "scope": "passage"})
            elif target is None and entity not in ref_to_passage:
                reasons.append({**record, "scope": "module"})
        status = (
            "review_pending"
            if outcome == "review_pending"
            else "accepted"
            if outcome == "accepted" or not reasons
            else "rejected"
        )
        verdicts.append(
            {
                "passage_slot": slot_name,
                "passage_id": passage_ids.get(slot_name) or public.get("id"),
                "title": public.get("title") or raw_draft.get("title"),
                "outcome": status,
                "module_outcome": outcome,
                "reasons": reasons,
                "warnings": list(warnings or ()),
                "band": slot.get("band"),
                "genre": slot.get("genre"),
                "topic": slot.get("topic"),
                "word_count": words,
                "word_range": slot.get("words"),
                "paragraph_count": len(paragraphs),
                "question_slots": [q["slot"] for q in slot.get("questions", ())],
                "question_count": len(slot.get("questions") or ()),
                "stages": dict(stages or ()),
            }
        )
    return verdicts


def _emit_passage_verdicts(verdicts):
    for verdict in verdicts:
        payload = {"title": verdict["title"]} if verdict.get("title") else None
        fields = {key: value for key, value in verdict.items() if key != "title"}
        llm_log.event(
            "passage_verdict",
            payload=payload,
            failed=verdict["outcome"] != "accepted",
            **fields,
        )


def _repair_passage(ask, room, record_failure, details, settings, plan, passage):
    words = plan["words"]

    def deficit(count):
        return max(words["min"] - count, count - words["max"], 0)

    best_passage = passage
    best_counts = None
    last_attempt = None
    stalls = 0
    repair_error = None
    for repair in range(settings.reading_length_repairs + 1):
        try:
            if repair_error is not None:
                raise repair_error
            _check_segment_slots(passage, {**details, "segment": "passage"})
        except DraftFailure as exc:
            error = exc
        else:
            frozen = passage.model_dump()["passages"]
            counts = _passage_metrics(frozen)
            current = counts["passage_words"]
            gap = deficit(current)
            valid = passage_length_ok(current, words["min"], words["max"])
            llm_log.event(
                "passage_draft_verdict", failed=not valid, passage_slot=plan["slot"],
                outcome="accepted" if valid else "rejected", stage="passage_length_check",
                reason=None if valid else "passage_length", passage_words=current,
                word_range={"min": words["min"], "max": words["max"]},
            )
            attempt_log.record(
                "passage", "passage-validation", status="passed" if valid else "failed",
                data={**counts, "paragraph_count": len(frozen[0]["paragraphs"]),
                      "requirements": {"words": words, "paragraphs": plan["paragraphs"]}},
                section="Passage generation",
            )
            if valid:
                return passage
            progress = best_counts is None or gap < deficit(best_counts["passage_words"])
            if progress:
                best_passage, best_counts = passage, counts
                stalls = 0
            else:
                stalls += 1
            if repair:
                last_attempt = {
                    **counts, "distance_to_range": gap, "improved": progress,
                }
            error = DraftFailure(Defect(
                "passage_length_check",
                "passage_length" if progress else "passage_repair_no_progress",
                plan["slot"], path=("passages", 0, "paragraphs"),
                expected=f"{words['min']}–{words['max']} prose words; aim for {words['target']}",
                observed=last_attempt or str(current),
            ))
        if (
            best_counts is None or repair == settings.reading_length_repairs
            or not room(GENERATION_OPERATIONS)
        ):
            raise error
        record_failure(error, terminal=False)
        frozen = best_passage.model_dump()["passages"]
        audit = _repair_plan(plan, frozen[0], best_counts)
        if last_attempt is not None:
            audit["last_attempt"] = last_attempt
        try:
            passage = ask(
                scoped.ParagraphRepair, "generate",
                {**details, "segment": "length_repair",
                 "_http_reserve": GENERATION_OPERATIONS - 1, "previous_passages": frozen,
                 "passage_repair": audit,
                 "defects": [defect.record() for defect in error.defects]},
            )
            repair_error = None
        except DraftFailure as exc:
            if (
                str(exc) not in {"schema_validation"} | reliability.OPERATION_RETRIES
                or repair + 1 == settings.reading_length_repairs
            ):
                raise
            repair_error = exc
            last_attempt = {"failure": str(exc)}
    raise AssertionError("Passage repair exhausted without a verdict")


def _prepare_passage(
    request, data, index, blueprint, metadata, remaining, room, check, *, retained=(),
    budget_status=None, adjudicator=None, bank_reserve=0, passage_repairs_left=0,
):
    # Indexed sentences carry the whole frozen passage exactly once on the wire.
    source = {
        "passage_version": index.version, "title": index.title,
        "sentence_index_version": data["sentence_index_version"],
        "sentence_index": [
            {"id": row.id, "paragraph": row.paragraph, "text": row.text}
            for row in index.sentences.values()
        ],
    }
    contract = data["assessment_contract"]
    planning_available = remaining[preflight.PLANNING]
    suitability_data = {
        **source, "assessment_contract": contract, "_frozen_passages": data["frozen_passages"],
    }
    suitability = {}
    targets = set(contract["competencies"])
    feedback = []
    transport_retries = 0
    retry_kind = None
    disposition = None
    reserve = DISCOVERY_RESERVE
    for attempt_number in range(1, remaining[preflight.SUITABILITY] + 1):
        # Advisory retry yields to a full discover/review recovery cycle.
        reserve = DISCOVERY_RESERVE + (2 if attempt_number > 1 else 0)
        if not targets or not room(reserve + 1):
            break
        check()
        packet = {**suitability_data, "target_competencies": sorted(targets)}
        if attempt_number > 1:
            packet.update(
                defects=feedback,
                retained_records=[row.model_dump() for row in suitability.values()],
                _retry_kind=retry_kind,
            )
            attempt_log.record(
                preflight.SUITABILITY,
                "suitability-retry-requested" if retry_kind == "transport_retries"
                else "suitability-repair-requested",
                data=packet, section=attempt_log.section_for(preflight.SUITABILITY),
            )
        try:
            response = request(
                preflight.SuitabilityResponse, preflight.SUITABILITY, packet, 1,
                reserve,
            )
            valid, defects, corrections = preflight.suitability_records(
                response, index, contract, targets,
            )
        except DraftFailure as exc:
            code = str(exc)
            if code == "module_deadline":
                raise
            if code in IMMEDIATE_RETRIES and transport_retries < data.get("_transport_retries", 0):
                transport_retries += 1
                retry_kind = "transport_retries"
            elif code in PERMANENT_ERRORS | reliability.ROUTE_BLOCKED | TRANSIENT_ERRORS:
                disposition = f"provider_unavailable:{code}"
            else:
                retry_kind = (
                    "provider_response_retries" if exc.defects[0].stage == "json_decoding"
                    else "suitability_schema_corrections"
                )
            valid, defects, corrections = {}, exc.defects, []
        else:
            retry_kind = "suitability_schema_corrections"
        suitability.update(valid)
        targets.difference_update(valid)
        feedback = []
        for defect in defects:
            observed = defect.observed if isinstance(defect.observed, dict) else {}
            feedback.append({
                **defect.record(), "competency": defect.entity,
                "original": observed.get("rejected", defect.original),
                "actual": observed.get(
                    "actual", defect.actual if defect.rejection_code else defect.observed,
                ),
                "passage_context": {"sentences": observed.get("evidence", ()),
                                    "full_passage_in_packet": True},
                "available_identifiers": list(index.sentences),
                "retained_competencies": sorted(suitability),
            })
        attempt_log.record(preflight.SUITABILITY, "suitability-record-validation", data={
            "attempt": attempt_number, "passage_version": index.version, "valid": valid,
            "defects": feedback, "automatic_corrections": corrections,
            "retained": sorted(suitability), "unknown": sorted(targets),
        }, section=attempt_log.section_for(preflight.SUITABILITY))
        if disposition:
            break
    findings = preflight.suitability_findings(index, contract, suitability)
    attempt_log.record(preflight.SUITABILITY, "suitability-disposition", data={
        "passage_version": index.version, "findings": findings,
        "retained": sorted(suitability), "unknown": sorted(targets),
        "reason": disposition or ("complete" if not targets else "attempts_exhausted"
                                 if not remaining[preflight.SUITABILITY] else "downstream_reserve"),
        "discovery": "guided" if suitability else "independent",
        "remaining_stage_attempts": dict(remaining),
        "reserved_downstream_calls": reserve,
        **(budget_status() if budget_status else {}),
    }, section=attempt_log.section_for(preflight.SUITABILITY))
    spec = blueprint.specs[0]
    queued = {item.id: item for item in retained}
    approved, rejected, seen = (), {}, dict(queued)
    replacement_of = {}
    # Reserve two calls after qualification for authoring and final blind review.
    initial_downstream = downstream = 2
    hints, passage_issue = {}, None
    discovery_data = {
        **source, "blueprint": blueprint.model_dump(), "assessment_contract": contract,
        "competency_suitability": findings, "_frozen_passages": data["frozen_passages"],
    }

    def recovery_budget(reserve):
        return {
            "remaining_stage_attempts": dict(remaining),
            "reserved_downstream_calls": reserve,
            **(budget_status() if budget_status else
               {"can_request_with_reserve": room(1 + reserve)}),
        }

    def audit(kind, **data):
        if kind.startswith(("recovery-", "opportunity-", "supplemental-")):
            data.setdefault("budget", recovery_budget(downstream))
        attempt_log.record("questions", kind, data={"passage_version": index.version, **data},
                           section="Question generation")

    def records(defects):
        return [
            {
                "code": defect.code, "stage": defect.stage,
                "entity": defect.entity, "opportunity_id": defect.entity,
                "invalid_field": list(defect.path[2:]), "path": list(defect.path),
                "competency": defect.observed["rejected"].get("competency")
                if isinstance(defect.observed["rejected"], dict) else None,
                "original": defect.observed["rejected"],
                "available_identifiers": list(index.sentences),
                "passage_context": {"sentences": defect.observed["evidence"],
                                    "full_passage_in_packet": True},
                "actual": defect.observed["actual"],
                "expected": defect.expected,
                "required_correction": defect.expected,
                "reason": defect.observed["reason"],
                "evidence": defect.observed["evidence"],
                "review_findings": defect.observed["review_findings"],
            }
            for group in defects.values() for defect in group
        ]

    def recoverable(exc):
        return all(defect.classified().category in {
            FailureCategory.CONTRACT, FailureCategory.EXECUTION, FailureCategory.BUDGET,
        } for defect in exc.defects) and str(exc) != "module_deadline"

    def discover(kind, limit, *, keep=(), targets=(), allocation_feedback=None):
        data = {**discovery_data, "candidate_limit": limit}
        if keep:
            data["retained_proposals"] = preflight.blind_opportunities(
                {item.id: item for item in keep}, index,
            )
        if targets:
            data["revision_targets"] = targets
        if allocation_feedback is not None:
            data["allocation_feedback"] = allocation_feedback
        if kind != "initial":
            data["_retry_kind"] = ("opportunity_schema_corrections"
                                   if kind == "malformed-opportunities"
                                   else "opportunity_semantic_revisions")
            data["reserved_opportunities"] = sorted(set(seen) | rejected.keys())
            if allocation_feedback is None:
                data["approved_opportunities"] = preflight.blind_opportunities(
                    {item.proposal.id: item.proposal for item in approved}, index,
                )
            audit("opportunity-revision-requested" if targets else "supplemental-discovery",
                  operation=kind, instructions=data, budget=recovery_budget(downstream + 1))

        def fit_to_limit(response, _):
            fitted = preflight.verify_discovery(response, index, limit)
            if fitted is not response:
                returned = [preflight._raw(row) for row in response.opportunities]
                kept = [preflight._raw(row) for row in fitted.opportunities]
                audit("opportunities-trimmed", operation=kind, candidate_limit=limit,
                      returned=len(returned),
                      dropped=[row for row in returned if row not in kept])
            return fitted

        try:
            response = request(preflight.FeasibilityResponse, preflight.PLANNING, data,
                               remaining[preflight.PLANNING], downstream + 1,
                               validate=fit_to_limit)
            candidates, defects = preflight.qualified_proposals(
                response, index, spec, limit=limit, retained=keep,
                require_judgment_proposition=True,
                existing=tuple(value for key, value in seen.items()
                               if key not in {item.id for item in keep}),
            )
        except DraftFailure as exc:
            if kind == "initial" or not recoverable(exc):
                raise
            audit("recovery-exhausted", operation=kind, reason=str(exc))
            return {}, {}
        originals = [preflight._raw(row) for row in response.opportunities]
        audit("opportunities-discovered", operation=kind, opportunities=originals,
              valid=list(candidates.values()), rejected=records(defects),
              retained_proposals=[item.id for item in keep])
        seen.update(candidates)
        for id_, errors in defects.items():
            raw = errors[0].observed["rejected"]
            try:
                seen.setdefault(id_, preflight.Opportunity.model_validate(
                    preflight.without_derived_context(raw),
                ))
            except ValidationError:
                seen.setdefault(id_, id_)
        rejected.update(defects)
        if targets:
            replacement_of.update((row["replacement_id"], row["opportunity_id"])
                                  for row in targets if row["replacement_id"] in candidates)
            audit("opportunities-revised", operation=kind, originals=targets,
                  revised=list(candidates.values()),
                  discarded_replacements=sorted(
                      {row["replacement_id"] for row in targets} - candidates.keys()
                  ))
        return candidates, defects

    def qualify(proposals, *, revised=False):
        nonlocal approved, passage_issue
        if not proposals:
            return {}
        prior_ids = {item.proposal.id for item in approved}
        known = prior_ids | proposals.keys()
        pending = proposals
        rows, links = {}, {}
        malformed = {}
        metadata_corrections = []
        while pending or metadata_corrections:
            compare_to = {item.proposal.id: item.proposal for item in approved} | {
                id_: proposals[id_] for id_ in rows if id_ not in pending
            }
            packet = {
                **source, "assessment_contract": contract,
                "opportunities": preflight.blind_opportunities(pending, index),
                "compare_to": preflight.blind_opportunities(compare_to, index),
            }
            if revised:
                packet["_retry_kind"] = "opportunity_semantic_revisions"
            if metadata_corrections:
                packet["review_metadata_corrections"] = metadata_corrections
            if malformed or metadata_corrections:
                # Only the reviewer's own rejected verdict is included. Author keys stay private.
                packet["verdict_corrections"] = [
                    {**record, "original": record["review_findings"],
                     "retained_records": sorted(prior_ids | rows.keys())}
                    for record in records(malformed)
                ]
                packet["_retry_kind"] = "opportunity_review_schema_corrections"
                audit("opportunity-review-repair-requested", instructions=packet,
                      defects=records(malformed))
            try:
                response = request(preflight.OpportunityReviewResponse, preflight.REVIEW, packet,
                                   remaining[preflight.REVIEW], downstream,
                                   validate=lambda response, _: preflight.verify_passage(
                                       response, index, preflight.REVIEW,
                                   ))
            except DraftFailure as exc:
                if not recoverable(exc):
                    raise
                audit("recovery-exhausted", operation="opportunity-review", reason=str(exc),
                      pending=sorted(pending))
                if not rows and not approved and any(
                    defect.classified().category != FailureCategory.CONTRACT
                    and defect.code != "passage_version_mismatch" for defect in exc.defects
                ):
                    raise
                for id_, item in pending.items():
                    malformed.setdefault(id_, [preflight._record_defect(
                        index, preflight.REVIEW, id_, preflight._raw(item), "review_unavailable",
                        "Independently solve the opportunity and return a verdict.",
                        field=("id",), actual=str(exc), contract=True,
                    )])
                break
            focus_ids = proposals.keys() if metadata_corrections else pending.keys()
            review_rows = preflight.review_records(
                response, index, pending, known_ids=known, focus_ids=focus_ids,
                compare_to=compare_to,
            )
            found, malformed, conflicts, repairs, issue, invalid_metadata = review_rows
            audit("opportunity-review", verdicts=[preflight._raw(row) for row in response.verdicts],
                  malformed=records(malformed), conflicts=conflicts, hints=repairs,
                  invalid_metadata=invalid_metadata, passage_issue=issue)
            rows.update(found)
            for link in conflicts:
                links[tuple(sorted((link.left, link.right)))] = link
            hints.update((hint.paragraph, hint.model_dump()) for hint in repairs)
            passage_issue = issue or passage_issue
            metadata_corrections = []
            for entry in invalid_metadata:
                field = entry.get("field") or {
                    "invalid_conflict": "conflicts",
                    "invalid_paragraph_repair": "passage_repairs",
                    "invalid_passage_issue": "passage_issue",
                }.get(entry["code"])
                if field:
                    metadata_corrections.append({
                        "field": field, "code": entry["code"],
                        "original": entry["original"], "actual": entry["original"],
                        "path": [field, *([entry["row"] - 1] if "row" in entry else [])],
                        "available_identifiers": list(index.sentences),
                        "passage_context": {"full_passage_in_packet": True},
                        "retained_records": sorted(prior_ids | rows.keys()),
                        "required_correction": {
                            "conflicts": "Name two distinct known opportunity IDs and explain "
                                         "their material conflict.",
                            "passage_repairs": (
                                "Name an existing paragraph and a focused objective."
                            ),
                            "passage_issue": "Use null or a concise material coherence concern.",
                        }[field],
                        "errors": [{"field": error["loc"], "expected": error["msg"],
                                    "code": error["type"], "actual": error.get("input")}
                                   for error in entry.get("errors", ())],
                    })
            if not malformed and not metadata_corrections:
                break
            if not remaining[preflight.REVIEW] or not room(downstream + 1):
                audit("recovery-skipped", operation="opportunity-review-repair",
                      reason=("opportunity_review_attempts_exhausted"
                              if not remaining[preflight.REVIEW]
                              else "insufficient_requests_after_downstream_reserve"),
                      pending=sorted(malformed),
                      metadata=metadata_corrections)
                break
            pending = {id_: proposals[id_] for id_ in malformed}
        completed = preflight.PartialResponse(index.version, verdicts=tuple(rows.values()),
                                               conflicts=tuple(links.values()))
        # A reviewed prose deficiency already has a bounded repair path. Keep
        # room to rewrite and requalify it before spending an optional call.
        repair_reserve = (
            passage_repairs_left * (1 + len(preflight.STAGES)) if passage_issue and hints else 0
        )
        if not passage_issue and remaining[preflight.PLANNING] and remaining[preflight.REVIEW]:
            repair_reserve = 2  # A further discovery and independent qualification.
        approved, defects = preflight.approve_opportunities(
            completed, index, proposals, previous=approved, spec=spec, malformed=malformed,
            adjudicator=adjudicator,
            reserve=max(downstream, ALLOCATION_RECOVERY_RESERVE) + bank_reserve + repair_reserve,
        )
        rejected.update(defects)
        new_ids = {item.proposal.id for item in approved} - prior_ids
        repaired = {}
        for id_ in sorted(new_ids):
            original = replacement_of.get(id_, id_)
            if old := rejected.pop(original, None):
                repaired[id_] = records({original: old})
        audit("opportunities-qualified", approved=approved, discarded=records(defects),
              newly_approved=sorted(new_ids), repaired=repaired, retained=sorted(prior_ids))
        return defects

    def targets_for(defects, prefix):
        return [
            {"opportunity_id": id_, "replacement_id": f"{prefix}-{pos}",
             "replace_task_id": preflight._task_for(errors),
             "defects": records({id_: errors})}
            for pos, (id_, errors) in enumerate(defects.items(), 1)
        ]

    def discovery_blocker():
        if not remaining[preflight.PLANNING]:
            return "discovery_attempts_exhausted"
        if not remaining[preflight.REVIEW]:
            return "opportunity_review_attempts_exhausted"
        # The first revision is needed to allocate at all. A later one must leave
        # enough calls to repair what independent review rejects.
        rounds = planning_available - remaining[preflight.PLANNING]
        repair = REFINEMENT_RESERVE if rounds >= 2 else 0
        if not room(downstream + 2 + repair):
            return "insufficient_requests_after_downstream_reserve"
        return None

    proposals, _ = discover(
        "initial", preflight.INITIAL_OPPORTUNITIES - len(queued), keep=tuple(queued.values()),
    )
    qualify(proposals)

    diagnosis = {}

    def allocate(*, fallback_reason=None):
        bounds = blueprint.scoring_unit_bounds
        target_count = bounds.max - 1 if fallback_reason is not None else bounds.max
        if target_count < bounds.min:
            return None
        check()
        try:
            selected = select_opportunities(
                blueprint, metadata, approved, target_count=target_count,
                allow_smaller=fallback_reason is not None,
                feedback=diagnosis if fallback_reason is None else None,
            )
        except ReadingError as exc:
            if fallback_reason is None:
                diagnosis["reason"] = str(exc)
                audit("allocation-deficits", **diagnosis)
            else:
                audit("allocation-fallback-unavailable", reason=str(exc), target_count=target_count)
            return None
        audit("allocation-succeeded",
              selected_count=len(selected), preferred_count=bounds.max, minimum_count=bounds.min,
              fallback_reason=fallback_reason,
              opportunities=[{"id": item.proposal.id, "family": family}
                             for item, family in selected],
              competencies=sorted({item.proposal.competency for item, _ in selected}),
              difficulty=dict(Counter(item.proposal.difficulty for item, _ in selected)))
        return selected

    selected = allocate()

    def allocation_feedback():
        uncovered = diagnosis["uncovered_competencies"]
        missing_competencies = uncovered if diagnosis["distinct_competency_shortfall"] else []
        missing_families = (diagnosis["unrepresented_families"]
                            if diagnosis["minimum_family_shortfall"] else [])
        families = set(spec.allowed_families) - set(diagnosis["families_at_cap"])
        extracts = sum(count for family, count in diagnosis["family_counts"].items()
                       if family in EXTRACTIVE)
        if extracts >= blueprint.extractive_units.max:
            families.difference_update(EXTRACTIVE)
        broken_tasks = {}
        for id_, errors in rejected.items():
            if task_id := preflight._task_for(errors):
                broken_tasks.setdefault(task_id, []).append(id_)
        return {
            **diagnosis,
            "candidate_competencies_for_added_coverage": uncovered,
            "targets": {
                "scoring_units": diagnosis["question_shortfall"],
                "difficulty": diagnosis["difficulty_shortfall"],
                "distinct_competencies": diagnosis["distinct_competency_shortfall"],
                "competency_options": missing_competencies,
                "distinct_families": diagnosis["minimum_family_shortfall"],
                "family_options": missing_families,
                "extractive_units": diagnosis["extractive_shortfall"],
                "bands_with_capacity": diagnosis["bands_with_capacity"],
                "eligible_family_options": {
                    competency: [family for family in definition["families"] if family in families]
                    for competency, definition in contract["competencies"].items()
                },
                "broken_tasks": broken_tasks,
            },
            "approved": [
                item.proposal.model_dump() | {
                    "evidence_sentence_ids": item.verdict.evidence_sentence_ids,
                    "conflicts": item.conflicts,
                } for item in approved
            ],
            "rejected": records(rejected),
            "instruction": "Cover targets.difficulty and only the positive coverage shortages "
                           "listed in targets. Fill remaining scoring units within the available "
                           "capacity. Where the partial selection is already full, propose "
                           "alternatives that can replace units while meeting the missing quotas. "
                           "Keep unaffected approvals and return any repaired task as a package.",
        }

    terminal_reason = None
    attempted_recovery = False
    while selected is None:
        feedback = allocation_feedback()
        downstream = ALLOCATION_RECOVERY_RESERVE
        if passage_issue:
            terminal_reason = "passage_deficiency_reported"
            break
        if terminal_reason := discovery_blocker():
            audit("recovery-skipped", operation="combined-opportunity-revision",
                  reason=terminal_reason, deficits=diagnosis, defects=feedback["rejected"],
                  targets=feedback["targets"], required_calls=downstream + 2,
                  budget=recovery_budget(downstream + 1))
            break
        # Reserve room in the same response for supplementary candidates.
        targets = feedback["targets"]

        def priority(record):
            original = record[1][0].observed["rejected"]
            if not isinstance(original, dict):
                return (False, False, False, False, False)
            difficulty = original.get("difficulty")
            family = original.get("family")
            return (isinstance(difficulty, str) and difficulty in targets["difficulty"],
                    original.get("competency") in targets["competency_options"],
                    family in targets["family_options"],
                    bool(targets["extractive_units"] and isinstance(family, str)
                         and family in EXTRACTIVE),
                    original.get("difficulty") in targets["bands_with_capacity"])

        # Flexible units can use any band with room. A band-only deficit needs leads for
        # that band, plus the companions needed to make a complete task.
        flexible = targets["scoring_units"] > sum(targets["difficulty"].values())
        ranked = sorted(rejected.items(), key=priority, reverse=True)
        direct_ids = set()
        task_ids = set()
        for id_, errors in ranked:
            band, competency, family, extract, capacity = priority((id_, errors))
            if band or competency or family or extract or flexible and capacity:
                direct_ids.add(id_)
                if task_id := preflight._task_for(errors):
                    task_ids.add(task_id)
        batch = preflight.revision_batch(
            {id_: errors for id_, errors in ranked
             if id_ in direct_ids or preflight._task_for(errors) in task_ids},
            preflight.INITIAL_OPPORTUNITIES - preflight.SUPPLEMENT_OPPORTUNITIES,
        )
        prefix = f"revision-{remaining[preflight.PLANNING]}"
        revisions = targets_for(batch, prefix)
        attempted_recovery = True
        revised, _ = discover(
            "combined-opportunity-revision", len(revisions) + preflight.SUPPLEMENT_OPPORTUNITIES,
            targets=revisions, allocation_feedback=feedback,
        )
        proposed = len(revised)
        qualify(revised, revised=True)
        diagnosis.clear()
        selected = allocate()
        if selected is None and not proposed:
            # An empty revision repeats the same deficits, so another round cannot
            # allocate where this one could not.
            terminal_reason = "revision_added_no_opportunities"
            audit("recovery-skipped", operation="combined-opportunity-revision",
                  reason=terminal_reason, deficits=diagnosis, defects=feedback["rejected"],
                  targets=feedback["targets"], required_calls=downstream + 2,
                  budget=recovery_budget(downstream + 1))
            break

    if selected is None and diagnosis["reason"] == "no_feasible_allocation":
        if not attempted_recovery:
            downstream = initial_downstream
        if room(downstream):
            selected = allocate(fallback_reason=terminal_reason)
        else:
            audit("allocation-fallback-unavailable", reason="insufficient_requests",
                  budget=recovery_budget(downstream))

    feedback = allocation_feedback() if selected is None else {}
    if selected is not None and passage_issue:
        audit("recovery-skipped", operation="passage-revision",
              reason="approved_questions_meet_coverage", passage_issue=passage_issue)
    if selected is None:
        diagnosis["terminal_reason"] = terminal_reason
        audit("recovery-exhausted", operation="allocation", reason=terminal_reason,
              deficits=diagnosis, targets=feedback["targets"],
              budget=recovery_budget(downstream + 1))
    if selected is None and not passage_issue:
        unresolved_review = {
            key: errors for key, errors in rejected.items()
            if any(d.stage == preflight.REVIEW
                   and d.classified().category == FailureCategory.CONTRACT for d in errors)
        }
        if unresolved_review:
            audit("recovery-exhausted", operation="opportunity-review",
                  reason="incomplete_independent_review", defects=records(unresolved_review))
            raise DraftFailure(Defect(
                preflight.REVIEW, "opportunity_review_inconclusive", index.slot,
                category=FailureCategory.CONTRACT,
                observed={"defects": records(unresolved_review), "allocation": diagnosis},
                expected="Independently review the remaining opportunities before allocation.",
            ))

    if selected is None:
        code = "passage_coherence" if passage_issue else diagnosis["reason"]
        revision = {
            **diagnosis,
            "target_competencies": feedback["candidate_competencies_for_added_coverage"],
            "preserve_opportunities": [
                item.proposal.model_dump() | {"evidence": [
                    index.sentences[ref].text for ref in item.verdict.evidence_sentence_ids
                ]} for item in approved
            ],
            "suitability_findings": {
                row.competency: row.justification for row in suitability.values()
            },
            "passage_issue": passage_issue, "reason": code,
        }
        raise DraftFailure(Defect(
            preflight.PLANNING, code, index.slot,
            observed={"approved": [a.proposal.id for a in approved], "discarded": records(rejected),
                      "passage_repairs": list(hints.values()) if passage_issue else [],
                      "passage_issue": passage_issue,
                      "source_passage_version": index.version, "source_title": index.title,
                      "source_prose_hash": content_hash(" ".join(index.paragraphs.values())),
                      "suitability_findings": findings,
                      "approved_pool": [a.model_dump() for a in approved],
                      "approval_evidence": {
                          ref: {"paragraph": index.sentences[ref].paragraph,
                                "text": index.sentences[ref].text}
                          for item in approved
                          for ref in (*item.proposal.evidence_sentence_ids,
                                      *item.verdict.evidence_sentence_ids)
                      },
                      "content_plan_revision": revision},
            expected=f"Provide {blueprint.scoring_unit_bounds.min} to "
                     f"{blueprint.scoring_unit_count} compatible questions spanning at least six "
                     "competencies and satisfying the difficulty ranges and format limits.",
        ))
    attempt_log.record("passage", "passage-retained", status="passed", data={
        "passage_version": index.version,
        "reason": "approved_opportunities_satisfy_blueprint",
    }, section="Passage generation")
    first_in_task = {}
    for item, _ in sorted(selected, key=lambda row: row[0].proposal.id):
        if item.proposal.task_id:
            first_in_task.setdefault(item.proposal.task_id, item.proposal.id)
    selected = tuple(sorted(selected, key=lambda row: (
        first_in_task.get(row[0].proposal.task_id, row[0].proposal.id), row[0].proposal.id,
    )))
    allocation = allocation_for(metadata, selected)
    preparation = preflight.Preparation(index, approved, tuple(
        (f"q-a-{i}", item.proposal.id, family)
        for i, (item, family) in enumerate(selected, 1)
    ), adjudicator=adjudicator, allocation_fallback_reason=terminal_reason)
    return preparation, allocation, downstream - 1


def _index_passage(passage, data, *, previous=None):
    _check_segment_slots(passage, {**data, "segment": "passage"})
    frozen = passage.model_dump()["passages"]
    source = frozen[0]
    plan = data["slots"][0]
    prose = [paragraph["text"] for paragraph in source["paragraphs"]]
    words = plan["words"]
    count = sum(map(word_count, prose))
    if not passage_length_ok(count, words["min"], words["max"]):
        raise DraftFailure(Defect("passage_length_check", "passage_length", plan["slot"],
                                 observed=count))
    try:
        validate_passage_text(source["title"], prose, "en", check_repetition=True)
    except ReadingError as exc:
        raise DraftFailure(Defect("passage_validation", str(exc), plan["slot"])) from None
    index = previous.revise(source) if previous else FrozenPassageIndex.freeze(source)
    return {**data, "frozen_passages": frozen, **index.packet()}, index


def _opportunity_patch(index, repairs):
    paragraphs = {}
    for slot, hint in repairs.items():
        ref = hint["paragraph"]
        row = paragraphs.setdefault(ref, {
            "ref": ref, "target_words": word_count(index.paragraphs[ref]), "objectives": [],
        })
        row["objectives"].append({"slot": slot, "objective": hint["objective"]})
    return {"mode": "opportunity", "paragraphs": list(paragraphs.values())}


def _author_module(
    ask, room, record_failure, details, settings, ctx, metadata, install, check,
    *, previous_preflight=None, budget_status=None, adjudicator=None, bank_reserve=0,
):
    per_passage = {
        preflight.SUITABILITY: settings.reading_suitability_attempts,
        preflight.PLANNING: settings.reading_opportunity_discovery_attempts,
        preflight.REVIEW: settings.reading_opportunity_review_attempts,
    }
    remaining = per_passage.copy()
    repairs_left = settings.reading_length_repairs

    def request(schema, segment, data, attempts, reserve, *, validate=None):
        data = {**data, "segment": segment, "_http_reserve": reserve}
        transport_retries = 0
        for attempt in range(attempts):
            if not room(1 + reserve):
                break
            if segment in remaining:
                remaining[segment] -= 1
            attempt_log.record(segment, "stage-request-budget", data={
                "attempt": attempt + 1, "attempts_remaining_in_request": attempts - attempt - 1,
                "remaining_stage_attempts": dict(remaining),
                "reserved_downstream_calls": reserve,
                **(budget_status() if budget_status else {}),
            })
            try:
                response = ask(schema, "generate", data)
                return validate(response, data) if validate else response
            except DraftFailure as exc:
                code = str(exc)
                transport = code in IMMEDIATE_RETRIES
                response_failure = code in {
                    "invalid_json", "duplicate_json_member", "invalid_control_character",
                } | reliability.OPERATION_RETRIES
                schema_failure = code in {
                    "schema_validation", "passage_version_mismatch",
                } or (
                    segment == "questions" and exc.defects[0].stage == "draft_schema"
                    and code in {"allocation", "invalid_reference"}
                )
                if (
                    attempt + 1 == attempts or not (transport or response_failure or schema_failure)
                    or transport and transport_retries >= settings.reading_transport_retries
                    or not room(1 + reserve)
                ):
                    raise
                transport_retries += int(transport)
                if not transport:
                    data["defects"] = _author_feedback(exc.defects, data)
                    data["retry_mode"] = "compact"
                data["_retry_kind"] = (
                    "transport_retries" if transport else
                    "provider_response_retries" if response_failure
                    else f"{segment}_schema_corrections"
                )
                record_failure(exc, terminal=False)
        if attempts:
            raise DraftFailure(Defect("budget", "call_budget"))
        raise DraftFailure(Defect(segment, "opportunity_attempts_exhausted"))

    def length_repair_ask(schema, operation, data):
        nonlocal repairs_left
        repairs_left -= 1
        return ask(schema, operation, data)

    def retain(feedback, index):
        if not feedback:
            return ()
        approved = [
            preflight.ApprovedOpportunity.model_validate(row) for row in feedback["approved_pool"]
        ]
        return preflight.retain_proposals(approved, feedback["approval_evidence"], index)

    plan = details["slots"][0]
    bounds = plan["paragraphs"]
    count = (bounds["min"] + bounds["max"]) // 2
    blueprint = {
        "level": plan["band"], **_development_plan(plan, count),
        "assessment_contract": details["assessment_contract"],
        "competency_content_plan": _competency_content_plan(
            details["assessment_contract"], details.get("_passage_plan_revision"),
        ),
    }
    attempt_log.record("passage", "passage-blueprint", data={"slot": plan["slot"], **blueprint})
    passage = request(
        scoped.PassageResponse, "passage", {**details, "passage_plan": blueprint},
        settings.reading_passage_attempts, GENERATION_OPERATIONS - 1,
    )
    passage = _repair_passage(
        length_repair_ask, room, record_failure, details, settings, plan, passage,
    )
    check()
    question_data, index = _index_passage(passage, details)
    if content_hash(" ".join(index.paragraphs.values())) in details.get("_retired_prose", ()):
        raise DraftFailure(Defect(
            "passage_validation", "regenerated_passage_unchanged", index.slot,
            expected="Write new prose that develops the missing reading competencies.",
        ))
    retained = retain(previous_preflight, index)
    tried_prose = {content_hash(" ".join(index.paragraphs.values()))}
    while True:
        try:
            preparation, allocation, authoring_reserve = _prepare_passage(
                request, question_data, index, ctx.blueprint, metadata, remaining, room, check,
                retained=retained, budget_status=budget_status,
                adjudicator=adjudicator, bank_reserve=bank_reserve,
                passage_repairs_left=repairs_left,
            )
            break
        except DraftFailure as failure:
            if str(failure) not in {"no_feasible_allocation", "passage_coherence"}:
                raise
            feedback = failure.defects[0].observed
            repairs = feedback["passage_repairs"]
            reserve = GENERATION_OPERATIONS - 1
            if not repairs or not room(1 + reserve) or not repairs_left:
                attempt_log.record("passage", "recovery-skipped", data={
                    "operation": "paragraph-repair",
                    "reason": ("no_verified_textual_deficiency" if not feedback["passage_issue"]
                               else "no_supported_paragraph_targets" if not repairs
                               else "paragraph_repair_attempts_exhausted" if not repairs_left
                               else "insufficient_requests_after_downstream_reserve"),
                    "passage_version": index.version,
                    "remaining_stage_attempts": dict(remaining),
                    "reserved_downstream_calls": reserve,
                    **(budget_status() if budget_status else {}),
                })
                raise
            record_failure(failure, terminal=False)
            attempt_log.record("passage", "passage-repair-requested", code=str(failure), data={
                "passage_version": index.version, "repairs": repairs,
                "reason": feedback["content_plan_revision"],
            }, section="Passage revisions")
            repairs_left -= 1
            patch = _opportunity_patch(index, {
                str(i): hint for i, hint in enumerate(repairs, 1)
            })
            try:
                passage = request(
                    scoped.ParagraphRepair, "length_repair", {
                        **details, "previous_passages": question_data["frozen_passages"],
                        "passage_repair": patch, "source_passage_version": index.version,
                        "allocation_feedback": feedback["content_plan_revision"],
                        "defects": [{
                            "code": str(failure),
                            "required_correction": failure.defects[0].expected,
                            "passage_issue": feedback["passage_issue"],
                            "discarded": [
                                {"opportunity_id": record["entity"], "code": record["code"],
                                 "required_correction": record["required_correction"]}
                                for record in feedback["discarded"]
                            ],
                        }],
                    }, 1, reserve,
                )
                check()
                question_data, revised_index = _index_passage(passage, details, previous=index)
            except DraftFailure as repair_failure:
                primary, *others = repair_failure.defects
                raise DraftFailure(replace(primary, observed={
                    **feedback,
                    "repair_observed": primary.observed,
                    "content_plan_revision": {
                        **feedback["content_plan_revision"],
                        "failed_paragraph_repair": primary.code,
                    },
                }), *others) from None
            revised_prose = content_hash(" ".join(revised_index.paragraphs.values()))
            if revised_prose in tried_prose:
                attempt_log.record("passage", "recovery-exhausted", data={
                    "operation": "paragraph-repair", "reason": "repeated_passage_prose",
                    "passage_version": index.version,
                })
                raise failure
            tried_prose.add(revised_prose)
            attempt_log.record("passage", "opportunity-recovery", data={
                "source_passage_version": index.version, "passage_version": revised_index.version,
                "revised_paragraphs": sorted({hint["paragraph"] for hint in repairs}),
            })
            # A new passage version requires fresh review, including for retained proposals.
            remaining.update(per_passage)
            retained = retain(feedback, revised_index)
            index = revised_index
    check()
    slots = install(allocation, preparation)
    question_data["slots"] = slots
    attempt_log.record(
        "passage", "passage-frozen", status="passed", data=question_data["frozen_passages"],
        section="Passage generation",
    )
    question_data.update(preparation.guidance(q["slot"] for q in slots[0]["questions"]))
    questions = request(
        scoped.QuestionResponse,
        "questions",
        question_data,
        settings.reading_question_attempts,
        authoring_reserve,
    )
    return scoped.GenerationResponse(
        passages=[
            timed.PassageDraft(
                **passage.passages[0].model_dump(), groups=questions.passages[0].groups
            )
        ],
        questions=questions.questions,
        rationale=questions.rationale,
    ), preparation


def content_settings(settings, operation, *, segment=None):
    if segment == preflight.REVIEW:
        return settings.model_copy(update={
            "reading_review_max_completion_tokens":
                settings.reading_opportunity_review_max_completion_tokens,
        })
    question_stage = segment in ("questions", preflight.SUITABILITY, preflight.PLANNING)
    if operation == "generate" and (question_stage or segment in ("passage", "length_repair")):
        tokens = (
            settings.reading_questions_max_completion_tokens
            if question_stage
            else settings.reading_passage_max_completion_tokens
        )
        if segment == preflight.SUITABILITY:
            tokens = settings.reading_suitability_max_completion_tokens
        elif segment == preflight.PLANNING:
            tokens = settings.reading_opportunity_discovery_max_completion_tokens
        return settings.model_copy(
            update={"reading_generation_max_completion_tokens": tokens}
        )
    return settings


def resolve_content(settings, operation, *, require_credentials=True, reviewer=None):
    config = resolve_reading(
        settings, operation, require_credentials=require_credentials, reviewer=reviewer,
    )
    if (
        (config.explicit_thinking is False or config.reasoning_effort == "none")
        and config.adapter == "kilo" and config.model == "kilo-auto/free"
    ):
        raise ProviderError("unsupported_parameters", "thinking")
    if (
        config.thinking and config.explicit_thinking is None
        and not config.reasoning_effort and config.thinking_budget is None
        and config.capability.accepts_thinking_toggle and config.capability.can_disable_thinking
    ):
        label = {"generate": "generation", "review": "review", "refine": "refinement"}[operation]
        config = resolve_reading(
            settings.model_copy(update={f"reading_{label}_thinking": False}),
            operation, require_credentials=require_credentials, reviewer=reviewer,
        )
    return config


STAGE_ROUTES = (
    ("generate", "passage"), ("generate", "length_repair"), ("generate", "questions"),
    ("generate", preflight.SUITABILITY), ("generate", preflight.PLANNING),
    ("review", preflight.REVIEW),
    ("review", None), ("refine", None),
)


def _stage_pins(settings, *, require_credentials=False):
    """Fingerprint resolved, credential-free role configuration for pending candidates."""
    pins = {}
    for operation, segment in STAGE_ROUTES:
        role = segment or operation
        reviewer = operation == "review" and segment is None
        if reviewer and not settings.reading_independent_review_enabled:
            continue
        effective = content_settings(settings, operation, segment=segment)
        try:
            config = resolve_content(
                effective, operation, require_credentials=require_credentials, reviewer=reviewer,
            )
        except ProviderError as exc:
            # Preserve enough to distinguish an incompatible role from any valid route.
            pins[role] = {"error": exc.code, "parameter": exc.parameter}
            continue
        inputs = {
            **config.metadata(),
            "endpoint": config.endpoint,
            "token_field": config.token_field,
            "explicit_thinking": config.explicit_thinking,
            "requested_effort": config.reasoning_effort,
            "request_parameters": config.extra_parameters,
            "opportunity_contract": preflight.OPPORTUNITY_VERSION,
        }
        pins[role] = {
            "digest": sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest(),
            "provider": config.metadata()["provider"],
            "model": config.metadata()["requested_model"],
        }
    return pins


def _compatible_alternative(config, issue, *, optional_disable):
    """Change only controls identified by an explicit wire-format rejection."""
    alternative = config
    if issue in {"response_format", "routing_parameters"}:
        modes = config.capability.thinking_output_modes if config.thinking else None
        modes = modes or config.capability.output_modes
        if config.output_mode in {"strict_json_schema", "json_schema", "json_object"}:
            mode = (
                "json_object"
                if (config.output_mode != "json_object" and "json_object" in modes)
                else "prompt_json"
            )
            if mode in modes:
                alternative = replace(alternative, output_mode=mode)
    if optional_disable and issue in {
        "reasoning",
        "reasoning_effort",
        "thinking",
        "enable_thinking",
        "routing_parameters",
    }:
        alternative = replace(
            alternative,
            explicit_thinking=None,
            thinking=config.capability.thinking_default,
        )
    if issue == "temperature" and "temperature" in config.sampling:
        alternative = replace(
            alternative,
            sampling={k: v for k, v in config.sampling.items() if k != "temperature"},
        )
    return alternative if alternative != config else None


class ConfiguredContent:
    max_http_attempts_per_operation = 1

    def __init__(self, *, exchange=None, replay=False, provider_db=None, cancel_event=None) -> None:
        self.settings = get_settings()
        self.exchange = exchange
        self.require_credentials = not (replay and exchange is not None)
        self.fixture = ReadingFixture()
        self.metadata: dict[str, Any] = {}
        self.deadline: float | None = None
        self.db = None
        self.provider_db = provider_db
        self.cancel_event = cancel_event
        self.compatibility_room = None
        self.persist_attempt = None

    def wait(self, seconds=0):
        if self.cancel_event is None:
            if seconds:
                sleep(seconds)
        elif self.cancel_event.wait(seconds):
            raise CancelledError

    @traced
    def complete(self, schema, operation, data, system):
        self.metadata = {"request_attempted": False, "http_attempts": 0}
        try:
            settings = self.settings
            version = configuration.require_active_skill(data.get("skill_version"))
            profile = for_skill(version)
            expected_schema = {
                "passage": scoped.PassageResponse,
                "length_repair": scoped.ParagraphRepair,
                "questions": scoped.QuestionResponse,
                preflight.SUITABILITY: preflight.SuitabilityResponse,
                preflight.PLANNING: preflight.FeasibilityResponse,
                preflight.REVIEW: preflight.OpportunityReviewResponse,
                "review": reviewed.Review,
                "refine": scoped.RefinementResponse,
                adjudication.STAGE: adjudication.Response,
                **semantic_review.SCHEMAS,
            }.get(data.get("segment", operation))
            if schema is not expected_schema:
                raise ProviderError("configuration", "reading_stage_contract")
            segment = data.get("segment")
            passage_only = segment == "passage"
            if operation == "generate" and segment in ("passage", "length_repair"):
                system += _segment_prompt(segment, data)
                if any(d["code"] == "schema_validation" for d in data.get("defects", ())):
                    system += (
                        "\nCorrect the JSON shape errors reported in defects. Return all fields "
                        "required by the response schema and omit fields it does not define."
                    )
            elif operation == "refine":
                if data.get("approved_references"):
                    system += "\n" + REFERENCE_INSTRUCTIONS
                words = data["slots"][0]["words"]
                if any(d.get("code") == "passage_length" for d in data.get("defects", ())):
                    system += (
                        "\nThe passage word count is a hard constraint. Write "
                        f"{words['min']} to {words['max']} words "
                        f"(aim for {_safe_word_aim(words)}). Keep every citation aligned."
                    )
            if segment == preflight.PLANNING and "candidate_limit" in data:
                system += (
                    f"\nReturn at most {data['candidate_limit']} opportunities in this response. "
                    "Count every new, revised or grouped scoring unit as one entry."
                )
            settings = content_settings(
                settings, operation, segment=segment,
            )
            if segment in semantic_review.STAGES:
                system = semantic_review.INSTRUCTIONS[segment]
            if segment == adjudication.STAGE:
                system = adjudication.INSTRUCTION
            route_operation = "review" if segment == preflight.REVIEW else operation
            reviewer = (
                operation == "review"
                and segment not in (*preflight.STAGES, *semantic_review.STAGES, adjudication.STAGE)
            )
            configured = resolve_reading(
                settings, route_operation, require_credentials=self.require_credentials,
                reviewer=reviewer,
            )
            config = resolve_content(
                settings, route_operation, require_credentials=self.require_credentials,
                reviewer=reviewer,
            )
            optional_disable = (
                configured.explicit_thinking is None and config.explicit_thinking is False
            )
            mandatory_disable = (
                configured.explicit_thinking is False or configured.reasoning_effort == "none"
            )
            self.metadata.update(
                config.metadata(), operation=operation, request_attempted=False, http_attempts=0,
            )
            fixture_operations = reading_providers(self.settings)
            if "fixture" in fixture_operations and len(fixture_operations) > 1:
                raise ProviderError("configuration", "mixed_fixture_operations")
            if config.provider == "fixture":
                self.metadata["actual_model"] = config.model
                value = self.fixture.complete(operation, data)
                llm_log.event("fixture", payload={"system": system, "input": data, "output": value})
                return value, config.model, {}
            # Slot-keyed schemas work for providers that accept strict JSON Schema
            # and for prompt-injected JSON routes whose slots are fixed by the
            # blueprint (e.g. Kilo's free Lightning/Ultra models).
            keyed = config.output_mode in ("strict_json_schema", "json_object", "prompt_json") and (
                (
                    config.provider == "openrouter"
                    and config.model
                    in {
                        "deepseek/deepseek-v4.1-flash",
                        "meta/muse-ember-1.1:free",
                        "z-ai/glm-5.3:free",
                        "nvidia/nemotron-3.5-super-vl",
                        "nvidia/nemotron-3.5-super-vl:free",
                        "nvidia/nemotron-3.5-lightning:free",
                        "nvidia/nemotron-3-ultra-550b-a55b:free",
                        "recursive/flint-v1.1:free",
                    }
                )
                or config.adapter == "kilo"
                or (config.adapter in ("custom", "deepseek"))
            )
            keyed_route = keyed
            private_reviews = (*semantic_review.STAGES, adjudication.STAGE)
            review = operation == "review" and segment not in private_reviews
            keyed = (
                review or operation == "refine"
                or keyed and segment not in ("length_repair", *preflight.STAGES,
                                             *private_reviews)
            )
            questions = list(_review_scope(data).values()) if review else []
            if review:
                system += (
                    "\nReturn one object with exactly three fields: units, quality, and findings. "
                    "units is an object keyed by the exact requested slots. Each key identifies "
                    "one unit. Omit the question field inside that unit. Use the assigned family "
                    "or the UNSOLVED family and a reason. Return all eight boolean quality flags. "
                    "Always return findings. Use an empty array only when your independent "
                    "evaluation identifies no findings. Keep quality and findings beside units. "
                    "Do not wrap the response. "
                    "For choice and matching answers use exact option or paragraph refs. "
                    "Return option_evaluations for every listed option, even when UNSOLVED. "
                    "For verdicts use the judgment object with its answer and evidence. "
                    "For text evidence cite each location once using a stable sentence_id "
                    "or an exact paragraph/text anchor. "
                    "For reference identification, cite both the expression and the selected "
                    "antecedent. Use the underlined occurrence in expression.highlighted_paragraph "
                    "and the full passage to resolve the expression. For incorrect options in "
                    "solved items, return distractor_check with ruled_out and decisive sentence "
                    "IDs. For fixed verdict labels use null for plausible and "
                    "difficulty_appropriate. Fill grammatical and semantic for reference "
                    "alternatives only. Use null distractor_check on the selected answer or "
                    "in an UNSOLVED unit. For synthesis cite every necessary contribution across "
                    "distinct paragraphs. For R01, cite decisive support for the overall meaning. "
                    f"Requested slots: {', '.join(q['slot'] for q in questions)}."
                )
                if data.get("defects"):
                    system += (
                        "\nUse the structural defects in the input to return a complete review. "
                        "Solve independently again from the public passage and questions."
                    )
            if keyed and passage_only:
                system += "\nReturn passages as an object keyed by passage slot."
            flat_bank = (
                keyed and segment == "questions" and config.output_mode != "strict_json_schema"
            )
            if segment == "questions":
                if flat_bank:
                    system += (
                        "\nReturn questions, rationale and groups as the three top-level fields. "
                        "Write questions first. Put matching banks in groups keyed by group ref, "
                        "or use [] if no groups are allocated."
                    )
                else:
                    system += (
                        "\nReturn passages, questions and rationale as the three top-level fields. "
                        "The passage entry contains only slot and groups."
                    )
                    if keyed:
                        system += " Key passages by passage slot."
            if keyed and not passage_only and not review:
                questions = [q for passage in data["slots"] for q in passage["questions"]]
                system += "\nReturn questions as an object keyed by question slot."
                if segment == "questions":
                    system += (
                        " Use exactly these keys: "
                        + ", ".join(q["slot"] for q in questions)
                        + ". Use rationale for module-level notes."
                    )
                for q in questions:
                    if q.get("competency") == "R09":
                        system += (
                            f"\n{q['slot']} must test synthesis across two different paragraphs. "
                            "Frame the prompt around a relationship that requires both paragraphs "
                            "and cite a sentence ID or exact excerpt from each."
                        )
                system += _english_slot_guidance(questions)
                system += (
                    "\nUse paragraph refs a, b, c, ... in sequence. For matching "
                    "information answer with a paragraph letter. Use unique lowercase option refs "
                    "for other matching tasks."
                )
                if operation != "refine" and not flat_bank:
                    system += "\nKey groups by ref or return [] if empty."
                if operation == "refine":
                    system += "\nReturn only replacements listed in repair_scope."
                    if data.get("fixed_visible_text"):
                        system += (
                            "\nEach extractive key must be absent from every entry in "
                            "fixed_visible_text and from all other prompts and options "
                            "you write."
                        )
                    defects = data.get("defects") or []
                    if defects:
                        system += (
                            "\nFix every defect below inside repair_scope; do not return "
                            "unchanged rejected content:"
                        )
                        for defect in defects:
                            entity = defect.get("entity") or "module"
                            system += (
                                f"\n- {entity}: "
                                f"{defect['code']}. {defect['expected']}"
                            )
                            if defect.get("code") == "synthesis_span":
                                system += (
                                    " Rewrite this slot so answering genuinely requires "
                                    "combining information from TWO DIFFERENT paragraphs; "
                                    "frame the prompt around that relationship and cite one "
                                    "exact anchor from each of two distinct paragraphs."
                                )

            def adapt(full):
                if keyed:
                    full = _slot_schema(
                        full,
                        questions,
                        review=review,
                        passages=data.get("slots"),
                        public_passages=data["public"]["passages"] if review else (),
                        approved_references=data.get("approved_references", ()),
                        segment=segment,
                        word_pattern=config.output_mode != "json_object"
                        and profile.per_paragraph_word_limits,
                        flat_bank=flat_bank,
                    )
                    if operation == "refine":
                        full = _patch_schema(full, data["repair_scope"])
                    if review:
                        refs = sorted(
                            {
                                para["ref"]
                                for p in data["public"]["passages"]
                                for para in p["paragraphs"]
                            }
                        )
                        definitions = full["$defs"]
                        definitions["Excerpt"]["properties"]["paragraph"] = {
                            "type": "string",
                            "enum": refs,
                        }
                        searched = definitions["AbsenceEvidence"]["properties"]["searched"]
                        searched["items"] = {"type": "string", "enum": refs}
                        public = data["public"]
                        targets = [
                            *(q["slot"] for q in public["questions"]),
                            *(p["slot"] for p in public["passages"]),
                            *(g["ref"] for p in public["passages"] for g in p["groups"]),
                        ]
                        sentences = list(dict.fromkeys(
                            ref for p in public["passages"] for ref in p.get("sentence_ids", ())
                        ))
                        finding = definitions["Finding"]["properties"]
                        finding["affected"]["items"] = {"type": "string", "enum": targets}
                        if sentences:
                            definitions["TextEvidence"]["properties"]["sentence_ids"]["items"] = {
                                "type": "string", "enum": sentences,
                            }
                            finding["evidence"]["items"] = {
                                "type": "string", "enum": [*targets, *refs, *sentences],
                            }
                    if operation == "refine":
                        _ground_retry(full, data)
                if segment == preflight.SUITABILITY:
                    targets = data.get("target_competencies") or sorted(
                        data["assessment_contract"]["competencies"],
                    )
                    full["properties"]["competencies"]["maxItems"] = len(targets)
                    fields = full["$defs"]["CompetencySuitability"]["properties"]
                    fields["competency"] = {"type": "string", "enum": targets}
                    sentence_ids = [row["id"] for row in data["sentence_index"]]
                    fields["sentence_ids"].update(
                        maxItems=len(sentence_ids), items={"type": "string", "enum": sentence_ids},
                    )
                if segment == preflight.PLANNING and "candidate_limit" in data:
                    full["properties"]["opportunities"]["maxItems"] = data["candidate_limit"]
                if segment == "length_repair":
                    refs = [row["ref"] for row in data["passage_repair"]["paragraphs"]]
                    full["$defs"]["DraftParagraph"]["properties"]["ref"] = {"enum": refs}
                    full["properties"]["replacements"].update(
                        minItems=len(refs), maxItems=len(refs),
                    )
                return _strict_schema(
                    full, keep_constraints=(
                        keyed or segment == "length_repair"
                        or segment in preflight.STAGES
                        and config.output_mode in ("prompt_json", "json_object")
                    ),
                    require_all=(
                        not review or transport_config.output_mode == "strict_json_schema"
                        or transport_config.output_mode == "function"
                        and transport_config.capability.function_strict
                    ),
                )

            provider_db = self.provider_db if self.provider_db is not None else self.db
            paced = provider_db is not None and self.deadline is not None
            spacing = self.settings.reading_free_spacing_seconds if keyed_route else 0
            custom_spacing = self.settings.reading_custom_spacing_seconds
            if keyed_route and custom_spacing is not None:
                spacing = custom_spacing
            threshold = self.settings.reading_provider_failure_threshold
            if paced and passage_only:
                questions_route = resolve_content(
                    content_settings(self.settings, "generate", segment="questions"), "generate",
                    reviewer=False,
                    require_credentials=self.require_credentials,
                )
                if reliability.route_identity(questions_route) != reliability.route_identity(
                    config,
                ):
                    try:
                        reliability.check_availability(
                            provider_db, questions_route, self.deadline, threshold=threshold,
                        )
                    except ProviderError as exc:
                        exc.metadata["preflight_stage"] = "questions"
                        raise
            claim = nullcontext()
            if paced:
                claim = reliability.route_claim(
                    provider_db, config,
                    deadline=self.deadline if self.provider_db is not None else None,
                    wait=self.wait,
                )
            with claim as route:
                self.wait()
                if paced:
                    reservation = reliability.acquire(
                        provider_db, route, spacing, self.deadline, threshold=threshold,
                        probe_cooldown=self.settings.reading_provider_cooldown_seconds,
                        wait=self.wait,
                    )
                if self.deadline is not None:
                    left = self.deadline - monotonic()
                    if left <= 0:
                        raise ProviderError("module_deadline")
                    config = replace(config, deadline_seconds=min(config.deadline_seconds, left))
                error = None
                returned = False
                attempts = []
                transport_config = config

                def record(metadata, outcome):
                    entry = {
                        k: v for k, v in metadata.items()
                        if not k.startswith("_")
                        and k not in {"request_attempted", "http_attempts", "citations"}
                    }
                    entry.update(
                        segment=segment or operation, operation=operation, method="POST",
                        outcome=outcome, attempt=len(attempts),
                        compatibility_retry=len(attempts) > 1,
                    )
                    attempts[-1] = entry
                    if outcome != "interrupted":
                        attempt_log.record(segment or operation, "http-result", data=entry)
                    if self.persist_attempt is not None:
                        self.persist_attempt(attempts)

                try:
                    packet = {key: value for key, value in data.items() if not key.startswith("_")}
                    if segment in ("passage", "length_repair"):
                        packet["slots"] = [{"slot": data["slots"][0]["slot"]}]
                    if segment == "questions" and packet.get("sentence_index"):
                        packet.pop("frozen_passages", None)
                    for index in range(2):
                        self.wait()
                        if self.deadline is not None:
                            left = self.deadline - monotonic()
                            if left <= 0:
                                raise ProviderError("module_deadline")
                            transport_config = replace(
                                transport_config,
                                deadline_seconds=min(transport_config.deadline_seconds, left),
                            )
                        wire = {}

                        def dispatched(metadata):
                            attempts.append({})
                            record(metadata, "interrupted")

                        wire["_on_dispatch"] = dispatched
                        wire["_on_body"] = attempt_log.wire_body
                        wire["_on_content"] = attempt_log.wire_response
                        wire["_on_headers"] = lambda metadata: record(metadata, "interrupted")
                        outcome = "interrupted"
                        try:
                            raw, model, usage = transport.complete(
                                schema, operation, packet, system, transport_config, wire,
                                adapt_schema=adapt, adapt_wire_schema=review,
                                reading_metadata=True,
                                exchange=self.exchange,
                            )
                            if mandatory_disable and (
                                not wire.get("wire_reasoning")
                                or wire.get("reasoning_control")
                                == "reasoning_observed_despite_disable"
                            ):
                                raise ProviderError("unsupported_parameters", "thinking")
                            outcome = "returned"
                        except ProviderError as exc:
                            outcome = exc.code
                            error = exc
                        finally:
                            if wire.get("request_attempted") is True:
                                if len(attempts) == index:
                                    attempts.append({})
                                record(wire, outcome)
                            self.metadata = {k: v for k, v in wire.items() if not k.startswith("_")}
                            self.metadata.update(
                                inference_attempts=attempts, http_attempts=len(attempts),
                                request_attempted=bool(attempts),
                            )
                        if outcome == "returned":
                            returned = True
                            error = None
                            break
                        assert error is not None
                        alternative = _compatible_alternative(
                            transport_config, wire.get("compatibility_issue"),
                            optional_disable=optional_disable,
                        )
                        has_room = self.compatibility_room is None or self.compatibility_room()
                        if (
                            index or not alternative or not wire.get("request_attempted")
                            or not has_room
                        ):
                            raise error
                        if paced:
                            reservation = reliability.acquire(
                                provider_db, route, spacing, self.deadline, threshold=threshold,
                                probe_cooldown=self.settings.reading_provider_cooldown_seconds,
                                wait=self.wait,
                            )
                        transport_config = alternative
                finally:
                    if paced and (returned or error and error.code in reliability.ROUTE_FAILURES):
                        reliability.report(
                            provider_db, route, spacing, reservation, error,
                            threshold=threshold,
                            cooldown=self.settings.reading_provider_cooldown_seconds,
                            configuration_cooldown=(
                                self.settings.reading_provider_configuration_cooldown_seconds
                            ),
                            base=self.settings.reading_custom_retry_base_seconds,
                            operation=segment or operation,
                            actual_model=self.metadata.get("actual_model"),
                        )
            normalizations = self.metadata.setdefault("normalizations", [])
            if (
                keyed and not review and not passage_only
                and isinstance(raw, dict)
            ):
                questions_map = raw.get("questions")
                if isinstance(questions_map, dict):
                    questions_map = dict(questions_map)
                    if (
                        isinstance(questions_map.get("rationale"), str)
                        and not raw.get("rationale")
                    ):
                        raw = {**raw, "rationale": questions_map.pop("rationale")}
                        normalizations.append("extract_question_rationale")
                    elif "rationale" in questions_map:
                        questions_map.pop("rationale")
                    if "groups" in questions_map:
                        nested = questions_map.pop("groups")
                        if isinstance(nested, dict):
                            groups = list(nested.values())
                        elif isinstance(nested, list):
                            groups = nested
                        else:
                            groups = []
                        if not raw.get("groups"):
                            raw = {**raw, "groups": groups}
                        normalizations.append("extract_question_groups")
                    raw = {**raw, "questions": questions_map}
                if segment == "questions" and not raw.get("rationale"):
                    raw = {**raw, "rationale": "Question rationale omitted."}
                    normalizations.append("fallback_question_rationale")
            if flat_bank and isinstance(raw, dict) and "passages" not in raw:
                slot = data["slots"][0]["slot"]
                raw = {**raw}
                groups = raw.pop("groups", [])
                if groups is None:
                    groups = []
                raw["passages"] = {slot: {"slot": slot, "groups": groups}}
                normalizations.append("attach_groups_to_passage")
            if keyed and not review and not passage_only:
                passages = raw.get("passages") if isinstance(raw, dict) else None
                for spec in data["slots"]:
                    if not isinstance(passages, dict) or spec["slot"] not in passages:
                        continue
                    passage = passages[spec["slot"]]
                    if isinstance(passage, dict) and spec["groups"]:
                        refs = [{"slot": g["ref"]} for g in spec["groups"]]
                        unpacked = _unpack_slots(passage, "groups", refs, "ref")
                        if unpacked is not passage:
                            normalizations.append("unpack_groups")
                            passages[spec["slot"]] = unpacked
            if keyed and not review and operation != "refine" and isinstance(raw, dict):
                raw = _unpack_generation_slots(
                    raw, data["slots"], passage_only=passage_only, records=normalizations,
                )
            return raw, model, usage
        except ProviderError as exc:
            for key, value in exc.metadata.items():
                self.metadata.setdefault(key, value)
            exc.metadata.update({
                key: self.metadata[key]
                for key in ("request_attempted", "http_attempts", "inference_attempts")
                if key in self.metadata
            })
            if exc.parameter:
                self.metadata["error_parameter"] = exc.parameter
                if exc.code == "unsupported_parameters" and exc.parameter in {
                    "thinking", "reasoning_effort", "thinking_budget",
                }:
                    self.metadata["reasoning_control"] = "unsupported"
            raise


@dataclass(frozen=True)
class GenerationResult:
    trace_id: str | None
    module_id: str | None
    reasons: tuple[str, ...]


def _config(ctx):
    """The pinned configuration block sent to every provider operation."""
    return {
        "language": ctx.language,
        "target_band": ctx.blueprint.target_band,
        "skill_version": ctx.skill_version,
        "blueprint_id": ctx.blueprint_id,
        "blueprint_version": ctx.blueprint_version,
        "blueprint_hash": ctx.blueprint_hash,
        "draft_version": ctx.blueprint_version,
    }


def _trace(ctx):
    return {
        "operation": ctx.operation,
        "skill_version": ctx.skill_version,
        "skill_hash": ctx.source_manifest["SKILL.md"],
        "source_hash": ctx.source_hash,
        "source_manifest": dict(ctx.source_manifest),
        "blueprint_version": ctx.blueprint_version,
        "blueprint_hash": ctx.blueprint_hash,
        "competency_version": ctx.blueprint.competency_version,
        "contract_id": SCHEMA_IDS[ctx.operation],
        "contract_version": ctx.skill_version,
        "draft_contract_version": ctx.skill_version,
        "draft_contract_id": f"reading-{ctx.operation}-draft",
    }


def _repair_opportunities(preparation, scope, defects, *, history=()):
    installed = {slot: (id_, family) for slot, id_, family in preparation.selected}
    used = {id_ for _, id_, _ in preparation.selected} | set(preparation.retired)
    by_id = {item.proposal.id: item for item in preparation.pool}
    for defect in defects:
        slot = defect.get("slot_id")
        if slot not in scope:
            continue
        selected = by_id[installed[slot][0]].proposal
        defect["opportunity_id"] = selected.id
        if selected.judgment_proposition and defect["repair_action"] not in {
            "restore_judgment_proposition", "correct_evidence", "correct_answer_and_evidence",
        }:
            defect.update(repair_action="replace_opportunity", editable_fields=None)
        if refinement.pins_answer(defect):
            if history and (before := history[-1]["before"].get(slot)):
                defect["previous_repair_input"] = before
            continue
        defect["alternative_opportunities"] = [
            {"id": a.proposal.id, "concept": a.proposal.concept, "families": a.families}
            for a in preparation.pool
            if a.proposal.id not in used
            and (a.proposal.competency, a.proposal.difficulty)
            == (selected.competency, selected.difficulty)
        ]
    return defects


def _replacement_plan(
    ctx,
    preparation,
    allocations,
    scope,
    *,
    allow_family_change=True,
    previous=None,
):
    """Reuse approved alternatives while pinning unaffected slots and shared banks."""
    items = {a.proposal.id: a for a in preparation.pool}
    selected = [(slot, items[id_], family) for slot, id_, family in preparation.selected]
    targets = [(slot, item, family) for slot, item, family in selected if slot in scope]
    if not targets:
        return None
    target_tasks = {item.proposal.task_id for _, item, _ in targets}
    grouped = target_tasks - {None}
    # Replacing a shared task requires its full membership and the same approved bank.
    target_task = None
    if grouped:
        if len(target_tasks) != 1 or any(
            item.proposal.task_id in grouped and slot not in scope for slot, item, _ in selected
        ):
            return None
        (target_task,) = grouped
        allow_family_change = False
    fixed = [(item, family) for slot, item, family in selected if slot not in scope]
    fixed_ids = {item.proposal.id for item, _ in fixed}

    def label(item, family):
        return (
            item.proposal.competency,
            item.proposal.difficulty,
            family if not allow_family_change else None,
        )

    expected = Counter(label(item, family) for _, item, family in targets)
    first_slot, _, first_family = targets[0]
    bank = None
    if target_task and first_family in MATCHING - {"MATCHING_INFORMATION"}:
        if previous is None:
            return None
        group = next(row["group"] for row in previous["questions"] if row["slot"] == first_slot)
        bank = {
            option["text"] for passage in previous["passages"] for row in passage["groups"]
            if row["ref"] == group for option in row["options"]
        }

    def eligible(item):
        proposal = item.proposal
        if not any(label(item, family) in expected for family in item.families):
            return False
        return bool(proposal.task_id) == bool(target_task) and (
            bank is None or item.verdict.answer in bank
        )

    def admissible(choices):
        replacements = [(item, f) for item, f in choices if item.proposal.id not in fixed_ids]
        return Counter(label(item, f) for item, f in replacements) == expected and (
            not target_task or len({item.proposal.task_id for item, _ in replacements}) == 1
        )

    pool = tuple(a for a in preparation.pool if a.proposal.id in fixed_ids or eligible(a))
    excluded = set(preparation.retired) | {a.proposal.id for _, a, _ in targets}
    try:
        choices = select_opportunities(
            ctx.blueprint,
            allocations[0],
            pool,
            fixed=fixed,
            excluded=excluded,
            admissible=admissible,
            target_count=len(selected),
        )
    except ReadingError:
        return None
    pending = sorted(
        ((a, family) for a, family in choices if a.proposal.id not in fixed_ids),
        key=lambda choice: (choice[0].proposal.id, choice[1]),
    )
    assigned = {}
    for slot, old, family in targets:
        index = next(i for i, (a, f) in enumerate(pending) if label(a, f) == label(old, family))
        assigned[slot] = pending.pop(index)
    positions = [(slot, *assigned.get(slot, (item, family))) for slot, item, family in selected]
    allocation = allocation_for(allocations[0], [(item, family) for _, item, family in positions])
    next_preparation = replace(
        preparation,
        selected=tuple((slot, a.proposal.id, family) for slot, a, family in positions),
        retired=tuple(sorted(excluded)),
    )
    return next_preparation, [allocation], slot_table(ctx, [allocation])


def _maybe_reassign(ctx, preparation, allocations, scope, defects, previous, *, previous_repairs):
    fixed_repairs = {
        item.get("slot_id") for item in defects
        if item["code"] in {"judgment_key_changed", "judgment_proposition_changed"}
    }
    scope = scope - refinement.pinned_answer_slots(defects) - fixed_repairs
    if not scope:
        return None
    defects = [item for item in defects if item.get("slot_id") in scope]
    if not previous_repairs and any(
        item.get("repair_action") == "restore_approved_choice" for item in defects
    ):
        return None
    replace_first = any(
        item.get("repair_action") in {
            "reconstruct_reference", "regenerate_for_competency", "replace_opportunity",
        }
        or item["code"] == "opportunity_answer_changed"
        for item in defects
    )
    if not replace_first and not previous_repairs:
        return None
    trial = _replacement_plan(
        ctx, preparation, allocations, scope, allow_family_change=False, previous=previous,
    ) or _replacement_plan(ctx, preparation, allocations, scope, previous=previous)
    if trial:
        revised, _, _ = trial
        chosen = {slot: (id_, family) for slot, id_, family in revised.selected if slot in scope}
        for item in defects:
            slot = item.get("slot_id")
            if slot in chosen:
                item.update(
                    repair_action="replace_opportunity", editable_fields=None,
                    replacement_opportunity_id=chosen[slot][0], replacement_family=chosen[slot][1],
                )
                item["immutable_fields"] = [
                    field for field in item["immutable_fields"] if field != "allocation"
                ] + ["difficulty_ranges", "minimum_distinct_competencies"]
        attempt_log.record(
            "refine", "opportunity-replacement", data={
                "retired": revised.retired, "selected": revised.selected,
            },
        )
    elif required := next(
        (item for item in defects if item.get("repair_action") == "replace_opportunity"), None,
    ):
        raise DraftFailure(Defect(
            "refinement", "judgment_replacement_unavailable", required["slot_id"],
            expected="Find a compatible reviewed opportunity for this judgment slot.",
            category=FailureCategory.EDUCATIONAL,
        ))
    return trial


def _check_frozen_prose(previous, successor):
    before = {p.slot: (p.title, p.paragraphs) for p in previous.passages}
    after = {p.slot: (p.title, p.paragraphs) for p in successor.passages}
    if before != after:
        changed = sorted(
            ref for ref in before.keys() | after.keys() if before.get(ref) != after.get(ref)
        )
        slot = changed[0]
        raise DraftFailure(Defect("refinement", "refinement_scope", slot))


def _check_refinement(original, successor, scope=(), *, pinned_answers=()):
    candidate = successor.candidate
    if original is None:
        require(candidate.generation.replaces_candidate_id is None, "refinement_lineage")
        return
    before = original.candidate
    require(
        candidate.generation.replaces_candidate_id == before.candidate_id, "refinement_lineage"
    )
    before_index = original.preparation.index if original.preparation else None
    after_index = successor.preparation.index if successor.preparation else None
    if (
        before.public.passages != candidate.public.passages
        or before.public.groups != candidate.public.groups
        or original.sentence_indexes() != successor.sentence_indexes()
        or before_index != after_index
    ):
        raise DraftFailure(Defect("refinement", "refinement_scope", path=("passages",)))
    old_keys = {key.unit_id: key for key in before.private_answers}
    new_keys = {key.unit_id: key for key in candidate.private_answers}
    require(original.questions.keys() == successor.questions.keys(), "refinement_scope")
    for slot, old in original.questions.items():
        new = successor.questions[slot]
        unit_id = old.public["id"]
        fields = ["id", "competency", "difficulty", "passage_id", "task_id"]
        if slot not in scope:
            fields.append("family")
        for field in fields:
            if old.public.get(field) != new.public.get(field):
                raise DraftFailure(Defect(
                    "refinement", "refinement_scope", slot, path=("questions", slot, field),
                ))
        unchanged = old.public == new.public and old_keys[unit_id] == new_keys[unit_id]
        if slot not in scope and not unchanged:
            raise DraftFailure(Defect("refinement", "refinement_scope", slot))
        if slot in pinned_answers:
            old_key, new_key = old_keys[unit_id], new_keys[unit_id]
            if old_key.answer != new_key.answer or old_key.normalization != new_key.normalization:
                raise DraftFailure(Defect(
                    "refinement", "refinement_scope", slot, path=("questions", slot, "answer"),
                    expected="Preserve the frozen private answer and normalization.",
                ))


def _validation_defect(exc, stage, assembly: Assembly, *, category=None):
    if str(exc) == "invalid_judgment_proposition" and (slot := assembly.entity(exc.entity)):
        return DraftFailure(Defect(
            stage, str(exc), slot, path=("questions", slot, "prompt"),
            observed=exc.observed, actual=exc.observed["prompt"], category=category,
        ))
    if str(exc) == "cross_question_leakage" and exc.observed:
        target = assembly.entity(exc.entity)
        clues = [assembly.entity(ref) for ref in exc.observed["clue_units"]]
        # A visible clue can be fixed at its source. When it lives in an
        # immutable option bank the extractive question has to change instead.
        repair = [target] if exc.observed["shared_bank_clue"] else clues
        return DraftFailure(*(
            Defect(stage, str(exc), ref,
                   path=("questions", ref, "prompt") if ref is not None else (),
                   category=category,
                   expected=("Remove the disclosed extract from this item's stem or options."
                             if ref in clues else None),
                   observed={
                "clue_slot": ref if ref in clues else None,
                "affected_slots": [target, *clues],
                "answer_variant": exc.observed["answer_variant"],
                "reason": "A learner-visible question or bank gives away this extract.",
            })
            for ref in repair
        ))
    return DraftFailure(Defect(
        stage, str(exc), assembly.entity(exc.entity), observed=exc.observed, category=category,
    ))


def _review_defects(review, assembly, error):
    code = str(error)
    blocking = [f for f in review.findings if f.severity in REJECTING_SEVERITIES]
    independent = list(independent_review_issues(assembly.candidate, review))
    mechanical = _unresolved_semantic_issues(
        assembly, list(review_prompt_issues(assembly.candidate, review)),
        "blind_prompt_validation", reserve=0, cached_only=True,
    )
    verdicts = {
        "review_disagreement", *("review_" + reason for reason in UNSOLVED_FLAGS.values()),
        *("review_" + finding.dimension for finding in blocking),
        *(str(issue) for issue in (*independent, *mechanical)),
    }
    if code not in verdicts:
        return _validation_defect(error, "review_contract", assembly)
    keys = {key.unit_id: key for key in assembly.candidate.private_answers}
    approved_options = {}
    if assembly.preparation:
        pool = {item.proposal.id: item.verdict.answer for item in assembly.preparation.pool}
        approved_options = {
            slot: pool[opportunity] for slot, opportunity, family in assembly.preparation.selected
            if family in semantic_review.WORDING_FAMILIES
        }
    records = []
    option_ambiguities = {}
    defective_options: dict[str, set[str]] = {}
    for unit in review.units:
        ref = assembly.entity(unit.unit_id)
        if unit.unsolved_reason is not None:
            question = assembly.questions[ref]
            key = keys[unit.unit_id].answer
            keyed_option = next((row for row in unit.option_evaluations if row.option == key), None)
            alternatives = [
                row for row in unit.option_evaluations
                if row.option != key and (row.defensible or row.ambiguous)
            ]
            if (
                unit.unsolved_reason == "ambiguous" and len(alternatives) == 1
                and keyed_option and keyed_option.support == "supported"
                and keyed_option.defensible and not keyed_option.ambiguous
                and question.public["family"] in {"MULTIPLE_CHOICE", "VOCABULARY_IN_CONTEXT"}
            ):
                option_ambiguities[unit.unit_id] = next(
                    choice for choice, row in question.options.items()
                    if row["id"] == alternatives[0].option
                )
            option = option_ambiguities.get(unit.unit_id)
            if option:
                defective_options[unit.unit_id] = {option}
            records.append(Defect(
                "review", "review_" + UNSOLVED_FLAGS[unit.unsolved_reason], ref,
                path=("questions", ref, "options", option) if option else
                ("questions", ref, "prompt"),
                observed={
                    "explanation": unit.explanation,
                    "alternative": alternatives[0].model_dump(),
                } if option else unit.explanation,
                severity=Severity.BLOCKING,
            ))
        elif unit.answer is not None and not matches(keys[unit.unit_id], unit.answer):
            question = assembly.questions[ref]
            option = next(
                (choice for choice, row in question.options.items() if row["id"] == unit.answer),
                unit.answer,
            )
            records.append(Defect(
                "review", "review_disagreement", ref, path=("questions", ref, "answer"),
                observed={
                    "independent_answer": option,
                    **(
                        {"approved_answer": approved_options[ref]}
                        if ref in approved_options else {}
                    ),
                    "explanation": unit.explanation,
                    "anchors": [
                        question.passage.describe_span(span)
                        for span in (unit.evidence.anchors if unit.evidence else ())
                    ],
                },
                expected=(
                    "Make exactly one keyed option express the approved answer in context."
                    if ref in approved_options else None
                ),
                severity=Severity.BLOCKING,
            ))
    for issue in (*independent, *mechanical):
        ref = assembly.entity(issue.entity)
        question = assembly.questions[ref]
        observed = dict(issue.observed or {})
        option = next(
            (ref for ref, row in question.options.items() if row["id"] == observed.get("option")),
            None,
        )
        if option and str(issue) == "review_distractor":
            defective_options.setdefault(issue.entity, set()).add(option)
        field = {"review_synthesis": "evidence", "review_extract_variants": "answer"}.get(
            str(issue), "prompt",
        )
        path = ("questions", ref, "options", option) if option else ("questions", ref, field)
        evidence = next(unit.evidence for unit in review.units if unit.unit_id == issue.entity)
        if evidence is not None:
            observed["anchors"] = [question.passage.describe_span(span)
                                   for span in evidence.anchors]
        clue = assembly.entity(observed.get("clue_unit"))
        if clue:
            observed.update(clue_slot=clue, affected_slots=[ref, clue])
        for target in (ref, clue) if clue else (ref,):
            records.append(Defect(
                "review", str(issue), target,
                path=path if target == ref else ("questions", target, "prompt"),
                observed=observed, severity=Severity.BLOCKING,
            ))
    def finding_slots(id_):
        members = [slot for slot, q in assembly.questions.items() if q.public.get("task_id") == id_]
        return members or [assembly.entity(id_) or "module"]

    for finding in blocking:
        if finding.dimension in {"distractors", "reference"}:
            field = "options"
        elif finding.dimension in {"synthesis", "evidence"}:
            field = "evidence"
        else:
            field = "prompt"
        observed = {
            "reason": finding.reason,
            "affected_ids": finding.affected_ids,
            "affected_slots": list(dict.fromkeys(
                slot for id_ in finding.affected_ids for slot in finding_slots(id_)
            )),
            "evidence_identifiers": finding.evidence_ids,
            "relationship": finding.relationship,
            **finding.model_dump(include={
                "scope", "intended_difficulty", "estimated_difficulty", "reading_operation",
            }, exclude_none=True),
        }
        for identifier in finding.affected_ids:
            option = (
                option_ambiguities.get(identifier) if finding.dimension == "ambiguity" else None
            )
            options = [option] if option else []
            if finding.dimension == "distractors":
                options = sorted(defective_options.get(identifier, ()))
            for ref in finding_slots(identifier):
                root = ("questions" if ref.startswith("q-") else "passages", ref)
                paths = [(*root, "options", choice) for choice in options] or [(*root, field)]
                records.extend(
                    Defect(
                        "review", "review_" + finding.dimension, ref, path=path, observed=observed,
                        category=FailureCategory.EDUCATIONAL, severity=Severity(finding.severity),
                    )
                    for path in paths
                )
    return DraftFailure(*sorted(records, key=lambda row: row.code != code), complete=True)


@traced
def _check_bank_compatibility(db, config, module_id):
    row = db.execute(
        "SELECT reading_module_compatible(m, %s) AS compatible FROM reading_modules m WHERE id=%s",
        (config, module_id),
    ).fetchone()
    if not row or not row["compatible"]:
        raise DraftFailure(Defect("bank_acceptance", "configuration"))


@traced
def _approve(
    db, assembly, semantic, provenance, config, module_id, *, review, ctx, allocations,
    counterpart=None,
):
    candidate = assembly.candidate
    public = candidate.public
    pinned = configuration.AssessmentConfig.model_validate(config.obj)
    configuration.check_context(pinned, public.blueprint_id, ctx)
    if assembly.preparation is None:
        raise DraftFailure(Defect("bank_acceptance", "missing_question_preflight"))
    validate_revision(ctx.blueprint, allocations)
    indexes = assembly.sentence_indexes()
    try:
        _validate_candidate_gates(assembly, ctx, allocations, cached_only=True)
    except ReadingError as exc:
        raise _validation_defect(exc, "educational_validation", assembly) from None
    issues: list[ReadingError] = []
    try:
        validate_review(candidate, review, sentence_indexes=indexes, semantic_issues=issues)
        _require_semantic_checks(
            assembly, issues, "blind_prompt_validation", reserve=0, cached_only=True,
        )
    except ReadingError as exc:
        raise _review_defects(review, assembly, exc) from None
    try:
        with db.transaction():
            # Serialize acceptance per language so a concurrent candidate sees the same bank.
            db.execute(
                "SELECT pg_advisory_xact_lock(%s,%s)",
                (14270823, 1),
            )
            archived = bank_comparison.accepted_rows(db, public.language)
            originals = [PublicModule.model_validate(row["public_module"]) for row in archived]
            duplicate = check_duplicates(
                public, originals, None,
                **bank_comparison.approval_comparisons(
                    candidate, counterpart, archived, provenance, semantic,
                ),
            )
            bank_comparison.check_counterpart(candidate, counterpart, provenance)
            checks = {**asdict(duplicate), "pair_reviews": provenance.get("pair_reviews", {})}
            provenance["stages"].update(duplicate_check="passed", bank_acceptance="passed")
            changed = db.execute(
                """UPDATE reading_modules SET status='accepted',accepted_at=now(),
                   candidate=NULL,public_module=%s,frozen_keys=%s,module_hash=%s,
                   passage_hashes=%s,semantic_clusters=%s,duplicate_checks=%s,provenance=%s
                   WHERE id=%s AND status='validating'""",
                (
                    Jsonb(public.model_dump()),
                    Jsonb([key.model_dump() for key in candidate.private_answers]),
                    duplicate.module_hash,
                    duplicate.passage_hashes,
                    duplicate.clusters,
                    Jsonb(checks),
                    Jsonb(provenance),
                    module_id,
                ),
            )
            if changed.rowcount != 1:
                raise DraftFailure(Defect("bank_acceptance", "bank_write_failed"))
            _check_bank_compatibility(db, config, module_id)
            attempt_log.record(
                "approval", "gates-passed", status="passed", data={
                    "module_id": module_id, "stages": provenance["stages"],
                    "duplicates": checks,
                },
            )
    except DatabaseError:
        raise DraftFailure(Defect("bank_acceptance", "bank_write_failed")) from None


def _review_projection(assembly, skill_version):
    projection = assembly.public_projection()
    configuration.require_active_skill(skill_version)
    for row, passage in zip(projection["passages"], assembly.passages.values(), strict=True):
        row["sentences"] = annotated_passage(
            {ref: paragraph["text"] for ref, paragraph in passage.paragraphs.items()},
            index=passage.sentences,
        )
        row["sentence_ids"] = list(passage.sentences)
        if assembly.preparation:
            row["passage_version"] = assembly.preparation.index.version
    for item in projection["questions"]:
        mode = preflight.evidence_scope(item)
        refs = next(row["paragraphs"] for row in projection["passages"]
                    if row["slot"] == item["passage"])
        item["reading_scope"] = {
            "mode": mode,
            "paragraph_refs": [p["ref"] for p in refs] if mode == "whole_passage" else [],
        }
        if item["family"] == "REFERENCE_IDENTIFICATION":
            question = assembly.questions[item["slot"]]
            span = question.public["response"]["expression"]
            expression = item["expression"]
            source = question.passage.paragraphs[expression["paragraph"]]["text"]
            expression["highlighted_paragraph"] = preflight.highlight(
                source, span["start"], span["end"],
            )

    return projection


def _blind_review_fingerprint(assembly):
    return refinement.fingerprint({
        "passage_version": assembly.preparation.index.version,
        "public": assembly.candidate.public.model_dump(mode="json"),
        "keys": [key.model_dump(mode="json") for key in assembly.candidate.private_answers],
    })


def _bypass_blind_review(assembly):
    """Build a local passing review from authored keys when blind review is bypassed."""
    candidate = assembly.candidate
    units = {unit.id: unit for unit in candidate.public.scoring_units}
    groups = {group.id: group for group in candidate.public.groups}
    keys = {key.unit_id: key for key in candidate.private_answers}
    reviewed = []
    for unit_id, key in keys.items():
        unit = units[unit_id]
        if isinstance(key.answer, list) and key.normalization is not None:
            answer, equivalents = key.answer[0], list(key.answer[1:8])
        else:
            answer, equivalents = str(key.answer), []
        options = options_for(unit, groups)
        evaluations = []
        for option in options:
            selected = option.id == answer
            evaluations.append({
                "option": option.id,
                "support": "supported" if selected else "contradicted",
                "defensible": selected,
                "partially_correct": False,
                "ambiguous": False,
                "explanation": (
                    "Bypassed blind review follows the authored answer key."
                    if selected else "Bypassed blind review keeps the option incorrect."
                ),
                **({} if selected else {"distractor_check": {
                    "ruled_out": True,
                    "evidence_sentence_ids": [],
                    "plausible": True,
                    "difficulty_appropriate": True,
                    "grammatical": True,
                    "semantic": True,
                }}),
            })
        row = {
            "unit_id": unit_id,
            "answer": answer,
            "evidence": key.evidence.model_dump(),
            "explanation": "Bypassed blind review follows the authored answer key.",
            "equivalent_answers": equivalents,
            "ambiguous": False,
            "unanswerable": False,
            "external_knowledge": False,
            "option_evaluations": evaluations,
        }
        if unit.competency == "R09":
            paragraphs = list(dict.fromkeys(
                span.paragraph_id for span in key.evidence.anchors
            ))
            if len(paragraphs) < 2:
                raise DraftFailure(Defect(
                    "review_contract", "review_synthesis_context", unit_id,
                    expected="Bypassed blind review requires evidence from two paragraphs.",
                ))
            row["synthesis"] = {
                "requires_combination": True,
                "contributions": [
                    {
                        "paragraph": paragraph,
                        "contribution": (
                            f"Bypassed blind review uses authored evidence from {paragraph}."
                        ),
                    }
                    for paragraph in paragraphs
                ],
                "explanation": "Bypassed blind review combines the authored evidence paragraphs.",
            }
        reviewed.append(row)
    return Review.model_validate({
        "contract_id": "reading-module-review",
        "contract_version": candidate.contract_version,
        "units": reviewed,
        "quality": dict.fromkeys(
            ("cefr_plausible", "competency_fit", "distractors_plausible",
             "free_of_cross_item_leakage", "fair_and_accessible", "topic_and_genre_fit",
             "writing_burden_appropriate", "passages_independent"),
            True,
        ),
        "findings": [],
        "evidence_provenance": [
            {"unit_id": unit_id, "source": "reviewer_selected"} for unit_id in keys
        ],
    })


def _checkpoint_blind_review(provenance, assembly, review):
    provenance["completed_blind_review"] = {
        "fingerprint": _blind_review_fingerprint(assembly),
        "review": review.model_dump(),
    }


def _cached_blind_review(provenance, assembly, warnings):
    cached = provenance.get("completed_blind_review") or {}
    if cached.get("fingerprint") != _blind_review_fingerprint(assembly):
        return None
    try:
        review = Review.model_validate(cached.get("review"))
        validate_review(
            assembly.candidate, review, warnings=warnings,
            sentence_indexes=assembly.sentence_indexes(),
        )
    except (ValidationError, ReadingError):
        warnings.clear()
        return None
    return review


def _validate_response(schema, normalized, *, records=(), review_feedback=False):
    for item in records:
        if isinstance(item, dict):
            item["validation_passed"] = False
    try:
        output = (preflight.partial_response(schema, normalized)
                  if schema in {preflight.SuitabilityResponse, preflight.FeasibilityResponse,
                                preflight.OpportunityReviewResponse}
                  else semantic_review.ENVELOPES.get(schema, schema).model_validate(normalized))
    except ValidationError as exc:
        raise DraftFailure(
            *schema_defects(schema, exc, "draft_schema", with_types=review_feedback, detailed=True)
        ) from None
    if not isinstance(output, preflight.PartialResponse) and re.search(
        r"\\u00(?:0[0-8bef]|1[0-9a-f])", output.model_dump_json(),
    ):
        raise DraftFailure(Defect("draft_schema", "invalid_control_character"))
    for item in records:
        if isinstance(item, dict):
            item["validation_passed"] = True
    return output


def _unresolved_semantic_issues(assembly, issues, stage, *, reserve, cached_only):
    if not issues:
        return []
    preparation = assembly.preparation
    if preparation is None or preparation.adjudicator is None:
        return issues
    units = {unit.id: unit for unit in assembly.candidate.public.scoring_units}
    keys = {key.unit_id: key for key in assembly.candidate.private_answers}
    cases = []
    for issue in issues:
        unit, key = units[issue.entity], keys[issue.entity]
        slot = assembly.entity(unit.id)
        observed = issue.observed or {}
        clue_ids = observed.get("clue_units", [])
        if observed.get("clue_unit"):
            clue_ids = [observed["clue_unit"]]
        groups = [group.model_dump() for group in assembly.candidate.public.groups
                  if group.id == unit.task_id]
        evidence = [
            assembly.questions[slot].passage.describe_span(span)
            for span in key.evidence.anchors
        ]
        rules = {
            "count_variant": "A simple quantity question must accept the full count alone.",
            "invalid_judgment_proposition": "The stem must be a declarative proposition.",
            "cross_question_leakage": "Another visible item must not give away this answer.",
            "review_leakage": "Another visible item must not give away this answer.",
            "review_ambiguity": "The stem and options must ask for one unambiguous reading.",
            "review_unanswerable": "The keyed option must answer the actual stem.",
        }
        cases.append(adjudication.Case(
            Defect(stage, str(issue), slot, observed=observed, expected=rules[str(issue)]),
            {"question": unit.model_dump(), "answer": observed.get("answer_variant", key.answer),
             "evidence": evidence, "groups": groups,
             "clue_questions": [units[ref].model_dump() for ref in clue_ids]},
            tuple({ref for span in evidence for ref in span["sentence_ids"]}),
        ))
    grants = preparation.adjudicator.approve(
        preparation.index, cases, reserve=reserve, cached_only=cached_only,
    )
    return [issue for issue, case in zip(issues, cases, strict=True) if case.key not in grants]


def _require_semantic_checks(assembly, issues, stage, *, reserve, cached_only):
    remaining = _unresolved_semantic_issues(
        assembly, issues, stage, reserve=reserve, cached_only=cached_only,
    )
    if remaining:
        raise remaining[0]


def _validate_candidate_gates(assembly, ctx, allocations, *, reserve=0, cached_only=False):
    issues: list[ReadingError] = []
    validate_candidate(
        assembly.candidate, ctx, allocations, sentence_indexes=assembly.sentence_indexes(),
        semantic_issues=issues,
    )
    _require_semantic_checks(
        assembly, issues, "educational_validation", reserve=reserve, cached_only=cached_only,
    )


def _validate_assembly(
    assembly: Assembly, ctx, allocations, provenance, operation, *, reserve=0, cached_only=False,
) -> Assembly:
    records: list[dict] = []
    candidate = normalize_count_variants(assembly.candidate, records)
    for record in records:
        record.update(operation=operation, validation_passed=False)
    provenance.setdefault("normalizations", []).extend(records)
    assembly = replace(assembly, candidate=candidate)
    try:
        _validate_candidate_gates(
            assembly, ctx, allocations, reserve=reserve, cached_only=cached_only,
        )
    except ReadingError as exc:
        raise _validation_defect(exc, "educational_validation", assembly) from None
    for record in records:
        record["validation_passed"] = True
    return assembly


def _validate_independent_review(
    assembly: Assembly, review: Review, ctx, allocations, warnings, provenance, *, reserve=0,
) -> Assembly:
    candidate = assembly.candidate
    indexes = assembly.sentence_indexes()
    records: list[dict] = []
    enriched = approve_short_answer_variants(candidate, review, records)
    issues: list[ReadingError] = []
    validate_review(enriched, review, warnings=warnings, sentence_indexes=indexes,
                    semantic_issues=issues)
    assembly = replace(assembly, candidate=enriched)
    if records:
        try:
            _validate_candidate_gates(assembly, ctx, allocations, reserve=reserve)
        except ReadingError as exc:
            raise _validation_defect(
                exc, "educational_validation", assembly, category=FailureCategory.EDUCATIONAL,
            ) from None
    _require_semantic_checks(
        assembly, issues, "blind_prompt_validation", reserve=reserve, cached_only=False,
    )
    if records:
        provenance.setdefault("normalizations", []).extend(records)
        attempt_log.record("review", "independent-short-answer-variants", data=records)
    return assembly


def _check_review_contract(draft, profile):
    if not profile.severity_findings:
        return
    dumped = draft.model_dump()
    quality_issues = review_quality_issues(dumped["quality"], dumped["findings"])
    if quality_issues:
        flags = dumped["quality"]
        for code in quality_issues:
            flag = code.removeprefix("review_quality_")
            flags[flag] = not flags[flag]
        draft.quality = draft.quality.model_copy(update=flags)
    issues = review_contract_issues(dumped["findings"])
    if issues:
        attempt_log.record("review", "contract-advisories", data={
            "issues": issues, "finding_count": len(dumped["findings"]),
        }, section="Reviews")


def _assemble_review(draft, assembly, skill_version, evidence_provenance):
    evidence_provenance.clear()
    try:
        review = assemble_review(draft, assembly, evidence_provenance=evidence_provenance)
        validate_review_contract(
            assembly.candidate, review,
            sentence_indexes=assembly.sentence_indexes() if assembly.preparation else None,
        )
        return review
    except DraftFailure:
        raise
    except ValidationError as exc:
        raise DraftFailure(*schema_defects(Review, exc, "canonical_schema")) from None
    except ReadingError as exc:
        raise _validation_defect(exc, "review_contract", assembly) from None


def _log_review(assembly, review, provenance):
    candidate = assembly.candidate
    keys = {item.unit_id: item for item in candidate.private_answers}
    attempt_log.record("review", "independent-answers", status="completed", data=[
        {
            **unit.model_dump(),
            "author_answer": keys[unit.unit_id].answer,
            "key_agreement": unit.answer is not None and matches(keys[unit.unit_id], unit.answer),
            "evidence_validation": "passed" if unit.evidence is not None else "unavailable",
        }
        for unit in review.units
    ], section="Independent answers")
    attempt_log.record("review", "canonical-review", data=review, section="Reviews")
    prompt_issues = _unresolved_semantic_issues(
        assembly, list(review_prompt_issues(assembly.candidate, review)),
        "blind_prompt_validation", reserve=0, cached_only=True,
    )
    dependencies = refinement.dependency_links(assembly, review, prompt_issues=prompt_issues)
    provenance["question_dependencies"] = dependencies
    attempt_log.record("review", "question-dependencies", data={
        "validated_slots": list(assembly.questions), "relationships": dependencies,
    }, section="Reviews")


def _log_refinement(before, after, scope):
    original = {question.slot: question.model_dump() for question in before.questions}
    revised = {question.slot: question.model_dump() for question in after.questions}
    attempt_log.record(
        "refine", "refinement-validated", status="passed",
        data={
            "scope": sorted(scope),
            "changes": [
                {"slot": slot, "before": original[slot], "after": revised[slot]}
                for slot in sorted(scope)
            ],
            "unchanged_slots": sorted(original.keys() - scope),
            "frozen_passage_fingerprint": sha256(
                before.passages[0].model_dump_json().encode()
            ).hexdigest(),
            "requires_fresh_review": True,
        },
        section="Refinement",
    )


def _log_refinement_review(previous_defects, current_defects=()):
    prior = {(defect["code"], defect.get("entity")) for defect in previous_defects}
    remaining = {(defect.code, defect.entity) for defect in current_defects}
    attempt_log.record(
        "refine", "fresh-review-decision", status="rejected" if remaining else "passed",
        data={
            "original_defects_resolved": not prior.intersection(remaining),
            # Report the fresh review's record, not the pre-refinement snapshot.
            # The latter contains the old answer and becomes misleading after a repair.
            "remaining_original_defects": [
                defect.record() for defect in current_defects
                if (defect.code, defect.entity) in prior
            ],
            "new_blocking_defects": [
                defect.record() for defect in current_defects
                if (defect.code, defect.entity) not in prior
            ],
        },
        section="Refinement",
    )


def _freeze_review_input(snapshot, allocations, slots, assembly, draft, examples, counterpart):
    return {
        "config": snapshot.obj,
        "allocations": [allocation.model_dump(mode="json") for allocation in allocations],
        "slots": slots,
        "draft": draft.model_dump(mode="json"),
        "preparation": {
            **assembly.preparation.index.packet(),
            "opportunity_version": preflight.OPPORTUNITY_VERSION,
            "pool": [row.model_dump() for row in assembly.preparation.pool],
            "selected": [list(row) for row in assembly.preparation.selected],
            "retired": list(assembly.preparation.retired),
            "allocation_fallback_reason": assembly.preparation.allocation_fallback_reason,
        } if assembly.preparation else None,
        "examples": examples,
        "counterpart": {
            key: counterpart.get(key)
            for key in ("public_module", "frozen_keys", "semantic_clusters", "duplicate_checks")
        } if counterpart else None,
        "passages": [
            {
                "slot": slot,
                "public": passage.public,
                "paragraphs": list(passage.paragraphs.items()),
                "groups": list(passage.groups.items()),
                "headings": [
                    (ref, list(options.items())) for ref, options in passage.headings.items()
                ],
            }
            for slot, passage in assembly.passages.items()
        ],
        "questions": [
            {
                "slot": slot,
                "passage_id": question.passage.public["id"],
                "public": question.public,
                "options": list(question.options.items()),
            }
            for slot, question in assembly.questions.items()
        ],
    }


def _restore_assembly(candidate: Candidate, frozen: dict, adjudicator=None) -> Assembly:
    passages = {}
    preparation = None
    if stored := frozen.get("preparation"):
        require(stored.get("opportunity_version") == preflight.OPPORTUNITY_VERSION,
                "incompatible_opportunity_artifact")
        index = FrozenPassageIndex.restore(frozen["draft"]["passages"][0], stored)
        preparation = preflight.Preparation(
            index,
            tuple(preflight.ApprovedOpportunity.model_validate(row) for row in stored["pool"]),
            tuple(tuple(row) for row in stored["selected"]), tuple(stored["retired"]),
            adjudicator=adjudicator,
            allocation_fallback_reason=stored.get("allocation_fallback_reason"),
        )
    for entry in frozen["passages"]:
        paragraphs = dict(entry["paragraphs"])
        if list(paragraphs.values()) != entry["public"]["paragraphs"]:
            raise DraftFailure(Defect(
                "reference_resolution", "invalid_span", entry["slot"],
                path=("review_input", "passages", entry["slot"], "paragraphs"),
                observed={"classification": "passage_version_mismatch",
                          "passage_id": entry["public"]["id"]},
            ))
        source = {**entry["public"], "slot": entry["slot"], "paragraphs": [
            {"ref": ref, "text": paragraph["text"]} for ref, paragraph in paragraphs.items()
        ]}
        if preparation and not preparation.index.matches(source):
            raise DraftFailure(Defect(
                "reference_resolution", "passage_version_mismatch", entry["slot"],
            ))
        passages[entry["slot"]] = PassageRefs(
            public=entry["public"],
            paragraphs=paragraphs,
            groups=dict(entry["groups"]),
            headings={ref: dict(options) for ref, options in entry["headings"]},
            sentences=preparation.index.sentences if preparation else sentence_index(
                {ref: paragraph["text"] for ref, paragraph in paragraphs.items()}
            ),
        )
    by_id = {passage.public["id"]: passage for passage in passages.values()}
    questions = {
        entry["slot"]: QuestionRefs(
            passage=by_id[entry["passage_id"]],
            public=entry["public"],
            options=dict(entry["options"]),
        )
        for entry in frozen["questions"]
    }
    public = PublicModule.model_validate({
        **candidate.public.model_dump(),
        "passages": [passage.public for passage in passages.values()],
        "groups": [group for passage in passages.values() for group in passage.groups.values()],
        "scoring_units": [question.public for question in questions.values()],
    })
    require(public == candidate.public, "recovery_assembly_mismatch")
    assembly = Assembly(candidate, passages, questions, preparation)
    if preparation is not None:
        draft = scoped.GenerationResponse.model_validate(frozen["draft"])
        expected = tuple((q["slot"], q["opportunity_id"], q["family"])
                         for slot in frozen["slots"] for q in slot["questions"])
        require(preparation.selected == expected, "recovery_allocation_mismatch")
        preparation.check_answers(draft, cached_only=True)
        verify_restored_references(draft, assembly)
    else:
        raise ReadingError("incompatible_opportunity_artifact")
    return assembly


@traced
@llm_log.workflow("reading")
def resume_review(
    db, module_id: str, content: ContentProvider, *, semantic=None, candidate_id_factory=uuid4,
):
    """Resume a pending candidate using a dedicated autocommit connection."""
    if not db.autocommit:
        raise ValueError("Reading recovery requires an autocommit connection")
    llm_log.bind(module_id=str(module_id), operation="review")
    # The lock lives for the connection, including during provider calls. No
    # transaction or time-based lease is needed, and PostgreSQL releases it
    # when a crashed worker's connection closes.
    lock_key = (14270825, str(module_id))
    row = db.execute(
        "SELECT pg_try_advisory_lock(%s, hashtext(%s)) AS locked", lock_key,
    ).fetchone()
    if not row["locked"]:
        return None
    try:
        return _resume_claimed(
            db, module_id, content, semantic=semantic, candidate_id_factory=candidate_id_factory,
        )
    finally:
        if not db.closed:
            db.execute("SELECT pg_advisory_unlock(%s, hashtext(%s))", lock_key)


def _resume_claimed(db, module_id, content, *, semantic, candidate_id_factory):
    row = db.execute(
        """SELECT language, blueprint_id, blueprint_version, blueprint_hash, skill_version,
                  candidate, provenance, generated_at
           FROM reading_modules
           WHERE id=%s AND status='validating' AND provenance->>'outcome'='review_pending'
           AND coalesce(
               (provenance->'recovery'->>'next_eligible_at')::timestamptz, now()
           ) <= now()""",
        (module_id,),
    ).fetchone()
    if row is None:
        return None
    provenance = row["provenance"]
    settings = get_settings()
    journal = attempt_log.AttemptLog.find(
        settings.reading_attempt_log_directory, provenance["attempt_log_id"],
        credential_secrets(settings),
    )
    if not journal.acquire(blocking=False):
        return None
    token = attempt_log.CURRENT.set(journal)
    try:
        if journal.status == "running":
            journal.finish("interrupted")
        journal.event(
            "attempt", "recovery-started", status="running",
            data={"module_id": str(module_id), "configuration": provenance["stage_configuration"]},
        )
        return _resume_candidate(db, module_id, content, row, semantic, candidate_id_factory)
    except BaseException as exc:
        if not isinstance(exc, OSError) and journal.status == "running":
            journal.finish("interrupted")
        raise
    finally:
        journal.close()
        attempt_log.CURRENT.reset(token)


def _resume_candidate(db, module_id, content, row, semantic, candidate_id_factory):
    provenance = row["provenance"]
    bypass_blind_review = provenance.get("bypass_blind_review", False)
    meta = provenance.setdefault("recovery", {})
    frozen = provenance.get("review_input")
    settings = get_settings()
    budgets = provenance["budgets"]
    max_attempts = budgets["recovery_attempts"]
    attempt = int(meta.get("attempts", 0))
    review_record = {"status": "inconclusive"}
    deadline = monotonic() + (
        datetime.fromisoformat(budgets["deadline_at"]) - datetime.now(UTC)
    ).total_seconds()
    reservation_size = getattr(content, "max_http_attempts_per_operation", 1)
    claim_http_start = provenance.get("request_budget_used", 0)

    def persist(status="validating", *, duplicate_checks=None):
        db.execute(
            """UPDATE reading_modules SET status=%s,provenance=%s,blind_review=%s,
                      duplicate_checks=coalesce(%s,duplicate_checks) WHERE id=%s""",
            (status, Jsonb(provenance), Jsonb(review_record), duplicate_checks, module_id),
        )

    def fail(
        outcome, category, code, *, retry=False, delay=None, duplicate_checks=None,
        operation="review", defects=(),
    ):
        meta.update(last_failure_category=category.value, last_failure_code=code)
        source = (frozen or {}).get("draft", {})
        records = feedback_records(
            defects or (Defect(operation, code, category=category),),
            source.get("passages", []), source.get("questions", []),
        )
        event = {
            "stage": operation, "operation": operation, "code": code,
            "category": category.value, "attempt": meta.get("attempts", 0), "terminal": not retry,
            "defects": records,
        }
        provenance.setdefault("recovery_events", []).append(event)
        attempt_log.record(operation, "recovery-rejected", code=code, status="rejected",
                           data=event, section="Rejection reasons")
        if retry:
            if delay is None:
                delay = min(300, 15 * 2 ** max(0, meta["attempts"] - 1))
            meta.update(
                status="pending",
                next_eligible_at=(datetime.now(UTC) + timedelta(
                    seconds=min(delay, max(0, deadline - monotonic())),
                )).isoformat(),
            )
            provenance["outcome"] = "review_pending"
            adjudication.finish(provenance, "review_pending", str(module_id))
            persist(duplicate_checks=duplicate_checks)
        else:
            meta.update(status="terminal", outcome=outcome, next_eligible_at=None)
            provenance.update(outcome=outcome, defects=records)
            for passage in provenance.get("passage_verdicts", []):
                passage["module_outcome"] = outcome
                passage["outcome"] = "rejected"
                passage["reasons"] = [{**event, "scope": "module"}]
            adjudication.finish(provenance, outcome, str(module_id))
            persist("rejected", duplicate_checks=duplicate_checks)
        attempt_log.current().finish(
            "pending" if retry else "rejected",
            reason=None if retry else code,
            provenance=provenance,
        )
        llm_log.event("recovery_outcome", outcome=outcome, code=code, category=category.value)
        return GenerationResult(None, module_id, (code,))

    configuration.require_active_skill(row["skill_version"])

    if monotonic() >= deadline:
        return fail("recovery_exhausted", FailureCategory.BUDGET, "module_deadline")
    if (
        isinstance(content, ConfiguredContent) and provenance.get("stage_configuration")
        and provenance["stage_configuration"] != _stage_pins(
            content.settings, require_credentials=content.require_credentials,
        )
    ):
        return fail(
            "review_pending", FailureCategory.EXECUTION, "stage_configuration_changed",
            retry=True, delay=settings.reading_provider_configuration_cooldown_seconds,
        )
    if provenance.get("semantic_required") and semantic is None:
        return fail(
            "review_pending", FailureCategory.EXECUTION, "semantic_provider_unavailable",
            retry=True, delay=settings.reading_provider_configuration_cooldown_seconds,
        )
    if attempt >= max_attempts or meta.get("status") == "exhausted":
        if meta.get("unresolved_educational_defect"):
            meta["refinement_state"] = "budget_exhausted"
            return fail(
                "recovery_educational_rejection", FailureCategory.EDUCATIONAL,
                meta["unresolved_educational_defect"],
            )
        return fail("recovery_exhausted", FailureCategory.BUDGET, "recovery_budget_exhausted")

    meta.update(
        attempts=attempt + 1, claims=meta.get("claims", attempt) + 1, status="claimed",
        last_recovery_at=datetime.now(UTC).isoformat(),
        first_pending_at=meta.get("first_pending_at", row["generated_at"].isoformat()),
    )
    persist()

    language = row["language"]
    blueprint_id = row["blueprint_id"]
    skill_version = row["skill_version"]
    llm_log.bind(language=language, blueprint=blueprint_id)
    llm_log.event("recovery_started", original_trace_id=provenance.get("trace_id"))
    if not frozen:
        return fail("recovery_unrecoverable", FailureCategory.STRUCTURAL, "missing_recovery_input")
    if not frozen.get("preparation"):
        return fail(
            "recovery_unrecoverable", FailureCategory.STRUCTURAL, "missing_question_preflight",
        )
    try:
        snapshot = Jsonb(frozen["config"])
        expected, by_band = configuration.load_current(language)
        config = configuration.resolve(snapshot.obj, language, RUBRIC, expected=expected).config
        candidate = Candidate.model_validate(row["candidate"])
        require(
            config.skill_version == skill_version == candidate.skill_version
            and config.blueprint_version == row["blueprint_version"]
            and config.blueprint_version == candidate.public.blueprint_version
            and config.blueprint_hashes[blueprint_id] == row["blueprint_hash"]
            and candidate.public.blueprint_id == blueprint_id
            and candidate.public.language == language,
            "incompatible_configuration",
        )
        contexts = by_band[blueprint_id]
        for context in contexts.values():
            configuration.check_context(config, blueprint_id, context)
        ctx = contexts["generate"]
        adjudicator = adjudication.Adjudicator(
            provenance, ctx.blueprint.model_dump(), checkpoint=persist,
            candidate_id=str(module_id),
        )
        allocations = [Allocation.model_validate(item) for item in frozen["allocations"]]
        require(slot_table(ctx, allocations) == frozen["slots"], "recovery_allocation_mismatch")
        assembly = _restore_assembly(candidate, frozen, adjudicator)
        assembly = _validate_assembly(
            assembly, ctx, allocations, provenance, "recovery", cached_only=True,
        )
        if candidate != assembly.candidate:
            candidate = assembly.candidate
            with db.transaction():
                db.execute(
                    "UPDATE reading_modules SET candidate=%s WHERE id=%s",
                    (Jsonb(candidate.model_dump()), module_id),
                )
                persist()
        projection = _review_projection(assembly, skill_version)
    except DraftFailure as exc:
        return fail(
            "recovery_unrecoverable", FailureCategory.STRUCTURAL, "invalid_recovery_input",
            defects=exc.defects,
        )
    except (HTTPException, KeyError, ValueError, TypeError):
        return fail("recovery_unrecoverable", FailureCategory.STRUCTURAL, "invalid_recovery_input")

    profile = for_skill(skill_version)
    review_context = contexts["review"]
    families = {family for allocation in allocations for family in allocation.families}
    data = {"public": projection}
    if meta.get("review_defects"):
        data["defects"] = meta["review_defects"]
    refinement_history = provenance.setdefault("refinement_history", [])
    if isinstance(content, ConfiguredContent):
        content.db = db
        content.deadline = deadline

    counts = provenance.setdefault("call_counts", {})
    review_limit = min(
        profile.max_review_attempts, settings.reading_independent_review_attempts,
        budgets["stage_attempt_limits"]["review"],
    )

    def remaining_reviews():
        return max(0, review_limit - counts.get("review", 0) + meta.get("review_attempt_base", 0))

    calls = provenance.setdefault("calls", [])
    http_limit = budgets["http"]
    evidence_provenance: dict[str, str] = {}

    def budget_room(count):
        return (
            provenance.get("content_operations", 0) + count
            <= budgets["operations"]
            and provenance.get("request_budget_used", 0) + count * reservation_size <= http_limit
        )

    def room(count):
        return budget_room(count) and monotonic() < deadline

    def exhausted():
        return fail("recovery_exhausted", FailureCategory.BUDGET, "recovery_budget_exhausted")

    def defer_provider(defect):
        call = calls[-1]
        code = defect.code
        category = defect.classified().category or FailureCategory.EXECUTION
        if code in reliability.ROUTE_BLOCKED:
            if provenance["request_budget_used"] == claim_http_start:
                meta["attempts"] = attempt
            delay = max(1, reliability.retry_after(call.get("retry_after")))
        elif code == "rate_limit":
            delay = max(
                settings.reading_provider_cooldown_seconds,
                reliability.retry_after(call.get("retry_after")),
            )
        elif code in PERMANENT_ERRORS:
            delay = settings.reading_provider_configuration_cooldown_seconds
        else:
            delay = None
        retry = call["segment"] != "review" or remaining_reviews() > 0
        return fail(
            "review_pending" if retry else "recovery_exhausted", category, code,
            retry=retry, delay=delay, operation=call["segment"],
        )

    def ask(context, schema, data, *, previous=None, scope=None):
        configuration.check_context(config, blueprint_id, context)
        operation = context.operation
        segment = data.get("segment", operation)
        reserve = data.get("_http_reserve", 2 if operation == "refine" else 0)
        if not room(1 + reserve):
            raise DraftFailure(Defect("budget", "call_budget"))
        counts[segment] = counts.get(segment, 0) + 1
        trace_counts = provenance.setdefault("trace_call_counts", {})
        trace_counts[segment] = trace_counts.get(segment, 0) + 1
        provenance["request_budget_used"] = (
            provenance.get("request_budget_used", 0) + reservation_size
        )
        provenance["content_operations"] = provenance.get("content_operations", 0) + 1
        if operation == "review":
            meta["calls"] = meta.get("calls", 0) + 1
        else:
            meta["refinements"] = meta.get("refinements", 0) + 1
            meta["repair"]["state"] = "requested"
        call = {
            **_trace(context), "segment": segment, "attempt": counts[segment],
            "outcome": "interrupted", "http_attempts_reserved": reservation_size,
        }
        # Charge the call first so a worker crash cannot reset its budget.
        usage_total = provenance.setdefault("trace_usage", summarize(calls))
        usage_total["operations"] = usage_total.get("operations", 0) + 1
        calls.append(call)
        persist()
        llm_log.bind(
            operation=operation, segment=segment, attempt=counts[segment], call_id=None,
        )
        if isinstance(content, ConfiguredContent):
            def persist_attempt(entries):
                call["inference_attempts"] = entries
                provenance["request_budget_used"] = request_base + max(
                    reservation_size, len(entries),
                )
                persist()

            request_base = provenance["request_budget_used"] - reservation_size
            content.compatibility_room = (
                lambda: request_base + 2 + reserve * reservation_size <= http_limit
            )
            content.persist_attempt = persist_attempt
        attempt_log.record(
            segment, "operation-started", status="running",
            data={"request": data, "prior_candidate": previous},
            section=attempt_log.section_for(segment),
        )
        charged = provenance["request_budget_used"]
        call_started = monotonic()
        raw = None
        try:
            if monotonic() >= deadline:
                if isinstance(content, ConfiguredContent):
                    content.metadata = {}
                raise ProviderError("module_deadline", metadata={"request_attempted": False})
            with attempt_log.wire_stage(segment):
                raw, model, usage = content.complete(
                    schema, operation, {**data, **_config(context)},
                    adjudication.INSTRUCTION if segment == adjudication.STAGE
                    else semantic_review.INSTRUCTIONS[segment] if segment in semantic_review.STAGES
                    else context.compile(families=families),
                )
            attempt_log.record(segment, "decoded-response", data=raw,
                               section=attempt_log.section_for(segment))
            call.update(model=model, usage=usage, outcome="returned")
            records = call.setdefault("normalizations", [])
            if isinstance(content, ConfiguredContent):
                records.extend(content.metadata.get("normalizations", ()))
            if previous is not None:
                call["output_fingerprint"] = refinement.fingerprint(raw)
                raw = _merge_patch(
                    raw, previous, scope, records=records, plan=data["slots"],
                    defects=data.get("defects", ()),
                )
            try:
                if schema is reviewed.Review:
                    output = _validate_review_response(raw, data, records, audit=call)
                else:
                    output = _validate_response(schema, raw, records=records)
            except DraftFailure as exc:
                raise _response_records(exc, raw, data) from None
            call["schema_valid"] = True
            if schema in semantic_review.ENVELOPES:
                call["schema_validation_scope"] = "envelope"
            attempt_log.record(segment, "validated-response", status="passed", data=output,
                               section=attempt_log.section_for(segment))
            llm_log.event("validated", payload=output.model_dump())
            return output
        except ProviderError as exc:
            failure = _provider_failure(exc)
            call.update(exc.metadata, outcome=exc.code, failure_stage=failure.defects[0].stage)
            raise failure from None
        except DraftFailure as exc:
            call.update(outcome=str(exc), validation_failure=str(exc),
                        failure_stage=exc.defects[0].stage)
            raise
        finally:
            if isinstance(content, ConfiguredContent):
                call.update({k: v for k, v in content.metadata.items() if k != "normalizations"})
            if call["outcome"] == "interrupted":
                # A crash can happen after dispatch but before provider metadata survives.
                call.pop("request_attempted", None)
                call.pop("http_attempts", None)
                if operation == "refine":
                    meta["repair"]["state"] = "interrupted"
            for record in call.get("normalizations", ()):
                if isinstance(record, dict):
                    record["operation"] = operation
            actual = _request_charge(call, reservation_size)
            provenance["request_budget_used"] = charged + actual - reservation_size
            if isinstance(content, ConfiguredContent):
                content.persist_attempt = content.compatibility_room = None
            provenance["content_operations"] += _operation_charge(call) - 1
            if operation == "refine" and call.get("request_attempted") is False:
                meta["refinements"] -= 1
            call["latency_ms"] = round((monotonic() - call_started) * 1000)
            _record_payload_sizes(call, context, data, raw)
            provenance["trace_time_to_complete_ms"] = (
                provenance.get("trace_time_to_complete_ms", 0) + call["latency_ms"]
            )
            for key, value in summarize([call]).items():
                if isinstance(value, dict):
                    total = usage_total.setdefault(key, {"sum": 0, "observations": 0})
                    total["sum"] += value["sum"]
                    total["observations"] += value["observations"]
                elif key != "operations":
                    usage_total[key] = usage_total.get(key, 0) + value
            llm_log.event(
                "attempt_end", duration_ms=call["latency_ms"], outcome=call["outcome"],
                usage=call.get("usage"), failed=call["outcome"] != "returned",
                normalizations=call.get("normalizations"),
            )
            attempt_log.record(
                segment, "operation-finished", status=call.get("outcome"), data=call,
            )
            persist()

    adjudicator.ask = lambda schema, packet: ask(review_context, schema, packet)
    adjudicator.room = room
    bank_reserve = int(bool(frozen.get("counterpart")))
    if meta.get("unresolved_educational_defect") and not meta.get("repair"):
        return fail(
            "recovery_educational_rejection", FailureCategory.EDUCATIONAL,
            meta["unresolved_educational_defect"],
        )

    reviewed_candidate_changed = False
    while True:
        repair = meta.get("repair")
        slots = frozen["slots"]
        if not repair:
            review_warnings: list[str] = []
            cached_review = _cached_blind_review(provenance, assembly, review_warnings)
            needs_blind_solve = cached_review is None and not bypass_blind_review
            if needs_blind_solve and not remaining_reviews():
                return fail(
                    "recovery_exhausted", FailureCategory.BUDGET,
                    "independent_review_attempts_exhausted",
                )
            while not needs_blind_solve or remaining_reviews():
                checking_semantics = True
                try:
                    semantic_review.verify_answers(
                        assembly, lambda schema, packet: ask(review_context, schema, packet),
                        provenance.setdefault("answer_semantic_verdicts", {}),
                        repaired_slots=refinement.semantic_repair_slots(
                            meta.get("refinement_review_defects", ()),
                        ),
                        room=room, reserve=int(needs_blind_solve), checkpoint=persist,
                        adjudicator=adjudicator, adjudication_reserve=bank_reserve,
                    )
                    checking_semantics = False
                    if cached_review is not None:
                        review = cached_review
                        review_record = review.model_dump()
                        defect = None
                        break
                    if bypass_blind_review:
                        review = _bypass_blind_review(assembly)
                        evidence_provenance = {
                            item.unit_id: item.source for item in review.evidence_provenance
                        }
                    else:
                        if not room(1):
                            return exhausted()
                        draft = ask(review_context, reviewed.Review, data)
                        _check_review_contract(draft, profile)
                        review = _assemble_review(
                            draft, assembly, skill_version, evidence_provenance
                        )
                    review_record = review.model_dump()
                    _log_review(assembly, review, provenance)
                    provenance["evidence_provenance"] = dict(evidence_provenance)
                    adjudicated = _validate_independent_review(
                        assembly, review, ctx, allocations, review_warnings, provenance,
                        reserve=bank_reserve,
                    )
                    reviewed_candidate_changed = adjudicated.candidate != candidate
                    assembly, candidate = adjudicated, adjudicated.candidate
                except DraftFailure as exc:
                    defects = exc
                    defect = exc.defects[0]
                except ReadingError as exc:
                    # A solved review may still violate the evidence contract. Retry
                    # that response, while an educational finding proceeds to repair.
                    defects = _review_defects(review, assembly, exc)
                    defect = defects.defects[0]
                else:
                    if bypass_blind_review:
                        provenance["stages"]["blind_review"] = "bypassed"
                    if previous_defects := meta.pop("refinement_review_defects", None):
                        _log_refinement_review(previous_defects)
                        meta.pop("refinement_version", None)
                    defect = None
                    break

                attempt_log.record(
                    "review",
                    "validation-rejected",
                    status="rejected",
                    code=defect.code,
                    data=[item.record() for item in defects.defects],
                    section="Rejection reasons",
                )
                category = defect.classified().category or FailureCategory.EXECUTION
                if category == FailureCategory.EDUCATIONAL:
                    if previous_defects := meta.pop("refinement_review_defects", None):
                        _log_refinement_review(previous_defects, defects.defects)
                        if version := meta.pop("refinement_version", None):
                            prior = frozen["draft"]
                            unresolved = refinement.record_rejection(
                                refinement_history, version, previous_defects,
                                feedback_records(
                                    defects.defects, prior["passages"], prior["questions"],
                                ),
                                stall_limit=profile.max_stalled_refinements,
                            )
                            if unresolved:
                                provenance["unresolved_refinement"] = unresolved
                                meta["refinement_state"] = "unresolved"
                                return fail(
                                    "recovery_educational_rejection", category, defect.code,
                                    defects=defects.defects,
                                )
                    break
                if defect.code in PERMANENT_ERRORS | reliability.ROUTE_BLOCKED:
                    return defer_provider(defect)
                if checking_semantics:
                    retry = (
                        category != FailureCategory.BUDGET and meta["attempts"] < max_attempts
                        and room(1 + int(needs_blind_solve))
                    )
                    return fail(
                        "review_pending" if retry else "recovery_exhausted",
                        category, defect.code, retry=retry, operation=semantic_review.ANSWERS,
                        defects=defects.defects,
                    )
                if bypass_blind_review:
                    return fail(
                        "recovery_review_rejected", category, defect.code, defects=defects.defects,
                    )
                retry_response = (
                    category == FailureCategory.CONTRACT
                    or defect.code in reliability.OPERATION_RETRIES
                )
                next_feedback = _review_feedback(
                    defects.defects, data["public"], index=assembly.preparation.index,
                )
                if (
                    retry_response
                    and next_feedback != data.get("defects")
                    and remaining_reviews() and room(1)
                ):
                    provenance.setdefault("recovery_events", []).append({
                        **defect.record(), "operation": "review", "terminal": False,
                    })
                    data["defects"] = next_feedback
                    meta["review_defects"] = next_feedback
                    continue
                if category == FailureCategory.CONTRACT:
                    meta["review_defects"] = next_feedback
                if (
                    meta["attempts"] >= max_attempts
                    or not remaining_reviews() or not budget_room(1)
                ):
                    return fail("recovery_exhausted", category, defect.code)
                fail("review_pending", category, defect.code, retry=True)
                return GenerationResult(None, module_id, ("review_failed",))

            if defect is None:
                break

            scope = repair_scope(list(defects.defects), slots)
            if not scope or scope.intersection(assembly.passages):
                meta["refinement_state"] = "unrepairable"
                return fail(
                    "recovery_educational_rejection", FailureCategory.EDUCATIONAL, defect.code,
                    defects=defects.defects,
                )
            repair = {
                "code": defect.code, "scope": sorted(scope),
                "defects": refinement.repair_feedback(
                    defects.defects, frozen["draft"], slots, scope, assembly,
                    assembly.preparation.index,
                ),
                "state": "awaiting_repair",
            }
            meta.update(repair=repair, unresolved_educational_defect=defect.code)
            provenance.setdefault("recovery_events", []).append({
                **defect.record(), "operation": "review", "terminal": False,
            })
            persist()

        if repair["state"] == "requested":
            repair["state"] = "interrupted"
        code = repair["code"]
        scope = set(repair["scope"])
        if not scope or scope.intersection(assembly.passages):
            meta["refinement_state"] = "unrepairable"
            return fail("recovery_educational_rejection", FailureCategory.EDUCATIONAL, code)
        if (
            provenance.get("refinement_attempt", 0) + meta.get("refinements", 0)
            >= settings.reading_question_refinements
            or not budget_room(REFINEMENT_RESERVE)
        ):
            meta["refinement_state"] = "budget_exhausted"
            return fail("recovery_educational_rejection", FailureCategory.EDUCATIONAL, code)
        if not room(2):
            return exhausted()

        previous = frozen["draft"]
        refine_context = contexts["refine"]
        successor_draft = None
        refinement_version = None
        previous_call_count = len(calls)
        try:
            preparation = assembly.preparation
            repair["defects"] = _repair_opportunities(
                preparation, scope, repair["defects"], history=refinement_history,
            )
            trial = _maybe_reassign(
                ctx, preparation, allocations, scope, repair["defects"], previous,
                previous_repairs=bool(refinement_history),
            )
            next_allocations = allocations
            if trial:
                preparation, next_allocations, slots = trial
            details = scoped.packet({
                "slots": slots,
                "skill_version": skill_version,
                "previous_draft": previous,
                "repair_scope": sorted(scope),
                "defects": repair["defects"],
                "question_dependencies": provenance.get("question_dependencies", []),
                **preparation.guidance(scope),
            }, index=preparation.index)
            if frozen["examples"]:
                details["public_examples"] = frozen["examples"]
            successor_draft = ask(
                refine_context, scoped.RefinementResponse, details, previous=previous, scope=scope,
            )
            previous_draft = scoped.GenerationResponse.model_validate(previous)
            enforce_preservation(previous_draft, successor_draft, scope)
            _check_frozen_prose(previous_draft, successor_draft)
            refinement_version = refinement.attempt_version(
                previous, successor_draft.model_dump(), scope, calls[-1].get("output_fingerprint"),
            )
            refinement.enforce_edit_scope(
                previous, successor_draft.model_dump(), scope, repair["defects"],
            )
            if not refinement_version["changed_questions"]:
                raise DraftFailure(Defect("refinement", "refinement_unchanged"))
            successor = assemble(
                successor_draft, ctx, slots, str(candidate_id_factory()), previous=assembly,
                previous_draft=previous_draft, replaces=candidate.candidate_id,
                preparation=preparation,
            )
            successor = _validate_assembly(
                successor, ctx, next_allocations, provenance, "refine", reserve=2 + bank_reserve,
            )
            _check_refinement(
                assembly, successor, scope,
                pinned_answers=refinement.pinned_answer_slots(repair["defects"]),
            )
            preparation.check_answers(successor_draft, reserve=2 + bank_reserve)
            next_candidate = successor.candidate.model_copy(update={
                "candidate_id": candidate.candidate_id, "generation": candidate.generation,
            })
        except (ReadingError, ValidationError) as exc:
            if isinstance(exc, DraftFailure):
                failure = exc.defects[0]
                if failure.classified().category == FailureCategory.EXECUTION:
                    repair["state"] = "provider_failure"
                    return defer_provider(failure)
            attempt_log.record(
                "refine",
                "validation-rejected",
                status="rejected",
                code=str(exc) if isinstance(exc, ReadingError) else "schema_validation",
                data={"scope": sorted(scope), "message": str(exc)},
                section="Rejection reasons",
            )
            repair["state"] = "validation_failed"
            meta["refinement_failure"] = (
                "schema_validation" if isinstance(exc, ValidationError) else str(exc)
            )
            attempt_defects = (
                exc.defects if isinstance(exc, DraftFailure)
                else (Defect("refinement", meta["refinement_failure"]),)
            )
            rejected = successor_draft.model_dump() if successor_draft else previous
            records = refinement.repair_feedback(
                attempt_defects, rejected, slots, scope, assembly, assembly.preparation.index,
            )
            version = refinement_version or refinement.attempt_version(
                previous, None, scope,
                calls[-1].get("output_fingerprint") if len(calls) > previous_call_count else None,
            )
            # A rejected patch was never installed. The saved source still has its original defects.
            unresolved = refinement.record_rejection(
                refinement_history, {**version, "installed": False}, repair["defects"], records,
                stall_limit=profile.max_stalled_refinements,
            )
            if unresolved:
                provenance["unresolved_refinement"] = unresolved
                meta["refinement_state"] = "unresolved"
                return fail(
                    "recovery_educational_rejection", FailureCategory.EDUCATIONAL, code,
                    defects=attempt_defects, operation="refine",
                )
            repair["defects"] = refinement.merge_feedback(repair["defects"], records)
            persist()
            continue

        _log_refinement(previous_draft, successor_draft, scope)
        next_assembly = replace(successor, candidate=next_candidate)
        frozen = _freeze_review_input(
            snapshot, next_allocations, slots, next_assembly, successor_draft,
            frozen["examples"], frozen.get("counterpart"),
        )
        candidate, assembly = next_candidate, next_assembly
        allocations = next_allocations
        provenance["review_input"] = frozen
        provenance.pop("completed_blind_review", None)
        provenance["stages"]["refinement"] = "validated"
        meta["refinement_review_defects"] = repair["defects"]
        meta["refinement_version"] = refinement_version
        meta.pop("unresolved_educational_defect")
        meta.pop("repair")
        meta["refinement_state"] = "persisted"
        meta["review_attempt_base"] = counts.get("review", 0)
        meta.pop("review_defects", None)
        review_record = {"status": "inconclusive"}
        with db.transaction():
            db.execute(
                "UPDATE reading_modules SET candidate=%s WHERE id=%s",
                (Jsonb(candidate.model_dump()), module_id),
            )
            persist()
        data["public"] = _review_projection(assembly, skill_version)
        data.pop("defects", None)

    _checkpoint_blind_review(provenance, assembly, review)
    if reviewed_candidate_changed:
        with db.transaction():
            db.execute(
                "UPDATE reading_modules SET candidate=%s WHERE id=%s",
                (Jsonb(candidate.model_dump()), module_id),
            )
            persist()
    else:
        persist()
    bank_comparison.review_bank(
        db, candidate, frozen.get("counterpart"), provenance,
        lambda schema, packet: ask(review_context, schema, packet), room,
        semantic=semantic, checkpoint=persist,
    )
    if not room(0):
        return exhausted()
    provenance.setdefault("stages", {}).update(
        review_assembly="passed", review="advisory" if review_warnings else "passed",
    )
    if review_warnings:
        provenance["review_warnings"] = review_warnings
        review_record["warnings"] = review_warnings
    provenance["acceptance"] = {
        "status": "accepted_with_warnings" if review_warnings else "accepted",
        "first_pass": False,
        "acceptance_attempt": provenance.get("retry_count", 0) + 1,
        "warnings": review_warnings,
    }
    provenance["passage_verdicts"] = _passage_verdicts(
        frozen["slots"], outcome="accepted", result=assembly, warnings=review_warnings,
        stages=provenance["stages"],
    )
    provenance["outcome"] = "accepted"
    adjudication.finish(provenance, "accepted", str(module_id))
    meta.update(status="terminal", outcome="recovered_accepted", next_eligible_at=None)
    for event in provenance.get("recovery_events", []):
        event["terminal"] = False
    try:
        with db.transaction():
            db.execute(
                "UPDATE reading_modules SET blind_review=%s WHERE id=%s",
                (Jsonb(review_record), module_id),
            )
            _approve(
                db, assembly, semantic, provenance,
                snapshot, module_id, review=review, ctx=ctx, allocations=allocations,
                counterpart=frozen.get("counterpart"),
            )
    except DuplicateRejection as exc:
        provenance.pop("acceptance", None)
        unresolved = (
            str(exc) == "duplicate_review_unresolved"
            and meta["attempts"] < max_attempts and room(1)
        )
        return fail(
            "review_pending" if unresolved else "recovery_duplicate",
            FailureCategory.EXECUTION if unresolved else FailureCategory.STRUCTURAL, str(exc),
            retry=unresolved, duplicate_checks=Jsonb(exc.record()),
        )
    except DraftFailure as exc:
        provenance.pop("acceptance", None)
        return fail("recovery_permanent_failure", FailureCategory.STRUCTURAL, str(exc))
    attempt_log.current().finish("approved", provenance=provenance)
    return GenerationResult(provenance.get("trace_id"), module_id, ())


@traced
@llm_log.workflow("reading")
def generate(
    db, language, blueprint_id, content: ContentProvider, *,
    session_id=None, snapshot=None, **options,
):
    settings = get_settings()
    config, by_band = configuration.load_current(language)
    if blueprint_id not in by_band:
        raise ReadingError(f"Unsupported v2.6.0 reading blueprint {blueprint_id!r}. Use B2 or C1.")
    if snapshot is None:
        snapshot = Jsonb(config.model_dump(mode="json"))
    else:
        payload = snapshot.obj
        if isinstance(payload, dict) and isinstance(version := payload.get("skill_version"), str):
            configuration.require_active_skill(version)
        config = configuration.resolve(payload, language, RUBRIC, expected=config).config
    contexts = by_band[blueprint_id]
    for context in contexts.values():
        configuration.check_context(config, blueprint_id, context)
    session_id = session_id or str(uuid4())
    journal = attempt_log.AttemptLog.create(
        settings.reading_attempt_log_directory, secrets=credential_secrets(settings),
        reading_skill_version=configuration.MODERN.skill_version,
        blueprint_id=blueprint_id, blueprint_version=config.blueprint_version,
        blueprint_hash=config.blueprint_hashes[blueprint_id], cefr_level=blueprint_id,
        language=language, session_id=session_id,
    )
    token = attempt_log.CURRENT.set(journal)
    try:
        result = _generate(
            db, language, blueprint_id, content, session_id=session_id,
            snapshot=snapshot, config=config, contexts=contexts, **options,
        )
        journal = attempt_log.current()
        if journal.status == "running":
            journal.finish(
                "rejected", reason=result.reasons[-1] if result.reasons else "call_budget"
            )
        return result
    except BaseException as exc:
        journal = attempt_log.current()
        if not isinstance(exc, OSError):
            journal.finish(
                "cancelled" if isinstance(exc, CancelledError) else (
                    "interrupted" if not isinstance(exc, Exception) else "failed"
                ),
                reason=str(exc) if isinstance(exc, ReadingError) else type(exc).__name__,
            )
        raise
    finally:
        attempt_log.current().close()
        attempt_log.CURRENT.reset(token)


@traced
def _generate(
    db,
    language,
    blueprint_id,
    content: ContentProvider,
    *,
    semantic: SemanticProvider | None = None,
    previous_content: tuple[str, ...] = (),
    fixture=False,
    passage_metadata: PassagePlan | None = None,
    counterpart: dict | None = None,
    snapshot: Jsonb,
    config: configuration.AssessmentConfig,
    contexts: dict,
    choose_passage=None,
    candidate_id_factory=uuid4,
    session_id=None,
):
    llm_log.bind(language=language, blueprint=blueprint_id, session_id=session_id)
    llm_log.event("started")
    settings = get_settings()
    version = config.blueprint_version
    skill_version = config.skill_version
    if not previous_content:
        previous_content = tuple(
            r["title"]
            for r in db.execute(
                """SELECT p->>'title' title FROM reading_modules m,
               jsonb_array_elements(m.public_module->'passages') p
               WHERE language=%s AND accepted_at IS NOT NULL AND p->>'title' IS NOT NULL
               ORDER BY accepted_at DESC LIMIT 12""",
                (language,),
            ).fetchall()
        )
    ctx = contexts["generate"]
    profile = for_skill(ctx.skill_version)
    excluded: tuple[tuple[str, str], ...] = ()
    if counterpart:
        paired = counterpart["public_module"]["passages"][0]
        if title := paired["title"]:
            previous_content = (*previous_content, title)
        excluded = ((paired["genre"], paired["topic"]),)
    metadata = passage_metadata
    if metadata is None and choose_passage is not None:
        metadata = choose_passage(ctx.blueprint)
    metadata = passage_plan(
        ctx.blueprint, randomize=metadata is None, exclude=excluded,
        metadata=(metadata.genre, metadata.topic) if metadata else None,
    )
    allocations: list[Allocation] = []
    prose_slots = slot_table(ctx, [metadata])
    slots = prose_slots
    reading_operations = dict(
        line.split(": ", 1)
        for fragment in ctx.instruction_fragments
        if fragment.sources == ("references/competencies.yaml",)
        for line in fragment.content.splitlines()
    )
    trace_id = llm_log.trace_id()
    reasons: list[str] = []
    feedback: list[Defect] = []
    passage_plan_revision: dict | None = None
    previous_preflight: dict | None = None
    retired_prose: set[str] = set()
    previous: scoped.GenerationResponse | None = None
    previous_assembly: Assembly | None = None
    previous_id: str | None = None
    preparation: preflight.Preparation | None = None
    permitted_scope: set[str] = set()
    review_dependencies: list[dict] = []
    recovery_events: list[dict] = []
    calls = 0
    trace_calls: list[dict] = []
    call_counts: dict[str, int] = {}
    trace_started = monotonic()
    deadline = trace_started + settings.reading_module_deadline_seconds
    http_limit = settings.reading_max_http_attempts or settings.reading_max_calls_per_module
    requests = 0
    reservation_size = getattr(content, "max_http_attempts_per_operation", 1)
    wait = sleep
    if isinstance(content, ConfiguredContent):
        content.db = db
        content.deadline = deadline
        wait = content.wait
        wait(0)

    def room(count, *, require_time=False):
        in_time = monotonic() < deadline
        if require_time and not in_time:
            raise DraftFailure(Defect("provider_transport", "module_deadline"))
        return (
            in_time and calls + count <= settings.reading_max_calls_per_module
            and requests + count * reservation_size <= http_limit
        )

    stage_configuration = (
        _stage_pins(content.settings, require_credentials=content.require_credentials)
        if isinstance(content, ConfiguredContent) else None
    )
    if stage_configuration is not None:
        attempt_log.record("configuration", "stage-routes", data=stage_configuration,
                           section="Generation configuration")
        missing = [stage for stage, pin in stage_configuration.items()
                   if "error" in pin and stage != preflight.SUITABILITY]
        if missing:
            raise ReadingError("Invalid Reading stage configuration for " + ", ".join(missing))
    def session_budgets():
        return {
            "operations": settings.reading_max_calls_per_module, "http": http_limit,
            "recovery_attempts": settings.reading_recovery_max_attempts,
            "candidate_attempts": settings.reading_candidate_attempts,
            "length_repairs_per_candidate": settings.reading_length_repairs,
            "transport_retries_per_operation": settings.reading_transport_retries,
            "stage_attempt_limits": {
                "passage": settings.reading_passage_attempts,
                preflight.SUITABILITY: settings.reading_suitability_attempts,
                preflight.PLANNING: settings.reading_opportunity_discovery_attempts,
                preflight.REVIEW: settings.reading_opportunity_review_attempts,
                "questions": settings.reading_question_attempts,
                "review": settings.reading_independent_review_attempts,
            },
            "question_refinements_per_candidate": settings.reading_question_refinements,
            "independent_review_attempts": settings.reading_independent_review_attempts,
            "deadline_at": (
                datetime.now(UTC) + timedelta(seconds=settings.reading_module_deadline_seconds)
            ).isoformat(),
        }

    budgets: dict[str, Any] = session_budgets()
    carry_delay = 0.0
    extras = (
        scoped.supplement(scoped.PublicExamples(db), ctx, slots)
        if settings.reading_similarity_enabled
        else []
    )
    last_rejection = None
    answer_verdicts: dict[str, dict] = {}
    adjudication_history: dict = {}
    refinement_history: list[dict] = []
    identifier_namespace = None
    candidate_attempts = refinements = 0
    refinement_limit = min(profile.max_refinements, settings.reading_question_refinements)
    for attempt in range(settings.reading_candidate_attempts * (1 + refinement_limit)):
        if isinstance(content, ConfiguredContent):
            wait(0)
        scope = permitted_scope
        op: Operation = "refine" if scope else "generate"
        if op == "generate":
            if candidate_attempts >= settings.reading_candidate_attempts:
                break
        elif refinements >= refinement_limit:
            break
        fresh_session = bool(attempt and op == "generate")
        if fresh_session:
            # Each new candidate attempt is an independent generation session:
            # its own identity, operation/HTTP/deadline budgets and stage counts.
            session_id = str(uuid4())
            llm_log.bind(session_id=session_id)
            calls = requests = 0
            call_counts = {}
            trace_calls = []
            trace_started = monotonic()
            deadline = trace_started + settings.reading_module_deadline_seconds
            http_limit = settings.reading_max_http_attempts or settings.reading_max_calls_per_module
            budgets = session_budgets()
            carry_delay = 0.0
            recovery_events = []
            answer_verdicts = {}
            adjudication_history = {}
            if isinstance(content, ConfiguredContent):
                content.deadline = deadline
        if not room(REFINEMENT_RESERVE if scope else GENERATION_OPERATIONS):
            break
        footprint("reading.bank.begin_candidate")
        if op == "generate":
            candidate_attempts += 1
            refinements = 0
        else:
            refinements += 1
        if fresh_session:
            prior = attempt_log.current()
            if last_rejection is not None:
                reason, previous_provenance = last_rejection
                prior.finish("rejected", reason=reason, provenance=previous_provenance)
            successor_journal = attempt_log.AttemptLog.create(
                settings.reading_attempt_log_directory, secrets=credential_secrets(settings),
                parent=prior.id, retry=candidate_attempts - 1, reading_skill_version=skill_version,
                blueprint_id=blueprint_id, blueprint_version=version,
                blueprint_hash=config.blueprint_hashes[blueprint_id],
                cefr_level=blueprint_id, language=language,
                session_id=session_id,
            )
            prior.close()
            attempt_log.CURRENT.set(successor_journal)
            last_rejection = None
        module_id = str(candidate_id_factory())
        if op == "generate":
            identifier_namespace = module_id
            refinement_history = []
            allocations, slots = [], prose_slots
            preparation = None
        if op == "refine":
            attempt_log.record("attempt", "refinement-started", status="running",
                               data={"module_id": module_id})
        llm_log.bind(
            module_id=module_id,
            candidate=attempt + 1,
            operation=op,
            segment=None,
            attempt=None,
            call_id=None,
        )
        llm_log.event("candidate")
        provenance = {
            "trace_id": trace_id,
            "session_id": session_id,
            "blueprint_id": blueprint_id,
            "blueprint_version": version,
            "blueprint_hash": ctx.blueprint_hash,
            "attempt_log_id": attempt_log.current().id,
            "stage_configuration": stage_configuration,
            "budgets": budgets,
            "retry_count": attempt,
            "candidate_attempt": candidate_attempts,
            "refinement_attempt": refinements,
            "fixture": fixture,
            "semantic_required": semantic is not None,
            "bypass_blind_review": not settings.reading_independent_review_enabled,
            "routing_policy": snapshot.obj["routing_policy"],
            "scoring_policy": snapshot.obj["scoring_policy"],
            "minimum_distinct_competencies": ctx.blueprint.min_distinct_competencies,
            "calls": [],
            "call_counts": {},
            "stages": {},
            "refinement_history": refinement_history,
            "answer_semantic_verdicts": answer_verdicts,
            **{
                key: deepcopy(adjudication_history[key])
                for key in ("adjudications", "adjudication_batches", "adjudication_by_rule")
                if key in adjudication_history
            },
        }
        adjudication_history = provenance
        attempt_log.record("configuration", "assessment-contract", status="passed", data={
            "module_id": module_id, "blueprint": ctx.blueprint, "slots": slots,
            "blueprint_version": version, "blueprint_hash": ctx.blueprint_hash,
            "stage_configuration": stage_configuration or {"provider": "injected"},
            "budgets": budgets,
        }, section="Generation configuration")
        db.execute(
            """INSERT INTO reading_modules(id,language,blueprint_id,blueprint_version,
               skill_version,blueprint_hash,status,provenance)
               VALUES (%s,%s,%s,%s,%s,%s,'candidate',%s)""",
            (
                module_id,
                language,
                blueprint_id,
                version,
                ctx.skill_version,
                ctx.blueprint_hash,
                Jsonb(provenance),
            ),
        )

        def install(allocation, approved):
            nonlocal allocations, slots, preparation
            preparation = approved
            allocations = [allocation]
            slots = slot_table(ctx, allocations)
            provenance["opportunity_plan"] = {
                "version": preflight.OPPORTUNITY_VERSION, "passage_version": approved.index.version,
                "selected": [list(row) for row in approved.selected],
                "scoring_unit_count": len(approved.selected),
                "fallback_reason": approved.allocation_fallback_reason,
                "difficulty_counts": dict(Counter(allocation.difficulties)),
                "format_counts": dict(Counter(allocation.families)),
            }
            attempt_log.record("questions", "allocation-resolved", status="passed", data={
                "passage_version": approved.index.version,
                "selected": approved.selected, "slots": slots,
                "unused_approved": sorted({a.proposal.id for a in approved.pool}
                                          - set(allocation.opportunity_ids)),
            })
            return slots

        def ask(schema, operation, data):
            nonlocal calls, requests, carry_delay
            footprint(f"reading.bank.provider_operation:{operation}")
            llm_log.bind(operation=operation, call_id=None)
            if carry_delay:
                # The previous request ended on a provider outage; give the
                # shared pool a window to recover instead of firing again at once.
                with llm_log.phase("retry_wait", seconds=carry_delay):
                    wait(min(carry_delay, max(0, deadline - monotonic())))
                carry_delay = 0.0
                footprint("reading.bank.transient_retry")
            segment = data.get("segment", operation)
            context = contexts["review" if segment == preflight.REVIEW else operation]
            configuration.check_context(config, blueprint_id, context)
            if segment in {preflight.SUITABILITY, preflight.PLANNING}:
                provenance["stages"]["passage_length_check"] = "passed"
                provenance["frozen_passages"] = data["_frozen_passages"]
                db.execute(
                    "UPDATE reading_modules SET provenance=%s WHERE id=%s",
                    (Jsonb(provenance), module_id),
                )
            if segment == "questions":
                provenance["stages"]["question_preflight"] = "passed"
            full_size = len(json.dumps(data))
            if operation == "refine":
                data = scoped.packet(
                    {**data, "skill_version": context.skill_version}, index=preparation.index,
                )
            no_examples = ("passage", "length_repair", "review", *preflight.STAGES,
                           *semantic_review.STAGES, adjudication.STAGE)
            examples = [] if segment in no_examples or data.get("retry_mode") else extras
            if examples:
                data = {**data, "public_examples": examples}
            families = {f for row in allocations for f in row.families}
            if segment in ("passage", "length_repair"):
                system = "Write a natural reading-assessment passage. " + "\n".join(
                    f.content
                    for f in context.instruction_fragments
                    if f.sources[0].endswith("levels.yaml")
                )
            elif segment in semantic_review.STAGES:
                system = semantic_review.INSTRUCTIONS[segment]
            elif segment == adjudication.STAGE:
                system = adjudication.INSTRUCTION
            elif segment in preflight.STAGES:
                system = preflight.instruction(segment) + "\n" + "\n".join(
                    f.content for f in context.instruction_fragments
                    if f.sources[0].endswith(("difficulty.md", "levels.yaml"))
                )
                if data.get("retry_mode") == "compact":
                    system += (
                        "\nReturn compact JSON. Keep explanations concise and complete. "
                        "Cite decisive "
                        "evidence and report material conflicts and repair hints."
                    )
            elif segment == "questions":
                system = context.compile(families=families) + _segment_prompt(segment, data)
                if data.get("retry_mode") == "compact":
                    system += (
                        "\nReturn the full question response with every allocated slot. "
                        "For a keyed response, make each slot a sibling directly in questions. "
                        "Close each question object before writing the next slot. "
                        "Keep the required wording and options, "
                        "cite decisive evidence by sentence ID and limit each justification "
                        "and the overall rationale to one short sentence."
                    )
            else:
                system = context.compile(families=families)
            delay = 0.0
            retry_limit = (
                settings.reading_transport_retries if operation == "refine" else 0
            )
            retry_kind = data.get("_retry_kind")
            for retry in range(retry_limit + 1):
                if retry:
                    with llm_log.phase("retry_wait", seconds=delay):
                        wait(min(delay, max(0, deadline - monotonic())))
                    footprint("reading.bank.transient_retry")
                downstream = (
                    data.get("_http_reserve", 0)
                    if segment in {semantic_review.ANSWERS, adjudication.STAGE} else 0
                )
                if not room(1 + downstream):
                    if monotonic() >= deadline:
                        raise DraftFailure(Defect("provider_transport", "module_deadline"))
                    raise DraftFailure(Defect("budget", "call_budget"))
                calls += 1
                requests += reservation_size
                call_counts[segment] = call_counts.get(segment, 0) + 1
                counts = provenance["call_counts"]
                counts[segment] = counts.get(segment, 0) + 1
                call = {
                    **_trace(context),
                    "operation": operation,
                    "segment": segment,
                    "attempt": call_counts[segment],
                    "outcome": "interrupted",
                    **_passage_metrics(data.get("frozen_passages")),
                    "normalizations": [],
                    "schema_error_paths": [],
                    "http_attempts_reserved": reservation_size,
                    "retry_count": sum(item["operation"] == operation for item in trace_calls),
                }
                call.update(
                    scoped=operation == "refine",
                    transport_retry=retry,
                    retry_kind=retry_kind,
                    full_chars=full_size,
                    packet_chars=len(json.dumps(data)),
                    solve_count=len(data["public"]["questions"])
                    if segment == "review"
                    else 0,
                    sources=[r["source"] for r in examples],
                    supplement_chars=len(json.dumps(examples)),
                )
                if segment == "length_repair":
                    call["passage_repair"] = deepcopy(data["passage_repair"])
                provenance["calls"].append(call)
                trace_calls.append(call)
                provenance.update(content_operations=calls, request_budget_used=requests)
                db.execute(
                    "UPDATE reading_modules SET provenance=%s WHERE id=%s",
                    (Jsonb(provenance), module_id),
                )
                llm_log.bind(segment=segment, attempt=call["attempt"], call_id=None)
                llm_log.event(
                    "attempt",
                    call_counts=call_counts,
                    schema=getattr(schema, "__name__", str(schema)),
                    request_chars=len(json.dumps(data, ensure_ascii=False, default=str)),
                    transport_retry=retry,
                )
                if isinstance(content, ConfiguredContent):
                    def persist_attempt(entries):
                        call["inference_attempts"] = entries
                        count = requests - reservation_size + max(reservation_size, len(entries))
                        provenance["request_budget_used"] = count
                        db.execute(
                            "UPDATE reading_modules SET provenance=%s WHERE id=%s",
                            (Jsonb(provenance), module_id),
                        )

                    reserve = data.get("_http_reserve", 2 if operation == "refine" else 0)
                    content.compatibility_room = (
                        lambda: requests - reservation_size + 2 + reserve * reservation_size
                        <= http_limit
                    )
                    content.persist_attempt = persist_attempt
                attempt_log.record(
                    segment, "operation-started", status="running",
                    data={"module_id": module_id, "operation": operation, "request": data},
                    section=attempt_log.section_for(segment),
                )
                start = monotonic()
                raw = None
                try:
                    if monotonic() >= deadline:
                        if isinstance(content, ConfiguredContent):
                            content.metadata = {}
                        raise ProviderError(
                            "module_deadline", metadata={"request_attempted": False},
                        )
                    with attempt_log.wire_stage(segment):
                        raw, model, usage = content.complete(
                            schema, operation, {**data, **_config(context)}, system,
                        )
                    attempt_log.record(
                        segment, "decoded-response", data=raw,
                        section=attempt_log.section_for(segment),
                    )
                    call.update(model=model, usage=usage, outcome="returned")
                    if isinstance(content, ConfiguredContent):
                        call["normalizations"].extend(content.metadata.get("normalizations", ()))
                    if operation == "refine":
                        call["output_fingerprint"] = refinement.fingerprint(raw)
                        raw = _merge_patch(
                            raw, previous.model_dump(), scope, records=call["normalizations"],
                            plan=data["slots"], defects=data.get("defects", ()),
                        )
                    if (
                        isinstance(raw, dict)
                        and "passages" in raw
                        and not data.get("frozen_passages")
                    ):
                        call.update(_passage_metrics(raw["passages"]))
                    records = call["normalizations"]
                    try:
                        if schema is reviewed.Review:
                            output = _validate_review_response(raw, data, records, audit=call)
                        else:
                            output = _validate_response(schema, raw, records=records)
                    except DraftFailure as exc:
                        if str(exc) == "schema_validation":
                            call["schema_errors"] = [
                                {"path": item.path, "type": item.observed} for item in exc.defects
                            ]
                            footprint("reading.bank.draft_schema_rejected")
                        raise
                    call["schema_valid"] = True
                    if isinstance(output, preflight.PartialResponse) or schema in (
                        semantic_review.ENVELOPES
                    ):
                        call["schema_validation_scope"] = "envelope"
                    if segment == "length_repair":
                        original = scoped.PassageResponse.model_validate(
                            {"passages": data["previous_passages"]}
                        )
                        report = call["passage_repair"]
                        report["returned_refs"] = [p.ref for p in output.replacements]
                        repaired = _apply_passage_repair(original, output, data)
                        metrics = _passage_metrics(repaired.model_dump()["passages"])
                        actual = metrics["passage_words"]
                        words = data["slots"][0]["words"]
                        valid = passage_length_ok(actual, words["min"], words["max"])
                        report.update(
                            repaired_words=actual,
                            outcome="accepted" if valid else "passage_length",
                        )
                        output = repaired
                    elif segment in ("passage", "questions"):
                        _check_segment_slots(output, data)
                        if segment == "questions":
                            call["question_slots"] = len(output.questions)
                            call["matching_groups"] = sum(
                                g["family"] in MATCHING for g in data["slots"][0]["groups"]
                            )
                    attempt_log.record(
                        segment, "validated-response", status="passed", data=output,
                        section=attempt_log.section_for(segment),
                    )
                    provenance["stages"][f"{segment}_draft"] = "passed"
                    llm_log.event("validated", payload=output.model_dump())
                    return output
                except ProviderError as exc:
                    call.update(exc.metadata, outcome=exc.code)
                    stage = "provider_transport"
                    if exc.code in {"invalid_json", "duplicate_json_member", "truncated_json"}:
                        stage = "json_decoding"
                    elif isinstance(content, ConfiguredContent) and content.metadata.get(
                        "response_json_decoded"
                    ):
                        stage = "draft_schema"
                    retry_base = 15.0
                    if isinstance(content, ConfiguredContent):
                        retry_base = settings.reading_custom_retry_base_seconds
                    retryable = (
                        exc.code in IMMEDIATE_RETRIES
                        or exc.code in reliability.OPERATION_RETRIES
                        # A valid JSON route can still occasionally emit malformed text.
                        # Retry that once before discarding a whole candidate chain.
                        or (exc.code in {"invalid_json", "duplicate_json_member"} and retry == 0)
                    )
                    if (
                        retryable
                        and retry < retry_limit
                        and (
                            calls - 1 + _operation_charge(call)
                            + (1 if operation == "review" else 2)
                            <= settings.reading_max_calls_per_module
                        )
                        and (
                            requests - reservation_size + _request_charge(call, reservation_size)
                            + (1 if operation == "review" else 2) * reservation_size <= http_limit
                        )
                        and monotonic() < deadline
                    ):
                        delay = _retry_delay(exc, retry, retry_base)
                        if delay < deadline - monotonic():
                            retry_kind = (
                                "transport_retries" if exc.code in TRANSIENT_ERRORS
                                else "provider_response_retries"
                            )
                            continue
                    if exc.code in TRANSIENT_ERRORS:
                        carry_delay = _retry_delay(exc, retry_limit, retry_base)
                    call["failure_stage"] = stage
                    raise DraftFailure(Defect(stage, exc.code)) from None
                except CancelledError:
                    call["outcome"] = "cancelled"
                    raise
                except DraftFailure as exc:
                    call.update(outcome=str(exc), validation_failure=str(exc),
                                failure_stage=exc.defects[0].stage)
                    if str(exc) == "schema_validation":
                        call["schema_error_paths"] = [item.path for item in exc.defects]
                    raise _response_records(
                        exc, raw, data, passage_response=schema is scoped.PassageResponse,
                    ) from None
                finally:
                    if isinstance(content, ConfiguredContent):
                        content.persist_attempt = content.compatibility_room = None
                        call.update(
                            {k: v for k, v in content.metadata.items() if k != "normalizations"}
                        )
                    if segment == "length_repair":
                        call["passage_repair"].setdefault("outcome", call.get("outcome"))
                        call["passage_repair"]["http_attempts"] = call.get("http_attempts")
                        call["passage_repair"]["logical_operations"] = _operation_charge(call)
                        attempt_log.record(
                            segment, "passage-revision-result", data=call["passage_repair"],
                            section="Passage revisions",
                        )
                        llm_log.event("passage_repair", **call["passage_repair"])
                    requests += _request_charge(call, reservation_size) - reservation_size
                    calls += _operation_charge(call) - 1
                    provenance.update(content_operations=calls, request_budget_used=requests)
                    for record in call["normalizations"]:
                        if isinstance(record, dict):
                            record["operation"] = segment
                    if call.get("provider") == "fixture":
                        provenance["fixture"] = True
                    call["latency_ms"] = round((monotonic() - start) * 1000)
                    _record_payload_sizes(call, context, data, raw)
                    llm_log.event(
                        "attempt_end",
                        payload=raw if operation in ("generate", "refine") else None,
                        duration_ms=call["latency_ms"],
                        outcome=call.get("outcome"),
                        failed=call.get("outcome") != "returned",
                        error=call.get("outcome") if call.get("outcome") != "returned" else None,
                        model=call.get("model"),
                        actual_model=call.get("actual_model"),
                        provider=call.get("provider"),
                        usage=call.get("usage"),
                        retry_after=call.get("retry_after"),
                        validation_failure=call.get("validation_failure"),
                        paragraph_words=call["paragraph_words"],
                        passage_words=call["passage_words"],
                        normalizations=call["normalizations"],
                        schema_error_paths=call["schema_error_paths"],
                        schema_errors=call.get("schema_errors"),
                        call_counts=call_counts,
                        request_attempted=call.get("request_attempted"),
                        http_attempts=call.get("http_attempts"),
                        circuit_reason=call.get("circuit_reason"),
                        finish_reason=call.get("finish_reason"),
                        max_completion_tokens=call.get("max_completion_tokens"),
                        requested_model=call.get("requested_model"),
                        reasoning_control=call.get("reasoning_control"),
                    )
                    attempt_log.record(
                        segment, "operation-finished", status=call.get("outcome"), data=call,
                    )
                    if not db.closed:
                        db.execute(
                            "UPDATE reading_modules SET provenance=%s WHERE id=%s",
                            (Jsonb(provenance), module_id),
                        )

        def record_failure(exc, *, terminal=True):
            call = next(
                (call for call in reversed(provenance["calls"])
                 if call["segment"] != adjudication.STAGE),
                {"operation": op},
            )
            if call["operation"] == "review" and result is not None:
                items = _review_feedback(
                    exc.defects, _review_projection(result, skill_version),
                    index=result.preparation.index,
                )
            else:
                rejected = (draft or previous)
                source = rejected.model_dump() if rejected else {"passages": [], "questions": []}
                items = feedback_records(exc.defects, source["passages"], source["questions"])
            primary = exc.defects[0]
            category = (
                primary.category or primary.classified().category or FailureCategory.STRUCTURAL
            )
            entry = {
                "stage": primary.stage,
                "code": primary.code,
                "category": category.value,
                "severity": primary.severity.value if primary.severity else None,
                "entity": primary.entity,
                "operation": call.get("operation"),
                "recovery": recovery_for(category),
                "attempt": call.get("attempt"),
                "model": call.get("model"),
                "latency_ms": call.get("latency_ms"),
                "tokens": call.get("usage"),
                "terminal": terminal,
            }
            if len(recovery_events) < 100:
                recovery_events.append(entry)
            if terminal:
                provenance["defects"] = items
            call["category"] = category.value
            call["defects"] = items
            call["failure_stage"] = exc.defects[0].stage
            call["failure_code"] = exc.defects[0].code
            if category not in {FailureCategory.EXECUTION, FailureCategory.BUDGET}:
                call["validation_failure"] = str(exc)
            provenance["last_rejection"] = str(exc)
            attempt_log.record(
                primary.stage,
                "validation-rejected",
                status="rejected",
                code=primary.code,
                data={
                    "defects": items,
                    "retrying_stage": not terminal,
                    "recovery": entry["recovery"],
                },
                section="Rejection reasons",
            )
            llm_log.event(
                "rejection",
                failed=True,
                stage=call["failure_stage"],
                reason=str(exc),
                code=exc.defects[0].code,
                entity=exc.defects[0].entity,
                segment=call.get("segment") or call.get("operation"),
                attempt=call.get("attempt"),
                errors=len(items),
                payload=items,
            )
            if terminal:
                provenance["stages"][exc.defects[0].stage] = "failed"
            elif not db.closed:
                db.execute(
                    "UPDATE reading_modules SET provenance=%s WHERE id=%s",
                    (Jsonb(provenance), module_id),
                )

        def finalize(outcome):
            adjudication.finish(provenance, outcome, module_id)
            provenance.update(
                outcome=outcome,
                content_operations=calls,
                request_budget_used=requests,
                trace_call_counts=call_counts.copy(),
                trace_usage=summarize(trace_calls),
                retry_counters=ledger.retry_counters(trace_calls, candidate_attempts),
                trace_time_to_complete_ms=round((monotonic() - trace_started) * 1000),
            )

        def checkpoint_review():
            db.execute("UPDATE reading_modules SET provenance=%s WHERE id=%s",
                       (Jsonb(provenance), module_id))

        adjudicator = adjudication.Adjudicator(
            provenance, ctx.blueprint.model_dump(),
            ask=lambda schema, packet: ask(schema, "review", packet),
            room=room, checkpoint=checkpoint_review, candidate_id=module_id,
        )
        if preparation is not None:
            preparation = replace(preparation, adjudicator=adjudicator)
        bank_reserve = int(counterpart is not None)
        draft = None
        result = None
        reviewer_response_failed = False
        answer_review_failed = False
        review_warnings: list[str] = []
        refinement_version = None
        refinement_validated = False
        trusted_plan = preparation, allocations, slots
        try:
            details: dict[str, Any] = {
                "_candidate_id": module_id,
                "slots": slots,
                "skill_version": ctx.skill_version,
                "previous_content": list(previous_content),
            }
            if feedback:
                details["defects"] = [defect.record() for defect in feedback]
                for defect in details["defects"]:
                    if defect["code"] == "passage_length" and previous_assembly is not None:
                        count = previous_assembly.candidate.public.passages[0].word_count
                        words_spec = slots[0]["words"]
                        aim = _safe_word_aim(words_spec)
                        if count > aim:
                            need = count - aim
                            floor = max(1, count - words_spec["max"] + 10)
                            change = f"Remove about {need} words (at least {floor})"
                        else:
                            need = aim - count
                            floor = max(1, words_spec["min"] + 10 - count)
                            change = f"Add about {need} words (at least {floor})"
                        defect["expected"] = (
                            f"Passage prose contains {count} words; the required range is "
                            f"{words_spec['min']}-{words_spec['max']} words (aim for {aim}). "
                            f"{change}; the final total MUST be inside that range. Recount "
                            "every paragraph before returning and keep all citations exact."
                        )
                        defect["required_correction"] = defect["expected"]
            if op == "refine":
                assert previous is not None
                previous_draft = previous.model_dump()
                assert preparation is not None
                configuration.check_context(config, blueprint_id, contexts["refine"])
                details["defects"] = refinement.repair_feedback(
                    feedback, previous_draft, slots, scope, previous_assembly, preparation.index,
                    namespace=identifier_namespace,
                )
                details["defects"] = _repair_opportunities(
                    preparation, scope, details["defects"], history=refinement_history,
                )
                trial = _maybe_reassign(
                    ctx, preparation, allocations, scope, details["defects"], previous_draft,
                    previous_repairs=bool(refinement_history),
                )
                if trial:
                    preparation, allocations, slots = trial
                    details["slots"] = slots
                assert preparation is not None
                attempt_log.record("refine", "before-refinement", data={
                    "draft": previous_draft, "scope": sorted(scope), "defects": details["defects"],
                    "frozen_passage_fingerprint": sha256(
                        json.dumps(previous_draft["passages"][0]["paragraphs"], sort_keys=True)
                        .encode()
                    ).hexdigest(),
                }, section="Refinement")
                details.update(
                    previous_draft=previous_draft,
                    repair_scope=sorted(scope),
                    question_dependencies=review_dependencies,
                    **preparation.guidance(scope),
                )
            if op == "generate":
                if passage_plan_revision:
                    details["_passage_plan_revision"] = passage_plan_revision
                    details["_retired_prose"] = sorted(retired_prose)
                    provenance["passage_plan_revision"] = passage_plan_revision
                    attempt_log.record(
                        "passage", "passage-regeneration-started", data=passage_plan_revision,
                        section="Passage generation",
                    )
                draft, preparation = _author_module(
                    ask, lambda count: room(count, require_time=True), record_failure,
                    {**details, "_transport_retries": settings.reading_transport_retries,
                     "assessment_contract": preflight.passage_requirements(
                        ctx.blueprint, reading_operations,
                    )}, settings, ctx, metadata, install,
                    lambda: configuration.check_context(config, blueprint_id, ctx),
                    previous_preflight=previous_preflight,
                    adjudicator=adjudicator, bank_reserve=bank_reserve,
                    budget_status=lambda: {
                        "global_operations_remaining": (
                            settings.reading_max_calls_per_module - calls
                        ),
                        "global_http_requests_remaining": http_limit - requests,
                    },
                )
                provenance["stages"]["generate_draft"] = "passed"
            else:
                draft = ask(scoped.RefinementResponse, op, details)
            if op == "refine":
                assert previous is not None
                enforce_preservation(previous, draft, scope)
                _check_frozen_prose(previous, draft)
                refinement_version = refinement.attempt_version(
                    previous_draft, draft.model_dump(), scope,
                    provenance["calls"][-1].get("output_fingerprint"),
                )
                refinement.enforce_edit_scope(
                    previous_draft, draft.model_dump(), scope, details["defects"],
                )
                if not refinement_version["changed_questions"]:
                    raise DraftFailure(Defect("refinement", "refinement_unchanged"))
            original = previous_assembly if op == "refine" else None
            assert preparation is not None
            configuration.check_context(config, blueprint_id, ctx)
            try:
                result = assemble(
                    draft,
                    ctx,
                    slots,
                    module_id,
                    previous=original,
                    previous_draft=previous if op == "refine" else None,
                    replaces=previous_id if op == "refine" else None,
                    identifier_namespace=identifier_namespace,
                    preparation=preparation,
                )
            except ValidationError as exc:
                raise DraftFailure(*schema_defects(Candidate, exc, "canonical_schema")) from None
            provenance["stages"].update(
                reference_resolution="passed", assembly="passed", canonical_schema="passed"
            )
            result = _validate_assembly(
                result, ctx, allocations, provenance, op, reserve=2 + bank_reserve,
            )
            candidate = result.candidate
            attempt_log.record(
                "questions",
                "candidate-validated",
                status="passed",
                data={
                    "questions": candidate.public.scoring_units,
                    "author_answers": candidate.private_answers,
                    "passages": candidate.public.passages,
                    "allocation_slots": {
                        ref: {
                            "question_id": row.public["id"],
                            "reading_operation": reading_operations.get(row.public["competency"]),
                        }
                        for ref, row in result.questions.items()
                    },
                },
                section="Question generation",
            )
            try:
                if op != "refine" or original is not None:
                    _check_refinement(
                        original, result, scope,
                        pinned_answers=refinement.pinned_answer_slots(details.get("defects", ())),
                    )
                elif candidate.generation.replaces_candidate_id != previous_id:
                    raise ReadingError("refinement_lineage")
            except DraftFailure:
                raise
            except ReadingError as exc:
                raise _validation_defect(exc, "educational_validation", result) from None
            preparation.check_answers(draft, reserve=2 + bank_reserve)
            db.execute(
                "UPDATE reading_modules SET status='validating',candidate=%s WHERE id=%s",
                (Jsonb(candidate.model_dump()), module_id),
            )
            provenance["stages"]["educational_validation"] = "passed"
            if op == "refine":
                refinement_validated = True
                _log_refinement(previous, draft, scope)
                provenance["stages"]["refinement"] = "validated"
            provenance["review_input"] = _freeze_review_input(
                snapshot, allocations, slots, result, draft, extras, counterpart,
            )
            if op == "refine":
                provenance.setdefault("recovery", {}).update(
                    refinement_review_defects=details["defects"],
                    refinement_version=refinement_version,
                )
            provenance["outcome"] = "review_pending"
            checkpoint_review()
            projection = _review_projection(result, ctx.skill_version)
            review_data: dict[str, Any] = {"public": projection}
            review = None
            review_draft = None
            evidence_provenance: dict[str, str] = {}
            review_limit = min(
                profile.max_review_attempts, settings.reading_independent_review_attempts,
            )
            review_transport_retries = 0
            review_rejection = None
            authored_candidate = candidate
            try:
                semantic_review.verify_answers(
                    result, lambda schema, packet: ask(schema, "review", packet), answer_verdicts,
                    repaired_slots=refinement.semantic_repair_slots(details.get("defects", ())),
                    room=room, reserve=1, checkpoint=checkpoint_review,
                    adjudicator=adjudicator, adjudication_reserve=bank_reserve,
                )
            except DraftFailure as exc:
                answer_review_failed = exc.defects[0].classified().category in {
                    FailureCategory.EXECUTION, FailureCategory.CONTRACT,
                }
                raise
            if not settings.reading_independent_review_enabled:
                review = _bypass_blind_review(result)
                evidence_provenance.update({
                    unit.unit_id: "reviewer_selected" for unit in review.units
                })
                review_warnings.clear()
                try:
                    result = _validate_independent_review(
                        result, review, ctx, allocations, review_warnings, provenance,
                        reserve=bank_reserve,
                    )
                    candidate = result.candidate
                except ReadingError as exc:
                    review_rejection = _review_defects(review, result, exc)
                    raise review_rejection from None
                provenance.setdefault("stages", {})["blind_review"] = "bypassed"
                attempt_log.record("review", "independent-review-skipped",
                                   status="SKIPPED_BY_CONFIGURATION")
                review_draft = reviewed.Review.model_validate({
                    "units": [],
                    "quality": review.quality.model_dump(),
                    "findings": [],
                })
            review_attempts = review_limit if settings.reading_independent_review_enabled else 0
            for review_attempt in range(review_attempts):
                review_rejection = None
                try:
                    review_draft = ask(reviewed.Review, "review", review_data)
                    _check_review_contract(review_draft, profile)
                    review = _assemble_review(
                        review_draft, result, ctx.skill_version, evidence_provenance,
                    )
                    review_warnings.clear()
                    try:
                        result = _validate_independent_review(
                            result, review, ctx, allocations, review_warnings, provenance,
                            reserve=bank_reserve,
                        )
                        candidate = result.candidate
                    except ReadingError as exc:
                        review_rejection = _review_defects(review, result, exc)
                        category = review_rejection.defects[0].classified().category
                        if category == FailureCategory.CONTRACT:
                            raise review_rejection from None
                except DraftFailure as exc:
                    code = str(exc)
                    transport = code in IMMEDIATE_RETRIES
                    response_failure = exc.defects[0].stage == "json_decoding" or (
                        code in reliability.OPERATION_RETRIES
                    )
                    correction = exc.defects[0].classified().category == FailureCategory.CONTRACT
                    next_feedback = _review_feedback(
                        exc.defects, projection, index=preparation.index,
                    )
                    if correction:
                        provenance.setdefault("recovery", {})["review_defects"] = next_feedback
                    if (
                        review_attempt + 1 < review_limit and room(1)
                        and (
                            transport
                            and review_transport_retries < settings.reading_transport_retries
                            or response_failure
                            or correction and next_feedback != review_data.get("defects")
                        )
                    ):
                        review_transport_retries += int(transport)
                        record_failure(exc, terminal=False)
                        review_data = {
                            **review_data,
                            "defects": next_feedback,
                            "_retry_kind": (
                                "transport_retries" if transport else
                                "provider_response_retries" if response_failure else
                                "independent_review_schema_corrections"
                            ),
                        }
                        continue
                    reviewer_response_failed = True
                    raise
                break
            if review is None or review_draft is None:
                raise DraftFailure(Defect("review_assembly", "review_missing_answer"))
            review_record = review.model_dump()
            _log_review(result, review, provenance)
            review_dependencies = provenance["question_dependencies"]
            provenance["stages"]["review_assembly"] = "passed"
            db.execute(
                "UPDATE reading_modules SET blind_review=%s WHERE id=%s",
                (Jsonb(review_record), module_id),
            )
            if review_rejection is not None:
                if op == "refine" and review_rejection.defects[0].classified().category == (
                    FailureCategory.EDUCATIONAL
                ):
                    _log_refinement_review(details["defects"], review_rejection.defects)
                raise review_rejection
            _checkpoint_blind_review(provenance, result, review)
            if candidate != authored_candidate:
                with db.transaction():
                    db.execute(
                        "UPDATE reading_modules SET candidate=%s WHERE id=%s",
                        (Jsonb(candidate.model_dump()), module_id),
                    )
                    checkpoint_review()
            else:
                checkpoint_review()
            provenance.get("recovery", {}).pop("review_defects", None)
            if op == "refine":
                _log_refinement_review(details["defects"])
                provenance["recovery"].pop("refinement_review_defects")
                provenance["recovery"].pop("refinement_version", None)
            if review_warnings:
                review_record["warnings"] = review_warnings
                provenance["review_warnings"] = review_warnings
                llm_log.event("review_warning", warnings=review_warnings)
                db.execute(
                    "UPDATE reading_modules SET blind_review=%s WHERE id=%s",
                    (Jsonb(review_record), module_id),
                )
            provenance["stages"]["review"] = "advisory" if review_warnings else "passed"
            passage_verdicts = _passage_verdicts(
                slots,
                outcome="accepted",
                result=result,
                draft=draft,
                warnings=review_warnings,
                stages=provenance["stages"],
            )
            provenance["passage_verdicts"] = passage_verdicts
            # Only final failures are terminal; every event on an accepted chain
            # was recovered.
            for event in recovery_events:
                event["terminal"] = False
            provenance["recovery_events"] = recovery_events
            provenance["acceptance"] = {
                "status": "accepted_with_warnings" if review_warnings else "accepted",
                "first_pass": not recovery_events,
                "acceptance_attempt": attempt + 1,
                "warnings": list(review_warnings),
            }
            if isinstance(content, ConfiguredContent):
                wait(0)
                if monotonic() >= deadline:
                    raise DraftFailure(Defect("provider_transport", "module_deadline"))
            bank_comparison.review_bank(
                db, candidate, counterpart, provenance,
                lambda schema, packet: ask(schema, "review", packet), room,
                semantic=semantic, checkpoint=checkpoint_review,
            )
            if isinstance(content, ConfiguredContent):
                wait(0)
            if monotonic() >= deadline:
                raise DraftFailure(Defect("provider_transport", "module_deadline"))
            finalize("accepted")
            with llm_log.phase("bank_acceptance"):
                _approve(
                    db, result, semantic, provenance, snapshot, module_id,
                    review=review, ctx=ctx, allocations=allocations,
                    counterpart=counterpart,
                )
            attempt_log.current().finish("approved", provenance=provenance)
            _emit_passage_verdicts(passage_verdicts)
            llm_log.event(
                "candidate_verdict",
                outcome="accepted",
                reason=None,
                stages=provenance["stages"],
                defects=[],
                warnings=list(review_warnings),
                passage_verdicts=[
                    {
                        "passage_slot": item["passage_slot"],
                        "outcome": item["outcome"],
                        "reasons": item["reasons"],
                    }
                    for item in passage_verdicts
                ],
            )
            footprint("reading.bank.candidate_accepted")
            return GenerationResult(trace_id, module_id, tuple(reasons))
        except CancelledError:
            finalize("cancelled")
            db.execute(
                "UPDATE reading_modules SET status='rejected',provenance=%s WHERE id=%s",
                (Jsonb(provenance), module_id),
            )
            attempt_log.current().finish("cancelled", reason="cancelled", provenance=provenance)
            raise
        except (DraftFailure, DuplicateRejection) as exc:
            error = (
                DraftFailure(Defect(
                    "duplicate_check", str(exc), observed=exc.record(),
                    category=(FailureCategory.EXECUTION if str(exc) == "duplicate_review_unresolved"
                              else FailureCategory.STRUCTURAL),
                ))
                if isinstance(exc, DuplicateRejection)
                else exc
            )
            footprint("reading.bank.candidate_rejected")
            provenance.pop("acceptance", None)
            reasons.append(str(error))
            record_failure(error)
            primary_defect = error.defects[0]
            primary_category = (
                primary_defect.category or primary_defect.classified().category
                or FailureCategory.STRUCTURAL
            )
            semantic_pending = answer_review_failed or primary_defect.code in {
                "pair_review_unresolved", "duplicate_review_unresolved",
            } or (
                primary_defect.stage == semantic_review.ANSWERS
                and primary_category in {FailureCategory.EXECUTION, FailureCategory.CONTRACT}
            )
            review_failure = reviewer_response_failed or semantic_pending or (
                primary_defect.stage == "review"
                and primary_category in {FailureCategory.EXECUTION, FailureCategory.CONTRACT}
            )
            preserve_review = bool(
                profile.preserve_candidate_on_review_failure
                and review_failure
                and ((semantic_pending and room(2 if answer_review_failed else 1)) or (
                    not semantic_pending and provenance["call_counts"].get("review", 0)
                    < budgets["stage_attempt_limits"]["review"]
                ))
                and draft is not None
                and result is not None
            )
            verdict_outcome = "review_pending" if preserve_review else "rejected"
            finalize(verdict_outcome)
            passage_verdicts = _passage_verdicts(
                slots,
                outcome=verdict_outcome,
                defects=error.defects,
                result=result,
                draft=draft,
                warnings=review_warnings,
                stages=provenance["stages"],
            )
            if (
                draft is None and provenance["calls"]
                and provenance["calls"][-1]["segment"] == "questions"
                and primary_category == FailureCategory.EXECUTION
            ):
                for passage in passage_verdicts:
                    passage.update(
                        outcome="frozen",
                        word_count=trace_calls[-1]["passage_words"],
                        paragraph_count=len(trace_calls[-1]["paragraph_words"]),
                    )
            _emit_passage_verdicts(passage_verdicts)
            llm_log.event(
                "candidate_verdict",
                outcome=verdict_outcome,
                reason=str(error),
                code=error.defects[0].code,
                stage=error.defects[0].stage,
                stages=provenance["stages"],
                defects=[defect.record() for defect in error.defects],
                warnings=list(review_warnings),
                passage_verdicts=[
                    {
                        "passage_slot": item["passage_slot"],
                        "outcome": item["outcome"],
                        "reasons": item["reasons"],
                    }
                    for item in passage_verdicts
                ],
            )
            provenance.update(
                rejection_reasons=reasons.copy(),
                recovery_events=recovery_events,
                passage_verdicts=passage_verdicts,
            )
            observed = primary_defect.observed if isinstance(primary_defect.observed, dict) else {}
            revision = observed.get("content_plan_revision")
            regenerate = (
                op == "generate" and revision is not None and bool(observed.get("passage_issue"))
                and primary_category not in {FailureCategory.EXECUTION, FailureCategory.BUDGET}
                and str(error) not in PERMANENT_ERRORS | {"allocation_search_limit"}
                and candidate_attempts < settings.reading_candidate_attempts
                and room(GENERATION_OPERATIONS)
            )
            if revision is not None:
                source_title = observed["source_title"]
                provenance["passage_disposition"] = {
                    "action": "regenerate" if regenerate else "reject",
                    "source_passage_version": observed["source_passage_version"],
                    "reason": revision,
                    "budget": {"candidate_attempts_used": candidate_attempts,
                               "candidate_attempts_limit": settings.reading_candidate_attempts,
                               "room_for_new_passage": room(GENERATION_OPERATIONS)},
                }
                attempt_log.record(
                    "passage", "passage-disposition", data=provenance["passage_disposition"],
                    section="Passage generation",
                )
                if regenerate:
                    previous_content = (*previous_content, source_title)
                    retired_prose.add(observed["source_prose_hash"])
                    previous_preflight = observed
                    passage_plan_revision = {
                        **revision,
                        "source_passage_version": observed["source_passage_version"],
                    }
            if op == "refine" and not preserve_review and primary_category not in {
                FailureCategory.EXECUTION, FailureCategory.BUDGET,
            }:
                assert preparation is not None
                refine_call: dict[str, Any] = next(
                    (call for call in provenance["calls"] if call["operation"] == "refine"), {},
                )
                attempt_version = refinement_version or refinement.attempt_version(
                    previous_draft, None, scope, refine_call.get("output_fingerprint"),
                )
                rejected = draft.model_dump() if draft is not None else previous_draft
                records = refinement.repair_feedback(
                    error.defects, rejected, slots, scope, previous_assembly, preparation.index,
                    namespace=identifier_namespace,
                )
                unresolved = refinement.record_rejection(
                    refinement_history, {**attempt_version, "installed": refinement_validated},
                    details["defects"], records,
                    stall_limit=profile.max_stalled_refinements,
                )
                if unresolved:
                    provenance["unresolved_refinement"] = unresolved
                    attempt_log.record("refine", "unresolved-failure", status="rejected",
                                       data=unresolved, section="Refinement")
            if preserve_review:
                assert result is not None
                # The candidate passed every deterministic check. A dead or
                # malformed reviewer is not evidence that its content is bad.
                # Keep the module validating (the trigger permits validating ->
                # validating) so a reviewer failure does not lose the candidate,
                # and write a failure review record plus any partial evidence
                # provenance so the preserved row is observable rather than
                # leaving blind_review NULL.
                if isinstance(exc, DuplicateRejection):
                    db.execute("UPDATE reading_modules SET duplicate_checks=%s WHERE id=%s",
                               (Jsonb(exc.record()), module_id))
                review_record = {
                    "status": "inconclusive",
                    "failure": {
                        "stage": primary_defect.stage,
                        "code": primary_defect.code,
                        "category": primary_category.value,
                    },
                    "findings": [
                        item.model_dump()
                        for item in (getattr(review_draft, "findings", None) or [])
                    ][:8],
                    "evidence_provenance": dict(evidence_provenance),
                }
                if review is not None:
                    review_record["review"] = review.model_dump()
                db.execute(
                    "UPDATE reading_modules SET blind_review=%s WHERE id=%s",
                    (Jsonb(review_record), module_id),
                )
                provenance["review_input"] = _freeze_review_input(
                    snapshot, allocations, slots, result, draft, extras, counterpart,
                )
                provenance.setdefault("recovery", {}).update(
                    status="pending", first_pending_at=datetime.now(UTC).isoformat(),
                )
                if primary_defect.code == "rate_limit":
                    delay = max(
                        settings.reading_provider_cooldown_seconds,
                        reliability.retry_after(trace_calls[-1].get("retry_after")),
                    )
                    provenance["recovery"]["next_eligible_at"] = (
                        datetime.now(UTC) + timedelta(
                            seconds=min(delay, max(0, deadline - monotonic())),
                        )
                    ).isoformat()
                provenance["outcome"] = "review_pending"
                provenance["review_failure"] = [
                    defect.record() for defect in error.defects
                ]
                provenance["evidence_provenance"] = dict(evidence_provenance)
                db.execute(
                    """UPDATE reading_modules SET status='validating',provenance=%s
                       WHERE id=%s""",
                    (Jsonb(provenance), module_id),
                )
                attempt_log.current().finish("pending", provenance=provenance)
                reasons.append("review_pending")
                break
            next_scope = (
                scope if op == "refine" and not refinement_validated
                else repair_scope(list(error.defects), slots)
            )
            if (
                next_scope and not next_scope.intersection(p["slot"] for p in slots)
                and not provenance.get("unresolved_refinement")
                and (
                    not room(2) or refinements >= refinement_limit
                )
            ):
                exhausted = {
                    "scope": sorted(next_scope),
                    "reason": str(error),
                    "defects": provenance.get("defects", []),
                }
                provenance["refinement_exhausted"] = exhausted
                attempt_log.record("refine", "repair-exhausted", status="rejected",
                                   data=exhausted, section="Refinement")
            db.execute(
                """UPDATE reading_modules SET status='rejected',provenance=%s,duplicate_checks=%s
                   WHERE id=%s""",
                (
                    Jsonb(provenance),
                    Jsonb(exc.record())
                    if isinstance(exc, DuplicateRejection)
                    else None,
                    module_id,
                ),
            )
            last_rejection = (str(error), provenance)
            attempt_log.record("approval", "candidate-rejected", status="rejected",
                               code=str(error), data={"module_id": module_id})
            latest_call: dict[str, Any] = next(
                (call for call in reversed(provenance["calls"])
                 if call["segment"] != adjudication.STAGE),
                {},
            )
            preflight_response_failed = (
                latest_call.get("segment") in preflight.STAGES and revision is None
                and (primary_category == FailureCategory.CONTRACT
                     or str(error) == "passage_version_mismatch")
            )
            if (
                provenance.get("unresolved_refinement")
                or reviewer_response_failed
                or preflight_response_failed
                or (op == "generate" and preparation is not None and draft is None)
                or primary_defect.code == "judgment_replacement_unavailable"
                or str(exc) in PERMANENT_ERRORS
                or primary_category in {FailureCategory.EXECUTION, FailureCategory.BUDGET}
            ):
                break
            if str(exc) == "allocation_search_limit" or (revision is not None and not regenerate):
                break
            permitted = {
                "reference_resolution", "educational_validation", "review", "refinement",
                semantic_review.ANSWERS,
            }
            if op == "refine" and not refinement_validated:
                preparation, allocations, slots = trusted_plan
                # Keep the trusted draft when a replacement fails a deterministic gate.
                feedback = list({
                    (d.stage, d.code, d.entity, d.path): d for d in [*feedback, *error.defects]
                }.values())
                continue
            if draft is not None and all(
                defect.stage in permitted and defect.entity is not None for defect in error.defects
            ):
                previous, previous_assembly, previous_id = draft, result, module_id
                permitted_scope = repair_scope(list(error.defects), slots)
                # Full regeneration is required for passage defects. A scoped patch
                # always sees and preserves the same frozen passage.
                if permitted_scope.intersection(p["slot"] for p in slots):
                    permitted_scope = set()
            else:
                previous, previous_assembly, previous_id = None, None, None
                review_dependencies = []
                permitted_scope = set()
            feedback = [] if regenerate else list(error.defects)
    if last_rejection is not None and attempt_log.current().status == "running":
        reason, previous_provenance = last_rejection
        attempt_log.current().finish("rejected", reason=reason, provenance=previous_provenance)
    footprint("reading.bank.generation_exhausted")
    return GenerationResult(trace_id, None, tuple(reasons or ["call_budget"]))
