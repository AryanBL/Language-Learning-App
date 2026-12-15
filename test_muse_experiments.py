"""One-call Muse Ember experiments for reading diagnostics.

Run from the repository root in an environment that can import the backend:
    python test_muse_experiments.py --test T1
    python test_muse_experiments.py --test T3.3 --language fr --blueprint B2 --seed 46 --inspect-allocation

Each inference invocation sends one request. T3.1 through T3.3 record backend validation.
"""

import argparse
import asyncio
import base64
import copy
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from functools import lru_cache
from itertools import combinations_with_replacement, product
from pathlib import Path
from random import Random
from time import monotonic
from uuid import NAMESPACE_URL, uuid5

ROOT = Path(__file__).resolve().parent
if ROOT.name == "backend" and (ROOT.parent / "backend" / "app").is_dir():
    ROOT = ROOT.parent
BACKEND = ROOT / "backend"
sys.path.insert(0, str(BACKEND))

MODEL = "meta/muse-ember-1.1:free"
ENDPOINT = "https://openrouter.ai/api/v1/chat/completions"
LANGUAGE = "en"
BLUEPRINT = "screening"
CONFIGURABLE_TESTS = {"T3.2", "T3.3"}
REFERENCE_TESTS = {"T3.1", *CONFIGURABLE_TESTS}
COMPACT_TESTS = {"T3", *REFERENCE_TESTS}
SIMPLIFIED_TESTS = {"T2", *COMPACT_TESTS}
MC_REFS = ("a", "b", "c", "d")
HEADING_REFS = [f"h{i}" for i in range(1, 9)]
GROUP_REFS = [f"g{i}" for i in range(1, 5)]
PARAGRAPH_REFS = [f"p{i}" for i in range(1, 33)]
COMPATIBILITY = {
    "R01": {"MULTIPLE_CHOICE", "MATCHING_HEADINGS"},
    "R02": {"MULTIPLE_CHOICE", "TRUE_FALSE_NOT_GIVEN", "SENTENCE_COMPLETION", "SHORT_ANSWER"},
    "R03": {"MULTIPLE_CHOICE", "SENTENCE_COMPLETION", "SHORT_ANSWER"},
    "R04": {"MULTIPLE_CHOICE", "TRUE_FALSE_NOT_GIVEN"},
    "R05": {"MULTIPLE_CHOICE", "MATCHING_HEADINGS"},
    "R06": {"REFERENCE_IDENTIFICATION"},
    "R07": {"MULTIPLE_CHOICE", "TRUE_FALSE_NOT_GIVEN"},
    "R08": {"MULTIPLE_CHOICE", "TRUE_FALSE_NOT_GIVEN"},
    "R09": {"MULTIPLE_CHOICE", "TRUE_FALSE_NOT_GIVEN"},
}
T33_COMPATIBILITY = {**COMPATIBILITY, "R03": {"MULTIPLE_CHOICE", "SHORT_ANSWER"}}
T33_COMPETENCY_RULES = {
    "R01": "Ask for the main idea or communicative purpose of the whole passage or target section. "
           "Use alternatives that distinguish plausible overall readings from isolated facts.",
    "R02": "Ask learners to locate information the passage explicitly states. Keep conditions, "
           "quantities and time scope faithful to the source.",
    "R03": "Ask what an identified word or expression means in its specific context. For multiple "
           "choice, use plausible meanings and evidence that disambiguates the intended sense. "
           "Use short answer only for a definition or synonym explicitly identifiable and extractable "
           "from context. Names, objects, times and other factual lookups belong to R02.",
    "R04": "Ask for an implication that follows from the text and requires a reasoning step beyond "
           "recognizing a paraphrase. Support the step in the justification. Keep the source's "
           "modality and conditions, including distinctions among hopes, possibilities and certainties.",
    "R05": "Ask what a paragraph does, how the discourse progresses or how two sections relate. "
           "For matching headings, distinguish the target paragraph's role in the passage.",
    "R06": "Select an expression with one clear antecedent. Verify every paragraph and sentence "
           "location mentioned in the prompt against the finished passage. Use enough exact context "
           "to locate a repeated expression uniquely. Make the keyed option equal the referent excerpt.",
}
REFERENCE_INSTRUCTIONS = (
    "\n\nUse lowercase symbolic references starting with a lowercase ASCII letter, "
    "followed only by lowercase ASCII letters, digits or hyphens, at most 32 characters. "
    "Reuse each reference exactly when pointing to its paragraph, option or heading group. "
    "For multiple choice, assign a, b, c and d exactly once each and select one of "
    "those references as the answer. Keep TRUE, FALSE and NOT_GIVEN uppercase."
)
FAMILY_DEFS = {
    "MULTIPLE_CHOICE": "DraftMultipleChoice",
    "TRUE_FALSE_NOT_GIVEN": "DraftTFNG",
    "MATCHING_HEADINGS": "DraftMatching",
    "SENTENCE_COMPLETION": "DraftExtractive",
    "SHORT_ANSWER": "DraftExtractive",
    "REFERENCE_IDENTIFICATION": "DraftReference",
}
OBJECT_FORMAT_INSTRUCTIONS = (
    "\n\nReturn passages and questions as JSON objects keyed by their exact "
    "allocated slot names. Include every allocated property. Do not "
    "repeat passage or question slot identifiers or question family "
    "identifiers inside their values. Keep rationale, answers, evidence, "
    "justifications, and ignore_case decisions. The blueprint disables "
    "surrounding punctuation normalization, so omit that field; Python "
    "supplies fixed response display labels. Do not return arrays for "
    "passages or questions."
)


