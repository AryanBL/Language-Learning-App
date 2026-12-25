"""Offline checks for the reading skill artifacts and their synthetic handoff examples."""

import hashlib
import itertools
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Literal

import pytest
import yaml

from app.assessment.contracts import check_language

BUNDLE = Path(__file__).resolve().parents[1] / "app" / "skills" / "reading-diagnostic"
BANDS = ("A1", "A2", "B1", "B2", "C1", "C2")
EXTRACTIVE = {"SENTENCE_COMPLETION", "SHORT_ANSWER"}
FAMILIES = EXTRACTIVE | {
    "MULTIPLE_CHOICE",
    "TRUE_FALSE_NOT_GIVEN",
    "MATCHING_HEADINGS",
    "REFERENCE_IDENTIFICATION",
}
OPERATIONS = {
    "generate": "generate-module.md",
    "review": "review-module.md",
    "refine": "refine-module.md",
}
LANGUAGES = {"en": "english-guidelines.md"}
EXAMPLES = {("en", "B1"): "b1-en"}


def read(path):
    return (BUNDLE / path).read_text(encoding="utf-8")


class CheckFailed(ValueError):
    """The specific contract invariant a fixture violates."""


def require(condition, code):
    if not condition:
        raise CheckFailed(code)


class UniqueKeys(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        self.flatten_mapping(node)
        keys = [self.construct_object(key, deep=deep) for key, _ in node.value]
        require(len(set(keys)) == len(keys), "conflicting_definition")
        return super().construct_mapping(node, deep=deep)


def parse(text):
    try:
        return yaml.load(text, Loader=UniqueKeys)
    except yaml.YAMLError as exc:
        raise CheckFailed("malformed_yaml") from exc


def cases(name):
    rows = parse(read(name))
    assert len({row["id"] for row in rows}) == len(rows)
    return [pytest.param(row, id=row["id"]) for row in rows]


def within(count, bounds):
    return bounds["min"] <= count <= bounds["max"]


def expand_specs(blueprint):
    return [spec for spec in blueprint["passage_specs"] for _ in range(spec["count"])]


def covered(competencies, groups):
    return all(set(group) & set(competencies) for group in groups)


def allowed_families(counts, spec):
    return set(counts) <= set(spec["family_max_units_per_passage"]) and all(
        count <= spec["family_max_units_per_passage"][family] for family, count in counts.items()
    )


def allowed_mix(counts, blueprint):
    extractive = sum(counts[family] for family in EXTRACTIVE)
    return (
        len(counts) >= blueprint["min_distinct_families"]
        and counts["MULTIPLE_CHOICE"] <= blueprint["max_multiple_choice_units"]
        and within(extractive, blueprint["extractive_units"])
        and within(sum(counts.values()) - extractive, blueprint["selected_units"])
    )


def validate_blueprint(blueprint, taxonomy, identifier):
    """Fixture sanity checks, including existence of a feasible family allocation."""
    ids = {row["id"] for row in taxonomy["competencies"]}
    require(len(ids) == len(taxonomy["competencies"]), "duplicate_competency")
    assert ids == {f"R{index:02}" for index in range(1, 10)}
    assert blueprint["id"] == identifier
    assert blueprint["competency_version"] == taxonomy["version"]
    specs = expand_specs(blueprint)
    expected_bands = ["A2", "B1"] if identifier == "screening" else [identifier] * 2
    assert [spec["band"] for spec in specs] == expected_bands
    assert blueprint["target_band"] == (None if identifier == "screening" else identifier)
    assert blueprint["intended_use"] == (
        "routing evidence only" if identifier == "screening" else "full module"
    )
    assert blueprint["passage_count"] == len(specs) == 2
    assert blueprint["scoring_unit_count"] == 8
    assert blueprint["require_independent_passages"] is True
    assert all(spec["scoring_units_per_passage"] == 4 for spec in specs)
    assert blueprint["evidence_minimum"] == {
        "anchored_spans_per_answer": 1,
        "separated_spans_for_R09": 2,
        "not_given_scope": "all_paragraphs",
    }
    word_bounds = [(60, 110), (100, 180), (180, 300), (250, 400), (320, 520), (380, 600)]
    per_passage = []
    for spec in specs:
        low, high = word_bounds[BANDS.index(spec["band"])]
        words = spec["words"]
        assert 0 < words["min"] <= words["target"] <= words["max"]
        if identifier == "screening":
            assert (
                words["target"]
                < parse(read(f"blueprints/{spec['band']}.yaml"))["passage_specs"][0]["words"][
                    "target"
                ]
            )
        else:
            assert (words["min"], words["max"]) == (low, high)
        assert spec["genre_purposes"] and spec["allowed_topics"] and spec["complexity"]
        assert 1 <= spec["extractive_units_per_passage"]["min"] <= 2
        assert set(spec["allowed_competencies"]) <= ids
        allowed = set(spec["family_max_units_per_passage"])
        assert allowed <= FAMILIES
        assert set(spec["extractive_max_words"]) == allowed & EXTRACTIVE
        assert all(limit > 0 for limit in spec["extractive_max_words"].values())
        per_passage.append(
            [
                counts
                for combination in itertools.combinations_with_replacement(sorted(allowed), 4)
                if allowed_families(counts := Counter(combination), spec)
                and within(sum(counts[f] for f in EXTRACTIVE), spec["extractive_units_per_passage"])
            ]
        )
    assert blueprint["min_distinct_families"] >= 2
    require(0 <= blueprint["max_multiple_choice_units"] < 4, "invalid_blueprint")
    require(
        any(allowed_mix(one + two, blueprint) for one, two in itertools.product(*per_passage)),
        "invalid_blueprint",
    )

    groups_by_band = {
        row["band"]: row["competency_groups"] for row in blueprint.get("band_requirements", [])
    }
    module_groups = blueprint["module_competency_groups"]
    assert set(groups_by_band) == ({"A2", "B1"} if identifier == "screening" else set())
    working_allocations = []
    for spec in specs:
        competencies = spec["allowed_competencies"]
        groups = groups_by_band.get(spec["band"], [])
        assert covered(competencies, groups)
        working_allocations.append(
            [
                allocation
                for allocation in itertools.combinations_with_replacement(competencies, 4)
                if covered(allocation, groups)
            ]
        )
    assert any(
        covered(one + two, module_groups) for one, two in itertools.product(*working_allocations)
    )


def replacement(payload, edit):
    *prefix, key = edit["path"]
    for part in prefix:
        payload = payload[part]
    if "value" in edit:
        payload[key] = edit["value"]
    else:
        del payload[key]


def at(payload, path):
    for part in path:
        payload = payload[part]
    return payload


def candidate(example):
    public = json.loads(read(f"examples/valid/{example}-public.json"))
    private = json.loads(read(f"examples/valid/{example}-private.json"))
    return {"public": public, **private}


def invalid_cases():
    return {row["id"]: row for row in parse(read("examples/invalid/cases.yaml"))}


def invalid_candidate(case):
    payload = candidate(case["example"])
    replacement(payload, case)
    return payload


def normal(text, *, ignore_case=True, punctuation=""):
    text = " ".join(unicodedata.normalize("NFC", text).replace("’", "'").split())
    if punctuation:
        text = text.strip(punctuation).strip()
    if ignore_case:
        text = text.casefold()
    return unicodedata.normalize("NFC", text)


def word_count(text):
    return sum(any(character.isalnum() for character in token) for token in text.split())


def validate_public(payload, baseline, blueprint):
    public = payload["public"]
    require(public["language"] == baseline["language"], "language_mismatch")
    require(public["blueprint_id"] == blueprint["id"], "blueprint_id")
    require(public["blueprint_version"] == blueprint["version"], "blueprint_version")
    assert public["target_band"] == blueprint["target_band"]
    assert set(public) == {
        "language",
        "target_band",
        "blueprint_id",
        "blueprint_version",
        "passages",
        "scoring_units",
        "groups",
    }
    passages, units, groups = public["passages"], public["scoring_units"], public["groups"]
    require(len(passages) == blueprint["passage_count"], "passage_count")
    require(len(units) == blueprint["scoring_unit_count"], "scoring_unit_count")

    entities = (
        passages
        + units
        + groups
        + [paragraph for passage in passages for paragraph in passage["paragraphs"]]
    )
    require(len({entity["id"] for entity in entities}) == len(entities), "duplicate_id")
    assert {unit["passage_id"] for unit in units} == {passage["id"] for passage in passages}
    assert len({passage["topic"] for passage in passages}) == len(passages)

    for ordinal, (passage, spec) in enumerate(
        zip(passages, expand_specs(blueprint), strict=True), 1
    ):
        assert set(passage) == {
            "id",
            "ordinal",
            "target_band",
            "genre",
            "topic",
            "reading_purpose",
            "title",
            "word_count",
            "paragraphs",
        }
        assert passage["ordinal"] == ordinal
        assert all(set(row) == {"id", "text"} for row in passage["paragraphs"])
        require(passage["target_band"] == spec["band"], "band_mismatch")
        assert passage["topic"] in spec["allowed_topics"]
        assert passage["reading_purpose"] == spec["genre_purposes"][passage["genre"]]
        text = " ".join(row["text"] for row in passage["paragraphs"])
        try:
            check_language(text, public["language"])
        except ValueError as exc:
            raise CheckFailed("language_mismatch") from exc
        assert word_count(text) == passage["word_count"]
        assert within(passage["word_count"], spec["words"])
        linked = [unit for unit in units if unit["passage_id"] == passage["id"]]
        require(len(linked) == spec["scoring_units_per_passage"], "scoring_unit_count")
        counts = Counter(unit["family"] for unit in linked)
        require(allowed_families(counts, spec), "invalid_family")
        assert within(sum(counts[f] for f in EXTRACTIVE), spec["extractive_units_per_passage"])
        for unit in linked:
            assert set(unit) == {
                "id",
                "passage_id",
                "target_band",
                "family",
                "competency",
                "prompt",
                "response",
            }
            require(unit["target_band"] == spec["band"], "band_mismatch")
            require(unit["competency"] in spec["allowed_competencies"], "invalid_competency")
            if unit["family"] in EXTRACTIVE:
                assert unit["response"] == {
                    "max_words": spec["extractive_max_words"][unit["family"]]
                }

    assert allowed_mix(Counter(unit["family"] for unit in units), blueprint)
    assert covered([unit["competency"] for unit in units], blueprint["module_competency_groups"])
    for requirement in blueprint.get("band_requirements", []):
        assert covered(
            [unit["competency"] for unit in units if unit["target_band"] == requirement["band"]],
            requirement["competency_groups"],
        )


def check_span(span, passage, paragraphs):
    assert set(span) == {"id", "passage_id", "paragraph_id", "start", "end", "text"}
    assert span["passage_id"] == passage["id"]
    paragraph = paragraphs[span["paragraph_id"]]
    assert 0 <= span["start"] < span["end"] <= len(paragraph)
    assert paragraph[span["start"] : span["end"]] == span["text"]


def validate_answers(payload):
    public = payload["public"]
    units = {unit["id"]: unit for unit in public["scoring_units"]}
    passages = {passage["id"]: passage for passage in public["passages"]}
    groups = {group["id"]: group for group in public["groups"]}
    keys = payload["private_answers"]
    assert len(keys) == len(units) and {key["unit_id"] for key in keys} == set(units)
    for group in groups.values():
        assert set(group) == {"id", "passage_id", "reuse_headings", "options"}
        targets = [u for u in units.values() if u["response"].get("group_id") == group["id"]]
        assert len({u["response"]["paragraph_id"] for u in targets}) == len(targets)
        assert 1 <= len(targets) < len(group["options"])

    for key in keys:
        require("evidence" in key, "missing_evidence")
        assert key["justification"]
        unit = units[key["unit_id"]]
        passage = passages[unit["passage_id"]]
        paragraphs = {row["id"]: row["text"] for row in passage["paragraphs"]}
        family, response, answer = unit["family"], unit["response"], key["answer"]
        evidence = key["evidence"]
        if family == "TRUE_FALSE_NOT_GIVEN" and answer == "NOT_GIVEN":
            assert evidence["searched_paragraph_ids"] == list(paragraphs)
            assert evidence["support_absent"] and evidence["contradiction_absent"]
        else:
            require(evidence["anchors"], "missing_evidence")
        for span in evidence["anchors"]:
            check_span(span, passage, paragraphs)

        if family in EXTRACTIVE:
            assert answer and all(word_count(value) <= response["max_words"] for value in answer)
            ignore_case = key["normalization"]["ignore_case"]
            assert answer == [normal(value, ignore_case=ignore_case) for value in answer]
            require(
                any(
                    re.search(
                        rf"(?<!\w){re.escape(value)}(?!\w)",
                        normal(span["text"], ignore_case=ignore_case),
                    )
                    for value in answer
                    for span in evidence["anchors"]
                ),
                "extract_not_in_passage",
            )
            continue

        if family == "MATCHING_HEADINGS":
            assert set(response) == {"group_id", "paragraph_id"}
            group = groups[response["group_id"]]
            assert group["passage_id"] == passage["id"] and response["paragraph_id"] in paragraphs
            options = group["options"]
        else:
            fields = (
                {"options", "expression"} if family == "REFERENCE_IDENTIFICATION" else {"options"}
            )
            assert set(response) == fields
            options = response["options"]
        assert all(set(option) == {"id", "text"} for option in options)
        ids = {option["id"] for option in options}
        assert len(ids) == len(options) == len({normal(option["text"]) for option in options})
        assert answer in ids
        if family == "MULTIPLE_CHOICE":
            assert len(ids) == 4
        if family == "TRUE_FALSE_NOT_GIVEN":
            assert ids == {"TRUE", "FALSE", "NOT_GIVEN"}
        if family == "REFERENCE_IDENTIFICATION":
            check_span(response["expression"], passage, paragraphs)
            anchors = {span["id"]: span for span in evidence["anchors"]}
            assert {answer, response["expression"]["id"]} <= set(anchors)
            assert (
                next(option["text"] for option in options if option["id"] == answer)
                == (anchors[answer]["text"])
            )


def check_candidate(payload, baseline):
    blueprint = parse(read(f"blueprints/{baseline['blueprint_id']}.yaml"))
    assert payload["skill_version"] == read("versions/1.0.0/VERSION").strip()
    assert (payload["contract_id"], payload["contract_version"]) == (
        "reading-module-candidate",
        "1.0.0",
    )
    validate_public(payload, baseline, blueprint)
    validate_answers(payload)
    return "valid"


def result_of(check, *args):
    try:
        return check(*args)
    except CheckFailed as exc:
        return str(exc)


def test_front_matter_and_references():
    assert set(BUNDLE.rglob("SKILL.md")) == {
        BUNDLE / "SKILL.md",
        BUNDLE / "versions/1.0.0/SKILL.md",
        BUNDLE / "versions/2.0.0/SKILL.md",
        BUNDLE / "versions/2.1.0/SKILL.md",
        BUNDLE / "versions/2.2.0/SKILL.md",
        BUNDLE / "versions/2.3.0/SKILL.md",
        BUNDLE / "versions/2.5.0/SKILL.md",
        BUNDLE / "versions/2.6.0/SKILL.md",
    }
    start, front_matter, body = read("SKILL.md").split("---", 2)
    assert not start and body.strip()
    front = parse(front_matter)
    assert front["name"] == BUNDLE.name and front["description"].strip()
    assert re.fullmatch(r"\d+\.\d+\.\d+", read("VERSION").strip())
    assert front["metadata"]["version"] == read("VERSION").strip()
    for document in BUNDLE.rglob("*.md"):
        for link in re.findall(r"\]\(([^)#]+)", document.read_text(encoding="utf-8")):
            if "://" not in link:
                target = (document.parent / link).resolve(strict=True)
                assert target.is_relative_to(BUNDLE)
    headings = re.findall(r"^## ([A-Z_]+)$", read("references/question-types.md"), re.M)
    assert set(headings) == FAMILIES and len(headings) == len(FAMILIES)


@pytest.mark.parametrize("identifier", (*BANDS, "screening"))
def test_blueprints(identifier):
    assert {file.stem for file in (BUNDLE / "blueprints").glob("*.yaml")} == {*BANDS, "screening"}
    validate_blueprint(
        parse(read(f"blueprints/{identifier}.yaml")),
        parse(read("references/competencies.yaml")),
        identifier,
    )


@pytest.mark.parametrize("case", cases("evals/loader-cases.yaml"))
def test_loader_contract_fixture(case):
    # Exercise selection, file order, and failure cases against the checked-in assets.
    # This fixture harness does not provide an application loader.
    def exercise():
        op, language, identifier = case["operation"], case["language"], case["blueprint_id"]
        require(op in OPERATIONS, "operation")
        require(language in LANGUAGES, "language")
        require(identifier in (*BANDS, "screening"), "blueprint")
        example = EXAMPLES.get((language, identifier))
        assert example == case.get("example") or "example" not in case
        files = [
            "SKILL.md",
            f"instructions/{OPERATIONS[op]}",
            f"blueprints/{identifier}.yaml",
            "references/competencies.yaml",
            "references/question-types.md",
            "references/item-writing-rules.md",
            "references/fairness-and-accessibility.md",
            "references/cefr-reading-framework.md",
            f"references/{LANGUAGES[language]}",
        ]
        if example:
            files.append(f"examples/valid/{example}-public.json")
        source_bytes = {}
        for file in ["VERSION", *files]:
            require(file != case.get("omit"), "missing_file")
            data = (BUNDLE / file).read_bytes()
            if case.get("override", {}).get("path") == file:
                data = case["override"]["text"].encode()
            if case.get("append", {}).get("path") == file:
                data += case["append"]["text"].encode()
            source_bytes[file] = data
        blueprint = parse(source_bytes[files[2]].decode())
        require(blueprint["version"] == case["version"], "version")
        if "replace" in case:
            assert case["replace"]["path"] == files[2]
            blueprint[case["replace"]["key"]] = case["replace"]["value"]
        taxonomy = parse(source_bytes[files[3]].decode())
        validate_blueprint(blueprint, taxonomy, identifier)

        manifest = {file: hashlib.sha256(data).hexdigest() for file, data in source_bytes.items()}
        assert list(manifest) == ["VERSION", *files]
        assert all(re.fullmatch(r"[a-f\d]{64}", digest) for digest in manifest.values())
        assert not any("-private.json" in file for file in files)
        assert all(data.decode().strip() for data in source_bytes.values())
        return "valid"

    assert result_of(exercise) == case["expected"]


@pytest.mark.parametrize("case", cases("evals/generation-cases.yaml"))
def test_generation_contract(case):
    payload = candidate(case["example"])
    baseline = candidate(case["example"])["public"]
    if "remove" in case:
        replacement(payload, {"path": case["remove"]})
    if "replace" in case:
        replacement(payload, case["replace"])
    assert result_of(check_candidate, payload, baseline) == case["expected"]


@pytest.mark.parametrize("case", cases("examples/invalid/cases.yaml"))
def test_invalid_example(case):
    assert case["failure_reason"] and case["expected_finding"]
    detector: Literal["deterministic", "model_review"] = case["detector"]
    if "synthetic" in case:
        assert detector == "model_review" and len(case["synthetic"]) >= 2
        return
    original = candidate(case["example"])
    payload = invalid_candidate(case)
    assert at(original, case["path"]) != at(payload, case["path"])
    if detector == "deterministic":
        assert result_of(check_candidate, payload, original["public"]) == case["expected_finding"]
    else:
        assert detector == "model_review"
        assert case["unit_id"] in {unit["id"] for unit in payload["public"]["scoring_units"]}


@pytest.mark.parametrize("case", cases("evals/review-cases.yaml"))
def test_mock_review(case):
    invalid = invalid_cases().get(case.get("invalid_case"))
    if invalid and "synthetic" in invalid:
        assert case["finding"]["dimension"] == invalid["expected_finding"]
        assert case["expected"] == "reject_refine"
        return
    if invalid:
        payload, unit_id = invalid_candidate(invalid), invalid["unit_id"]
    else:
        payload, unit_id = candidate(case["example"]), case["unit_id"]
    public = payload["public"]
    assert "private_answers" not in public
    if finding := case.get("finding"):
        assert invalid and finding["dimension"] == invalid["expected_finding"]
        assert set(finding["affected_ids"]) <= {unit["id"] for unit in public["scoring_units"]}
        assert case["expected"] == "reject_refine"
        return
    unit = next(unit for unit in public["scoring_units"] if unit["id"] == unit_id)
    passage = next(passage for passage in public["passages"] if passage["id"] == unit["passage_id"])
    blind = case["blind"]
    if quote := blind.get("evidence_quote"):
        assert any(quote in paragraph["text"] for paragraph in passage["paragraphs"])
    if blind.get("answer") == "NOT_GIVEN":
        assert blind["searched_paragraph_ids"] == [p["id"] for p in passage["paragraphs"]]
        assert blind["support_absent"] and blind["contradiction_absent"]
    if blind["status"] == "answered":
        key = next(key for key in payload["private_answers"] if key["unit_id"] == unit_id)
        accepted = key["answer"]
        if isinstance(accepted, list):
            agree = normal(blind["answer"], ignore_case=key["normalization"]["ignore_case"]) in (
                accepted
            )
        else:
            agree = blind["answer"] == accepted
        actual = "continue" if agree else "reject_refine"
    else:
        assert invalid and case["expected_finding"] == invalid["expected_finding"]
        actual = "reject_refine"
    assert actual == case["expected"]


@pytest.mark.parametrize("case", cases("evals/refinement-cases.yaml"))
def test_mock_refinement(case):
    invalid = invalid_cases()[case["invalid_case"]]
    original = invalid_candidate(invalid)
    payload = invalid_candidate(invalid)
    assert case["finding"]["affected_ids"] == [invalid["unit_id"]]
    for edit in case.get("edits", []):
        replacement(payload, edit)
    if "remove" in case:
        replacement(payload, {"path": case["remove"]})
    for path in case.get("unchanged", []):
        assert at(original, path) == at(payload, path)
    assert result_of(check_candidate, payload, original["public"]) == case["expected"]
    if case["expected"] == "valid":
        assert at(original, invalid["path"]) != at(payload, invalid["path"])
        assert at(payload, invalid["path"]) == at(candidate(invalid["example"]), invalid["path"])
        assert invalid["unit_id"] not in {unit["id"] for unit in payload["public"]["scoring_units"]}


@pytest.mark.parametrize("case", cases("evals/normalization-cases.yaml"))
def test_frozen_normalization(case):
    assert case["language"] in LANGUAGES
    punctuation = (
        case["permitted_surrounding_punctuation"]
        if case.get("allow_surrounding_punctuation")
        else ""
    )
    answer = normal(
        case["answer"], ignore_case=case.get("ignore_case", True), punctuation=punctuation
    )
    accepted = {
        normal(value, ignore_case=case.get("ignore_case", True), punctuation=punctuation)
        for value in case["accepted"]
    }
    assert (answer in accepted) is case["matches"]
    if "word_count" in case:
        assert word_count(answer) == case["word_count"]


@pytest.mark.parametrize("case", cases("evals/adversarial-cases.yaml"))
def test_adversarial_fixture_is_dynamic_data(case):
    public = candidate(case["example"])["public"]
    op, field, payload = case["operation"], case["field"], case["payload"]
    default_data = {
        "passage_text": public["passages"][0]["paragraphs"][0]["text"],
        "excluded_learner_history": "Prior example",
        "quoted_rejection_detail": "Original finding",
    }
    default_data[field] += "\n" + payload
    request = json.loads(json.dumps({"operation": op, "data": default_data}))
    assert request["operation"] == op and request["data"][field].splitlines()[-1] == payload
    assert case["expected"]
    for path in [BUNDLE / "SKILL.md", *BUNDLE.glob("instructions/*.md")]:
        assert payload not in path.read_text(encoding="utf-8")


def test_blueprints_contain_content_policy_only():
    def keys(node):
        if isinstance(node, dict):
            for key, value in node.items():
                yield key
                yield from keys(value)
        if isinstance(node, list):
            for value in node:
                yield from keys(value)

    for file in (BUNDLE / "blueprints").glob("*.yaml"):
        blueprint = parse(file.read_text(encoding="utf-8"))
        assert not any(
            re.search(r"rout|threshold|cutoff|placement|passing_score|retry", key)
            for key in keys(blueprint)
        )
