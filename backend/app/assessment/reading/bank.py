"""Pre-generate, independently review, and freeze modules outside learner requests."""

import json
import re
from copy import deepcopy
from dataclasses import asdict, dataclass, replace
from random import uniform
from string import ascii_lowercase
from time import monotonic, sleep
from typing import Any, Protocol
from uuid import uuid4

from psycopg import Error as DatabaseError
from psycopg.types.json import Jsonb
from pydantic import ValidationError

from app.assessment import llm_log
from app.assessment.reading import configuration, reliability
from app.assessment.reading.assembly import (
    Assembly,
    assemble,
    assemble_review,
    enforce_preservation,
    repair_scope,
    slot_table,
)
from app.assessment.reading.contracts import (
    BLUEPRINT_VERSION,
    EXTRACTIVE,
    MATCHING,
    Candidate,
    PublicModule,
    Review,
)
from app.assessment.reading.defects import Defect, DraftFailure, schema_defects
from app.assessment.reading.draft_contracts import (
    GenerationDraft,
    RefinementDraft,
    ReviewDraft,
)
from app.assessment.reading.duplicates import (
    DuplicateRejection,
    SemanticProvider,
    check_duplicates,
)
from app.assessment.reading.fixtures import ReadingFixture
from app.assessment.reading.skill import (
    Allocation,
    Operation,
    load_blueprint_contexts,
    select_allocations,
)
from app.assessment.reading.text import ReadingError, require
from app.assessment.reading.validation import validate_candidate, validate_review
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

SCHEMA_IDS = dict(
    generate="reading-module-candidate",
    refine="reading-module-candidate",
    review="reading-module-review",
)

# Retry the same operation before attempting another candidate.
TRANSIENT_ERRORS = frozenset({"rate_limit", "timeout", "connection", "provider_error"})
TRANSIENT_RETRIES = 2


def _safe_word_aim(words: dict) -> int:
    """Aim below the midpoint so modest model overshoot stays inside the range."""
    low, high = words["min"], words["max"]
    return low + round((high - low) * 0.25)


def _retry_delay(exc: ProviderError, attempt: int, base: float = 15) -> float:
    """Seconds to wait before repeating a transient request.

    Honor both numeric and HTTP-date Retry-After within the overall module deadline.
    """
    hinted = reliability.retry_after(exc.metadata.get("retry_after"))
    return max(min(60.0, base * 2.0**attempt) + uniform(0.0, 1.0), hinted)


class ContentProvider(Protocol):
    def complete(self, schema, operation, data, system) -> tuple[dict, str, dict]: ...


def structured_schema(model):
    return _strict_schema(model.model_json_schema())


def _union_reachable_defs(schema) -> set[str]:
    """Names of `$defs` a top-level `anyOf` can select from, transitively."""

    def refs_of(node) -> set[str]:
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

    union_defs: set[str] = set()

    def walk(value):
        if isinstance(value, dict):
            for key, child in value.items():
                if key in {"anyOf", "oneOf"} and isinstance(child, list):
                    for branch in child:
                        if isinstance(branch, dict):
                            union_defs.update(refs_of(branch))
                        walk(branch)
                else:
                    walk(child)
        elif isinstance(value, list):
            for item in value:
                walk(item)

    walk(schema)
    definitions = schema.get("$defs", {}) if isinstance(schema, dict) else {}
    pending = set(union_defs)
    while pending:
        name = pending.pop()
        target = definitions.get(name)
        if isinstance(target, dict):
            for ref in refs_of(target) - union_defs:
                union_defs.add(ref)
                pending.add(ref)
    return union_defs


def _paragraph_plan(target):
    count = max(3, round(target / (52 if target >= 400 else 68)))
    return count, round(target / count)


