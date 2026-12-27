"""Pre-generate, independently review, and freeze modules outside learner requests."""

import json
import re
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
from app.assessment.reading import configuration, reliability
from app.assessment.reading import draft_contracts_v3 as reviewed
from app.assessment.reading.assembly import (
    Assembly,
    PassageRefs,
    QuestionRefs,
    assemble,
    assemble_review,
    enforce_preservation,
    repair_scope,
    slot_table,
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
    ProgressTracker,
    review_contract_issues,
    review_quality_issues,
)
from app.assessment.reading.defects import (
    Defect,
    DraftFailure,
    FailureCategory,
    Severity,
    json_type,
    schema_defects,
)
from app.assessment.reading.draft_contracts import (
    GenerationDraft,
)
from app.assessment.reading.duplicates import (
    DuplicateRejection,
    SemanticProvider,
    check_duplicates,
)
from app.assessment.reading.fixtures import ReadingFixture
from app.assessment.reading.profiles import for_skill, is_modern, is_weighted, recovery_for
from app.assessment.reading.sentences import annotated_passage, sentence_index
from app.assessment.reading.skill import (
    ADAPTIVE_SKILLS,
    FLEXIBLE_SKILLS,
    SCOPED_SKILLS,
    Allocation,
    Operation,
    load_blueprint_contexts,
    select_allocations,
)
from app.assessment.reading.text import ReadingError, require, word_count
from app.assessment.reading.validation import (
    normalize_count_variants,
    passage_length_ok,
    validate_candidate,
    validate_review,
)
from app.assessment.text_ai import transport
from app.assessment.text_ai.configuration import (
    PERMANENT_ERRORS,
    ProviderError,
    reading_providers,
    resolve_reading,
)
from app.assessment.text_ai.usage import summarize
from app.config import get_settings
from app.footprints import footprint, traced

from . import draft_contracts_v2 as timed
from . import scope as scoped
from .allocation import validate_revision

SCHEMA_IDS = dict(
    generate="reading-module-candidate",
    refine="reading-module-candidate",
    review="reading-module-review",
)

# Retry the same operation before attempting another candidate.
TRANSIENT_ERRORS = frozenset(
    {"rate_limit", "timeout", "connection", "dns_failure", "provider_error"}
)
TRANSIENT_RETRIES = 2

def _safe_word_aim(words: dict) -> int:
    """Aim below the midpoint so modest model overshoot stays inside the range."""
    low, high = words["min"], words["max"]
    return low + round((high - low) * 0.25)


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
    if type(actual) is int and actual >= 0:
        return actual
    if "inference_attempts" in call:
        return len(call["inference_attempts"])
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


def _provider_failure(exc):
    stage = (
        "json_decoding" if exc.code in {"invalid_json", "duplicate_json_member"}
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


def _paragraph_plan(target):
    count = max(3, round(target / (52 if target >= 400 else 68)))
    return count, round(target / count)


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
    flexible=False,
    language="en",
    public_passages=(),
    frozen_passage=None,
    segment=None,
    word_pattern=True,
    flat_bank=False,
    sentence_evidence=False,
    bind_review_keys=False,
):
    """Require one object per allocated slot, including an independent UNSOLVED path."""
    schema = deepcopy(schema)
    if not sentence_evidence:
        # Keep the legacy wire contract byte-for-byte: sentence references were
        # introduced with skill 2.6.0 and old providers must not be asked for them.
        def strip_sentences(node):
            if isinstance(node, dict):
                properties = node.get("properties")
                if isinstance(properties, dict) and "sentence_ids" in properties:
                    properties.pop("sentence_ids")
                    if isinstance(node.get("required"), list):
                        node["required"] = [r for r in node["required"] if r != "sentence_ids"]
                    # TextEvidence became permissive in 2.6.0 so providers may
                    # cite sentence IDs. Restore the historical wire contract
                    # for every older skill version.
                    if "kind" in properties and "anchors" in properties:
                        properties["kind"].pop("default", None)
                        properties["anchors"].pop("default", None)
                        properties["anchors"]["minItems"] = 1
                        required = list(node.get("required", ()))
                        for name in ("kind", "anchors"):
                            if name not in required:
                                required.append(name)
                        node["required"] = required
                for value in node.values():
                    strip_sentences(value)
            elif isinstance(node, list):
                for value in node:
                    strip_sentences(value)
        strip_sentences(schema)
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
        if bind_review_keys:
            del props["question"]
            item["required"].remove("question")
        else:
            props["question" if review else "slot"] = {"type": "string", "enum": [slot]}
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
            if options:
                item["properties"]["answer"] = {
                    "type": "string",
                    "enum": [o["ref"] for o in options],
                }
            item = {"anyOf": [item, branch("UNSOLVED", slot)]}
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
        v3 = bank_only or "PassageDraft" in definitions
        if v3:
            definitions["Normalization"]["properties"]["surrounding_punctuation"] = {
                "type": "string",
                "enum": [""],
            }
            # A citation belongs to one paragraph. Ranges such as "a-d" cannot
            # be resolved, even when a main-idea question spans the whole text.
            longest = max(p["paragraphs"]["max"] for p in passages)
            letters = list("abcdefghijklmnopqrstuvwxyz"[:longest])
            definitions["Excerpt"]["properties"]["paragraph"] = {"type": "string", "enum": letters}
            if flexible:
                searched = definitions["AbsenceEvidence"]["properties"]["searched"]
                searched["items"] = {"type": "string", "enum": letters}
        template = definitions.pop(
            "GroupsOnly" if bank_only else "PassageDraft" if v3 else "DraftPassage"
        )
        for passage in passages:
            slot = passage["slot"]
            item = deepcopy(template)
            props = item["properties"]
            props["slot"] = {"type": "string", "enum": [slot]}
            if v3:
                count = passage["paragraphs"]["max"]
                if not bank_only:
                    _paragraph_schema(
                        props, definitions, passage, letters, word_pattern=word_pattern
                    )
                for q in passage["questions"]:
                    question_props = fields[q["slot"]]["properties"]
                    if "options" in question_props:
                        question_props["answer"] = {"type": "string", "enum": list("abcd")}
                    elif flexible and q["family"] == "MATCHING_INFORMATION":
                        question_props["answer"] = {
                            "type": "string",
                            "enum": letters[:count],
                        }
                    if "max_words" in q:
                        question_props["answer"]["items"] = {
                            "type": "string",
                            "pattern": rf"^\S+( \S+){{0,{q['max_words'] - 1}}}$",
                        }
                    if "group" in question_props:
                        question_props["group"] = {"type": "string", "enum": [q["group"]]}
                    if q["family"].endswith("_COMPLETION"):
                        label = r"[^|_]{1,60}[|]" if q["family"] == "TABLE_COMPLETION" else ""
                        if flexible and label:
                            label = r"([^|_]{1,60}[|]){1,3}"
                        question_props["prompt"] = {
                            "type": "string",
                            "pattern": "^" + label + r"[^|_]{0,180}___[^|_]{0,180}$",
                        }
                    if q.get("competency") == "R09":
                        evidence = deepcopy(definitions["TextEvidence"])
                        evidence["properties"]["anchors"]["minItems"] = 2
                        question_props["evidence"] = evidence
                    if q.get("difficulty") == "A1" and q["family"] in EXTRACTIVE:
                        evidence = deepcopy(definitions["TextEvidence"])
                        excerpt = deepcopy(definitions["Excerpt"])
                        excerpt["properties"]["paragraph"] = {"type": "string", "enum": letters[:2]}
                        evidence["properties"]["anchors"]["items"] = excerpt
                        question_props["evidence"] = evidence
                    if not flexible and q["family"] == "REFERENCE_IDENTIFICATION":
                        fields[q["slot"]]["properties"]["expression"] = {
                            "type": "object",
                            "properties": {
                                "paragraph": {"type": "string", "enum": ["b"]},
                                "text": {"type": "string", "enum": ["It"]},
                            },
                            "additionalProperties": False,
                        }
                    elif flexible and q["family"] == "REFERENCE_IDENTIFICATION":
                        # The expression is the pronoun itself. Constrain it to
                        # third-person pronouns so a noun phrase or "I" cannot be
                        # decoded into this slot, and let the assembler normalize
                        # sentence-initial capitalization from the passage.
                        pronouns = ["It", "it", "They", "they", "He", "he", "She", "she"]
                        question_props["expression"] = {
                            "type": "object",
                            "additionalProperties": False,
                            "properties": {
                                "paragraph": {"type": "string", "enum": letters[:count]},
                                "text": {"type": "string", "enum": pronouns},
                            },
                        }
                        if frozen_passage and frozen_passage["slot"] == slot:
                            occurrences = _unique_reference_occurrences(
                                frozen_passage["paragraphs"]
                            )
                            if occurrences:
                                question_props["expression"] = {
                                    "anyOf": [
                                        {
                                            "type": "object",
                                            "additionalProperties": False,
                                            "properties": {
                                                "paragraph": {"type": "string", "enum": [ref]},
                                                "text": {"type": "string", "enum": pronouns},
                                            },
                                            "required": ["paragraph", "text"],
                                        }
                                        for ref, pronouns in occurrences.items()
                                    ]
                                }
                groups = {}
                for spec in passage["groups"]:
                    group = deepcopy(definitions["Group"])
                    group_props = group["properties"]
                    group_props["ref"] = {"type": "string", "enum": [spec["ref"]]}
                    family = spec["family"]
                    headers = 2 if family == "TABLE_COMPLETION" else 0
                    group_props["headers"].update(
                        minItems=headers, maxItems=4 if flexible and headers else headers
                    )
                    options = group_props["options"]
                    if family == "MATCHING_INFORMATION":
                        group_props["reuse"] = {"type": "boolean", "enum": [True]}
                        if flexible:
                            options.update(minItems=0, maxItems=count)
                        else:
                            options.update(minItems=0, maxItems=count)
                    elif family in MATCHING:
                        options.update(minItems=len(spec["questions"]) + 1)
                        if flexible and family in {
                            "MATCHING_HEADINGS",
                            "MATCHING_SENTENCE_ENDINGS",
                        }:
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
                continue
            if target := passage.get("words", {}).get("target"):
                count, _ = _paragraph_plan(target)
                props["paragraphs"].update(minItems=count, maxItems=count)
            matching = [q for q in passage["questions"] if q["family"] == "MATCHING_HEADINGS"]
            groups = props["heading_groups"]
            groups["minItems"] = groups["maxItems"] = int(bool(matching))
            if matching:
                group = deepcopy(definitions["DraftHeadingGroup"])
                group_ref = {"type": "string", "enum": [f"headings-{slot[-1]}"]}
                group["properties"]["ref"] = group_ref
                group["properties"]["headings"]["minItems"] = len(matching) + 2
                groups["items"] = group
                for q in matching:
                    fields[q["slot"]]["properties"]["group"] = group_ref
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


def _unpack_slots(raw, field, slots, ref, *, records=None):
    items = raw.get(field)
    if (
        isinstance(items, dict)
        and items.keys() == {q["slot"] for q in slots}
        and all(isinstance(item, dict) for item in items.values())
    ):
        if ref == "slot" and all(item.get(ref, key) == key for key, item in items.items()):
            bound = []
            for spec in slots:
                key = spec["slot"]
                item = dict(items[key])
                _bind_slot(item, field, key, records)
                bound.append(item)
            return {**raw, field: bound}
        if all(item.get(ref) == key for key, item in items.items()):
            return {**raw, field: [items[q["slot"]] for q in slots]}
        prompts = {slot["slot"]: slot.get("prompt") for slot in slots}
        if ref == "question" and all(
            item.get(ref) in (None, key, prompts[key]) for key, item in items.items()
        ):
            # A matching prompt echo carries no competing slot information.
            repaired = {key: {**item, "question": key} for key, item in items.items()}
            return {**raw, field: [repaired[q["slot"]] for q in slots]}
    return raw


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


def _canonical_options_for_group(source_passages, group_ref, passage_slot=None):
    """Look up canonical options for a matching group ref.

    source_passages: list of passage dicts, each with an optional "groups"
    list containing {"ref": ..., "options": [...]}. Returns the canonical
    options list or None when the group is not found.
    """
    matches = [
        group for passage in source_passages
        if isinstance(passage, dict)
        and (passage_slot is None or passage.get("slot") == passage_slot)
        and isinstance(passage.get("groups"), list)
        for group in passage["groups"]
        if isinstance(group, dict) and group.get("ref") == group_ref
    ]
    if len(matches) == 1 and isinstance(matches[0].get("options"), list):
        return matches[0]["options"]
    return None


def _options_agree_with_canonical(echoed, canonical):
    """Return True when echoed options semantically match canonical group options.

    Safe to remove only when every echoed option ref maps to the same
    canonical text (casefold/whitespace-normalized). Different refs or
    conflicting texts mean an ambiguous or conflicting mapping that must
    not be silently discarded.
    """
    def by_ref(options):
        return {
            option["ref"]: option["text"].strip().casefold()
            for option in options
            if isinstance(option, dict)
            and isinstance(option.get("ref"), str)
            and isinstance(option.get("text"), str)
        }

    if not echoed or not canonical:
        return False
    echoed_by_ref, canonical_by_ref = by_ref(echoed), by_ref(canonical)
    return (
        len(echoed_by_ref) == len(echoed)
        and len(canonical_by_ref) == len(canonical)
        and echoed_by_ref.items() <= canonical_by_ref.items()
    )


def _bind_reference(item, field, ref):
    if item.setdefault(field, ref) != ref:
        raise DraftFailure(Defect("draft_schema", "invalid_reference"))


def _bind_slot(item, field, key, records):
    missing = "slot" not in item
    _bind_reference(item, "slot", key)
    if missing and records is not None:
        records.append({"rule": "bind_enclosing_slot", "field": field, "slot": key})


def _key_patch_slots(items):
    result = {}
    for item in items:
        if isinstance(item, dict) and isinstance(item.get("slot"), str):
            slot = item["slot"]
            if slot in result:
                raise DraftFailure(Defect("draft_schema", "duplicate_reference"))
            result[slot] = item
    return result


def _strip_authoring_word_count(raw, records):
    """Strip integer metadata only from draft envelopes and authored passages."""
    if not isinstance(raw, dict) or "scoring_units" in raw or "public" in raw:
        return

    def strip(item, field):
        if type(item.get("word_count")) is int:
            del item["word_count"]
            records.append({
                "rule": "authoring_word_count", "field": field,
                "transformed": True, "validation_passed": False,
            })

    strip(raw, "word_count")
    passages = raw.get("passages")
    items = passages if isinstance(passages, list) else (
        list(passages.values()) if isinstance(passages, dict) and "slot" not in passages
        else [passages]
    )
    for index, item in enumerate(items):
        if isinstance(item, dict) and isinstance(item.get("slot"), str) and "id" not in item:
            strip(item, f"passages.{index}.word_count")