def _narrowed_question_schema(full_schema, slots):
    defs = full_schema["$defs"]
    prefix = []
    for row in slots:
        for question in row["questions"]:
            definition = copy.deepcopy(defs[FAMILY_DEFS[question["family"]]])
            definition["properties"]["slot"] = {"type": "string", "enum": [question["slot"]]}
            definition["properties"]["family"] = {
                "type": "string", "enum": [question["family"]]
            }
            prefix.append(definition)
    full_schema["properties"]["questions"] = {
        "type": "array", "prefixItems": prefix, "minItems": len(prefix),
        "maxItems": len(prefix),
    }
    full_schema["$defs"]["DraftPassage"]["properties"]["slot"] = {
        "type": "string", "enum": [row["slot"] for row in slots]
    }


def _t1_object_schema(full_schema, slots):
    """Require every allocated passage and question as a named object property."""
    definitions = full_schema["$defs"]
    passages = {}
    questions = {}
    for row in slots:
        passage = copy.deepcopy(definitions["DraftPassage"])
        passage["properties"]["slot"] = {"type": "string", "enum": [row["slot"]]}
        passages[row["slot"]] = passage
        for item in row["questions"]:
            question = copy.deepcopy(definitions[FAMILY_DEFS[item["family"]]])
            question["properties"]["slot"] = {"type": "string", "enum": [item["slot"]]}
            question["properties"]["family"] = {
                "type": "string", "enum": [item["family"]]
            }
            questions[item["slot"]] = question
    full_schema["properties"]["passages"] = {
        "type": "object", "properties": passages,
        "required": list(passages), "additionalProperties": False,
    }
    full_schema["properties"]["questions"] = {
        "type": "object", "properties": questions,
        "required": list(questions), "additionalProperties": False,
    }


def _t2_object_schema(full_schema, slots, blueprint):
    """Keep T1's required objects and omit values fixed by Python."""
    _t1_object_schema(full_schema, slots)
    for passage in full_schema["properties"]["passages"]["properties"].values():
        passage["properties"].pop("slot")
        passage["required"].remove("slot")
    for question in full_schema["properties"]["questions"]["properties"].values():
        for field in ("slot", "family"):
            question["properties"].pop(field)
            question["required"].remove(field)
    if not blueprint.allow_surrounding_punctuation_normalization:
        normalization = full_schema["$defs"]["Normalization"]
        normalization["properties"].pop("surrounding_punctuation")
        normalization["required"].remove("surrounding_punctuation")


def _mc_reference_fields(schema, slots):
    for row in slots:
        for item in row["questions"]:
            if item["family"] == "MULTIPLE_CHOICE":
                yield schema["properties"]["questions"]["properties"][item["slot"]]["properties"]


def _constrain_mc_refs(schema, slots):
    for fields in _mc_reference_fields(schema, slots):
        option = copy.deepcopy(schema["$defs"]["DraftOption"])
        option["properties"]["ref"]["enum"] = list(MC_REFS)
        fields["options"]["items"] = option
        fields["answer"]["enum"] = list(MC_REFS)


def _inspect_mc_refs(body, slots):
    schema = body["response_format"]["json_schema"]["schema"]
    for fields in _mc_reference_fields(schema, slots):
        if (fields["answer"].get("enum") != list(MC_REFS)
                or fields["options"]["items"]["properties"]["ref"].get("enum") != list(MC_REFS)):
            raise ValueError("Multiple-choice reference enums missing from final schema.")


def _t33_reference_fields(schema, slots, *, populate=False):
    """Return each symbolic field and its bounded vocabulary, before or after adaptation."""
    definitions = schema["$defs"]
    option = definitions["DraftOption"]
    group = definitions["DraftHeadingGroup"]["properties"]
    if populate:
        group["headings"]["items"] = copy.deepcopy(option)
    yield group["ref"], GROUP_REFS
    yield group["headings"]["items"]["properties"]["ref"], HEADING_REFS
    yield definitions["DraftParagraph"]["properties"]["ref"], PARAGRAPH_REFS
    yield definitions["Excerpt"]["properties"]["paragraph"], PARAGRAPH_REFS
    yield definitions["AbsenceEvidence"]["properties"]["searched"]["items"], PARAGRAPH_REFS
    questions = schema["properties"]["questions"]["properties"]
    for row in slots:
        for item in row["questions"]:
            fields = questions[item["slot"]]["properties"]
            if item["family"] == "REFERENCE_IDENTIFICATION":
                if populate:
                    fields["options"]["items"] = copy.deepcopy(option)
                yield fields["options"]["items"]["properties"]["ref"], list(MC_REFS)
                yield fields["answer"], list(MC_REFS)
            elif item["family"] == "MATCHING_HEADINGS":
                yield fields["group"], GROUP_REFS
                yield fields["paragraph"], PARAGRAPH_REFS
                yield fields["answer"], HEADING_REFS


def _constrain_t33_refs(schema, slots):
    for field, labels in _t33_reference_fields(schema, slots, populate=True):
        field["enum"] = labels


def _inspect_t33_refs(body, slots):
    schema = body["response_format"]["json_schema"]["schema"]
    for field, labels in _t33_reference_fields(schema, slots):
        if field.get("enum") != labels:
            raise ValueError(f"T3.3 lost symbolic references {labels} in the transmitted schema.")