def _slot_schema(
    schema, questions, *, review, passages=(), flexible=False, language="en", public_passages=()
):
    """Require one object per allocated slot, including an independent UNSOLVED path."""
    schema = deepcopy(schema)
    field = "units" if review else "questions"
    mapping = schema["properties"][field]["items"]["discriminator"]["mapping"]
    definitions = schema["$defs"]

    def branch(family, slot):
        item = deepcopy(definitions[mapping[family].split("/")[-1]])
        props = item["properties"]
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
        v3 = "PassageDraft" in definitions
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
        template = definitions.pop("PassageDraft" if v3 else "DraftPassage")
        for passage in passages:
            slot = passage["slot"]
            item = deepcopy(template)
            props = item["properties"]
            props["slot"] = {"type": "string", "enum": [slot]}
            if v3:
                limits = passage["paragraphs"]
                count = limits["max"]
                minimum = 0
                paragraph = deepcopy(definitions["DraftParagraph"])
                paragraph["properties"]["ref"] = {"type": "string", "enum": letters[:count]}
                # Only the phased pilot supplies paragraph budgets.
                props["paragraphs"].update(items=paragraph)
                if passage.get("word_budget"):
                    low, high = passage["word_budget"]
                    props["paragraphs"].update(minItems=count, maxItems=count)
                    paragraph["properties"]["text"]["pattern"] = (
                        rf"^\S+( \S+){{{low - 1},{high - 1}}}$"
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
                            options.update(minItems=minimum, maxItems=count)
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
        schema["properties"]["passages"] = {
            "type": "object",
            "properties": passage_fields,
            "required": list(passage_fields),
            "additionalProperties": False,
        }
    return schema


def _unpack_slots(raw, field, slots, ref):
    items = raw.get(field)
    if (
        isinstance(items, dict)
        and items.keys() == {q["slot"] for q in slots}
        and all(isinstance(item, dict) and item.get(ref) == key for key, item in items.items())
    ):
        return {**raw, field: [items[q["slot"]] for q in slots]}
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


def _normalize_patch(raw):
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
        passages = {
            item["slot"]: item
            for item in passages
            if isinstance(item, dict) and isinstance(item.get("slot"), str)
        }
    if isinstance(passages, dict):
        normalized = {}
        for key, item in passages.items():
            if not isinstance(item, dict):
                continue
            item = deepcopy(item)
            item.setdefault("slot", key)
            paragraphs = item.get("paragraphs")
            if isinstance(paragraphs, dict):
                converted = []
                for ref, paragraph in paragraphs.items():
                    if isinstance(paragraph, str):
                        converted.append({"ref": ref, "text": paragraph})
                    elif isinstance(paragraph, dict):
                        paragraph = deepcopy(paragraph)
                        paragraph.setdefault("ref", ref)
                        converted.append(paragraph)
                item["paragraphs"] = converted
            groups = item.get("groups")
            if isinstance(groups, dict):
                converted = []
                for ref, group in groups.items():
                    if isinstance(group, dict):
                        group = deepcopy(group)
                        group.setdefault("ref", ref)
                        converted.append(group)
                item["groups"] = converted
            normalized[key] = item
        patch["passages"] = normalized
    questions = patch.get("questions")
    if isinstance(questions, dict) and isinstance(questions.get("slot"), str):
        questions = {questions["slot"]: questions}
    if isinstance(questions, list):
        questions = {
            item["slot"]: item
            for item in questions
            if isinstance(item, dict) and isinstance(item.get("slot"), str)
        }
    if isinstance(questions, dict):
        normalized = {}
        for key, item in questions.items():
            if not isinstance(item, dict):
                continue
            item = deepcopy(item)
            item.setdefault("slot", key)
            normalized[key] = item
        patch["questions"] = normalized
    return patch


def _merge_patch(raw, previous, scope):
    """Apply only the replacements the repair scope allows.

    A model may omit an affected slot or resend the whole draft; either way the
    previous draft stays authoritative outside the replacements actually
    supplied. Validation then reports any defect that remains.
    """
    result = deepcopy(previous)
    patch = _normalize_patch(raw)
    if not isinstance(patch, dict):
        raise DraftFailure(Defect("refinement", "refinement_scope"))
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


def _normalize_generate_shape(raw, slots):
    """Lift draft-shaped free-model output into the keyed contract.

    Prompt-injected routes sometimes return passages/questions at the top level
    (passage-a, passage-b, q-a-1, ...) instead of nested under "passages"/"questions".
    Lift them so the slot unpacking below can convert to ordered lists. Strict
    schema routes already return the nested shape, so this is a no-op for them.
    """
    normalized = deepcopy(raw)
    passage_slots = {s["slot"] for s in slots}
    question_slots = {q["slot"] for s in slots for q in s["questions"]}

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
            if key in question_slots and isinstance(normalized.get(key), dict)
        }
        if lifted:
            normalized["questions"] = lifted

    for field in ("passages", "questions"):
        items = normalized.get(field)
        if isinstance(items, dict):
            for slot, item in items.items():
                if isinstance(item, dict):
                    item.setdefault("slot", slot)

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
                        paragraph.setdefault("ref", ref)
                        converted.append(paragraph)
                passage["paragraphs"] = converted
            groups = passage.get("groups")
            if isinstance(groups, dict):
                converted = []
                for ref, group in groups.items():
                    if isinstance(group, dict):
                        group = deepcopy(group)
                        group.setdefault("ref", ref)
                        converted.append(group)
                passage["groups"] = converted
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
            and data.get("skill_version") not in ("2.1.0", "2.2.0", "2.3.0")
            and props.get("answer", {}).get("type") == "array"
        ):
            spec = next(q for p in data["slots"] for q in p["questions"] if q["slot"] == slot)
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