def _normalize_patch(raw, previous=None, *, records=None):
    """Coerce free-model replacement shapes into the keyed patch contract.

    Strict schema routes already return the exact patch. Prompt-injected and
    ``json_object`` routes sometimes echo the draft shape instead: passages at
    the top level, lists instead of slot-keyed maps, or paragraph/group maps
    instead of ordered lists. Every repair below is unambiguous because keys are
    slot refs; scope filtering and preservation checks still decide what may
    change.
    """
    if not isinstance(raw, dict):
        return raw
    patch = deepcopy(raw)
    patch.pop("rationale", None)
    # Canonical groups from the previous draft, used to decide whether a
    # matching question's echoed options agree before they are dropped.
    canonical_passages = []
    if isinstance(previous, dict):
        cp = previous.get("passages") or []
        if isinstance(cp, list):
            canonical_passages = cp
        elif isinstance(cp, dict):
            for key, item in cp.items():
                if isinstance(item, dict):
                    item = deepcopy(item)
                    _bind_reference(item, "slot", key)
                    canonical_passages.append(item)
    passages = patch.get("passages")
    if passages is None:
        lifted = {
            key: value
            for key, value in patch.items()
            if key.startswith("passage-") and isinstance(value, dict)
        }
        for key in lifted:
            patch.pop(key, None)
        passages = lifted or None
    if isinstance(passages, dict) and isinstance(passages.get("slot"), str):
        passages = {passages["slot"]: passages}
    if isinstance(passages, list):
        passages = _key_patch_slots(passages)
    if isinstance(passages, dict):
        normalized = {}
        for key, item in passages.items():
            if not isinstance(item, dict):
                continue
            item = deepcopy(item)
            if item.setdefault("slot", key) != key:
                raise DraftFailure(Defect("refinement", "refinement_scope", key))
            paragraphs = item.get("paragraphs")
            if isinstance(paragraphs, dict):
                converted = []
                for ref, paragraph in paragraphs.items():
                    if isinstance(paragraph, str):
                        converted.append({"ref": ref, "text": paragraph})
                    elif isinstance(paragraph, dict):
                        paragraph = deepcopy(paragraph)
                        _bind_reference(paragraph, "ref", ref)
                        converted.append(paragraph)
                item["paragraphs"] = converted
            groups = item.get("groups")
            if isinstance(groups, dict):
                converted = []
                for ref, group in groups.items():
                    if isinstance(group, dict):
                        group = deepcopy(group)
                        _bind_reference(group, "ref", ref)
                        converted.append(group)
                item["groups"] = converted
            normalized[key] = item
        patch["passages"] = normalized
    questions = patch.get("questions")
    if isinstance(questions, dict) and isinstance(questions.get("slot"), str):
        questions = {questions["slot"]: questions}
    if isinstance(questions, list):
        questions = _key_patch_slots(questions)
    if isinstance(questions, dict):
        normalized = {}
        for key, item in questions.items():
            if not isinstance(item, dict):
                continue
            item = deepcopy(item)
            if item.setdefault("slot", key) != key:
                raise DraftFailure(Defect("refinement", "refinement_scope", key))
            # Matching questions: only drop echoed options when they agree
            # with the canonical group. Conflicting or ambiguous mappings
            # are left in place for validation to catch instead of silently
            # changing answer semantics.
            if str(item.get("family", "")).startswith("MATCHING_"):
                echoed = item.get("options")
                if isinstance(echoed, list):
                    group_ref = item.get("group")
                    canonical = _canonical_options_for_group(
                        canonical_passages, group_ref
                    )
                    if canonical is not None and _options_agree_with_canonical(
                        echoed, canonical
                    ):
                        item.pop("options", None)
            normalized[key] = item
        patch["questions"] = normalized
    # Clean group-level echoes and null option definitions in refine patches.
    if isinstance(patch.get("passages"), dict):
        for passage in patch["passages"].values():
            if not isinstance(passage, dict):
                continue
            groups = passage.get("groups")
            if isinstance(groups, list):
                for group in groups:
                    if not isinstance(group, dict):
                        continue
                    group.pop("family", None)
                    group.pop("questions", None)
                    _repair_option_extras(group.get("options"))
            elif isinstance(groups, dict):
                for group in groups.values():
                    if not isinstance(group, dict):
                        continue
                    group.pop("family", None)
                    group.pop("questions", None)
                    _repair_option_extras(group.get("options"))
    _strip_authoring_word_count(patch, records if records is not None else [])
    for key in ("metadata", "operation", "previous_content", "segment", "previous_passages"):
        patch.pop(key, None)
    return patch


def _merge_patch(raw, previous, scope, *, records=None):
    """Apply only the replacements the repair scope allows.

    A model may omit an affected slot or resend the whole draft; either way the
    previous draft stays authoritative outside the replacements actually
    supplied. Validation then reports any defect that remains.
    """
    result = deepcopy(previous)
    patch = _normalize_patch(raw, previous, records=records)
    if not isinstance(patch, dict):
        raise DraftFailure(Defect("refinement", "refinement_scope"))
    if patch.keys() - {"passages", "questions"}:
        raise DraftFailure(Defect("draft_schema", "schema_validation"))
    scope = set(scope)
    replaced = 0
    for field in ("questions", "passages"):
        keys = {item["slot"] for item in previous[field]} & scope
        if not keys:
            continue
        items = patch.get(field)
        if not isinstance(items, dict):
            continue
        selected = {
            key: item
            for key, item in items.items()
            if key in keys and isinstance(item, dict) and item.get("slot") == key
        }
        if not selected:
            continue
        replaced += len(selected)
        result[field] = [selected.get(item["slot"], item) for item in result[field]]
    if not replaced:
        raise DraftFailure(Defect("refinement", "refinement_scope"))
    return result


def _normalize_generate_shape(raw, slots, *, segment=None, records=None):
    """Lift draft-shaped free-model output into the keyed contract.

    Prompt-injected routes sometimes return passages/questions at the top level
    (passage-a, passage-b, q-a-1, ...) instead of nested under "passages"/"questions".
    Lift them so the slot unpacking below can convert to ordered lists. Strict
    schema routes already return the nested shape, so this is a no-op for them.
    """
    normalized = deepcopy(raw)
    passage_slots = {s["slot"] for s in slots}
    passage_for_question = {
        question["slot"]: passage["slot"] for passage in slots for question in passage["questions"]
    }

    if segment == "questions" and isinstance(normalized.get("passages"), dict):
        passages = normalized["passages"]
        for field in ("questions", "rationale"):
            if field in passages and (
                field == "rationale"
                or field not in normalized
                or normalized[field] == passages[field]
            ):
                nested_value = passages.pop(field)
                normalized.setdefault(field, nested_value)
        for slot in passage_slots:
            passage = passages.get(slot)
            if isinstance(passage, dict):
                if "passages" in passage and passage["passages"] is None:
                    del passage["passages"]
    elif segment in ("passage", "length_repair"):
        # Prompt-guided models sometimes echo input metadata. The backend counts prose.
        if normalized.get("operation") == "generate":
            del normalized["operation"]
        normalized.pop("metadata", None)
        passages = normalized.get("passages")
        if isinstance(passages, dict):
            for passage in passages.values():
                if not isinstance(passage, dict):
                    continue
                passage.pop("metadata", None)

    if "passages" not in normalized:
        lifted = {
            key: normalized.pop(key)
            for key in list(normalized.keys())
            if key in passage_slots and isinstance(normalized.get(key), dict)
        }
        if lifted:
            normalized["passages"] = lifted

    if "questions" not in normalized:
        lifted = {
            key: normalized.pop(key)
            for key in list(normalized.keys())
            if key in passage_for_question and isinstance(normalized.get(key), dict)
        }
        if lifted:
            normalized["questions"] = lifted

    for field in ("passages", "questions"):
        items = normalized.get(field)
        if isinstance(items, dict):
            for slot, item in items.items():
                if isinstance(item, dict):
                    _bind_slot(item, field, slot, records)

    passages = normalized.get("passages")
    if isinstance(passages, dict):
        for passage in passages.values():
            if not isinstance(passage, dict):
                continue
            paragraphs = passage.get("paragraphs")
            if isinstance(paragraphs, dict):
                converted = []
                for ref, paragraph in paragraphs.items():
                    if isinstance(paragraph, str):
                        converted.append({"ref": ref, "text": paragraph})
                    elif isinstance(paragraph, dict):
                        paragraph = deepcopy(paragraph)
                        _bind_reference(paragraph, "ref", ref)
                        converted.append(paragraph)
                passage["paragraphs"] = converted
            groups = passage.get("groups")
            if isinstance(groups, dict):
                converted = []
                for ref, group in groups.items():
                    if isinstance(group, dict):
                        group = deepcopy(group)
                        _bind_reference(group, "ref", ref)
                        group.pop("family", None)
                        group.pop("questions", None)
                        _repair_option_extras(group.get("options"))
                        converted.append(group)
                passage["groups"] = converted
    # Matching questions: only drop echoed options when they agree with the
    # canonical group in the same draft. Conflicting or ambiguous mappings
    # are left in place for validation to catch.
    passage_groups = {}
    if isinstance(passages, dict):
        for passage in passages.values():
            if isinstance(passage, dict):
                passage_groups[passage.get("slot")] = passage
    questions = normalized.get("questions")
    if isinstance(questions, dict):
        for slot, item in questions.items():
            if not isinstance(item, dict):
                continue
            if str(item.get("family", "")).startswith("MATCHING_"):
                echoed = item.get("options")
                if isinstance(echoed, list):
                    passage_slot = passage_for_question.get(slot)
                    group_ref = item.get("group")
                    source = list(passage_groups.values())
                    canonical = _canonical_options_for_group(
                        source, group_ref, passage_slot
                    )
                    if (
                        passage_slot is not None and canonical is not None
                        and _options_agree_with_canonical(echoed, canonical)
                    ):
                        item.pop("options", None)
    _strip_authoring_word_count(normalized, records if records is not None else [])
    return normalized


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
        if not review:
            spec = next(q for p in data["slots"] for q in p["questions"] if q["slot"] == slot)
            if spec.get("difficulty") == "A1":
                paragraphs = [p for p in paragraphs if p["ref"] in {"a", "b"}]
        choices = list(
            dict.fromkeys(
                sentence
                for p in paragraphs
                for sentence in re.split(r"(?<=[.!?])\s+", p["text"].strip())
                if sentence and p["text"].count(sentence) == 1
            )
        )
        if not choices:
            continue
        if (
            not review
            and data.get("skill_version") not in FLEXIBLE_SKILLS
            and props.get("answer", {}).get("type") == "array"
        ):
            if limit := spec.get("max_words"):
                spans = _extract_choices(source, slot, choices, limit)
                if spans:
                    props["answer"].update(maxItems=1, items={"type": "string", "enum": spans})
        evidence = deepcopy(schema["$defs"]["TextEvidence"])
        if defect["code"] == "synthesis_span":
            evidence["properties"]["anchors"]["minItems"] = 2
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


def _clean_excerpts(items):
    if not isinstance(items, list):
        return items
    return [
        {key: item[key] for key in ("paragraph", "text") if key in item}
        if isinstance(item, dict)
        else item
        for item in items
    ]


def _repair_review_evidence(container):
    if not isinstance(container, dict):
        return
    evidence = container.get("evidence")
    if not isinstance(evidence, dict):
        return
    if "kind" not in evidence:
        if "anchors" in evidence or {"paragraph", "text"} <= evidence.keys():
            evidence["kind"] = "text"
        elif "searched" in evidence:
            evidence["kind"] = "not_given"
    kind = evidence.get("kind")
    if kind == "text":
        # A single citation object is sometimes placed directly at evidence.
        anchors = evidence.get("anchors")
        if anchors is None and {"paragraph", "text"} <= evidence.keys():
            anchors = [{"paragraph": evidence["paragraph"], "text": evidence["text"]}]
        for key in list(evidence):
            if key not in {"kind", "anchors", "sentence_ids"}:
                evidence.pop(key)
        if anchors is not None:
            evidence["anchors"] = _clean_excerpts(anchors)
    elif kind == "not_given":
        # ``kind`` is the required discriminator for AbsenceEvidence; preserve it
        # alongside the searched/support/contradiction fields instead of
        # stripping it (which would make every not_given review fail validation).
        for key in list(evidence):
            if key not in {
                "kind",
                "searched",
                "support_absent",
                "contradiction_absent",
                "nearby",
            }:
                evidence.pop(key)
        evidence["nearby"] = _clean_excerpts(evidence.get("nearby"))


def _review_options(public, item):
    options = item.get("options")
    if isinstance(options, list) and options:
        return options
    if item.get("family") not in MATCHING:
        return None
    for passage in public.get("passages", ()):
        if passage.get("slot") != item.get("passage"):
            continue
        for group in passage.get("groups", ()):
            if group.get("ref") == item.get("group"):
                return group.get("options")
    return None


def _repair_review_reference(unit, item, public):
    """Restore the two citations a reference review unit needs.

    Free reviewers often quote the antecedent sentence but omit either the
    expression or the exact selected option. The reviewer's option choice is
    canonical and the public passage is immutable, so the required citation
    anchors can be rebuilt unambiguously from those two facts.
    """
    answer = unit.get("answer")
    options = item.get("options")
    if not isinstance(options, list) or not isinstance(answer, str):
        return
    chosen = next(
        (option for option in options if isinstance(option, dict) and option.get("ref") == answer),
        None,
    )
    expression = item.get("expression")
    if chosen is None or not isinstance(expression, dict):
        return
    passage = next(
        (
            row
            for row in public.get("passages", ())
            if isinstance(row, dict) and row.get("slot") == item.get("passage")
        ),
        None,
    )
    if passage is None:
        return
    paragraphs = {
        row.get("ref"): row.get("text", "")
        for row in passage.get("paragraphs", ())
        if isinstance(row, dict)
    }
    expr_ref = expression.get("paragraph")
    expr_text = expression.get("text")
    if (
        expr_ref not in paragraphs
        or not isinstance(expr_text, str)
        or len(
            re.findall(rf"(?<!\w){re.escape(expr_text)}(?!\w)", paragraphs[expr_ref], re.I)
        )
        != 1
    ):
        return
    option_text = chosen.get("text")
    if not isinstance(option_text, str) or not option_text.strip():
        return
    matches = [
        (ref, source[found.start() : found.end()])
        for ref, source in paragraphs.items()
        for found in re.finditer(
            rf"(?<!\w){re.escape(option_text)}(?!\w)", source, re.I
        )
    ]
    same = [match for match in matches if match[0] == expr_ref]
    target = same[0] if same else matches[0] if len(matches) == 1 else None
    if target is None:
        return
    unit["evidence"] = {
        "kind": "text",
        "anchors": [
            {"paragraph": expr_ref, "text": expr_text},
            {"paragraph": target[0], "text": target[1]},
        ],
    }


def _repair_option_extras(options):
    """Drop a null/empty documentation alias some models add to options."""
    if not isinstance(options, list):
        return
    for option in options:
        if not isinstance(option, dict):
            continue
        if "definition" in option and option.get("definition") in (None, ""):
            option.pop("definition")


def _review_scope(data):
    questions = data["public"]["questions"]
    scope = set(data["solve_scope"]) if "solve_scope" in data else None
    return {q["slot"]: q for q in questions if scope is None or q["slot"] in scope}