def _joint_allocations(blueprint, seed):
    from app.assessment.reading.skill import Allocation, covers, family_counts, family_mix

    rng = Random(seed)
    specs = blueprint.specs
    mixes = []
    for spec in specs:
        choices = [
            families for families in combinations_with_replacement(spec.family_max_units_per_passage, 4)
            if family_counts(families, spec)
        ]
        rng.shuffle(choices)
        mixes.append(choices)
    text_pairs = [
        (a, b) for a, b in product(*(product(spec.genre_purposes, spec.allowed_topics) for spec in specs))
        if a[0] != b[0] and a[1] != b[1]
    ]
    if not text_pairs:
        raise ValueError("No independent genre and topic allocation exists.")
    for first, second in product(*mixes):
        if not family_mix(first + second, blueprint):
            continue
        assignments = []
        for spec, families in zip(specs, (first, second), strict=True):
            domains = [
                [c for c in spec.allowed_competencies if family in COMPATIBILITY[c]]
                for family in families
            ]
            choices = [
                values for values in product(*domains) if covers(values, blueprint.groups(spec.band))
            ]
            rng.shuffle(choices)
            assignments.append(choices)
        for left, right in product(*assignments):
            if not covers(left + right, blueprint.module_competency_groups):
                continue
            result = []
            for families, competencies, (genre, topic) in zip(
                (first, second), (left, right), rng.choice(text_pairs), strict=True
            ):
                pairs = list(zip(families, competencies, strict=True))
                rng.shuffle(pairs)
                result.append(Allocation(genre=genre, topic=topic,
                                         families=[f for f, _ in pairs],
                                         competencies=[c for _, c in pairs]))
            return result
    raise ValueError("No compatible family and competency allocation exists.")


@lru_cache(maxsize=14)
def _t33_best_assignments(blueprint_json):
    from app.assessment.reading.skill import Blueprint, covers, family_counts, family_mix

    blueprint = Blueprint.model_validate_json(blueprint_json)
    mixes = []
    for spec in blueprint.specs:
        profiles = defaultdict(list)
        for families in combinations_with_replacement(spec.family_max_units_per_passage, 4):
            if not family_counts(families, spec):
                continue
            domains = [
                [c for c in spec.allowed_competencies if family in T33_COMPATIBILITY[c]]
                for family in families
            ]
            # Canonicalize competency permutations among slots of the same family.
            pairs = dict.fromkeys(tuple(sorted(zip(families, values))) for values in product(*domains))
            for assignment in pairs:
                competencies = frozenset(c for _, c in assignment)
                if covers(competencies, blueprint.groups(spec.band)):
                    vocab_extracts = assignment.count(("SHORT_ANSWER", "R03"))
                    synthesis_choices = assignment.count(("MULTIPLE_CHOICE", "R09"))
                    organization_headings = assignment.count(("MATCHING_HEADINGS", "R05"))
                    profiles[families].append((assignment, competencies, vocab_extracts,
                                               synthesis_choices, organization_headings))
        mixes.append(profiles)

    best_score = ()
    best = []
    for first, second in product(*mixes):
        if not family_mix(first + second, blueprint):
            continue
        for left_profile, right_profile in product(mixes[0][first], mixes[1][second]):
            left, left_competencies, left_vocab, left_synthesis, left_headings = left_profile
            right, right_competencies, right_vocab, right_synthesis, right_headings = right_profile
            combined = left_competencies | right_competencies
            if not covers(combined, blueprint.module_competency_groups):
                continue
            score = (
                len(combined),
                -(left_vocab + right_vocab),
                left_synthesis + right_synthesis,
                len(left_competencies) + len(right_competencies),
                left_headings + right_headings,
            )
            if score > best_score:
                best_score, best = score, []
            if score == best_score:
                best.append((left, right))
    if not best:
        raise ValueError("No compatible T3.3 family and competency allocation exists.")
    return tuple(best)


def _t33_allocations(blueprint, seed):
    from app.assessment.reading.skill import Allocation

    rng = Random(seed)
    assignments = rng.choice(_t33_best_assignments(blueprint.model_dump_json()))
    text_pairs = [
        (a, b) for a, b in product(*(product(spec.genre_purposes, spec.allowed_topics)
                                     for spec in blueprint.specs))
        if a[0] != b[0] and a[1] != b[1]
    ]
    if not text_pairs:
        raise ValueError("No independent genre and topic allocation exists.")
    result = []
    for assignment, (genre, topic) in zip(assignments, rng.choice(text_pairs), strict=True):
        pairs = list(assignment)
        rng.shuffle(pairs)
        families, competencies = zip(*pairs, strict=True)
        result.append(Allocation(genre=genre, topic=topic, families=list(families),
                                 competencies=list(competencies)))
    return result