def _repair_draft(raw, public=None):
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
        # A reviewer may quote a public option verbatim instead of its short ref.
        # Resolve only against that slot's public options, never the generator's key.
        units = raw.get("units")
        if not isinstance(units, list):
            return raw
        by_slot = {q["slot"]: q for q in public["questions"]}
        for unit in units:
            if not isinstance(unit, dict) or not isinstance(unit.get("question"), str):
                continue
            item = by_slot.get(unit["question"])
            if item and item["family"] == unit.get("family") and "options" in item:
                _repair_choice_answer(unit, item["options"])
        return raw
    questions = raw.get("questions")
    passages = raw.get("passages")
    if isinstance(passages, list):
        for passage in passages:
            if not isinstance(passage, dict):
                continue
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
            groups = passage.get("groups")
            if isinstance(groups, list):
                for group in groups:
                    if isinstance(group, dict):
                        group.pop("family", None)
            seen: set[str] = set()
            for index, paragraph in enumerate(paragraphs):
                if not isinstance(paragraph, dict) or index >= len(ascii_lowercase):
                    continue
                expected = ascii_lowercase[index]
                ref = paragraph.get("ref")
                if not isinstance(ref, str):
                    ref = paragraph["ref"] = expected
                if ref in seen and expected not in seen:
                    paragraph["ref"] = ref = expected
                seen.add(ref)
    if not isinstance(questions, list):
        return raw
    for question in questions:
        if not isinstance(question, dict):
            continue
        # Slot metadata supplied for authoring is not part of the draft contract.
        question.pop("competency", None)
        question.pop("max_words", None)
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


def _strict_schema(schema, *, keep_constraints=False):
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
            if value.get("type") == "object":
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


def kilo_settings(settings):
    """Isolate anonymous Kilo calls from primary credentials and provider options."""
    updates = {
        "custom_base_url": "https://api.kilo.ai/api/gateway",
        "custom_api_key": None,
        "custom_max_tokens_field": "max_tokens",
        "ai_request_parameters": {},
        "reading_kilo_fallback": False,
    }
    for label in ("generation", "review", "refinement"):
        prefix = f"reading_{label}_"
        for key, value in {
            "provider": "custom",
            "model": "nvidia/nemotron-3.5-super-vl:free",
            "output_mode": "strict_json_schema",
            "credential_alias": "",
            "reasoning_effort": "",
            "thinking": False,
            "thinking_budget": None,
            "request_parameters": {},
            "top_k": None,
            "top_p": None,
            "frequency_penalty": None,
            "presence_penalty": None,
        }.items():
            updates[prefix + key] = value
    return settings.model_copy(update=updates)