def _normalize_review(raw, data, records):
    """Normalize documented v2.6.0 representations using only public context."""
    if not isinstance(raw, dict):
        return raw
    raw = deepcopy(raw)
    expected = _review_scope(data)
    public = data["public"]

    def action(name, path, original, canonical, entity=None, *, rejected=False):
        records.append({
            "action": name, "path": path, "entity": entity,
            "original": original, "canonical": canonical,
            "validation_passed": False, "rejected": rejected,
        })

    def conflict(code, path, entity=None, observed=None):
        action(code, path, "conflicting values", None, entity, rejected=True)
        raise DraftFailure(Defect("draft_schema", code, entity, path=path, observed=observed))

    def move(source, target, old, new, action_name, path, entity=None):
        if old not in source:
            return
        if new in target and json.dumps(target[new], sort_keys=True) != json.dumps(
            source[old], sort_keys=True,
        ):
            conflict(
                "conflicting_review_metadata" if new in {"quality", "findings"}
                else "conflicting_review_alias",
                (*path, new), entity,
            )
        target[new] = source.pop(old)
        action(action_name, (*path, new), old, new, entity)

    if "review" in raw and isinstance(raw["review"], dict):
        if len(raw) != 1:
            conflict("conflicting_review_wrapper", ("review",))
        raw = raw["review"]
        action("unwrap_review", ("review",), "wrapped object", "root object")

    units = raw.get("units")
    if isinstance(units, dict):
        for field in ("quality", "findings"):
            move(units, raw, field, field, "relocate_review_metadata", ())
        # One recorded response closed the units object early. Only explicit,
        # allocated slot keys can be continued at the root.
        for slot in expected:
            if slot in raw:
                if slot in units:
                    conflict("duplicate_review_identifier", ("units", slot), slot)
                move(raw, units, slot, slot, "relocate_review_unit", ("units",), slot)
        bound = []
        for slot, item in units.items():
            path = ("units", slot if slot in expected else "<unexpected>")
            if slot not in expected:
                raise DraftFailure(Defect(
                    "draft_schema", "unexpected_review_unit", path=path,
                    missing_ids=tuple(q for q in expected if q not in units),
                ))
            if not isinstance(item, dict):
                raise DraftFailure(Defect(
                    "draft_schema", "invalid_review_unit_type", slot, path=path,
                    expected_type="object", actual_type=json_type(item),
                ))
            if "question" in item and item["question"] != slot:
                embedded = item["question"]
                conflict(
                    "conflicting_review_identifier", (*path, "question"), slot,
                    observed=embedded if isinstance(embedded, str) and embedded in expected
                    else json_type(embedded) if not isinstance(embedded, str) else "<unexpected>",
                )
            if "question" not in item:
                item["question"] = slot
                action("bind_review_identifier", (*path, "question"), "object key", slot, slot)
            bound.append(item)
        units = raw["units"] = bound
        action("unpack_review_units", ("units",), "keyed object", "list")

    if not isinstance(units, list):
        return raw
    for index, unit in enumerate(units):
        if not isinstance(unit, dict) or not isinstance(unit.get("question"), str):
            continue
        slot = unit["question"]
        item = expected.get(slot)
        if item is None:
            continue
        for field in ("prompt", "expression"):
            if field in unit and field in item and unit[field] == item[field]:
                unit.pop(field)
                action("remove_public_echo", ("units", index, field), field, None, slot)
        path = ("units", index)
        judgment = unit.get("judgment")
        container = judgment if isinstance(judgment, dict) else unit
        evidence_path = (*path, "judgment") if container is judgment else path
        evidence = container.get("evidence")
        before = deepcopy(evidence)
        if (
            container.get("answer") == "NOT_GIVEN"
            and isinstance(evidence, dict) and evidence.keys() == {"answer", "evidence"}
            and evidence["answer"] == "NOT_GIVEN" and isinstance(evidence["evidence"], dict)
        ):
            evidence = container["evidence"] = evidence["evidence"]
        if isinstance(evidence, dict):
            if "kind" not in evidence:
                if evidence.keys() & {"anchors", "sentence_ids"} or {
                    "paragraph", "text",
                } <= evidence.keys():
                    evidence["kind"] = "text"
                elif "searched" in evidence:
                    evidence["kind"] = "not_given"
            if (
                evidence.get("kind") == "text"
                and set(evidence) <= {"kind", "paragraph", "text", "sentence_ids"}
                and {"paragraph", "text"} <= evidence.keys()
            ):
                evidence["anchors"] = [
                    {"paragraph": evidence.pop("paragraph"), "text": evidence.pop("text")}
                ]
            if container is unit and evidence.get("kind") == "text":
                move(unit, evidence, "sentence_ids", "sentence_ids", "relocate_review_citations",
                     (*evidence_path, "evidence"), slot)
        if evidence != before:
            action("normalize_review_evidence", (*evidence_path, "evidence"),
                   "alternate citation object", "citation object", slot)
        if item["family"] == unit.get("family") and (options := _review_options(public, item)):
            original = unit.get("answer")
            _repair_choice_answer(unit, options)
            if unit.get("answer") != original:
                action("bind_public_option", (*path, "answer"), "option text", "option ref", slot)

    findings = raw.get("findings")
    if isinstance(findings, list):
        for index, finding in enumerate(findings):
            if not isinstance(finding, dict):
                continue
            path = ("findings", index)
            for field in ("affected", "evidence"):
                move(finding, finding, field + "_ids", field, "canonicalize_review_alias", path)
            severity = finding.get("severity")
            if isinstance(severity, str) and severity != severity.strip().lower():
                finding["severity"] = severity.strip().lower()
                action(
                    "canonicalize_review_severity", (*path, "severity"),
                    "severity label", "lowercase label",
                )

    ids = [unit.get("question") if isinstance(unit, dict) else None for unit in units]
    if (
        ids != list(expected) and len(ids) == len(expected)
        and all(isinstance(slot, str) for slot in ids) and set(ids) == expected.keys()
    ):
        by_slot = dict(zip(ids, units, strict=True))
        raw["units"] = [by_slot[slot] for slot in expected]
        action("order_review_units", ("units",), "reviewer order", "allocation order")
    return raw


def _validate_review_response(raw, data, records, *, audit=None):
    normalized = _normalize_review(raw, data, records)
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
        raise DraftFailure(*defects) from None
    if audit is not None:
        audit["schema_valid"] = True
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


def _repair_draft(raw, public=None, *, records=None):
    """Recover the content defects guidance cannot prevent.

    Inside union branches the ``answer`` pattern has to stay off the wire, so a
    model may occasionally emit the option's text where a reference is
    required; and ``surrounding_punctuation`` is a bare string, so the model
    may write a word like ``none`` instead of the empty character set. Both
    repairs are unambiguous readings of the intent; anything else is left
    alone for validation to reject.
    """
    if not isinstance(raw, dict):
        return raw
    if public is not None:
        # A reviewer may omit evidence.kind, echo authoring metadata, or quote a
        # public option verbatim instead of its short ref. Resolve only against
        # the supplied public projection, never the generator's private key.
        units = raw.get("units")
        if not isinstance(units, list):
            return raw
        for key in list(raw):
            if key not in {"units", "quality", "findings", "difficulty_fit"}:
                raw.pop(key)
        findings = raw.get("findings")
        if isinstance(findings, list):
            for finding in findings:
                if isinstance(finding, dict):
                    # Public contracts name these affected_ids/evidence_ids, while
                    # the reviewer wire contract uses affected/evidence. Accept
                    # the unambiguous alias instead of discarding the target.
                    if "affected" not in finding and isinstance(
                        finding.get("affected_ids"), list
                    ):
                        finding["affected"] = finding["affected_ids"]
                    if "evidence" not in finding and isinstance(
                        finding.get("evidence_ids"), list
                    ):
                        finding["evidence"] = finding["evidence_ids"]
                    severity = finding.get("severity")
                    if isinstance(severity, str):
                        finding["severity"] = severity.strip().lower()
                    for key in list(finding):
                        if key not in {
                            "dimension", "affected", "reason", "severity", "evidence",
                            "scope", "intended_difficulty", "estimated_difficulty",
                            "reading_operation",
                        }:
                            finding.pop(key)
        by_slot = {q["slot"]: q for q in public["questions"]}
        allowed = {"family", "question", "answer", "evidence", "judgment", "reason"}
        for unit in units:
            if not isinstance(unit, dict) or not isinstance(unit.get("question"), str):
                continue
            if unit["question"] not in by_slot:
                matches = [q for q in public["questions"] if q.get("prompt") == unit["question"]]
                if len(matches) == 1:
                    unit["question"] = matches[0]["slot"]
            item = by_slot.get(unit["question"])
            if item is None:
                continue
            for key in list(unit):
                if key not in allowed:
                    unit.pop(key)
            _repair_review_evidence(unit)
            judgment = unit.get("judgment")
            if isinstance(judgment, dict):
                for key in list(judgment):
                    if key not in {"answer", "evidence"}:
                        judgment.pop(key)
                _repair_review_evidence(judgment)
                wrapper = judgment.get("evidence")
                if (
                    judgment.get("answer") == "NOT_GIVEN"
                    and isinstance(wrapper, dict)
                    and wrapper.keys() == {"answer", "evidence"}
                    and wrapper.get("answer") == "NOT_GIVEN"
                    and isinstance(wrapper.get("evidence"), dict)
                ):
                    judgment["evidence"] = wrapper["evidence"]
                    _repair_review_evidence(judgment)
            if item["family"] == unit.get("family"):
                options = _review_options(public, item)
                if options:
                    _repair_choice_answer(unit, options)
                if item["family"] == "REFERENCE_IDENTIFICATION":
                    _repair_review_reference(unit, item, public)
        return raw
    # Authoring metadata belongs to the backend. Models may echo it alongside
    # the content; dropping these known wrapper keys never changes meaning.
    for key in (
        "metadata",
        "operation",
        "previous_content",
        "segment",
        "previous_passages",
    ):
        if key in raw:
            raw.pop(key)
    for field in ("passages", "questions"):
        items = raw.get(field)
        if isinstance(items, dict) and all(isinstance(item, dict) for item in items.values()):
            converted = []
            for key, item in items.items():
                item = deepcopy(item)
                _bind_slot(item, field, key, records)
                converted.append(item)
            raw[field] = converted
    passages, questions = raw.get("passages"), raw.get("questions")
    _strip_authoring_word_count(raw, records if records is not None else [])
    if isinstance(passages, list):
        for passage in passages:
            if not isinstance(passage, dict):
                continue
            passage.pop("metadata", None)
            groups = passage.get("groups")
            if isinstance(groups, list):
                for group in groups:
                    if isinstance(group, dict):
                        group.pop("family", None)
                        # Group membership is allocation-owned, not model-owned.
                        if isinstance(group.get("questions"), list):
                            group.pop("questions")
                        _repair_option_extras(group.get("options"))
            paragraphs = passage.get("paragraphs")
            if isinstance(paragraphs, dict) and all(
                isinstance(item, dict) and item.get("ref") == ref
                for ref, item in paragraphs.items()
            ):
                # A prompt-injected schema occasionally returns paragraphs keyed
                # by their ref even though the contract is an ordered list.
                passage["paragraphs"] = [paragraphs[ref] for ref in sorted(paragraphs)]
                paragraphs = passage["paragraphs"]
            if not isinstance(paragraphs, list):
                continue
            refs = [p.get("ref") for p in paragraphs if isinstance(p, dict)]
            if len({ref for ref in refs if isinstance(ref, str)}) < sum(
                isinstance(ref, str) for ref in refs
            ):
                raise DraftFailure(Defect("draft_schema", "duplicate_reference"))
    if not isinstance(questions, list):
        return raw
    for question in questions:
        if not isinstance(question, dict):
            continue
        # Slot metadata supplied for authoring is not part of the draft contract.
        question.pop("competency", None)
        question.pop("max_words", None)
        # Matching questions sometimes echo the group's options. Drop the echo
        # only when it semantically agrees with the canonical group in public.
        # Conflicting or ambiguous mappings are left in place for validation.
        if str(question.get("family", "")).startswith("MATCHING_") and isinstance(
            question.get("options"), list
        ):
            echoed = question["options"]
            group_ref = question.get("group")
            passage_slot = question.get("passage")
            if public is not None:
                public_passages = public.get("passages") if isinstance(public, dict) else None
                if isinstance(public_passages, list):
                    canonical = _canonical_options_for_group(
                        public_passages, group_ref, passage_slot
                    )
                    if (
                        canonical is not None
                        and _options_agree_with_canonical(echoed, canonical)
                    ):
                        question.pop("options")
        if (
            question.get("family") == "MATCHING_INFORMATION"
            and isinstance(question.get("answer"), str)
            and question.get("paragraph") == question["answer"]
        ):
            question.pop("paragraph")
        judgment = question.get("judgment")
        if isinstance(judgment, dict) and judgment.get("answer") == "NOT_GIVEN":
            evidence = judgment.get("evidence")
            # Some models repeat the complete judgment inside its evidence field.
            if (
                isinstance(evidence, dict)
                and evidence.keys() == {"answer", "evidence"}
                and evidence["answer"] == "NOT_GIVEN"
                and isinstance(evidence["evidence"], dict)
                and evidence["evidence"].get("kind") == "not_given"
            ):
                judgment["evidence"] = evidence["evidence"]
        if not str(question.get("family", "")).startswith("MATCHING_"):
            question.pop("group", None)
        prompt = question.get("prompt")
        # A decoder sometimes wraps the literal blank in paired SOH markers.
        # Only unwrap that exact token; never guess missing letters or punctuation.
        if isinstance(prompt, str) and str(question.get("family")).endswith("_COMPLETION"):
            question["prompt"] = prompt.replace("\x01___\x01", "___")
        if isinstance(prompt, str) and question.get("family") in (
            "REFERENCE_IDENTIFICATION",
            "VOCABULARY_IN_CONTEXT",
        ):
            question["prompt"] = re.sub(r"\x00([\w’'-]+)\x00", r"“\1”", prompt)
        if question.get("family") in (
            "MULTIPLE_CHOICE",
            "REFERENCE_IDENTIFICATION",
            "VOCABULARY_IN_CONTEXT",
        ):
            _repair_option_extras(question.get("options"))
            _repair_choice_answer(question, question.get("options"))
        rules = question.get("normalization")
        if isinstance(rules, dict) and isinstance(rules.get("surrounding_punctuation"), str):
            rules["surrounding_punctuation"] = _repair_punctuation_set(
                rules["surrounding_punctuation"]
            )
    return raw


def _repair_choice_answer(question, options):
    answer = question.get("answer")
    if not isinstance(options, list) or not isinstance(answer, str):
        return
    if any(isinstance(o, dict) and o.get("ref") == answer for o in options):
        return
    matches = [o.get("ref") for o in options if isinstance(o, dict) and o.get("text") == answer]
    if len(matches) == 1 and isinstance(matches[0], str):
        question["answer"] = matches[0]


def _repair_punctuation_set(value: str) -> str:
    return "" if value.strip().casefold() in {"none", "none."} else value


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


def _english_slot_guidance(questions, *, frozen=False):
    """Keep authoring instructions specific to the allocated tasks."""
    families = {q["family"] for q in questions}
    lines = []
    if "REFERENCE_IDENTIFICATION" in families:
        lines.append(
            "Find a short antecedent and its unique third-person pronoun in one paragraph. "
            "Quote them exactly."
            if frozen
            else "Introduce the antecedent as the subject of sentence one. Begin sentence two "
            "with the pronoun. Use the same paragraph for both citations."
        )
    if any(q.get("competency") == "R05" for q in questions):
        lines.append(
            "R05 tests text organization. Ask where the writer introduces a problem, "
            "contrasts explanations or qualifies a claim. Locating a fact alone tests R02."
        )
    if "MATCHING_HEADINGS" in families:
        lines.append("Assign each section a different heading letter. Check for repeated keys.")
    if "MATCHING_SENTENCE_ENDINGS" in families:
        lines.append(
            "Read each stem together with its keyed ending. Check grammar, attribution "
            "and direct support for the entire resulting sentence."
        )
    if families & EXTRACTIVE:
        limits = ", ".join(f"{q['slot']}: {q['max_words']}" for q in questions if "max_words" in q)
        lines.append(
            "Reserve a separate fact for each extract. Every entry in the answer array must be "
            "a complete answer copied as a continuous phrase from one cited excerpt. Keep it "
            "out of all question and option text. Include additional variants only if each "
            "one independently answers the prompt, occurs verbatim and fits the word limit."
        )
        if limits:
            lines.append(f"Maximum words per answer variant by slot: {limits}.")
    return "".join("\n" + line for line in lines)


def _passage_fact_plan(questions):
    """Describe assessment opportunities, never draft the questions themselves.

    This is deterministic guidance derived from the allocation and is appended to
    the one passage-planning/writing call. It deliberately avoids prescribing a
    fact for each slot: repeated model-selected facts made the prose formulaic.
    """
    families = {q["family"] for q in questions}
    competencies = {q.get("competency") for q in questions}
    facts = [
        "Make the content worth reading on its own: a specific situation, "
        "a clear line of thought and naturally connected paragraphs.",
        "Provide accessible explicit statements as well as material that requires "
        "inference or synthesis, so the passage can support the allocated range "
        "of reading operations without becoming a list of facts.",
    ]
    if "REFERENCE_IDENTIFICATION" in families:
        facts.append(
            "Start one paragraph with a concrete noun phrase of up to four words as subject. "
            "Start its next sentence with It or They referring to that subject. Use that "
            "pronoun only once in the paragraph, counting both cases."
        )
    if "YES_NO_NOT_GIVEN" in families:
        facts.append("Develop two contrasting views and make clear which view the writer endorses.")
    extracts = sum(q["family"] in EXTRACTIVE for q in questions)
    if extracts:
        facts.append(
            f"Include {extracts} separate extractable details in different sentences, such as a "
            "distinctive number, date or named object stated exactly once."
        )
    if "R09" in competencies:
        facts.append(
            "Put a claim and a specific example or qualification that changes its interpretation "
            "in two different paragraphs."
        )
    if "R04" in competencies:
        facts.append("Place two concrete clues in separate sentences for an implied conclusion.")
    if families.intersection({"TABLE_COMPLETION", "FLOWCHART_COMPLETION"}):
        facts.append("Include comparable attributes or a sequence of clearly ordered steps.")
    if "VOCABULARY_IN_CONTEXT" in families:
        facts.append("Use precise words whose meaning is recoverable from the surrounding text.")
    if "R05" in competencies:
        facts.append("Signal shifts, contrasts or qualifications in the argument.")
    if "R08" in competencies:
        facts.append("Develop the writer's viewpoint and distinguish it from quoted views.")
    if families.intersection({"MATCHING_HEADING", "MATCHING_INFORMATION"}) or "R01" in competencies:
        facts.append(
            "Give each paragraph a distinct main idea, developed with identifiable details."
        )
    if "SHORT_ANSWER" in families:
        facts.append(
            "Where a simple count fits the topic, state it alongside the countable noun. "
            "Use another distinctive literal detail where a quantity would feel forced."
        )
    return facts