def _backend_validation(draft, ctx, slots, allocations, run_id, *, t33=False):
    from pydantic import ValidationError

    from app.assessment.reading.assembly import assemble
    from app.assessment.reading.defects import DraftFailure
    from app.assessment.reading.draft_contracts import GenerationDraft
    from app.assessment.reading.text import ReadingError
    from app.assessment.reading.validation import validate_candidate

    result = dict.fromkeys(("pydantic", "assembly", "candidate"), "not_run")
    if t33:
        result["reference_resolution"] = "not_run"
    for stage in ("pydantic", "assembly", "candidate"):
        try:
            if stage == "pydantic":
                model = GenerationDraft.model_validate(draft)
            elif stage == "assembly":
                assembled = assemble(model, ctx, slots, str(uuid5(NAMESPACE_URL, run_id)))
                candidate = assembled.candidate
            else:
                validate_candidate(candidate, ctx, allocations)
        except (ValidationError, ReadingError) as exc:
            result[stage] = "fail"
            if isinstance(exc, ValidationError):
                result["errors"] = exc.errors(include_url=False, include_context=False, include_input=False)
                if t33 and stage == "assembly":
                    result["reference_resolution"] = "pass"
            elif isinstance(exc, DraftFailure):
                result["errors"] = [defect.record() for defect in exc.defects]
                if t33 and stage == "assembly":
                    result["reference_resolution"] = "fail"
            else:
                result["errors"] = [{"code": str(exc), "entity": exc.entity}]
                if t33 and stage == "candidate":
                    result["errors"][0]["slot"] = assembled.entity(exc.entity)
            return result
        result[stage] = "pass"
        if t33 and stage == "assembly":
            result["reference_resolution"] = "pass"
    return result


def _t33_completion_errors(draft):
    """Check each completion variant for duplicated words across either gap boundary."""
    errors = []
    for question in draft["questions"]:
        if question["family"] != "SENTENCE_COMPLETION":
            continue
        parts = re.split(r"_{2,}|\[blank\]", question["prompt"], flags=re.I)
        if len(parts) != 2:
            continue  # The canonical validator owns gap structure.
        left, right = parts
        for index, value in enumerate(question["answer"]):
            starts = re.match(r"\s*(\w+)\b", value)
            ends = re.search(r"\b(\w+)\s*$", value)
            previous = re.search(r"\b(\w+)\s+$", left)
            following = re.match(r"\s+(\w+)\b", right)
            if any(a and b and a[1].casefold() == b[1].casefold()
                   for a, b in ((previous, starts), (ends, following))):
                errors.append({"code": "duplicated_gap_boundary", "slot": question["slot"],
                               "path": ["answer", index]})
    return errors


def _reconstruct_t2_draft(output, slots, blueprint):
    """Restore only allocation and blueprint constants, preserving model decisions."""
    passages = output["passages"]
    questions = output["questions"]
    passage_names = [row["slot"] for row in slots]
    question_rows = [item for row in slots for item in row["questions"]]
    question_names = [item["slot"] for item in question_rows]
    if set(passages) != set(passage_names) or set(questions) != set(question_names):
        raise ValueError("T2 output does not contain exactly the allocated slots.")
    draft = copy.deepcopy(output)
    draft["passages"] = [dict(draft["passages"][name], slot=name) for name in passage_names]
    draft["questions"] = []
    for item in question_rows:
        question = dict(questions[item["slot"]], slot=item["slot"], family=item["family"])
        if (item["family"] in {"SENTENCE_COMPLETION", "SHORT_ANSWER"}
                and not blueprint.allow_surrounding_punctuation_normalization):
            question["normalization"] = {
                **question["normalization"], "surrounding_punctuation": ""
            }
        draft["questions"].append(question)
    return draft


def _inspect_t1_request(body, slots):
    """Check the exact schema in the final HTTP body before sending it."""
    format_spec = body["response_format"]["json_schema"]
    schema = format_spec["schema"]
    if format_spec.get("strict") is not True:
        raise ValueError("T1 lost strict JSON Schema mode.")
    expected = {
        "passages": [row["slot"] for row in slots],
        "questions": [item["slot"] for row in slots for item in row["questions"]],
    }
    for kind, names in expected.items():
        section = schema["properties"][kind]
        if (section.get("type") != "object" or section.get("additionalProperties") is not False
                or list(section.get("properties", {})) != names
                or section.get("required") != names):
            raise ValueError(f"T1 lost required {kind} slots in the transmitted schema.")
        for name, definition in section["properties"].items():
            if definition["properties"]["slot"].get("enum") != [name]:
                raise ValueError(f"T1 lost the slot binding for {name}.")
    for row in slots:
        for item in row["questions"]:
            definition = schema["properties"]["questions"]["properties"][item["slot"]]
            if definition["properties"]["family"].get("enum") != [item["family"]]:
                raise ValueError(f"T1 lost the family binding for {item['slot']}.")
    if '"oneOf"' in json.dumps(schema):
        raise ValueError("T1 contains oneOf after strict schema conversion.")


def _inspect_t2_request(body, slots, blueprint):
    """Inspect the final transmitted schema, including the strict adapter output."""
    schema = body["response_format"]["json_schema"]["schema"]
    if body["response_format"]["json_schema"].get("strict") is not True:
        raise ValueError("T2 lost strict JSON Schema mode.")
    expected = {
        "passages": [row["slot"] for row in slots],
        "questions": [item["slot"] for row in slots for item in row["questions"]],
    }
    for kind, names in expected.items():
        section = schema["properties"][kind]
        if (section.get("type") != "object" or section.get("additionalProperties") is not False
                or list(section.get("properties", {})) != names or section.get("required") != names):
            raise ValueError(f"T2 lost required {kind} slots.")
        for definition in section["properties"].values():
            for field in (("slot",) if kind == "passages" else ("slot", "family")):
                if field in definition["properties"] or field in definition["required"]:
                    raise ValueError(f"T2 still requests the deterministic {field} field.")
    if "rationale" not in schema["required"]:
        raise ValueError("T2 lost rationale.")
    if not blueprint.allow_surrounding_punctuation_normalization:
        normalization = schema["$defs"]["Normalization"]
        if ("surrounding_punctuation" in normalization["properties"]
                or "surrounding_punctuation" in normalization["required"]):
            raise ValueError("T2 still requests fixed punctuation normalization.")