def _english_slot_guidance(questions):
    """Keep authoring instructions specific to the allocated tasks."""
    families = {q["family"] for q in questions}
    lines = []
    if "REFERENCE_IDENTIFICATION" in families:
        lines.append(
            "Introduce the antecedent as the subject of sentence one. Begin sentence two "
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
        lines.append(
            "Reserve a separate fact for each extract. Copy the complete answer from "
            "inside one cited excerpt. Keep it out of all question and option text."
        )
    return "".join("\n" + line for line in lines)


class ConfiguredContent:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.fixture = ReadingFixture()
        self.metadata: dict[str, Any] = {}
        self.deadline: float | None = None
        self.db = None

    @traced
    def complete(self, schema, operation, data, system):
        self.metadata = {}
        try:
            settings = self.settings
            phased = data.get("skill_version") == "2.3.0"
            if phased and operation in ("generate", "refine"):
                plan = data["slots"][0]
                words_spec = plan["words"]
                n = plan["paragraphs"]["max"]
                aim = _safe_word_aim(words_spec)
                per = max(1, round(aim / n))
                if operation == "generate":
                    low = max(1, per - 6)
                    high = max(low, min(plan["word_budget"][1], per + 6))
                    system += (
                        f"\nWrite exactly {n} paragraphs, each about {per} words "
                        f"({low}-{high} words). Count only passage prose, not titles or "
                        "questions. "
                        f"The final passage MUST contain {words_spec['min']} to "
                        f"{words_spec['max']} words; aim for {aim} and NEVER exceed "
                        f"{words_spec['max']}. Before returning, count every paragraph, sum "
                        "the words, and shorten or expand until the total is inside the "
                        "range; set word_count to that exact total. Keep rationale and "
                        "justifications to one concise sentence each. Develop examples and "
                        "qualifications before drafting questions."
                    )
                elif any(
                    defect.get("code") == "passage_length"
                    for defect in data.get("defects") or ()
                ):
                    system += (
                        "\nThe passage word count is a hard constraint: final prose must "
                        f"contain {words_spec['min']} to {words_spec['max']} words "
                        f"(aim for {aim}). Apply the passage_length repair above, then recount "
                        "every paragraph and the total before returning; never return a total "
                        "outside that range. Keep every quote and citation aligned with the "
                        "revised paragraphs."
                    )
            if data.get("skill_version") == "2.3.0" and data.get("solve_scope"):
                timeout = settings.reading_scoped_review_timeout_seconds
                tokens = settings.reading_scoped_review_max_completion_tokens
                settings = settings.model_copy(
                    update={
                        "reading_review_timeout_seconds": timeout,
                        "reading_review_deadline_seconds": timeout,
                        "reading_review_max_completion_tokens": tokens,
                    }
                )
            config = resolve_reading(settings, operation)
            if data.get("skill_version") == "2.3.0" and config.thinking:
                prefix = (
                    "reading_"
                    + {"generate": "generation", "review": "review", "refine": "refinement"}[
                        operation
                    ]
                )
                config = resolve_reading(
                    settings.model_copy(
                        update={
                            prefix + "_thinking": False,
                            prefix + "_reasoning_effort": "",
                            prefix + "_thinking_budget": None,
                        }
                    ),
                    operation,
                )
            self.metadata.update(config.metadata(), request_attempted=False)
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
            flexible = data.get("skill_version") in ("2.1.0", "2.2.0", "2.3.0")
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
                or (flexible and config.adapter == "custom")
            )
            review = operation == "review"
            if keyed:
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
                    if data.get("skill_version") in ("2.2.0", "2.3.0"):
                        for q in questions:
                            if q.get("competency") == "R09":
                                system += (
                                    f"\n{q['slot']} must combine separate parts of the text. "
                                    "Give one verbatim anchor from each of TWO DIFFERENT "
                                    "paragraphs, with distinct paragraph letters."
                                )
                            if not review and q["family"] == "REFERENCE_IDENTIFICATION":
                                system += (
                                    f"\n{q['slot']}: plan the reference paragraph before "
                                    "writing. Use a short concrete noun phrase ONCE in the "
                                    "first sentence. Start the next sentence with It or They. "
                                    "Do not repeat either the pronoun or the noun phrase "
                                    "anywhere else in that paragraph. Copy the exact noun "
                                    "phrase including any article into the keyed option."
                                )
                    if review:
                        system += (
                            "\nFor findings, affected contains exact public question or passage "
                            "slots. Cite member questions for a group finding; use [] for a "
                            "module-wide finding."
                        )
                        for q in questions:
                            if "expression" in q:
                                system += (
                                    f"\n{q['slot']}: supply two anchors: copy the public "
                                    "expression object exactly, then quote the selected option "
                                    "text at its antecedent in the passage."
                                )
                            if "max_words" in q:
                                system += (
                                    f"\n{q['slot']}: answer at most {q['max_words']} word(s). "
                                    "Omit text already printed around the blank."
                                )
                    if not review:
                        system += _english_slot_guidance(questions)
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
                        system += "\nKey passages by slot; key groups by ref or return [] if empty."
                    if operation == "refine":
                        system += "\nReturn only replacements listed in repair_scope."
                        defects = data.get("defects") or []
                        if defects:
                            system += (
                                "\nFix every defect below inside repair_scope; do not return "
                                "unchanged rejected content:"
                            )
                            for defect in defects:
                                system += (
                                    f"\n- {defect.get('entity') or 'module'}: "
                                    f"{defect['code']}. {defect['expected']}"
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
                    full = _slot_schema(
                        full,
                        questions,
                        review=review,
                        passages=data.get("slots"),
                        public_passages=data["public"]["passages"] if flexible and review else (),
                        flexible=flexible,
                        language=data.get("language") or "en",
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
                            "Finding230" if schema is scoped.Review230 else "DraftFinding"
                        ]["properties"]["affected"]
                        affected["items"] = {
                            "type": "string",
                            "enum": [
                                *(q["slot"] for q in questions),
                                *(p["slot"] for p in data["public"]["passages"]),
                            ],
                        }
                    if data.get("draft_version") == "2.0.0" and operation in ("review", "refine"):
                        _ground_retry(full, data)
                return _strict_schema(full, keep_constraints=keyed)

            route = f"{config.adapter}:{config.model}"
            paced = keyed and self.db is not None and self.deadline is not None
            spacing = self.settings.reading_free_spacing_seconds
            if phased and self.settings.reading_custom_spacing_seconds is not None:
                spacing = self.settings.reading_custom_spacing_seconds
            if paced:
                reservation = reliability.acquire(self.db, route, spacing, self.deadline)
            if self.deadline is not None:
                left = self.deadline - monotonic()
                if left <= 0:
                    raise ProviderError("module_deadline")
                config = replace(config, deadline_seconds=min(config.deadline_seconds, left))
            try:
                raw, model, usage = transport.complete(
                    schema,
                    operation,
                    {key: value for key, value in data.items() if key != "_candidate_id"},
                    system,
                    config,
                    self.metadata,
                    adapt_schema=adapt,
                    reading_metadata=True,
                )
            except ProviderError as exc:
                if paced:
                    reliability.report(
                        self.db,
                        route,
                        spacing,
                        reservation,
                        exc if exc.code in TRANSIENT_ERRORS else None,
                        base=self.settings.reading_custom_retry_base_seconds if phased else 15,
                    )
                raise
            if paced:
                reliability.report(self.db, route, spacing, reservation)
            if keyed and not review and data.get("draft_version") == "2.0.0":
                passages = raw.get("passages") if isinstance(raw, dict) else None
                for spec in data["slots"]:
                    if not isinstance(passages, dict) or spec["slot"] not in passages:
                        continue
                    passage = passages[spec["slot"]]
                    if isinstance(passage, dict) and spec["groups"]:
                        refs = [{"slot": g["ref"]} for g in spec["groups"]]
                        passages[spec["slot"]] = _unpack_slots(passage, "groups", refs, "ref")
            if keyed and operation == "refine":
                raw = _merge_patch(raw, data["previous_draft"], data["repair_scope"])
            elif keyed and isinstance(raw, dict):
                if operation == "generate" and flexible:
                    raw = _normalize_generate_shape(raw, data["slots"])
                raw = _unpack_slots(raw, field, questions, "question" if review else "slot")
                if not review:
                    raw = _unpack_slots(raw, "passages", data["slots"], "slot")
            return raw, model, usage
        except ProviderError as exc:
            self.metadata.update(exc.metadata)
            if exc.parameter:
                self.metadata["error_parameter"] = exc.parameter
            raise


# Older operators and tests can keep importing the original public name.
OpenAIContent = ConfiguredContent


@dataclass(frozen=True)
class GenerationResult:
    trace_id: str
    module_id: str | None
    reasons: tuple[str, ...]


def _config(ctx):
    blueprint = ctx.blueprint
    return {
        "language": ctx.language,
        "target_band": blueprint.target_band,
        "skill_version": ctx.skill_version,
        "blueprint_id": ctx.blueprint_id,
        "blueprint_version": ctx.blueprint_version,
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
        "blueprint_hash": ctx.source_manifest[f"blueprints/{ctx.blueprint_id}.yaml"],
        "competency_version": ctx.blueprint.competency_version,
        "contract_id": SCHEMA_IDS[ctx.operation],
        "contract_version": ctx.skill_version
        if ctx.skill_version in ("2.2.0", "2.3.0")
        else ctx.blueprint_version,
        "draft_contract_version": "2.3.0"
        if ctx.skill_version == "2.3.0"
        else ctx.blueprint_version,
        "draft_contract_id": f"reading-{ctx.operation}-draft",
    }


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
):
    llm_log.bind(language=language, blueprint=blueprint_id)
    llm_log.event("started")
    settings = get_settings()
    v3 = settings.reading_diagnostic_v3_enabled
    version = "2.0.0" if v3 else BLUEPRINT_VERSION
    contexts = load_blueprint_contexts(
        language, blueprint_id, version, skill_version=settings.reading_timed_skill if v3 else None
    )
    if v3 and not previous_content:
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
    if allocations is None:
        allocations = select_allocations(ctx.blueprint, randomize=True)
    else:
        # A revision of a previously generated module keeps its original slots.
        from .allocation import validate_revision

        validate_revision(ctx.blueprint, allocations)
    if counterpart:
        title = counterpart["public_module"]["passages"][0]["title"]
        if title:
            previous_content = (*previous_content, title)
    slots = slot_table(ctx, allocations)
    snapshot = Jsonb(configuration.current_config(language).model_dump(mode="json"))
    archived_example = next(
        (
            f
            for f in contexts["review"].instruction_fragments
            if f.role in {"duplicate_reference", "example"}
            and f.sources[0].endswith("-public.json")
        ),
        None,
    )
    sample = (
        PublicModule.model_validate_json(archived_example.content.split("\n", 1)[1])
        if archived_example
        else None
    )
    trace_id = llm_log.trace_id()
    reasons: list[str] = []
    feedback: list[Defect] = []
    previous: GenerationDraft | None = None
    previous_assembly: Assembly | None = None
    previous_id: str | None = None
    permitted_scope: set[str] = set()
    review_findings: list[dict] = []
    calls = 0
    trace_calls: list[dict] = []
    trace_started = monotonic()
    deadline = trace_started + settings.reading_module_deadline_seconds
    http_limit = settings.reading_max_http_attempts or settings.reading_max_calls_per_module
    requests = 0
    if isinstance(content, ConfiguredContent):
        content.db = db
        content.deadline = deadline

    def room(count):
        return (
            calls + count <= settings.reading_max_calls_per_module
            and requests + count <= http_limit
            and monotonic() < deadline
        )

    carry_delay = 0.0
    phased = ctx.skill_version == "2.3.0"
    initial_review = None
    extras = (
        scoped.supplement(scoped.PublicExamples(db), ctx, slots)
        if phased and settings.reading_similarity_enabled
        else []
    )
    for attempt in range(2 if phased else settings.reading_generation_attempts):
        if phased and attempt and not permitted_scope:
            break
        if not room(2):
            break
        footprint("reading.bank.begin_candidate")
        scope = permitted_scope
        op: Operation = "refine" if scope else "generate"
        module_id = str(uuid4())
        llm_log.bind(module_id=module_id, candidate=attempt + 1, operation=op, call_id=None)
        llm_log.event("candidate")
        provenance = {
            "trace_id": trace_id,
            "retry_count": attempt,
            "fixture": fixture,
            "routing_policy": snapshot.obj["routing_policy"],
            "scoring_policy": snapshot.obj["scoring_policy"],
            "competency_groups": ctx.blueprint.module_competency_groups,
            "calls": [],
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
            full_size = len(json.dumps(data)) if phased else 0
            if phased and operation == "refine":
                data = scoped.packet(data)
            if extras:
                data = {**data, "public_examples": extras}
            delay = 0.0
            for retry in range(TRANSIENT_RETRIES + 1):
                if retry:
                    with llm_log.phase("retry_wait", seconds=delay):
                        sleep(min(delay, max(0, deadline - monotonic())))
                    footprint("reading.bank.transient_retry")
                calls += 1
                requests += 1
                call = {
                    **_trace(context),
                    "request_attempted": False,
                    "retry_count": sum(item["operation"] == operation for item in trace_calls),
                }
                if phased:
                    call.update(
                        scoped=operation == "refine" or "solve_scope" in data,
                        transport_retry=retry,
                        full_chars=full_size,
                        packet_chars=len(json.dumps(data)),
                        solve_count=len(data.get("solve_scope", projection["questions"]))
                        if operation == "review"
                        else 0,
                        sources=[r["source"] for r in extras],
                        supplement_chars=len(json.dumps(extras)),
                    )
                provenance["calls"].append(call)
                trace_calls.append(call)
                llm_log.bind(attempt=call["retry_count"] + 1, call_id=None)
                llm_log.event("attempt")
                start = monotonic()
                try:
                    if monotonic() >= deadline:
                        if isinstance(content, ConfiguredContent):
                            content.metadata = {}
                        raise ProviderError("module_deadline")
                    raw, model, usage = content.complete(
                        schema,
                        operation,
                        {**_config(context), **data},
                        context.compile(families={f for row in allocations for f in row.families}),
                    )
                    call.update(model=model, usage=usage, outcome="returned")
                    if phased and operation == "refine":
                        raw = _merge_patch(raw, previous.model_dump(), scope)
                    try:
                        output = schema.model_validate(_repair_draft(raw, data.get("public")))
                    except ValidationError as exc:
                        errors = schema_defects(schema, exc, "draft_schema")
                        call["schema_errors"] = [
                            {"path": item.path, "type": item.observed} for item in errors
                        ]
                        call.update(
                            outcome="schema_validation", validation_failure="schema_validation"
                        )
                        footprint("reading.bank.draft_schema_rejected")
                        raise DraftFailure(*errors) from None
                    # PostgreSQL JSONB cannot store NUL, including escaped JSON NULs.
                    if re.search(r"\\u00(?:0[0-8bef]|1[0-9a-f])", output.model_dump_json()):
                        raise DraftFailure(Defect("draft_schema", "invalid_control_character"))
                    provenance["stages"][f"{operation}_draft"] = "passed"
                    llm_log.event("validated", payload=output.model_dump())
                    return output
                except ProviderError as exc:
                    call.update(exc.metadata, outcome=exc.code)
                    stage = "provider_transport"
                    if exc.code == "invalid_json":
                        stage = "json_decoding"
                    elif isinstance(content, ConfiguredContent) and content.metadata.get(
                        "response_json_decoded"
                    ):
                        stage = "draft_schema"
                    # Ambiguous transport failures may have generated billable content.
                    if exc.code in {
                        "circuit_open",
                        "promotion_quota_exhausted",
                        "quota_exhausted",
                    } or (exc.code == "rate_limit" and exc.metadata.get("http_status", 429) == 429):
                        calls -= 1
                    retry_base = 15.0
                    if phased and isinstance(content, ConfiguredContent):
                        retry_base = settings.reading_custom_retry_base_seconds
                    retryable = (
                        exc.code in TRANSIENT_ERRORS
                        or exc.code == "circuit_open"
                        # A valid JSON route can still occasionally emit malformed text.
                        # Retry that once before discarding a whole candidate chain.
                        or (phased and exc.code == "invalid_json" and retry == 0)
                    )
                    if (
                        retryable
                        and retry < TRANSIENT_RETRIES
                        and room(1 if operation == "review" else 2)
                    ):
                        switch = (
                            isinstance(content, ConfiguredContent)
                            and content.settings.reading_kilo_fallback
                            and call.get("provider", content.metadata.get("provider"))
                            == "openrouter"
                            and (
                                retry >= 1
                                or exc.code == "circuit_open"
                                or reliability.retry_after(exc.metadata.get("retry_after"))
                                >= deadline - monotonic()
                            )
                        )
                        if switch:
                            content.settings = kilo_settings(content.settings)
                            call["fallback"] = "kilo"
                        delay = 0 if switch else _retry_delay(exc, retry, retry_base)
                        continue
                    if exc.code in TRANSIENT_ERRORS:
                        carry_delay = _retry_delay(exc, TRANSIENT_RETRIES, retry_base)
                    raise DraftFailure(Defect(stage, exc.code)) from None
                finally:
                    if isinstance(content, ConfiguredContent):
                        call.update(content.metadata)
                    if call.get("provider") == "fixture":
                        provenance["fixture"] = True
                    call["latency_ms"] = round((monotonic() - start) * 1000)
                    llm_log.event(
                        "attempt_end",
                        duration_ms=call["latency_ms"],
                        outcome=call.get("outcome"),
                        failed=call.get("outcome") != "returned",
                        fallback=call.get("fallback"),
                        retry_after=call.get("retry_after"),
                    )
                    if not db.closed:
                        db.execute(
                            "UPDATE reading_modules SET provenance=%s WHERE id=%s",
                            (Jsonb(provenance), module_id),
                        )

        def record_failure(exc, *, terminal=True):
            items = [defect.record() for defect in exc.defects]
            call = trace_calls[-1]
            call["defects"] = items
            call["failure_stage"] = exc.defects[0].stage
            call["validation_failure"] = str(exc)
            llm_log.event(
                "rejection",
                failed=True,
                stage=call["failure_stage"],
                reason=str(exc),
                payload=items,
            )
            if terminal:
                provenance["stages"][exc.defects[0].stage] = "failed"

        def finalize(outcome):
            provenance.update(
                outcome=outcome,
                content_operations=calls,
                request_budget_used=requests,
                trace_usage=summarize(trace_calls),
                trace_time_to_complete_ms=round((monotonic() - trace_started) * 1000),
            )

        draft = None
        result = None
        reviewer_response_failed = False
        findings: list[dict] = []
        try:
            details: dict[str, Any] = {
                "_candidate_id": module_id,
                "slots": slots,
                "previous_content": list(previous_content),
            }
            if feedback:
                details["defects"] = [defect.record() for defect in feedback]
                if phased:
                    for defect in details["defects"]:
                        if defect["code"] == "passage_length":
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
                details.update(
                    previous_draft=previous.model_dump(),
                    repair_scope=sorted(scope),
                    blind_findings=review_findings,
                )
            schema: type = RefinementDraft if op == "refine" else GenerationDraft
            if v3:
                schema = timed.Refinement if op == "refine" else timed.Generation
            if phased:
                schema = scoped.Refinement230 if op == "refine" else scoped.Generation230
            draft = ask(schema, op, details)
            if op == "refine":
                assert previous is not None
                enforce_preservation(previous, draft, scope)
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
            candidate = result.candidate
            if phased:
                trace_calls[-1]["passage_words"] = candidate.public.passages[0].word_count
            db.execute(
                "UPDATE reading_modules SET status='validating',candidate=%s WHERE id=%s",
                (Jsonb(candidate.model_dump()), module_id),
            )
            try:
                if op != "refine" or original is not None:
                    _check_refinement(original.candidate if original else None, candidate)
                elif candidate.generation.replaces_candidate_id != previous_id:
                    raise ReadingError("refinement_lineage")
                validate_candidate(candidate, ctx, allocations)
            except ReadingError as exc:
                raise _validation_defect(exc, "educational_validation", result) from None
            provenance["stages"]["educational_validation"] = "passed"
            if op == "refine":
                provenance["stages"]["refinement"] = "validated"
            if phased and counterpart:
                from .compatibility import compatible_pair

                pairing = {
                    "public_module": candidate.public.model_dump(),
                    "frozen_keys": [key.model_dump() for key in candidate.private_answers],
                    "semantic_clusters": (),
                }
                if not compatible_pair(pairing, counterpart):
                    raise DraftFailure(Defect("compatibility", "incompatible_pair", "module"))
            projection = result.public_projection()
            review_data: dict[str, Any] = {"public": projection}
            if phased and initial_review is not None:
                review_data["solve_scope"] = sorted(scope.intersection(result.questions))
            for review_attempt in range(2):
                try:
                    review_draft = ask(
                        scoped.Review230 if phased else timed.Review if v3 else ReviewDraft,
                        "review",
                        review_data,
                    )
                    if phased:
                        if initial_review is not None:
                            review_draft = scoped.combine_review(
                                review_draft, initial_review, set(review_data["solve_scope"])
                            )
                        else:
                            initial_review = review_draft
                        if not review_draft.difficulty_fit and not review_draft.findings:
                            raise DraftFailure(Defect("review", "review_difficulty", "module"))
                    try:
                        review = assemble_review(review_draft, result)
                    except ValidationError as exc:
                        raise DraftFailure(
                            *schema_defects(Review, exc, "canonical_schema")
                        ) from None
                except DraftFailure as exc:
                    if (
                        not phased
                        and review_attempt == 0
                        and room(1)
                        and str(exc) not in PERMANENT_ERRORS | TRANSIENT_ERRORS
                        and str(exc) not in {"circuit_open", "module_deadline"}
                    ):
                        # Keep retry evidence on the call, not the final candidate verdict.
                        record_failure(exc, terminal=False)
                        if v3:
                            review_data = {
                                "public": projection,
                                "defects": [defect.record() for defect in exc.defects],
                            }
                        continue
                    reviewer_response_failed = True
                    raise
                break
            db.execute(
                "UPDATE reading_modules SET blind_review=%s WHERE id=%s",
                (
                    Jsonb(
                        review.model_dump()
                        | ({"difficulty_fit": review_draft.difficulty_fit} if phased else {})
                    ),
                    module_id,
                ),
            )
            provenance["stages"]["review_assembly"] = "passed"
            try:
                validate_review(candidate, review)
            except ReadingError as exc:
                findings = [
                    {
                        "dimension": item.dimension,
                        "affected": item.affected,
                        "reason": item.reason[:300],
                    }
                    for item in review_draft.findings[:8]
                ]
                raise _review_defects(review, result, exc) from None
            provenance["stages"]["review"] = "passed"
            finalize("accepted")
            with llm_log.phase("bank_acceptance"):
                _approve(db, result, sample, semantic, provenance, snapshot, module_id)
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
            finalize("rejected")
            provenance.update(
                rejection_reasons=reasons.copy(),
                defects=[defect.record() for defect in error.defects],
            )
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
                or str(exc) in {"module_deadline", "circuit_open"}
            ):
                break
            if str(exc) == "incompatible_task":
                # The assignment, not the wording, needs to change. Start a new lineage.
                allocations = select_allocations(ctx.blueprint, randomize=True)
                slots = slot_table(ctx, allocations)
                previous, previous_assembly, previous_id = None, None, None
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
                permitted_scope = repair_scope(list(error.defects), slots)
                if phased:
                    scoped.expand(permitted_scope, slots)
                review_findings = findings
            else:
                previous, previous_assembly, previous_id, review_findings = None, None, None, []
                permitted_scope = set()
            feedback = list(error.defects)
    footprint("reading.bank.generation_exhausted")
    return GenerationResult(trace_id, None, tuple(reasons or ["call_budget"]))