def _unique_reference_occurrences(paragraphs):
    eligible = {}
    for paragraph in paragraphs:
        pronouns = re.findall(r"\b(?:he|she|it|they)\b", paragraph["text"], re.I)
        folded = [pronoun.casefold() for pronoun in pronouns]
        unique = [pronoun for pronoun in pronouns if folded.count(pronoun.casefold()) == 1]
        if unique:
            eligible[paragraph["ref"]] = unique
    return eligible


def _reference_target_guidance(eligible):
    examples = ", ".join(
        f"{ref}: {pronoun}" for ref, pronouns in eligible.items() for pronoun in pronouns
    )
    return (
        "Choose a pronoun with a clear antecedent from these unique occurrences "
        f"(paragraph: exact pronoun): {examples}. Put the pronoun only in expression.text. "
        "Put the exact noun phrase it refers to in referent.text and in the selected option. "
        "Keep its article and wording exactly as printed."
    )


def _segment_prompt(segment, data):
    plan = data["slots"][0]
    if segment == "questions":
        instructions = (
            "\nUse the supplied frozen passage as the sole source. Quote only from this "
            "passage. Write every allocated question and a brief rationale. Every group must "
            "include ref, instructions, headers, reuse and options. Always write reuse as "
            "a JSON boolean, including false when options cannot be reused. Use empty headers "
            "outside tables. Each choice question has four options with refs a–d. "
            "For true/false and writer-claim questions, put answer and evidence inside "
            "judgment. Use evidence.kind=text with anchors for TRUE, FALSE, YES and NO. "
            "For NOT_GIVEN use evidence.kind=not_given with searched (all paragraph refs, in any "
            "order), support_absent, contradiction_absent and nearby (an array of excerpts). "
            "Leave anchors out of NOT_GIVEN evidence. Give one short justification per "
            "question. Copy each exact "
            "evidence excerpt from its single cited paragraph. Use separate facts, and keep "
            "extractive answers out of all prompts and options. For gaps set "
            "surrounding_punctuation to the empty string."
        )
        if any(q["family"] == "REFERENCE_IDENTIFICATION" for q in plan["questions"]):
            eligible = _unique_reference_occurrences(data["frozen_passages"][0]["paragraphs"])
            if eligible:
                instructions += "\nFor reference questions: " + _reference_target_guidance(eligible)
        instructions += (
            "\nThe supplied sentence_index lists stable sentence IDs for the passage. "
            "Prefer sentence_ids for ordinary supporting evidence; the backend resolves "
            "them to exact passage text. Use exact anchors only when a span itself matters."
        )
        return instructions
    words = plan["words"]
    if segment == "length_repair":
        repair = data["passage_repair"]
        action = "Expand" if repair["target_words"] > repair["original_words"] else "Compress"
        return (
            f"\n{action} only the listed paragraph refs in the supplied {plan['genre']}. "
            f"The passage has {repair['original_words']} words. Aim for "
            f"{repair['target_words']} after assembly ({words['min']}–{words['max']} required). "
            "Follow the advisory changes and development objectives in passage_repair. "
            "Preserve the topic, chronology, viewpoint, facts, attribution and transitions. "
            "For compression, combine redundant explanations and preserve details needed "
            "for the allocated reading operations. For expansion, develop the existing ideas "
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
        f"Aim for {advisory['target_words']} words. Follow the advisory "
        "development plan, adapting its objectives to your specific situation. "
        f"The allowed paragraph count is {plan['paragraphs']['min']}–{plan['paragraphs']['max']}. "
        "Develop complete prose, including explanations, examples, qualifications or consequences "
        "that advance the passage. Avoid summaries, outlines, lists, filler, invented statistics "
        "and citations. Use a fresh title. Return only passages with slot, title and paragraphs. "
        "Each paragraph has consecutive ref and text."
    ) + "".join(f"\n- {fact}" for fact in _passage_fact_plan(plan["questions"]))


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
    if len(objectives) < count:
        objectives.insert(-1, "Develop a related implication or contrasting example")
    target = plan["words"]["target"]
    base, remainder = divmod(target, count)
    return {
        "target_words": target,
        "reading_opportunities": list(
            dict.fromkeys(
                plan.get("operations", {}).get(
                    q.get("competency"), q.get("competency", q["family"])
                )
                for q in plan["questions"]
            )
        ),
        "paragraphs": [
            {
                "ref": ref,
                "objective": objective,
                "advisory_words": base + (i < remainder),
            }
            for i, (ref, objective) in enumerate(zip(ascii_lowercase, objectives))
        ],
    }