def _strip_deterministic_fields(schema):
    """T2 removes slots/family labels/rationale already defined by the request."""
    schema["properties"].pop("rationale", None)
    schema["required"] = [name for name in schema["required"] if name != "rationale"]
    passage = schema["$defs"]["DraftPassage"]
    passage["properties"].pop("slot", None)
    passage["required"] = [name for name in passage["required"] if name != "slot"]
    question_array = schema["properties"]["questions"]
    for question in question_array.get("prefixItems", []):
        for key in ("slot", "family"):
            question["properties"].pop(key, None)
            question["required"] = [name for name in question["required"] if name != key]


def _short_skill(slots):
    lines = [
        "Create the requested English screening reading content. Return only the JSON object.",
        "Write two independent passages at the blueprint's specified band and word range.",
        "Use only the supplied slot allocations; keep every answer explicitly supported by its passage.",
        "For each question, follow its allocated family and competency. Use concise, unambiguous wording.",
        "Use exact paragraph references and evidence excerpts copied verbatim from the passage.",
        "Avoid outside knowledge, trick questions, stereotypes, and unsupported inferences.",
        "Passages and question slots:",
        json.dumps(slots, ensure_ascii=False, separators=(",", ":")),
    ]
    return "\n".join(lines)


def _t3_skill(ctx, slots):
    """Select generation guidance from the loaded skill for this allocation."""
    from app.assessment.reading.skill import parse

    fragments = {fragment.role: fragment.content for fragment in ctx.instruction_fragments}
    families = {item["family"] for row in slots for item in row["questions"]}
    competencies = {item["competency"] for row in slots for item in row["questions"]}
    skill_paragraphs = fragments["skill"].split("\n\n")
    core = "\n\n".join(skill_paragraphs[:3])
    # The final core paragraph also describes backend delivery and scoring.
    core = core.split("The model writes natural passages", 1)[0].strip()
    operation = fragments["operation"]
    if "MATCHING_HEADINGS" not in families:
        operation = operation.replace(" Group heading questions by a shared bank within their passage.", "")
        operation = operation.replace(", or from the named heading group", "")
    if "REFERENCE_IDENTIFICATION" not in families:
        operation = operation.replace(
            " Reference items supply an exact expression and referent excerpt in named paragraphs."
            " The selected option text must equal the referent excerpt.", ""
        )
    if "R09" not in competencies:
        operation = operation.replace(" Add separate excerpts for synthesis when needed.", "")
        operation = operation.replace("coverage, independence and separated-span requirements",
                                      "coverage and independence requirements")

    source_blueprint = ctx.blueprint
    blueprint = source_blueprint.model_dump(mode="json")
    # Band blueprints can share one specification across both passages.
    blueprint["passage_specs"] = [
        {**spec.model_dump(mode="json"), "count": 1} for spec in source_blueprint.specs
    ]
    for spec, row in zip(blueprint["passage_specs"], slots, strict=True):
        assigned_families = {item["family"] for item in row["questions"]}
        assigned_competencies = {item["competency"] for item in row["questions"]}
        spec["allowed_competencies"] = [
            value for value in spec["allowed_competencies"] if value in assigned_competencies
        ]
        spec["family_max_units_per_passage"] = {
            name: count for name, count in spec["family_max_units_per_passage"].items()
            if name in assigned_families
        }
        spec["extractive_max_words"] = {
            name: count for name, count in spec["extractive_max_words"].items()
            if name in assigned_families
        }
        spec["genre_purposes"] = {row["genre"]: spec["genre_purposes"][row["genre"]]}
        spec["allowed_topics"] = [row["topic"]]
    for requirement in blueprint["band_requirements"]:
        requirement["competency_groups"] = [
            [value for value in group if value in competencies]
            for group in requirement["competency_groups"]
        ]
    if "R09" not in competencies:
        blueprint["evidence_minimum"].pop("separated_spans_for_R09")
    taxonomy = parse(fragments["competencies"])
    taxonomy["competencies"] = [
        row for row in taxonomy["competencies"] if row["id"] in competencies
    ]

    references = {
        section.split("\n", 1)[0]: section
        for section in re.split(r"\n\n(?=# )", fragments["question_families"])
    }
    family_sections = re.split(r"\n(?=## )", references["# Question families"])
    selected_families = [
        section for section in family_sections[1:]
        if section.split("\n", 1)[0][3:] in families
    ]
    item_rules = references["# Item writing and evidence"]
    if "MATCHING_HEADINGS" not in families and "R09" not in competencies:
        item_rules = item_rules.replace(
            "For gist or heading matching, cite the portion supporting the overall interpretation. "
            "For synthesis, cite separated spans in one passage and explain their relationship. ",
            "For gist, cite the portion supporting the overall interpretation. "
        )
    fairness = references["# Fairness and accessibility"].split("\n\nThe delivery UI", 1)[0]
    cefr = references["# CEFR-informed reading design"]
    # The purpose table and provisional-standards note add no allocation rule.
    cefr = next(paragraph for paragraph in cefr.split("\n\n") if paragraph.startswith("Assess text and task jointly."))
    language = fragments["language"].replace(
        "Follow the shared [normalization rules](item-writing-rules.md#extractive-answer-normalization). ",
        "",
    )
    return "\n\n".join((
        core,
        operation,
        f"# Selected {ctx.blueprint_id} blueprint\n"
        + json.dumps(blueprint, ensure_ascii=False, separators=(",", ":")),
        "# Assigned competencies\n" + json.dumps(taxonomy, ensure_ascii=False, separators=(",", ":")),
        "# Allocated question families\n" + "\n\n".join(selected_families),
        item_rules,
        fairness,
        cefr,
        language,
    ))


def _t33_quality_instructions(slots):
    items = [item for row in slots for item in row["questions"]]
    competencies = {item["competency"] for item in items}
    families = {item["family"] for item in items}
    rules = [
        "Before returning the draft, check that each question measures its assigned competency.",
        *(f"{code}: {rule}" for code, rule in T33_COMPETENCY_RULES.items() if code in competencies),
        "Cite evidence for every material part of the keyed answer and justification. When support "
        "comes from multiple statements, cite the necessary statements with separate anchors. "
        "Copy verbatim excerpts that occur exactly once inside their named paragraph. Preserve "
        "the separate NOT_GIVEN evidence format and any synthesis span requirements.",
        "Label passage paragraphs p1, p2 and so on in order, and use those labels for evidence references.",
    ]
    if "REFERENCE_IDENTIFICATION" in families:
        rules.append("For reference identification, assign distinct option labels from a, b, c and d. "
                     "Use one of that question's labels in answer.")
    if "MATCHING_HEADINGS" in families:
        rules.append("Use distinct g1–g4 heading group labels within each passage and distinct h1–h8 "
                     "heading labels within each group. Use a group from the question's passage, "
                     "a paragraph from that passage, and an answer label from the selected group.")
    if families.intersection({"SENTENCE_COMPLETION", "SHORT_ANSWER"}):
        rules.append("Constrain each extractive prompt so the intended answer is unambiguous. "
                     "Use exact passage extracts within the allocated word limit for every accepted "
                     "variant. Store each key in its selected normalized form, with lowercase letters "
                     "when ignore_case is true. Copy the evidence with the original capitalization.")
    if "SENTENCE_COMPLETION" in families:
        rules.append("Read the entire sentence after inserting each accepted answer into the single gap. "
                     "Every result must be grammatical, meaningful and supported by the passage. "
                     "Check both gap boundaries for duplicated words, including articles and prepositions.")
    return "\n\n# T3.3 item checks\n" + "\n".join(rules)


def _arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test", required=True,
                        choices=("T1", "T2", "T3", "T3.1", "T3.2", "T3.3", "T4", "T5", "T6"))
    parser.add_argument("--seed", type=int, help="T3.2/T3.3 allocation seed (default: 0).")
    parser.add_argument("--language", help="T3.2/T3.3 language: en or fr (default: en).")
    parser.add_argument("--blueprint",
                        help="T3.2/T3.3 blueprint: screening or A1 through C2 (default: screening).")
    parser.add_argument("--inspect-allocation", action="store_true",
                        help="Print the allocation as JSON and exit before inference.")
    parser.add_argument("--model", help="Alternative OpenRouter model; required for T6 only.")
    args = parser.parse_args()
    if args.test not in CONFIGURABLE_TESTS and (
        args.seed is not None or args.language is not None or args.blueprint is not None
        or args.inspect_allocation
    ):
        parser.error("--seed, --language, --blueprint and --inspect-allocation require T3.2 or T3.3")
    if args.test == "T6":
        if not args.model:
            parser.error("T6 requires --model with an explicitly selected model ID")
    elif args.model:
        parser.error("--model is available only with --test T6")
    return args


def _select_t32(args, *, t33=False):
    from app.assessment.contracts import BANDS
    from app.assessment.reading.assembly import slot_table
    from app.assessment.reading.contracts import BLUEPRINT_VERSION
    from app.assessment.reading.skill import LANGUAGES, load_reading_skill

    language = LANGUAGE if args.language is None else args.language
    blueprint = BLUEPRINT if args.blueprint is None else args.blueprint
    seed = 0 if args.seed is None else args.seed
    if language not in LANGUAGES:
        raise ValueError(f"Unsupported language. Choose from {', '.join(LANGUAGES)}.")
    if blueprint not in (BLUEPRINT, *BANDS):
        raise ValueError(f"Unsupported blueprint. Choose from {', '.join((BLUEPRINT, *BANDS))}.")
    ctx = load_reading_skill("generate", language, blueprint, BLUEPRINT_VERSION)
    allocator = _t33_allocations if t33 else _joint_allocations
    allocations = allocator(ctx.blueprint, seed)
    record = {"seed": seed, "language": ctx.language, "blueprint": ctx.blueprint_id,
              "slots": slot_table(ctx, allocations)}
    return ctx, allocations, record


def _artifact_paths(test):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    directory = ROOT / "artifacts" / "muse-experiments" / f"{stamp}-{test}"
    directory.mkdir(parents=True, exist_ok=False)
    return directory / "request.json", directory / "response.json"