def _repair_plan(plan, passage, counts):
    rows = _development_plan(plan, len(passage["paragraphs"]))
    target = rows["target_words"]
    current = counts["passage_words"]
    expand = current < target
    remaining = abs(target - current)
    ranked = []
    for row, actual in zip(rows["paragraphs"], counts["paragraph_words"], strict=True):
        difference = row["advisory_words"] - actual
        capacity = max(0, difference if expand else -difference)
        ranked.append((capacity, row, actual))
    selected = []
    for capacity, row, actual in sorted(ranked, key=lambda entry: -entry[0]):
        amount = min(remaining, capacity)
        if not amount:
            break
        selected.append(
            {**row, "original_words": actual, "change": amount if expand else -amount}
        )
        remaining -= amount
    return {
        "original_words": current,
        "target_words": target,
        "reading_opportunities": rows["reading_opportunities"],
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
    repaired = scoped.Passage230(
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
    raise DraftFailure(Defect("draft_schema", "schema_validation", path=path, observed="slot_plan"))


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


def _author_module(ask, room, record_failure, details, settings):
    def request(schema, segment, data, attempts, reserve):
        data = {**data, "segment": segment, "_http_reserve": reserve}
        for index in range(attempts):
            try:
                return ask(schema, "generate", data)
            except DraftFailure as exc:
                code = str(exc)
                if code == "schema_validation":
                    data = {
                        **data,
                        "defects": [defect.record() for defect in exc.defects],
                    }
                retryable = (
                    {"schema_validation", "invalid_json"}
                    | TRANSIENT_ERRORS
                    | reliability.OPERATION_RETRIES
                )
                if index + 1 < attempts and code in retryable and room(1 + reserve):
                    record_failure(exc, terminal=False)
                    continue
                raise

    plan = details["slots"][0]
    words = plan["words"]
    bounds = plan["paragraphs"]
    count = (bounds["min"] + bounds["max"]) // 2
    passage_plan = {**plan, "operations": details.get("_reading_operations", {})}
    passage = request(
        scoped.Passage230,
        "passage",
        {**details, "passage_plan": _development_plan(passage_plan, count)},
        settings.reading_passage_attempts,
        2,
    )
    error = None
    for repair in range(settings.reading_length_repairs + 1):
        frozen = passage.model_dump()["passages"]
        counts = _passage_metrics(frozen)
        if error is None:
            valid = passage_length_ok(
                counts["passage_words"], words["min"], words["max"]
            )
            llm_log.event(
                "passage_draft_verdict",
                failed=not valid,
                passage_slot=plan["slot"],
                outcome="accepted" if valid else "rejected",
                stage="passage_length_check",
                reason=None if valid else "passage_length",
                passage_words=counts["passage_words"],
                word_range={"min": words["min"], "max": words["max"]},
            )
            if valid:
                break
            error = DraftFailure(
                Defect("passage_length_check", "passage_length", plan["slot"])
            )
        if repair == settings.reading_length_repairs or not room(3):
            raise error
        record_failure(error, terminal=False)
        audit = _repair_plan(passage_plan, frozen[0], counts)
        try:
            passage = ask(
                scoped.ParagraphRepair,
                "generate",
                {
                    **details,
                    "segment": "length_repair",
                    "_http_reserve": 2,
                    "previous_passages": frozen,
                    "passage_repair": audit,
                    "defects": [defect.record() for defect in error.defects],
                },
            )
        except DraftFailure as exc:
            if str(exc) not in {"schema_validation"} | reliability.OPERATION_RETRIES:
                raise
            error = exc
        else:
            error = None
    question_data = {
        key: value for key, value in details.items() if key != "_reading_operations"
    } | {"frozen_passages": frozen}
    question_data["sentence_index"] = [
        {"id": sentence.id, "paragraph": sentence.paragraph, "text": sentence.text}
        for sentence in sentence_index(
            {p["ref"]: p["text"] for p in frozen[0]["paragraphs"]}
        ).values()
    ]
    questions = request(
        scoped.Bank230,
        "questions",
        question_data,
        settings.reading_question_attempts,
        1,
    )
    return scoped.Generation230(
        passages=[
            timed.PassageDraft(
                **passage.passages[0].model_dump(), groups=questions.passages[0].groups
            )
        ],
        questions=questions.questions,
        rationale=questions.rationale,
    )


def content_settings(settings, operation, *, segment=None, scoped_review=False):
    if operation == "generate" and segment in ("passage", "length_repair", "questions"):
        tokens = (
            settings.reading_questions_max_completion_tokens
            if segment == "questions"
            else settings.reading_passage_max_completion_tokens
        )
        stage_model = {
            "passage": settings.reading_passage_model,
            "length_repair": settings.reading_passage_repair_model
            or settings.reading_passage_model,
            "questions": settings.reading_questions_model,
        }[segment]
        return settings.model_copy(
            update={
                "reading_generation_max_completion_tokens": tokens,
                "reading_generation_model": stage_model.strip()
                or settings.reading_generation_model,
            }
        )
    if operation == "review" and scoped_review:
        timeout = settings.reading_scoped_review_timeout_seconds
        tokens = settings.reading_scoped_review_max_completion_tokens
        return settings.model_copy(
            update={
                "reading_review_timeout_seconds": timeout,
                "reading_review_deadline_seconds": timeout,
                "reading_review_max_completion_tokens": tokens,
            }
        )
    return settings


def resolve_content(settings, operation, *, require_credentials=True):
    config = resolve_reading(settings, operation, require_credentials=require_credentials)
    if (
        config.thinking and config.explicit_thinking is None
        and not config.reasoning_effort and config.thinking_budget is None
        and config.capability.accepts_thinking_toggle and config.capability.can_disable_thinking
    ):
        label = {"generate": "generation", "review": "review", "refine": "refinement"}[operation]
        config = resolve_reading(
            settings.model_copy(update={f"reading_{label}_thinking": False}),
            operation, require_credentials=require_credentials,
        )
    return config


def _stage_pins(settings):
    """Fingerprint resolved, credential-free role configuration for pending candidates."""
    pins = {}
    for operation, segment, scoped_review in (
        ("generate", "passage", False),
        ("generate", "length_repair", False),
        ("generate", "questions", False),
        ("review", None, False),
        ("review", "scoped_review", True),
        ("refine", None, False),
    ):
        role = segment or operation
        effective = content_settings(
            settings, operation, segment=segment, scoped_review=scoped_review
        )
        try:
            config = resolve_content(effective, operation, require_credentials=False)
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
        }
        pins[role] = {
            "digest": sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()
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

    def __init__(self, *, exchange=None, replay=False) -> None:
        self.settings = get_settings()
        self.exchange = exchange
        self.require_credentials = not (replay and exchange is not None)
        self.fixture = ReadingFixture()
        self.metadata: dict[str, Any] = {}
        self.deadline: float | None = None
        self.db = None
        self.compatibility_room = None
        self.persist_attempt = None

    @traced
    def complete(self, schema, operation, data, system):
        self.metadata = {"request_attempted": False, "http_attempts": 0}
        try:
            settings = self.settings
            if (version := data.get("skill_version")) is not None:
                configuration.require_active_skill(version)
            profile = for_skill(data.get("skill_version"))
            phased = data.get("skill_version") in SCOPED_SKILLS
            segment = data.get("segment")
            passage_only = segment == "passage"
            if operation == "generate" and segment in ("passage", "length_repair", "questions"):
                system += _segment_prompt(segment, data)
                if any(d["code"] == "schema_validation" for d in data.get("defects", ())):
                    system += (
                        "\nCorrect the JSON shape errors reported in defects. Return all fields "
                        "required by the response schema and omit fields it does not define."
                    )
            elif phased and operation == "refine":
                words = data["slots"][0]["words"]
                if any(d.get("code") == "passage_length" for d in data.get("defects", ())):
                    system += (
                        "\nThe passage word count is a hard constraint. Write "
                        f"{words['min']} to {words['max']} words "
                        f"(aim for {_safe_word_aim(words)}). Keep every citation aligned."
                    )
            settings = content_settings(
                settings, operation, segment=segment, scoped_review=bool(data.get("solve_scope")),
            )
            configured = resolve_reading(
                settings, operation, require_credentials=self.require_credentials,
            )
            config = resolve_content(
                settings, operation, require_credentials=self.require_credentials,
            )
            optional_disable = (
                configured.explicit_thinking is None and config.explicit_thinking is False
            )
            mandatory_disable = (
                configured.explicit_thinking is False or configured.reasoning_effort == "none"
            )
            if mandatory_disable and config.adapter == "kilo" and config.model == "kilo-auto/free":
                raise ProviderError("unsupported_parameters", "thinking")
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
            flexible = data.get("skill_version") in FLEXIBLE_SKILLS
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
                or (flexible and config.adapter in ("custom", "deepseek"))
            )
            keyed_route = keyed
            modern_review = operation == "review" and schema is reviewed.Review
            keyed = modern_review or keyed and segment != "length_repair"
            review = operation == "review"
            questions = list(_review_scope(data).values()) if modern_review else []
            if modern_review:
                system += (
                    "\nReturn one object with exactly three fields: units, quality, and findings. "
                    "units is an object keyed by the exact requested slots. Each key identifies "
                    "one unit. Omit the question field inside that unit. Use the assigned family "
                    "or the UNSOLVED family and a reason. Return all eight boolean quality flags. "
                    "Always return findings. Use an empty array only when your independent "
                    "evaluation identifies no findings. Keep quality and findings beside units. "
                    "Do not wrap the response. "
                    "For choice and matching answers use exact option or paragraph refs. "
                    "For verdicts use the judgment object with its answer and evidence. "
                    "For text evidence cite stable sentence_ids or exact paragraph/text anchors. "
                    "For reference identification, cite both the expression and the selected "
                    "antecedent. For synthesis cite two different paragraphs. "
                    f"Requested slots: {', '.join(q['slot'] for q in questions)}."
                )
                if data.get("defects"):
                    system += (
                        "\nUse the structural defects in the input to return a complete review. "
                        "Solve independently again from the public passage and questions."
                    )
            if review and not modern_review and phased and profile.severity_findings:
                system += (
                    "\nReturn units, quality and findings. Every finding must include "
                    "severity (critical, major or minor), a nonempty affected list of exact "
                    "slot/passage refs and a concrete reason. A minor difficulty finding needs "
                    "only those fields. A critical or major difficulty finding must also "
                    "include scope, intended and estimated difficulty, reading operation and "
                    "supporting evidence. Minor imperfections are warnings, not blocking defects."
                )
                if profile.require_sentence_ids:
                    system += (
                        "\nThe public passages include sentence annotations with stable IDs "
                        "such as a1. Cite sentence_ids for supporting evidence when possible; "
                        "exact anchors remain valid when a specific span matters."
                    )
                if data.get("defects"):
                    system += (
                        "\nCorrect the listed defects from the previous review response and "
                        "return a complete review. Recheck the affected slots against the "
                        "public passage."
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
            if keyed and not passage_only and not modern_review:
                questions = (
                    data["public"]["questions"]
                    if review
                    else [q for passage in data["slots"] for q in passage["questions"]]
                )
                if review and data.get("solve_scope"):
                    questions = [q for q in questions if q["slot"] in data["solve_scope"]]
                field = "units" if review else "questions"
                system += f"\nReturn {field} as an object keyed by question slot."
                if flexible:
                    if not review and is_weighted(data.get("skill_version")):
                        opening = [q["slot"] for q in questions if q.get("difficulty") == "A1"]
                        if opening:
                            system += (
                                f"\nFor A1 questions {', '.join(opening)}, ask about distinct "
                                "concrete facts stated in paragraphs a or b. All evidence for "
                                "those questions must come from those two paragraphs."
                            )
                    if data.get("skill_version") in ADAPTIVE_SKILLS:
                        for q in questions:
                            if q.get("competency") == "R09":
                                if review:
                                    system += (
                                        f"\n{q['slot']} is synthesis: give one verbatim anchor "
                                        "from each of TWO DIFFERENT paragraphs, with distinct "
                                        "paragraph letters."
                                    )
                                else:
                                    system += (
                                        f"\n{q['slot']} must test synthesis across two different "
                                        "paragraphs: frame the prompt around a relationship "
                                        "(such as a claim in one paragraph and an example, "
                                        "qualification or contrast in another) so no single "
                                        "paragraph answers it. Cite one verbatim anchor from "
                                        "each of TWO DIFFERENT paragraphs, with distinct "
                                        "paragraph letters."
                                    )
                            if (
                                not review
                                and not segment
                                and q["family"] == "REFERENCE_IDENTIFICATION"
                            ):
                                system += (
                                    f"\n{q['slot']}: plan the reference paragraph before "
                                    "writing. Use a short concrete noun phrase ONCE in the "
                                    "first sentence. Start the next sentence with It or They. "
                                    "Do not repeat either the pronoun or the noun phrase "
                                    "anywhere else in that paragraph. Copy the exact noun "
                                    "phrase including any article into the keyed option."
                                )
                    if review:
                        if profile.severity_findings:
                            system += (
                                "\nFor findings, affected must be a nonempty list of exact "
                                "public question or passage slots naming what must change. "
                                "Cite member questions for a group finding. evidence may list "
                                "supporting sentence IDs or public refs. Never invent reasons. "
                                "For choice, matching and vocabulary answers use the exact "
                                "option ref, not its text."
                            )
                        else:
                            system += (
                                "\nFor findings, affected contains exact public question or "
                                "passage slots. Cite member questions for a group finding; use "
                                "[] for a module-wide finding. Copy every evidence anchor "
                                "character-for-character from the cited paragraph. Never "
                                "paraphrase, append explanations or invent reasons. For choice, "
                                "matching and vocabulary use the exact option ref."
                            )
                        for q in questions:
                            if "expression" in q:
                                system += (
                                    f"\n{q['slot']}: supply two anchors: copy the public "
                                    "expression object exactly, then quote the selected option "
                                    "text at its antecedent in the passage."
                                )
                            if "max_words" in q:
                                system += f"\n{q['slot']}: answer within {q['max_words']} words."
                        for defect in data.get("defects", ()):
                            system += (
                                f"\nRETRY {defect.get('entity') or 'unit'}: {defect['code']}. "
                                f"{defect['expected']} Recheck the affected unit against the "
                                "public text and cite only exact quotations."
                            )
                    if not review:
                        system += _english_slot_guidance(questions, frozen=segment == "questions")
                        system += (
                            "\nUse paragraph refs a, b, c, ... in exact sequence with no repeats "
                            "or gaps. For REFERENCE_IDENTIFICATION expression.text is only "
                            "He/She/It/They (never I/we/you), and it must occur exactly once in "
                            "expression.paragraph; referent and the correct option must be "
                            "identical verbatim text from that paragraph. Keep every excerpt "
                            "unique in its paragraph. For MATCHING_INFORMATION answer with a "
                            "paragraph letter and leave group options empty. Other matching "
                            "banks use unique lowercase refs a, b, c, ... with no duplicates."
                        )
                        if not segment:
                            system += "\nKey passages by slot."
                        if not flat_bank:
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
                            planned = [
                                q
                                for passage in data.get("slots", ())
                                for q in passage.get("questions", ())
                            ]
                            for defect in defects:
                                entity = defect.get("entity") or "module"
                                system += (
                                    f"\n- {entity}: "
                                    f"{defect['code']}. {defect['expected']}"
                                )
                                spec = next(
                                    (q for q in planned if q.get("slot") == entity), None
                                )
                                if defect.get("code") == "synthesis_span":
                                    system += (
                                        " Rewrite this slot so answering genuinely requires "
                                        "combining information from TWO DIFFERENT paragraphs; "
                                        "frame the prompt around that relationship and cite one "
                                        "exact anchor from each of two distinct paragraphs."
                                    )
                                if spec and spec.get("family") == "REFERENCE_IDENTIFICATION":
                                    system += (
                                        " For this reference item expression.text must be one "
                                        "pronoun occurring exactly once in expression.paragraph; "
                                        "referent.text and the correct option must be the same "
                                        "exact noun phrase from that paragraph, naming the nearest "
                                        "plausible antecedent rather than a later unrelated noun; "
                                        "rewrite the prompt and justification to fit the chosen "
                                        "pronoun and referent; every option needs a distinct ref "
                                        "and distinct text."
                                    )
                elif data.get("draft_version") == "2.0.0":
                    system += (
                        "\nLabel paragraphs a, b, c, ... in sequence. Each anchor quotes one "
                        "continuous verbatim excerpt from ONE paragraph. Never use ellipses "
                        "or ranges. For main ideas cite short excerpts as distinct anchors."
                    )
                if review and not flexible:
                    synthesis = [q["slot"] for q in questions if q.get("competency") == "R09"]
                    if synthesis:
                        system += (
                            f"\nFor {', '.join(synthesis)}, return two or more evidence "
                            "anchors with DIFFERENT paragraph references. If the required "
                            "synthesis cannot be supported, report UNSOLVED."
                        )
                    system += (
                        "\nFor choice, heading and reference answers use the exact lowercase "
                        "option ref, not its text. For REFERENCE_IDENTIFICATION use two "
                        "separate anchors: copy the "
                        "public expression object exactly (the pronoun alone, no surrounding "
                        "words), and quote the chosen option text exactly in its paragraph."
                        " For all items, "
                        "quote enough context so each evidence excerpt matches once."
                    )
                    if data.get("draft_version") == "2.0.0":
                        system += (
                            "\nEvery anchor must be copied character-for-character from the "
                            "cited paragraph of the public text. Never paraphrase, shorten, "
                            "reorder, or join distant words. If an exact quote cannot support "
                            "the answer, report UNSOLVED instead of rewriting it. Findings "
                            "are blocking defects: report every actual issue, not confirmations "
                            "of correctness. In affected use only question or passage slots. "
                            "Group letters are local: cite their member questions instead."
                            "\nFor each gap insert only the missing words, NEVER words already "
                            "printed next to the gap. Read the resulting sentence back before "
                            "answering. For 'arrived in ___' and text 'arrived in 1990', "
                            "return '1990', not 'in 1990'. Respect each max_words limit. "
                            "R02 tests locating a specific detail; direct textual support is "
                            "expected. For inference and stance items evaluate the writer's "
                            "argument from the text, not whether you agree with its claims."
                        )
                    for defect in data.get("defects", ()):
                        system += (
                            f"\nRETRY {defect.get('entity') or 'unit'}: {defect['code']}. "
                            f"{defect['expected']} Recheck every field of this unit against "
                            "the public text."
                        )
                elif not flexible and data.get("draft_version") == "2.0.0":
                    system += (
                        "\nReturn passages keyed by passage slot. Within each passage key groups "
                        "by their allocated ref, or [] when none. Headers=[] except for tables. "
                        "No separate greeting, signature or one-sentence paragraphs. "
                        "For vocabulary ask about ONE quoted word actually in the text, "
                        "give its paragraph letter but NEVER include the whole sentence. "
                        "Choose gap answers from a DIFFERENT paragraph from vocabulary. "
                        "Never include internal slot or group codes in visible content. "
                        "Use a, b, c, d for four-option refs and select one letter as answer. "
                        "For all extracts set surrounding_punctuation to the empty string. "
                        "Only TABLE_COMPLETION uses a pipe: 'Opening time | Doors open at ___.' "
                        "Each completion prompt has exactly one ___ and no explanation. "
                        "Omit directions, word limits and headings from individual prompts. "
                        "Reserve facts for each extract before writing other items. Prefer "
                        "a distinctive number, date or named object not mentioned elsewhere. "
                        "A gap must have a unique boundary. If the passage lists A and B, "
                        "write '___ and B', never leave an open gap for a partial list. "
                        "One answer array entry is one COMPLETE phrase, not one word per entry. "
                        "For notes use plain sentences. A matching option must name exactly "
                        "the person, object or idea described, not a broader category. "
                        "MATCHING_INFORMATION allows reuse; set reuse=true. "
                        "Develop each paragraph with specific connected details and examples. "
                        "For REFERENCE_IDENTIFICATION use a pronoun ONCE in its paragraph. "
                        "expression.text is ONLY that pronoun. referent.text and the correct "
                        "option must be identical, copied exactly from the passage, including "
                        "articles and case. Example: 'The blue bus stopped. It was full.' "
                        "expression='It', referent='The blue bus', option='The blue bus'. "
                        "Use different facts and anchors per question. Never include a gap "
                        "answer in its own label or prompt. For matching tasks, write the "
                        "correct options first, then real plausible distractors. Never use "
                        "placeholder options like 'Spare'. For sentence endings, concatenate "
                        "each stem and selected ending: it must be grammatical, supported by "
                        "the passage, and not repeat a conjunction such as 'because'. "
                        "Never include a gap "
                        "answer in another question or option. "
                        "For SHORT_ANSWER ask for a named object, place, time or number, "
                        "never a definition or an explanation. Choose a short literal answer "
                        "first, then write the question. Never merge words to fit the limit. "
                        "Extractive answers must be copied word-for-word from the cited "
                        "anchor; never paraphrase, add an article the text does not contain, "
                        "or replace a pronoun with its referent. "
                        'For matching information use only {"ref":"a","text":"A"} etc., one '
                        "per paragraph. "
                        "Quote verbatim from the correct paragraph. For R09 anchor two "
                        "different paragraphs. Write full-length passages before questions:"
                    )
                    for passage in data["slots"]:
                        n = passage["paragraphs"]["max"]
                        for item in passage["questions"]:
                            if item.get("competency") == "R09":
                                system += (
                                    f"\n{item['slot']} must explicitly NAME TWO paragraphs "
                                    "in its prompt. Ask how an example in one qualifies or "
                                    "contrasts with a claim in the other. The answer must "
                                    "require BOTH paragraphs. Cite each separately."
                                )
                        words_spec = passage["words"]
                        words = _safe_word_aim(words_spec)
                        each = max(1, round(words / n))
                        sentence_words = {"A1": 6, "A2": 7, "B1": 8, "B2": 11}.get(
                            passage["band"], 14
                        )
                        sentences = max(3, round(each / sentence_words))
                        system += (
                            f"\n{passage['slot']}: EXACTLY {n} paragraphs of about {each} "
                            f"words EACH ({sentences} full sentences each, around "
                            f"{sentence_words} words per sentence), about {words} words total. "
                            f"Keep the final passage between {words_spec['min']} and "
                            f"{words_spec['max']} words; anything outside is rejected."
                        )
                        if any(
                            q["family"] == "REFERENCE_IDENTIFICATION" for q in passage["questions"]
                        ):
                            pronoun = "It"
                            system += (
                                f"\nMANDATORY for {passage['slot']}: start paragraph b with a "
                                "concrete singular noun phrase as subject. The SECOND sentence "
                                f"starts with {pronoun} referring to this subject. Use this "
                                "pronoun only once. The reference question must use that exact "
                                "pronoun in b. Copy the subject verbatim as both option and "
                                "referent. No inferred or composite referents."
                            )
                elif not flexible:
                    for passage in data["slots"]:
                        target = passage.get("words", {}).get("target", 0)
                        if target:
                            count, per_paragraph = _paragraph_plan(target)
                            system += (
                                f"\nFor {passage['slot']} write {count} distinct paragraphs "
                                f"of about {per_paragraph} words EACH, {target} words total. "
                                "Keep evidence exact when "
                                "expanding a passage. Cite two distinct paragraphs for R09."
                            )
                    system += (
                        "\nReturn passages keyed by passage slot. Supply heading_groups for "
                        "every matching task, including plausible spare headings. Name the "
                        "target paragraph letter in each distinct matching prompt. "
                        "Design R04 around an unstated conclusion requiring two clues. "
                        "Never state the inference in the passage. R05 tests the role of a "
                        "paragraph in the text. R03 asks what a word means in context. "
                        "For FALSE provide a direct contradiction, not a missing fact. "
                        "Use plausible distractors based on the passage. Avoid giving away "
                        "another item's answer. Test different facts and use different "
                        "evidence for each item. For TFNG avoid unstated assumptions: "
                        "absence alone is NOT_GIVEN, never FALSE. Make short-answer prompts "
                        "require one unique extract; list all valid exact variants within "
                        "the word limit. For 'How many' ask for a simple "
                        "count. Include both the number alone and the exact number plus "
                        "noun as variants when within the word limit. Cite the full phrase "
                        "as evidence. Use an empty string for no punctuation. "
                        "Provide a unique gap ___ for sentence completion. For reference "
                        "items choose a pronoun occurring only once in its paragraph."
                        " R07 tests the author's stance or purpose, R08 the relationship "
                        "of an argument to its evidence or counterargument, R09 synthesis "
                        "across two different paragraphs, with an exact anchor from each. "
                        "For reference items copy the referent exactly, preserving capitalization "
                        "in both the answer option and excerpt. Use parallel, equally "
                        "plausible alternatives with similar word counts, specificity and syntax. "
                        "Avoid making the key longer or more detailed than the distractors. "
                        "Never output placeholders. Target the midpoint "
                        "of each passage's word range. Use exact, unique verbatim anchors."
                    )
                if operation == "refine" and not flexible:
                    if data.get("draft_version") == "2.0.0":
                        old = {q["slot"]: q for q in data["previous_draft"]["questions"]}
                        for defect in data.get("defects", []):
                            slot = defect.get("entity")
                            if slot in old:
                                if defect["code"] == "reference_context":
                                    system += f"\nFor {slot}: {defect['expected']}"
                                    continue
                                group = old[slot].get("group")
                                if group and defect["code"] in (
                                    "review_disagreement",
                                    "reused_heading",
                                ):
                                    system += (
                                        f"\nFor {slot} select a DIFFERENT supported option from "
                                        f"{group}. Write a new stem specifically for its exact "
                                        "text, then cite the supporting sentence verbatim."
                                    )
                                if defect["code"] == "review_disagreement" and old[slot][
                                    "family"
                                ].endswith("_COMPLETION"):
                                    system += (
                                        f"\nFor {slot} rewrite the gap so its boundaries are "
                                        "explicit. Include the words immediately BEFORE and "
                                        "AFTER the intended extract. Avoid partial lists."
                                    )
                                    continue
                                system += (
                                    f"\nREPLACE {slot} completely: {defect['code']}. "
                                    f"{defect['expected']} Do NOT copy the rejected prompt. "
                                    "Select a different fact with fresh evidence from the text."
                                )
                    system = system.replace(
                        "Return one complete replacement in the same slots.",
                        "Return only replacements listed in repair_scope.",
                    )
                    system += (
                        "\nPatch format: only return the fields and slots requested in the "
                        "response schema. The backend preserves all other fields. Use complete "
                        "replacement objects, fixing every defect without changing family."
                    )

            def adapt(full):
                if keyed:
                    frozen_passage = None
                    if segment == "questions":
                        frozen_passage = data["frozen_passages"][0]
                    elif phased and operation == "refine":
                        previous = data["previous_draft"]["passages"][0]
                        if previous["slot"] not in data["repair_scope"]:
                            frozen_passage = previous
                    full = _slot_schema(
                        full,
                        questions,
                        review=review,
                        passages=data.get("slots"),
                        public_passages=data["public"]["passages"] if flexible and review else (),
                        frozen_passage=frozen_passage,
                        flexible=flexible,
                        language=data.get("language") or "en",
                        segment=segment,
                        word_pattern=config.output_mode != "json_object"
                        and profile.per_paragraph_word_limits,
                        flat_bank=flat_bank,
                        sentence_evidence=profile.require_sentence_ids,
                        bind_review_keys=modern_review,
                    )
                    if operation == "refine":
                        full = _patch_schema(full, data["repair_scope"])
                    if flexible and review:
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
                        affected = definitions[
                            "Finding"
                            if schema is reviewed.Review
                            else "Finding230"
                            if schema is scoped.Review230
                            else "DraftFinding"
                        ]["properties"]["affected"]
                        affected["items"] = {
                            "type": "string",
                            "enum": [
                                *(q["slot"] for q in data["public"]["questions"]),
                                *(p["slot"] for p in data["public"]["passages"]),
                            ],
                        }
                    if not modern_review and data.get("draft_version") == "2.0.0" and (
                        operation in ("review", "refine")
                    ):
                        _ground_retry(full, data)
                if segment == "length_repair":
                    refs = [row["ref"] for row in data["passage_repair"]["paragraphs"]]
                    full["$defs"]["DraftParagraph"]["properties"]["ref"] = {"enum": refs}
                    full["properties"]["replacements"].update(
                        minItems=len(refs), maxItems=len(refs),
                    )
                return _strict_schema(
                    full, keep_constraints=keyed or segment == "length_repair",
                    require_all=(
                        not modern_review or transport_config.output_mode == "strict_json_schema"
                        or transport_config.output_mode == "function"
                        and transport_config.capability.function_strict
                    ),
                )

            paced = self.db is not None and self.deadline is not None
            spacing = self.settings.reading_free_spacing_seconds if keyed_route else 0
            custom_spacing = self.settings.reading_custom_spacing_seconds
            if keyed_route and phased and custom_spacing is not None:
                spacing = custom_spacing
            threshold = self.settings.reading_provider_failure_threshold
            claim = reliability.route_claim(self.db, config) if paced else nullcontext()
            with claim as route:
                if paced:
                    reservation = reliability.acquire(
                        self.db, route, spacing, self.deadline, threshold=threshold,
                        probe_cooldown=self.settings.reading_provider_cooldown_seconds,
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
                    if self.persist_attempt is not None:
                        self.persist_attempt(attempts)

                try:
                    packet = {key: value for key, value in data.items() if not key.startswith("_")}
                    if segment in ("passage", "length_repair"):
                        packet["slots"] = [{"slot": data["slots"][0]["slot"]}]
                    for index in range(2):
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
                        wire["_on_headers"] = lambda metadata: record(metadata, "interrupted")
                        outcome = "interrupted"
                        try:
                            raw, model, usage = transport.complete(
                                schema, operation, packet, system, transport_config, wire,
                                adapt_schema=adapt, adapt_wire_schema=modern_review,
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
                                self.db, route, spacing, self.deadline, threshold=threshold,
                                probe_cooldown=self.settings.reading_provider_cooldown_seconds,
                            )
                        transport_config = alternative
                finally:
                    if paced and (returned or error and error.code in reliability.ROUTE_FAILURES):
                        reliability.report(
                            self.db, route, spacing, reservation, error,
                            threshold=threshold,
                            cooldown=self.settings.reading_provider_cooldown_seconds,
                            configuration_cooldown=(
                                self.settings.reading_provider_configuration_cooldown_seconds
                            ),
                            base=self.settings.reading_custom_retry_base_seconds if phased else 15,
                            operation=segment or operation,
                            actual_model=self.metadata.get("actual_model"),
                        )
            normalizations = self.metadata.setdefault("normalizations", [])
            if flat_bank and isinstance(raw, dict) and "groups" in raw and "passages" not in raw:
                slot = data["slots"][0]["slot"]
                raw = {**raw}
                raw["passages"] = {slot: {"slot": slot, "groups": raw.pop("groups")}}
                normalizations.append("attach_groups_to_passage")
            if keyed and not review and not passage_only and data.get("draft_version") == "2.0.0":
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
            if keyed and operation == "refine":
                raw = _merge_patch(
                    raw, data["previous_draft"], data["repair_scope"], records=normalizations,
                )
            elif keyed and isinstance(raw, dict):
                if operation == "generate" and (flexible or segment):
                    normalized = _normalize_generate_shape(
                        raw,
                        data["slots"],
                        segment=segment if config.output_mode != "strict_json_schema" else None,
                        records=normalizations,
                    )
                    if normalized != raw:
                        normalizations.append("normalize_generation_shape")
                        raw = normalized
                if not review:
                    raw = _unpack_generation_slots(
                        raw, data["slots"], passage_only=passage_only, records=normalizations,
                    )
                elif not passage_only and not modern_review:
                    unpacked = _unpack_slots(
                        raw, field, questions, "question"
                    )
                    if unpacked is not raw:
                        normalizations.append(f"unpack_{field}")
                        raw = unpacked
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


def _config_values(
    language: str,
    target_band: str | None,
    skill_version: str,
    blueprint_id: str,
    blueprint_version: str,
) -> dict:
    """The configuration block sent to every provider operation."""
    return {
        "language": language,
        "target_band": target_band,
        "skill_version": skill_version,
        "blueprint_id": blueprint_id,
        "blueprint_version": blueprint_version,
        "draft_version": blueprint_version,
    }


def _config(ctx):
    return _config_values(
        ctx.language,
        ctx.blueprint.target_band,
        ctx.skill_version,
        ctx.blueprint_id,
        ctx.blueprint_version,
    )


def _trace(ctx):
    return {
        "operation": ctx.operation,
        "skill_version": ctx.skill_version,
        "skill_hash": ctx.source_manifest["SKILL.md"],
        "source_hash": ctx.source_hash,
        "source_manifest": dict(ctx.source_manifest),
        "blueprint_version": ctx.blueprint_version,
        "blueprint_hash": ctx.source_manifest[f"blueprints/{ctx.blueprint_id}.yaml"],
        "competency_version": ctx.blueprint.competency_version,
        "contract_id": SCHEMA_IDS[ctx.operation],
        "contract_version": ctx.skill_version
        if ctx.skill_version in ADAPTIVE_SKILLS
        else ctx.blueprint_version,
        "draft_contract_version": ctx.skill_version
        if ctx.skill_version in SCOPED_SKILLS
        else ctx.blueprint_version,
        "draft_contract_id": f"reading-{ctx.operation}-draft",
    }


def _check_frozen_prose(previous, successor):
    before = {p.slot: (p.title, p.paragraphs) for p in previous.passages}
    after = {p.slot: (p.title, p.paragraphs) for p in successor.passages}
    if before != after:
        changed = sorted(
            ref for ref in before.keys() | after.keys() if before.get(ref) != after.get(ref)
        )
        slot = changed[0]
        raise DraftFailure(Defect("refinement", "refinement_scope", slot))


def _check_refinement(original, successor):
    if original is None:
        require(successor.generation.replaces_candidate_id is None, "refinement_lineage")
        return
    require(
        successor.generation.replaces_candidate_id == original.candidate_id, "refinement_lineage"
    )
    for before, after in (
        (original.public.passages, successor.public.passages),
        (original.public.scoring_units, successor.public.scoring_units),
        (original.public.groups, successor.public.groups),
    ):
        old = {entry.id: entry for entry in before}
        require(
            all(entry.id not in old or entry == old[entry.id] for entry in after),
            "refinement_reused_changed_id",
        )


def _validation_defect(exc, stage, assembly: Assembly):
    return DraftFailure(Defect(stage, str(exc), assembly.entity(exc.entity)))


def _review_defects(review, assembly, error):
    modern = is_modern(assembly.candidate.skill_version)
    if modern:
        code = str(error)
        blocking = [
            finding
            for finding in review.findings
            if finding.severity in {"critical", "major"}
        ]
        # Only an actionable blocking finding may turn validation into an
        # educational rejection. Contract failures keep their own code and a
        # minor finding is advisory even if the response had another defect.
        verdict = bool(blocking) and code in {
            "review_" + finding.dimension for finding in blocking
        }
        if not verdict:
            return _validation_defect(error, "review", assembly)
        primary = (
            _validation_defect(error, "review", assembly).defects
            if error.entity
            else []
        )
        return DraftFailure(
            *primary,
            *(
                Defect(
                    "review",
                    "review_" + finding.dimension,
                    assembly.entity(identifier) if identifier else "module",
                    category=FailureCategory.EDUCATIONAL,
                    severity=Severity(finding.severity),
                )
                for finding in blocking
                for identifier in (finding.affected_ids or [None])
            ),
        )
    if review.findings:
        primary = _validation_defect(error, "review", assembly).defects if error.entity else []
        return DraftFailure(
            *primary,
            *(
                Defect(
                    "review",
                    "review_" + finding.dimension,
                    assembly.entity(identifier) if identifier else "module",
                )
                for finding in review.findings
                for identifier in (finding.affected_ids or [None])
            ),
        )
    return _validation_defect(error, "review", assembly)


@traced
def _check_bank_compatibility(db, config, module_id):
    row = db.execute(
        "SELECT reading_module_compatible(m, %s) AS compatible FROM reading_modules m WHERE id=%s",
        (config, module_id),
    ).fetchone()
    if not row or not row["compatible"]:
        raise DraftFailure(Defect("bank_acceptance", "configuration"))


@traced
def _approve(db, assembly, sample, semantic, provenance, config, module_id):
    candidate = assembly.candidate
    public = candidate.public
    try:
        with db.transaction():
            # Serialize acceptance per language so a concurrent candidate sees the same bank.
            db.execute(
                "SELECT pg_advisory_xact_lock(%s,%s)",
                (14270823, 1),
            )
            originals = [
                PublicModule.model_validate(row["public_module"])
                for row in db.execute(
                    "SELECT public_module FROM reading_modules WHERE language=%s "
                    "AND accepted_at IS NOT NULL",
                    (public.language,),
                ).fetchall()
            ]
            if sample:
                check_duplicates(public, [sample], None)
            duplicate = check_duplicates(public, originals, semantic)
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
                    Jsonb(asdict(duplicate)),
                    Jsonb(provenance),
                    module_id,
                ),
            )
            if changed.rowcount != 1:
                raise DraftFailure(Defect("bank_acceptance", "bank_write_failed"))
            _check_bank_compatibility(db, config, module_id)
    except DatabaseError:
        raise DraftFailure(Defect("bank_acceptance", "bank_write_failed")) from None


def _review_projection(assembly, skill_version):
    projection = assembly.public_projection()
    if is_modern(skill_version):
        for row, passage in zip(projection["passages"], assembly.passages.values(), strict=True):
            row["sentences"] = annotated_passage(
                {ref: paragraph["text"] for ref, paragraph in passage.paragraphs.items()}
            )
    return projection


def _validate_response(schema, normalized, *, records=(), review_feedback=False):
    for item in records:
        if isinstance(item, dict):
            item["validation_passed"] = False
    try:
        output = schema.model_validate(normalized)
    except ValidationError as exc:
        raise DraftFailure(
            *schema_defects(schema, exc, "draft_schema", with_types=review_feedback)
        ) from None
    if re.search(r"\\u00(?:0[0-8bef]|1[0-9a-f])", output.model_dump_json()):
        raise DraftFailure(Defect("draft_schema", "invalid_control_character"))
    for item in records:
        if isinstance(item, dict):
            item["validation_passed"] = True
    return output


def _validate_assembly(
    assembly: Assembly, ctx, allocations, provenance, operation,
) -> Assembly:
    records: list[dict] = []
    candidate = normalize_count_variants(assembly.candidate, records)
    for record in records:
        record.update(operation=operation, validation_passed=False)
    provenance.setdefault("normalizations", []).extend(records)
    try:
        validate_candidate(candidate, ctx, allocations)
    except ReadingError as exc:
        raise _validation_defect(exc, "educational_validation", assembly) from None
    for record in records:
        record["validation_passed"] = True
    return replace(assembly, candidate=candidate)


def _check_review_contract(draft, profile):
    if profile.severity_findings:
        dumped = draft.model_dump()
        issues = review_contract_issues(dumped["findings"])
        issues += review_quality_issues(dumped["quality"], dumped["findings"])
        if issues:
            raise DraftFailure(Defect("review_contract", issues[0], "module"))


def _assemble_review(draft, assembly, skill_version, evidence_provenance):
    evidence_provenance.clear()
    try:
        return assemble_review(
            draft, assembly, strict_evidence=is_modern(skill_version),
            evidence_provenance=evidence_provenance,
        )
    except ValidationError as exc:
        raise DraftFailure(*schema_defects(Review, exc, "canonical_schema")) from None


def _freeze_review_input(snapshot, allocations, slots, assembly, draft, examples, counterpart):
    return {
        "config": snapshot.obj,
        "allocations": [allocation.model_dump(mode="json") for allocation in allocations],
        "slots": slots,
        "draft": draft.model_dump(mode="json"),
        "examples": examples,
        "counterpart": counterpart,
        "passages": [
            {
                "slot": slot,
                "public": passage.public,
                "paragraphs": list(passage.paragraphs.items()),
                "groups": list(passage.groups.items()),
                "headings": [
                    (ref, list(options.items())) for ref, options in passage.headings.items()
                ],
                "timed": passage.timed,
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


def _restore_assembly(candidate: Candidate, frozen: dict) -> Assembly:
    passages = {}
    for entry in frozen["passages"]:
        paragraphs = dict(entry["paragraphs"])
        passages[entry["slot"]] = PassageRefs(
            public=entry["public"],
            paragraphs=paragraphs,
            groups=dict(entry["groups"]),
            headings={ref: dict(options) for ref, options in entry["headings"]},
            sentences=sentence_index(
                {ref: paragraph["text"] for ref, paragraph in paragraphs.items()}
            ),
            timed=entry["timed"],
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
    return Assembly(candidate, passages, questions)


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
    meta = provenance.setdefault("recovery", {})
    settings = get_settings()
    max_attempts = settings.reading_recovery_max_attempts
    attempt = int(meta.get("attempts", 0))
    review_record = {"status": "inconclusive"}
    started = monotonic()
    deadline = started + settings.reading_module_deadline_seconds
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
        operation="review",
    ):
        meta.update(last_failure_category=category.value, last_failure_code=code)
        event = {
            "stage": operation, "operation": operation, "code": code,
            "category": category.value, "attempt": meta.get("attempts", 0), "terminal": not retry,
        }
        provenance.setdefault("recovery_events", []).append(event)
        if retry:
            if delay is None:
                delay = min(300, 15 * 2 ** max(0, meta["attempts"] - 1))
            meta.update(
                status="pending",
                next_eligible_at=(datetime.now(UTC) + timedelta(seconds=delay)).isoformat(),
            )
            persist()
        else:
            meta.update(status="terminal", outcome=outcome, next_eligible_at=None)
            provenance.update(outcome=outcome, defects=[event])
            for passage in provenance.get("passage_verdicts", []):
                passage["module_outcome"] = outcome
                passage["outcome"] = "rejected"
                passage["reasons"] = [{**event, "scope": "module"}]
            persist("rejected", duplicate_checks=duplicate_checks)
        llm_log.event("recovery_outcome", outcome=outcome, code=code, category=category.value)
        return GenerationResult(None, module_id, (code,))

    if not is_modern(row["skill_version"]):
        # Keep the original candidate, blind review and diagnostics intact.
        code = "unsupported_reading_skill_version"
        meta.update(status="terminal", outcome=code, next_eligible_at=None)
        meta["unsupported_skill_version"] = row["skill_version"]
        provenance["outcome"] = code
        db.execute(
            "UPDATE reading_modules SET status='rejected',provenance=%s WHERE id=%s",
            (Jsonb(provenance), module_id),
        )
        return GenerationResult(None, None, (code,))

    if (
        isinstance(content, ConfiguredContent) and provenance.get("stage_configuration")
        and provenance["stage_configuration"] != _stage_pins(content.settings)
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
    frozen = provenance.get("review_input")
    if not frozen:
        return fail("recovery_unrecoverable", FailureCategory.STRUCTURAL, "missing_recovery_input")
    try:
        snapshot = Jsonb(frozen["config"])
        config = configuration.resolve(snapshot.obj, language, RUBRIC).config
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
        contexts = load_blueprint_contexts(
            language, blueprint_id, config.blueprint_version, skill_version=skill_version,
        )
        for operation, context in contexts.items():
            require(
                context.source_hash == config.blueprints[blueprint_id].source_hashes[operation],
                "incompatible_configuration",
            )
        ctx = contexts["generate"]
        allocations = [Allocation.model_validate(item) for item in frozen["allocations"]]
        require(slot_table(ctx, allocations) == frozen["slots"], "recovery_allocation_mismatch")
        assembly = _restore_assembly(candidate, frozen)
        assembly = _validate_assembly(assembly, ctx, allocations, provenance, "recovery")
        if candidate != assembly.candidate:
            candidate = assembly.candidate
            with db.transaction():
                db.execute(
                    "UPDATE reading_modules SET candidate=%s WHERE id=%s",
                    (Jsonb(candidate.model_dump()), module_id),
                )
                persist()
        projection = _review_projection(assembly, skill_version)
    except (HTTPException, KeyError, ValueError, TypeError):
        return fail("recovery_unrecoverable", FailureCategory.STRUCTURAL, "invalid_recovery_input")

    profile = for_skill(skill_version)
    review_context = contexts["review"]
    families = {family for allocation in allocations for family in allocation.families}
    data = {"public": projection}
    if frozen["examples"]:
        data["public_examples"] = frozen["examples"]
    if isinstance(content, ConfiguredContent):
        content.db = db
        content.deadline = deadline

    counts = provenance.setdefault("call_counts", {})
    calls = provenance.setdefault("calls", [])
    http_limit = settings.reading_max_http_attempts or settings.reading_max_calls_per_module
    evidence_provenance: dict[str, str] = {}

    def budget_room(count):
        return (
            provenance.get("content_operations", 0) + count
            <= settings.reading_max_calls_per_module
            and provenance.get("request_budget_used", 0) + count * reservation_size <= http_limit
        )

    def room(count):
        return budget_room(count) and monotonic() < deadline

    def exhausted():
        if budget_room(1) and monotonic() >= deadline and meta["attempts"] < max_attempts:
            return fail("review_pending", FailureCategory.BUDGET, "module_deadline", retry=True)
        return fail("recovery_exhausted", FailureCategory.BUDGET, "recovery_budget_exhausted")

    def defer_provider(defect):
        call = calls[-1]
        code = defect.code
        category = defect.classified().category or FailureCategory.EXECUTION
        if code in reliability.ROUTE_BLOCKED:
            if provenance["request_budget_used"] == claim_http_start:
                meta["attempts"] = attempt
            delay = max(1, reliability.retry_after(call.get("retry_after")))
        elif code in PERMANENT_ERRORS:
            delay = settings.reading_provider_configuration_cooldown_seconds
        else:
            delay = None
        return fail(
            "review_pending", category, code, retry=True, delay=delay, operation=call["segment"],
        )

    def ask(context, schema, data, *, previous=None, scope=None):
        operation = context.operation
        counts[operation] = counts.get(operation, 0) + 1
        trace_counts = provenance.setdefault("trace_call_counts", {})
        trace_counts[operation] = trace_counts.get(operation, 0) + 1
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
            **_trace(context), "segment": operation, "attempt": counts[operation],
            "outcome": "interrupted", "http_attempts_reserved": reservation_size,
        }
        # Charge the call first so a worker crash cannot reset its budget.
        usage_total = provenance.setdefault("trace_usage", summarize(calls))
        usage_total["operations"] = usage_total.get("operations", 0) + 1
        calls.append(call)
        persist()
        llm_log.bind(
            operation=operation, segment=operation, attempt=counts[operation], call_id=None,
        )
        if isinstance(content, ConfiguredContent):
            def persist_attempt(entries):
                call["inference_attempts"] = entries
                provenance["request_budget_used"] = request_base + len(entries)
                persist()

            request_base = provenance["request_budget_used"] - reservation_size
            reserve = 1 if operation == "refine" else 0
            content.compatibility_room = lambda: request_base + 2 + reserve <= http_limit
            content.persist_attempt = persist_attempt
        charged = provenance["request_budget_used"]
        call_started = monotonic()
        try:
            if monotonic() >= deadline:
                if isinstance(content, ConfiguredContent):
                    content.metadata = {}
                raise ProviderError("module_deadline", metadata={"request_attempted": False})
            raw, model, usage = content.complete(
                schema, operation, {**_config(context), **data},
                context.compile(families=families),
            )
            call.update(model=model, usage=usage, outcome="returned")
            records = call.setdefault("normalizations", [])
            if isinstance(content, ConfiguredContent):
                records.extend(content.metadata.get("normalizations", ()))
            if previous is not None:
                raw = _merge_patch(raw, previous, scope, records=records)
            if schema is reviewed.Review:
                output = _validate_review_response(raw, data, records, audit=call)
            else:
                normalized = _repair_draft(deepcopy(raw), data.get("public"), records=records)
                output = _validate_response(schema, normalized, records=records)
            call["schema_valid"] = True
            llm_log.event("validated", payload=output.model_dump())
            return output
        except ProviderError as exc:
            call.update(exc.metadata, outcome=exc.code)
            raise _provider_failure(exc) from None
        except DraftFailure as exc:
            call.update(outcome=str(exc), validation_failure=str(exc))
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
            persist()

    if meta.get("unresolved_educational_defect") and not meta.get("repair"):
        return fail(
            "recovery_educational_rejection", FailureCategory.EDUCATIONAL,
            meta["unresolved_educational_defect"],
        )

    while True:
        repair = meta.get("repair")
        slots = frozen["slots"]
        if not repair:
            review_warnings: list[str] = []
            for review_attempt in range(profile.max_review_attempts):
                if not room(1):
                    return exhausted()
                try:
                    draft = ask(review_context, reviewed.Review, data)
                    _check_review_contract(draft, profile)
                    review = _assemble_review(draft, assembly, skill_version, evidence_provenance)
                    review_record = review.model_dump()
                    provenance["evidence_provenance"] = dict(evidence_provenance)
                    validate_review(candidate, review, warnings=review_warnings)
                except DraftFailure as exc:
                    defects = exc
                    defect = exc.defects[0]
                except ReadingError as exc:
                    # A solved review may still violate the evidence contract. Retry
                    # that response, while an educational finding proceeds to repair.
                    defects = _review_defects(review, assembly, exc)
                    defect = defects.defects[0]
                    if defect.classified().category == FailureCategory.EDUCATIONAL:
                        break
                else:
                    defect = None
                    break

                category = defect.classified().category or FailureCategory.EXECUTION
                if defect.code in PERMANENT_ERRORS | reliability.ROUTE_BLOCKED:
                    return defer_provider(defect)
                retry_response = (
                    category == FailureCategory.CONTRACT
                    or defect.code in reliability.OPERATION_RETRIES
                )
                next_feedback = [item.record() for item in defects.defects]
                if (
                    retry_response
                    and next_feedback != data.get("defects")
                    and review_attempt + 1 < profile.max_review_attempts
                    and room(1)
                ):
                    provenance.setdefault("recovery_events", []).append({
                        **defect.record(), "operation": "review", "terminal": False,
                    })
                    data["defects"] = next_feedback
                    continue
                if meta["attempts"] >= max_attempts or not budget_room(1):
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
                )
            repair = {
                "code": defect.code, "scope": sorted(scoped.expand(scope, slots)),
                "defects": [item.record() for item in defects.defects],
                "blind_findings": [item.model_dump() for item in draft.findings],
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
            provenance.get("retry_count", 0) + meta.get("refinements", 0) >= profile.max_refinements
            or not budget_room(2)
        ):
            meta["refinement_state"] = "budget_exhausted"
            return fail("recovery_educational_rejection", FailureCategory.EDUCATIONAL, code)
        if not room(2):
            return exhausted()

        previous = frozen["draft"]
        refine_context = contexts["refine"]
        details = scoped.packet({
            "slots": slots,
            "skill_version": skill_version,
            "previous_draft": previous,
            "repair_scope": sorted(scope),
            "defects": repair["defects"],
            "blind_findings": repair["blind_findings"],
        })
        if frozen["examples"]:
            details["public_examples"] = frozen["examples"]
        try:
            successor_draft = ask(
                refine_context, scoped.Refinement230, details, previous=previous, scope=scope,
            )
            previous_draft = scoped.Generation230.model_validate(previous)
            enforce_preservation(previous_draft, successor_draft, scope)
            _check_frozen_prose(previous_draft, successor_draft)
            # Assemble with a fresh ID namespace so changed items cannot reuse
            # old IDs. The bank row and its candidate identity stay stable.
            successor = assemble(
                successor_draft, ctx, slots, str(candidate_id_factory()), previous=assembly,
                previous_draft=previous_draft, replaces=candidate.candidate_id,
            )
            _check_refinement(candidate, successor.candidate)
            next_candidate = successor.candidate.model_copy(update={
                "candidate_id": candidate.candidate_id, "generation": candidate.generation,
            })
            successor = _validate_assembly(
                replace(successor, candidate=next_candidate), ctx, allocations, provenance,
                "refine",
            )
            next_candidate = successor.candidate
            require(
                next_candidate.public != candidate.public
                or next_candidate.private_answers != candidate.private_answers,
                "refinement_unchanged",
            )
        except (ReadingError, ValidationError) as exc:
            if isinstance(exc, DraftFailure):
                failure = exc.defects[0]
                if failure.classified().category == FailureCategory.EXECUTION:
                    repair["state"] = "provider_failure"
                    return defer_provider(failure)
            repair["state"] = "validation_failed"
            meta["refinement_failure"] = (
                "schema_validation" if isinstance(exc, ValidationError) else str(exc)
            )
            persist()
            continue

        candidate = next_candidate
        assembly = replace(successor, candidate=candidate)
        frozen = _freeze_review_input(
            snapshot, allocations, slots, assembly, successor_draft,
            frozen["examples"], frozen.get("counterpart"),
        )
        provenance["review_input"] = frozen
        provenance["stages"]["refinement"] = "validated"
        meta.pop("unresolved_educational_defect")
        meta.pop("repair")
        meta["refinement_state"] = "persisted"
        review_record = {"status": "inconclusive"}
        with db.transaction():
            db.execute(
                "UPDATE reading_modules SET candidate=%s WHERE id=%s",
                (Jsonb(candidate.model_dump()), module_id),
            )
            persist()
        data["public"] = _review_projection(assembly, skill_version)
        data.pop("defects", None)

    if frozen.get("counterpart"):
        from .compatibility import compatible_pair

        pairing = {
            "public_module": candidate.public.model_dump(),
            "frozen_keys": [key.model_dump() for key in candidate.private_answers],
            "semantic_clusters": (),
        }
        if not compatible_pair(pairing, frozen["counterpart"]):
            return fail("recovery_unrecoverable", FailureCategory.STRUCTURAL, "incompatible_pair")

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
                db, assembly, _duplicate_sample(review_context), semantic, provenance,
                snapshot, module_id,
            )
    except DuplicateRejection as exc:
        provenance.pop("acceptance", None)
        return fail(
            "recovery_duplicate", FailureCategory.STRUCTURAL, str(exc),
            duplicate_checks=Jsonb({"outcome": str(exc), "semantic_status": exc.semantic_status}),
        )
    except DraftFailure as exc:
        provenance.pop("acceptance", None)
        return fail("recovery_permanent_failure", FailureCategory.STRUCTURAL, str(exc))
    return GenerationResult(provenance.get("trace_id"), module_id, ())


def _duplicate_sample(context):
    example = next(
        (
            fragment for fragment in context.instruction_fragments
            if fragment.role in {"duplicate_reference", "example"}
            and fragment.sources[0].endswith("-public.json")
        ),
        None,
    )
    return PublicModule.model_validate_json(example.content.split("\n", 1)[1]) if example else None


@traced
@llm_log.workflow("reading")
def generate(
    db,
    language,
    blueprint_id,
    content: ContentProvider,
    *,
    semantic: SemanticProvider | None = None,
    previous_content: tuple[str, ...] = (),
    fixture=False,
    allocations: list[Allocation] | None = None,
    counterpart: dict | None = None,
    snapshot: Jsonb | None = None,
    allocate_slots=None,
    candidate_id_factory=uuid4,
):
    llm_log.bind(language=language, blueprint=blueprint_id)
    llm_log.event("started")
    settings = get_settings()
    if snapshot is None:
        snapshot = Jsonb(configuration.current_config(language).model_dump(mode="json"))
    configuration.require_active_skill(settings.reading_timed_skill)
    configuration.require_active_skill(snapshot.obj.get("skill_version", ""))
    config = configuration.resolve(snapshot.obj, language, RUBRIC).config
    version = config.blueprint_version
    skill_version = config.skill_version
    if blueprint_id not in config.blueprints:
        raise ReadingError(f"Unsupported v2.6.0 reading blueprint {blueprint_id!r}. Use B2 or C1.")
    contexts = load_blueprint_contexts(language, blueprint_id, version, skill_version=skill_version)
    for operation, context in contexts.items():
        require(
            context.source_hash == config.blueprints[blueprint_id].source_hashes[operation],
            "incompatible_configuration",
        )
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
    def new_allocation() -> list[Allocation]:
        if allocate_slots is None:
            return select_allocations(ctx.blueprint, randomize=True)
        return allocate_slots(ctx.blueprint)

    if allocations is None:
        allocations = new_allocation()
    validate_revision(ctx.blueprint, allocations)
    if counterpart:
        title = counterpart["public_module"]["passages"][0]["title"]
        if title:
            previous_content = (*previous_content, title)
    slots = slot_table(ctx, allocations)
    reading_operations = dict(
        line.split(": ", 1)
        for fragment in ctx.instruction_fragments
        if fragment.sources == ("references/competencies.yaml",)
        for line in fragment.content.splitlines()
    )
    sample = _duplicate_sample(contexts["review"])
    trace_id = llm_log.trace_id()
    reasons: list[str] = []
    feedback: list[Defect] = []
    previous: GenerationDraft | None = None
    previous_assembly: Assembly | None = None
    previous_id: str | None = None
    permitted_scope: set[str] = set()
    review_findings: list[dict] = []
    recovery_events: list[dict] = []
    calls = 0
    trace_calls: list[dict] = []
    call_counts: dict[str, int] = {}
    trace_started = monotonic()
    deadline = trace_started + settings.reading_module_deadline_seconds
    http_limit = settings.reading_max_http_attempts or settings.reading_max_calls_per_module
    requests = 0
    reservation_size = getattr(content, "max_http_attempts_per_operation", 1)
    if isinstance(content, ConfiguredContent):
        content.db = db
        content.deadline = deadline

    def room(count):
        return (
            calls + count <= settings.reading_max_calls_per_module
            and requests + count * reservation_size <= http_limit
            and monotonic() < deadline
        )

    stage_configuration = (
        _stage_pins(content.settings) if isinstance(content, ConfiguredContent) else None
    )
    carry_delay = 0.0
    initial_review = None
    extras = (
        scoped.supplement(scoped.PublicExamples(db), ctx, slots)
        if settings.reading_similarity_enabled
        else []
    )
    progress = ProgressTracker(profile.repeat_before_regenerate)
    for attempt in range(1 + profile.max_refinements):
        if not room(2 if permitted_scope else 3):
            break
        footprint("reading.bank.begin_candidate")
        scope = permitted_scope
        op: Operation = "refine" if scope else "generate"
        module_id = str(candidate_id_factory())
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
            "stage_configuration": stage_configuration,
            "retry_count": attempt,
            "fixture": fixture,
            "semantic_required": semantic is not None,
            "routing_policy": snapshot.obj["routing_policy"],
            "scoring_policy": snapshot.obj["scoring_policy"],
            "competency_groups": ctx.blueprint.module_competency_groups,
            "calls": [],
            "call_counts": {},
            "stages": {},
        }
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
                ctx.source_manifest[f"blueprints/{blueprint_id}.yaml"],
                Jsonb(provenance),
            ),
        )

        def ask(schema, operation, data):
            nonlocal calls, requests, carry_delay
            footprint(f"reading.bank.provider_operation:{operation}")
            llm_log.bind(operation=operation, call_id=None)
            if carry_delay:
                # The previous request ended on a provider outage; give the
                # shared pool a window to recover instead of firing again at once.
                with llm_log.phase("retry_wait", seconds=carry_delay):
                    sleep(min(carry_delay, max(0, deadline - monotonic())))
                carry_delay = 0.0
                footprint("reading.bank.transient_retry")
            context = contexts[operation]
            segment = data.get("segment", operation)
            if segment == "questions" and data.get("frozen_passages"):
                provenance["stages"]["passage_length_check"] = "passed"
                provenance["frozen_passages"] = data["frozen_passages"]
                db.execute(
                    "UPDATE reading_modules SET provenance=%s WHERE id=%s",
                    (Jsonb(provenance), module_id),
                )
            full_size = len(json.dumps(data))
            if operation == "refine":
                data = scoped.packet({**data, "skill_version": context.skill_version})
            examples = [] if segment in ("passage", "length_repair") else extras
            if examples:
                data = {**data, "public_examples": examples}
            families = {f for row in allocations for f in row.families}
            if segment in ("passage", "length_repair"):
                system = "Write a natural reading-assessment passage. " + "\n".join(
                    f.content
                    for f in context.instruction_fragments
                    if f.sources[0].endswith("levels.yaml")
                )
            elif segment == "questions":
                fragments = tuple(
                    f
                    for f in context.instruction_fragments
                    if not f.sources[0].endswith("/generate.md")
                )
                system = replace(context, instruction_fragments=fragments).compile(
                    families=families
                )
            else:
                system = context.compile(families=families)
            delay = 0.0
            retry_limit = 0 if data.get("segment") else TRANSIENT_RETRIES
            for retry in range(retry_limit + 1):
                if retry:
                    with llm_log.phase("retry_wait", seconds=delay):
                        sleep(min(delay, max(0, deadline - monotonic())))
                    footprint("reading.bank.transient_retry")
                if not room(1):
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
                    "segment": segment,
                    "attempt": call_counts[segment],
                    **_passage_metrics(data.get("frozen_passages")),
                    "normalizations": [],
                    "schema_error_paths": [],
                    "http_attempts_reserved": reservation_size,
                    "retry_count": sum(item["operation"] == operation for item in trace_calls),
                }
                call.update(
                    scoped=operation == "refine" or "solve_scope" in data,
                    transport_retry=retry,
                    full_chars=full_size,
                    packet_chars=len(json.dumps(data)),
                    solve_count=len(data.get("solve_scope", projection["questions"]))
                    if operation == "review"
                    else 0,
                    sources=[r["source"] for r in examples],
                    supplement_chars=len(json.dumps(examples)),
                )
                if segment == "length_repair":
                    call["passage_repair"] = deepcopy(data["passage_repair"])
                provenance["calls"].append(call)
                trace_calls.append(call)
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
                        count = requests - reservation_size + len(entries)
                        provenance["request_budget_used"] = count
                        db.execute(
                            "UPDATE reading_modules SET provenance=%s WHERE id=%s",
                            (Jsonb(provenance), module_id),
                        )

                    reserve = data.get("_http_reserve", 1 if operation == "refine" else 0)
                    content.compatibility_room = lambda: requests + 1 + reserve <= http_limit
                    content.persist_attempt = persist_attempt
                start = monotonic()
                raw = None
                try:
                    if monotonic() >= deadline:
                        if isinstance(content, ConfiguredContent):
                            content.metadata = {}
                        raise ProviderError(
                            "module_deadline", metadata={"request_attempted": False},
                        )
                    raw, model, usage = content.complete(
                        schema,
                        operation,
                        {**_config(context), **data},
                        system,
                    )
                    call.update(model=model, usage=usage, outcome="returned")
                    if isinstance(content, ConfiguredContent):
                        call["normalizations"].extend(content.metadata.get("normalizations", ()))
                    if operation == "refine":
                        raw = _merge_patch(
                            raw, previous.model_dump(), scope, records=call["normalizations"],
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
                            normalized = _repair_draft(
                                deepcopy(raw), data.get("public"), records=records,
                            )
                            if normalized != raw:
                                records.append("repair_draft")
                            output = _validate_response(schema, normalized, records=records)
                    except DraftFailure as exc:
                        if str(exc) == "schema_validation":
                            call["schema_errors"] = [
                                {"path": item.path, "type": item.observed} for item in exc.defects
                            ]
                            footprint("reading.bank.draft_schema_rejected")
                        raise
                    call["schema_valid"] = True
                    if segment == "length_repair":
                        original = scoped.Passage230.model_validate(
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
                    elif data.get("segment"):
                        _check_segment_slots(output, data)
                        if segment == "questions":
                            call["question_slots"] = len(output.questions)
                            call["matching_groups"] = sum(
                                g["family"] in MATCHING for g in data["slots"][0]["groups"]
                            )
                    provenance["stages"][f"{segment}_draft"] = "passed"
                    llm_log.event("validated", payload=output.model_dump())
                    return output
                except ProviderError as exc:
                    call.update(exc.metadata, outcome=exc.code)
                    stage = "provider_transport"
                    if exc.code in {"invalid_json", "duplicate_json_member"}:
                        stage = "json_decoding"
                    elif isinstance(content, ConfiguredContent) and content.metadata.get(
                        "response_json_decoded"
                    ):
                        stage = "draft_schema"
                    retry_base = 15.0
                    if isinstance(content, ConfiguredContent):
                        retry_base = settings.reading_custom_retry_base_seconds
                    retryable = (
                        exc.code in TRANSIENT_ERRORS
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
                            continue
                    if exc.code in TRANSIENT_ERRORS:
                        carry_delay = _retry_delay(exc, retry_limit, retry_base)
                    raise DraftFailure(Defect(stage, exc.code)) from None
                except DraftFailure as exc:
                    call.update(outcome=str(exc), validation_failure=str(exc))
                    if str(exc) == "schema_validation":
                        call["schema_error_paths"] = [item.path for item in exc.defects]
                    raise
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
                    if not db.closed:
                        db.execute(
                            "UPDATE reading_modules SET provenance=%s WHERE id=%s",
                            (Jsonb(provenance), module_id),
                        )

        def record_failure(exc, *, terminal=True):
            items = [defect.record() for defect in exc.defects]
            call = provenance["calls"][-1] if provenance["calls"] else {"operation": op}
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
            call["category"] = category.value
            call["defects"] = items
            call["failure_stage"] = exc.defects[0].stage
            call["failure_code"] = exc.defects[0].code
            if category not in {FailureCategory.EXECUTION, FailureCategory.BUDGET}:
                call["validation_failure"] = str(exc)
            provenance["last_rejection"] = str(exc)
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
            provenance.update(
                outcome=outcome,
                content_operations=calls,
                request_budget_used=requests,
                trace_call_counts=call_counts.copy(),
                trace_usage=summarize(trace_calls),
                trace_time_to_complete_ms=round((monotonic() - trace_started) * 1000),
            )

        draft = None
        result = None
        reviewer_response_failed = False
        findings: list[dict] = []
        review_warnings: list[str] = []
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
            if op == "refine":
                assert previous is not None
                previous_draft = previous.model_dump()
                passage = previous_draft["passages"][0]
                if passage["slot"] not in scope:
                    for defect in details["defects"]:
                        if defect["code"] in {
                            "reference_context",
                            "reference_target",
                            "excerpt_not_found",
                            "excerpt_ambiguous",
                        }:
                            eligible = _unique_reference_occurrences(passage["paragraphs"])
                            if eligible:
                                defect["expected"] = (
                                    "Replace the rejected reference item with a different example. "
                                    + _reference_target_guidance(eligible)
                                )
                details.update(
                    previous_draft=previous_draft,
                    repair_scope=sorted(scope),
                    blind_findings=review_findings,
                )
            if op == "generate":
                draft = _author_module(
                    ask, room, record_failure,
                    {**details, "_reading_operations": reading_operations}, settings,
                )
                provenance["stages"]["generate_draft"] = "passed"
            else:
                draft = ask(scoped.Refinement230, op, details)
            if op == "refine":
                assert previous is not None
                enforce_preservation(previous, draft, scope)
                _check_frozen_prose(previous, draft)
            original = previous_assembly if op == "refine" else None
            try:
                result = assemble(
                    draft,
                    ctx,
                    slots,
                    module_id,
                    previous=original,
                    previous_draft=previous if op == "refine" else None,
                    replaces=previous_id if op == "refine" else None,
                )
            except ValidationError as exc:
                raise DraftFailure(*schema_defects(Candidate, exc, "canonical_schema")) from None
            provenance["stages"].update(
                reference_resolution="passed", assembly="passed", canonical_schema="passed"
            )
            result = _validate_assembly(
                result, ctx, allocations, provenance, op,
            )
            candidate = result.candidate
            db.execute(
                "UPDATE reading_modules SET status='validating',candidate=%s WHERE id=%s",
                (Jsonb(candidate.model_dump()), module_id),
            )
            try:
                if op != "refine" or original is not None:
                    _check_refinement(original.candidate if original else None, candidate)
                elif candidate.generation.replaces_candidate_id != previous_id:
                    raise ReadingError("refinement_lineage")
            except ReadingError as exc:
                raise _validation_defect(exc, "educational_validation", result) from None
            provenance["stages"]["educational_validation"] = "passed"
            if op == "refine":
                provenance["stages"]["refinement"] = "validated"
            if counterpart:
                from .compatibility import compatible_pair

                pairing = {
                    "public_module": candidate.public.model_dump(),
                    "frozen_keys": [key.model_dump() for key in candidate.private_answers],
                    "semantic_clusters": (),
                }
                if not compatible_pair(pairing, counterpart):
                    raise DraftFailure(Defect("compatibility", "incompatible_pair", "module"))
            projection = _review_projection(result, ctx.skill_version)
            review_data: dict[str, Any] = {"public": projection}
            if initial_review is not None:
                review_data["solve_scope"] = sorted(scope.intersection(result.questions))
            review = None
            review_draft = None
            evidence_provenance: dict[str, str] = {}
            review_limit = profile.max_review_attempts
            for review_attempt in range(review_limit):
                try:
                    review_draft = ask(reviewed.Review, "review", review_data)
                    _check_review_contract(review_draft, profile)
                    if initial_review is not None:
                        review_draft = scoped.combine_review(
                            review_draft, initial_review, set(review_data["solve_scope"])
                        )
                    review = _assemble_review(
                        review_draft, result, ctx.skill_version, evidence_provenance,
                    )
                    initial_review = review_draft
                except DraftFailure as exc:
                    allowed_stages = {
                        "draft_schema",
                        "review_response_evidence",
                        "review_contract",
                        "reference_resolution",
                        "canonical_schema",
                        "review_assembly",
                    }
                    next_feedback = [defect.record() for defect in exc.defects]
                    if (
                        review_attempt + 1 < review_limit
                        and next_feedback != review_data.get("defects")
                        and room(1)
                        and str(exc) not in PERMANENT_ERRORS | TRANSIENT_ERRORS
                        and str(exc) not in {"circuit_open", "module_deadline"}
                        and exc.defects[0].stage in allowed_stages
                    ):
                        # Keep retry evidence on the call, not the final candidate verdict.
                        record_failure(exc, terminal=False)
                        review_data = {
                            **review_data,
                            "defects": next_feedback,
                        }
                        continue
                    reviewer_response_failed = True
                    raise
                break
            if review is None or review_draft is None:
                raise DraftFailure(Defect("review_assembly", "review_missing_answer"))
            review_record = review.model_dump()
            provenance["stages"]["review_assembly"] = "passed"
            db.execute(
                "UPDATE reading_modules SET blind_review=%s WHERE id=%s",
                (Jsonb(review_record), module_id),
            )
            try:
                validate_review(candidate, review, warnings=review_warnings)
            except ReadingError as exc:
                findings = []
                for item in review_draft.findings[:8]:
                    data = item.model_dump()
                    record = {
                        "dimension": data["dimension"],
                        "affected": data.get("affected", data.get("affected_ids", [])),
                        "reason": data["reason"][:300],
                    }
                    for key in (
                        "severity",
                        "evidence",
                        "scope",
                        "intended_difficulty",
                        "estimated_difficulty",
                        "reading_operation",
                    ):
                        value = data.get(key)
                        if value not in (None, [], ""):
                            record[key] = value
                    findings.append(record)
                raise _review_defects(review, result, exc) from None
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
            finalize("accepted")
            with llm_log.phase("bank_acceptance"):
                _approve(db, result, sample, semantic, provenance, snapshot, module_id)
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
        except (DraftFailure, DuplicateRejection) as exc:
            error = (
                DraftFailure(Defect("duplicate_check", str(exc)))
                if isinstance(exc, DuplicateRejection)
                else exc
            )
            footprint("reading.bank.candidate_rejected")
            reasons.append(str(error))
            record_failure(error)
            primary_defect = error.defects[0]
            primary_category = (
                primary_defect.category or primary_defect.classified().category
                or FailureCategory.STRUCTURAL
            )
            review_failure = reviewer_response_failed or (
                primary_defect.stage == "review"
                and primary_category in {FailureCategory.EXECUTION, FailureCategory.CONTRACT}
            )
            preserve_review = bool(
                profile.preserve_candidate_on_review_failure
                and review_failure
                and draft is not None
                and result is not None
                and not isinstance(exc, DuplicateRejection)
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
                defects=[defect.record() for defect in error.defects],
                recovery_events=recovery_events,
                passage_verdicts=passage_verdicts,
            )
            if preserve_review:
                # The candidate passed every deterministic check. A dead or
                # malformed reviewer is not evidence that its content is bad.
                # Keep the module validating (the trigger permits validating ->
                # validating) so a reviewer failure does not lose the candidate,
                # and write a failure review record plus any partial evidence
                # provenance so the preserved row is observable rather than
                # leaving blind_review NULL.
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
                provenance["recovery"] = {
                    "status": "pending", "first_pending_at": datetime.now(UTC).isoformat(),
                }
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
                reasons.append("review_pending")
                break
            db.execute(
                """UPDATE reading_modules SET status='rejected',provenance=%s,duplicate_checks=%s
                   WHERE id=%s""",
                (
                    Jsonb(provenance),
                    Jsonb({"outcome": str(exc), "semantic_status": exc.semantic_status})
                    if isinstance(exc, DuplicateRejection)
                    else None,
                    module_id,
                ),
            )
            if (
                reviewer_response_failed
                or str(exc) in PERMANENT_ERRORS
                or primary_category in {FailureCategory.EXECUTION, FailureCategory.BUDGET}
            ):
                break
            if str(exc) == "incompatible_task":
                # The assignment, not the wording, needs to change. Start a new lineage.
                allocations = new_allocation()
                validate_revision(ctx.blueprint, allocations)
                slots = slot_table(ctx, allocations)
                previous, previous_assembly, previous_id = None, None, None
                initial_review = None
                review_findings, feedback, permitted_scope = [], [], set()
                continue
            signature = tuple(
                sorted(
                    {
                        (defect.stage, defect.code, defect.entity or "")
                        for defect in error.defects
                    }
                )
            )
            if progress.observe(signature):
                progress.reset()
                if len(recovery_events) < 100:
                    recovery_events.append(
                        {
                            "stage": "refinement",
                            "code": "repeated_defects",
                            "category": FailureCategory.WARNING.value,
                            "severity": None,
                            "entity": error.defects[0].entity,
                            "operation": op,
                            "recovery": "regenerate",
                            "attempt": attempt,
                            "model": None,
                            "latency_ms": None,
                            "tokens": None,
                            "terminal": False,
                        }
                    )
                previous, previous_assembly, previous_id = None, None, None
                initial_review = None
                review_findings, feedback, permitted_scope = [], [], set()
                continue
            permitted = {"reference_resolution", "educational_validation", "review", "refinement"}
            if error.defects[0].stage == "refinement" or (op == "refine" and draft is None):
                # Keep the last trusted source when the attempted replacement drifted.
                feedback = [*feedback, *error.defects][:8]
                continue
            if draft is not None and all(
                defect.stage in permitted and defect.entity is not None for defect in error.defects
            ):
                previous, previous_assembly, previous_id = draft, result, module_id
                reference_slots = {
                    q["slot"]
                    for passage in slots
                    for q in passage["questions"]
                    if q["family"] == "REFERENCE_IDENTIFICATION"
                }
                keep_reference_passage = (
                    any(
                        defect.code
                        in {
                            "reference_context",
                            "reference_target",
                            "excerpt_not_found",
                            "excerpt_ambiguous",
                        }
                        and defect.entity in reference_slots
                        for defect in error.defects
                    )
                    and bool(
                        _unique_reference_occurrences(draft.passages[0].model_dump()["paragraphs"])
                    )
                )
                permitted_scope = repair_scope(
                    list(error.defects), slots, keep_reference_passage=keep_reference_passage
                )
                scoped.expand(permitted_scope, slots)
                review_findings = findings
            else:
                previous, previous_assembly, previous_id, review_findings = None, None, None, []
                initial_review = None
                permitted_scope = set()
            feedback = list(error.defects)
    footprint("reading.bank.generation_exhausted")
    return GenerationResult(trace_id, None, tuple(reasons or ["call_budget"]))