async def run(args):
    started = monotonic()
    status = None
    key = ""
    t33 = args.test == "T3.3"
    try:
        # Delay application imports until after argparse so --help works without
        # loading the network stack. The inference path still uses app settings.
        import httpx

        from app.config import get_settings
        from app.assessment.reading.assembly import slot_table
        from app.assessment.reading.bank import _config, _strict_schema
        from app.assessment.reading.contracts import BLUEPRINT_VERSION
        from app.assessment.reading.draft_contracts import GenerationDraft
        from app.assessment.reading.skill import load_reading_skill, select_allocations
        from app.assessment.text_ai.adapters import ADAPTERS
        from app.assessment.text_ai.configuration import resolve_reading
        from app.assessment.text_ai.transport import MAX_RESPONSE_BYTES

        if args.test in CONFIGURABLE_TESTS:
            ctx, allocations, allocation_record = _select_t32(args, t33=t33)
            slots = allocation_record["slots"]
        else:
            ctx = load_reading_skill("generate", LANGUAGE, BLUEPRINT, BLUEPRINT_VERSION)
            allocations = select_allocations(ctx.blueprint, randomize=False)
            slots = slot_table(ctx, allocations)
            allocation_record = {
                "seed": None, "language": ctx.language, "blueprint": ctx.blueprint_id, "slots": slots,
            }

        request_path, response_path = _artifact_paths(args.test)
        reconstructed_path = request_path.with_name("reconstructed-draft.json")
        config = resolve_reading(get_settings(), "generate")
        if config.provider != "openrouter" or config.model != MODEL:
            raise ValueError(f"Set reading generation to OpenRouter and {MODEL}.")
        if config.endpoint != ENDPOINT:
            raise ValueError("This experiment requires the official OpenRouter HTTPS endpoint.")
        if config.credential is None:
            raise ValueError("OpenRouter generation credential is missing.")
        if config.output_mode != "strict_json_schema" or config.max_completion_tokens != 12000:
            raise ValueError("Generation must use strict JSON Schema and 12000 max tokens.")
        if config.sampling.get("temperature") != 0.25 or config.reasoning_effort != "low":
            raise ValueError("Generation must use temperature 0.25 and low reasoning effort.")
        key = config.credential.get_secret_value()

        if args.test == "T5":
            slots = slots[:1]
            slots[0]["questions"] = slots[0]["questions"][:4]

        schema = copy.deepcopy(GenerationDraft.model_json_schema())
        if args.test == "T1":
            _t1_object_schema(schema, slots)
        elif args.test in SIMPLIFIED_TESTS:
            _t2_object_schema(schema, slots, ctx.blueprint)
            if args.test in REFERENCE_TESTS:
                _constrain_mc_refs(schema, slots)
            if t33:
                _constrain_t33_refs(schema, slots)
        else:
            _narrowed_question_schema(schema, slots)
        if args.test in {"T4", "T5", "T6"}:
            _strip_deterministic_fields(schema)
        if args.test == "T5":
            schema["properties"]["passages"]["minItems"] = 1
            schema["properties"]["passages"]["maxItems"] = 1
            schema["properties"]["questions"]["minItems"] = 4
            schema["properties"]["questions"]["maxItems"] = 4

        default_system = ctx.compile(families={q["family"] for row in slots for q in row["questions"]})
        system = default_system if args.test in {"T1", "T2"} else _short_skill(slots)
        if args.test in COMPACT_TESTS:
            system = _t3_skill(ctx, slots)
        if args.test == "T1":
            system += ("\n\nReturn passages and questions as JSON objects keyed by their exact "
                       "allocated slot names. Include every passage-a, passage-b, q-a-1 "
                       "through q-a-4, and q-b-1 through q-b-4 property. Each value must "
                       "contain its slot field and the allocated question family. Do not "
                       "return arrays for passages or questions.")
        if args.test in SIMPLIFIED_TESTS:
            system += OBJECT_FORMAT_INSTRUCTIONS
        if args.test in REFERENCE_TESTS:
            system += REFERENCE_INSTRUCTIONS
        if t33:
            system += _t33_quality_instructions(slots)
        payload_slots = slots
        data = {"operation": "generate", **_config(ctx), "slots": payload_slots, "previous_content": []}
        messages = [
            {"role": "system", "content": system},
            {"role": "user", "content": json.dumps(data, ensure_ascii=False, separators=(",", ":"))},
        ]

        request_config = config
        if args.test == "T4":
            from dataclasses import replace
            request_config = replace(config, reasoning_effort="medium")
        body = ADAPTERS["openrouter"].body(
            request_config, messages, GenerationDraft.__name__, schema, _strict_schema(schema)
        )
        if args.test == "T6":
            body["model"] = args.model
        body["provider"] = {
            **body["provider"], "allow_fallbacks": False,
            "max_price": {"prompt": 0, "completion": 0, "request": 0}, "only": ["meta"],
        }
        if args.test == "T1":
            _inspect_t1_request(body, slots)
        if args.test in SIMPLIFIED_TESTS:
            _inspect_t2_request(body, slots, ctx.blueprint)
        if args.test in REFERENCE_TESTS:
            _inspect_mc_refs(body, slots)
            if t33:
                _inspect_t33_refs(body, slots)
            request_path.with_name("allocation.json").write_text(
                json.dumps(allocation_record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )

        # Save the request body and non-secret headers before the single POST.
        request_record = {
            "method": "POST", "url": config.endpoint,
            "headers": {"Accept": "application/json", "Authorization": "Bearer [REDACTED]"},
            "body": body,
        }
        if args.test in COMPACT_TESTS:
            t2_system = default_system + OBJECT_FORMAT_INSTRUCTIONS
            request_record["system_prompt_lengths"] = {
                "t2_characters": len(t2_system), "t3_characters": len(system),
                "t2_utf8_bytes": len(t2_system.encode("utf-8")),
                "t3_utf8_bytes": len(system.encode("utf-8")),
            }
        request_path.write_text(json.dumps(request_record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        timeout = httpx.Timeout(config.timeout_seconds, connect=min(5, config.timeout_seconds))
        headers = {"Accept": "application/json", "Authorization": "Bearer " + key}
        remaining = config.deadline_seconds - (monotonic() - started)
        if remaining <= 0:
            raise TimeoutError("Request deadline exhausted before POST")
        raw = bytearray()
        transport_error = None
        request_started = monotonic()
        try:
            async with asyncio.timeout(remaining):
                async with httpx.AsyncClient(timeout=timeout, follow_redirects=False, trust_env=True) as client:
                    request_started = monotonic()
                    async with client.stream("POST", config.endpoint, headers=headers, json=body) as response:
                        status = response.status_code
                        async for chunk in response.aiter_bytes():
                            if len(raw) + len(chunk) > MAX_RESPONSE_BYTES:
                                raise ValueError("Response exceeded the application's 2 MiB limit.")
                            raw.extend(chunk)
                        elapsed = monotonic() - request_started
        except (httpx.HTTPError, TimeoutError, ValueError) as exc:
            elapsed = monotonic() - request_started
            transport_error = exc
        raw_response = bytes(raw)
        response_record = {
            "http_status": status,
            "raw_body": raw_response.decode("utf-8", errors="replace"),
            "raw_body_base64": base64.b64encode(raw_response).decode("ascii"),
            "elapsed_request_seconds": elapsed,
        }
        if args.test in COMPACT_TESTS:
            try:
                response_record["usage"] = json.loads(raw_response).get("usage")
            except (ValueError, AttributeError):
                response_record["usage"] = None
        response_path.write_text(json.dumps(response_record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if args.test in REFERENCE_TESTS:
            validation = {"pydantic": "not_run", "assembly": "not_run", "candidate": "not_run"}
            if t33:
                validation["reference_resolution"] = "not_run"
                validation["completion_boundaries"] = "not_run"
            if transport_error is not None:
                validation["errors"] = [{"stage": "transport", "code": type(transport_error).__name__}]
            elif not response.is_success:
                validation["errors"] = [{"stage": "http", "status": status}]
        else:
            validation = None
        if transport_error is None and args.test in SIMPLIFIED_TESTS and response.is_success:
            try:
                content = json.loads(raw_response)["choices"][0]["message"]["content"]
                reconstructed = _reconstruct_t2_draft(json.loads(content), slots, ctx.blueprint)
                reconstructed_path.write_text(
                    json.dumps(reconstructed, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8",
                )
            except (KeyError, IndexError, TypeError, ValueError) as exc:
                if validation is not None:
                    validation["errors"] = [{"stage": "reconstruction", "code": type(exc).__name__}]
            else:
                if validation is not None:
                    validation = _backend_validation(
                        reconstructed, ctx, slots, allocations, request_path.parent.name, t33=t33
                    )
                    if t33:
                        validation["completion_boundaries"] = "not_run"
                        if validation["pydantic"] == "pass":
                            errors = _t33_completion_errors(reconstructed)
                            validation["completion_boundaries"] = "fail" if errors else "pass"
                            if errors:
                                validation["errors"] = validation.get("errors", []) + errors
        if validation is not None:
            request_path.with_name("validation.json").write_text(
                json.dumps(validation, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
        if transport_error is not None:
            if status is not None:
                print(f"HTTP {status}")
            raise transport_error
        print(f"HTTP {status} {response.reason_phrase}")
        try:
            envelope = json.loads(raw_response)
            choice = (envelope.get("choices") or [None])[0]
            finish = choice.get("finish_reason") if choice else None
            print("Finish reason:", finish)
            if not response.is_success:
                print(raw_response.decode("utf-8", errors="replace").replace(key, "[REDACTED]"))
            elif choice:
                message = choice.get("message", {})
                content = message.get("content")
                if isinstance(content, str):
                    print(content)
                else:
                    print(raw_response.decode("utf-8", errors="replace").replace(key, "[REDACTED]"))
            else:
                print(raw_response.decode("utf-8", errors="replace").replace(key, "[REDACTED]"))
        except (ValueError, AttributeError, IndexError, TypeError):
            print("Finish reason: unavailable")
            print(raw_response.decode("utf-8", errors="replace").replace(key, "[REDACTED]"))
        return 0 if response.is_success else 1
    except Exception as exc:
        if status is None:
            print("HTTP: no response")
        detail = re.sub(r"(https?://)[^/\s@]+@", r"\1[REDACTED]@", str(exc))
        if key:
            detail = detail.replace(key, "[REDACTED]")
        print(f"{type(exc).__name__}: {detail or 'Request failed'}")
        return 1


if __name__ == "__main__":
    args = _arguments()
    project_python = BACKEND / ".venv" / "bin" / "python"
    if project_python.is_file() and Path(sys.executable).resolve() != project_python.resolve():
        import subprocess

        sys.exit(subprocess.call([str(project_python), str(Path(__file__).resolve()), *sys.argv[1:]]))
    if args.inspect_allocation:
        try:
            _, _, allocation_record = _select_t32(args, t33=args.test == "T3.3")
        except ValueError as exc:
            sys.exit(str(exc))
        print(json.dumps(allocation_record, ensure_ascii=False, indent=2))
    else:
        sys.exit(asyncio.run(run(args)))
