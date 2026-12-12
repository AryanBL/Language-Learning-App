"""Offline authoring checks for the writing skill, without importing the app."""

import json
import re
import unittest
from copy import deepcopy
from pathlib import Path

import yaml  # type: ignore[import-untyped]
from jsonschema import Draft202012Validator, ValidationError
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
BANDS = ["A1", "A2", "B1", "B2", "C1", "C2"]


def unique_map(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate key: {key}")
        result[key] = value
    return result


class UniqueKeyLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        return unique_map(self.construct_pairs(node, deep=deep))


def read_yaml(path):
    return yaml.load((ROOT / path).read_text(encoding="utf-8"), Loader=UniqueKeyLoader)


def walk(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)


def ids(rows, key):
    values = [row[key] for row in rows]
    if len(set(values)) != len(values):
        raise ValueError(f"Duplicate {key}")
    return set(values)


def literal_span(raw, quote, occurrence):
    if not quote.strip():
        raise ValueError("Blank quotation")
    matches = list(re.finditer(re.escape(quote), raw))
    if occurrence is None and len(matches) == 1:
        return matches[0].span()
    if occurrence is not None and 1 <= occurrence <= len(matches):
        return matches[occurrence - 1].span()
    raise ValueError("Unanchored or ambiguous quotation")


class ResourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        cls.manifest = read_yaml("manifest.yaml")
        cls.blueprints = {key: read_yaml(path) for key, path in cls.manifest["blueprints"].items()}
        cls.families = {
            row["id"]: row for row in read_yaml("resources/task-taxonomy.yaml")["families"]
        }
        cls.competencies = read_yaml("rubrics/competency-descriptors.yaml")["competencies"]
        cls.rubric = read_yaml("rubrics/analytic-rubric.yaml")
        cls.dimensions = cls.rubric["dimensions"]
        cls.evidence_rules = read_yaml("rubrics/evidence-requirements.yaml")
        cls.schemas = {
            path.name.removesuffix(".schema.json"): json.loads(
                path.read_text(encoding="utf-8"), object_pairs_hook=unique_map
            )
            for path in (ROOT / "schemas").glob("*.schema.json")
        }
        cls.by_id = {schema["$id"]: schema for schema in cls.schemas.values()}
        cls.registry = Registry().with_resources(
            (key, Resource.from_contents(doc)) for key, doc in cls.by_id.items()
        )
        cls.tasks = read_yaml("fixtures/tasks.yaml")["examples"]
        cls.workflow = read_yaml("fixtures/task-workflow.yaml")
        cls.evidence = read_yaml("fixtures/evidence-workflow.yaml")["cases"]

    def validate(self, name, data):
        Draft202012Validator(self.schemas[name], registry=self.registry).validate(data)

    def test_manifest_and_local_links(self):
        manifest = self.manifest
        self.assertEqual(self.version, manifest["skill_version"])
        self.assertEqual(set(manifest["blueprints"]), {*BANDS, "screening"})
        self.assertEqual(set(manifest["supported_languages"]), {"en", "fr"})
        for key in ("blueprints", "supported_languages", "resources"):
            for path in manifest[key].values():
                self.assertTrue((ROOT / path).is_file(), path)
        for name, binding in manifest["operations"].items():
            with self.subTest(operation=name):
                self.assertTrue((ROOT / binding["schema"]).is_file())
                if name == "summarize":
                    self.assertEqual(binding["owner"], "backend")
                else:
                    self.assertTrue((ROOT / binding["instruction"]).is_file())
                self.assertLessEqual(
                    set(binding["load"]), set(manifest["resources"]) | set(manifest["selectors"])
                )
        for path in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^ )]+)\)", path.read_text(encoding="utf-8")):
                if "://" not in link and not link.startswith("#"):
                    self.assertTrue((path.parent / link.split("#")[0]).exists(), (path, link))

    def test_schema_metadata_refs_and_closed_objects(self):
        self.assertEqual(len(self.schemas), len(self.by_id))
        for name, schema in self.schemas.items():
            with self.subTest(schema=name):
                Draft202012Validator.check_schema(schema)
                if name != "common":
                    self.assertEqual(
                        schema["properties"]["schema_version"]["enum"],
                        [self.manifest["contracts_version"]],
                    )
                resolver = self.registry.resolver(schema["$id"])
                for node in walk(schema):
                    if "$ref" in node:
                        self.assertIsInstance(resolver.lookup(node["$ref"]).contents, dict)
                    if node.get("type") == "object":
                        self.assertFalse(node["additionalProperties"])
                        self.assertEqual(set(node["required"]), set(node["properties"]))

    def test_educational_resource_consistency(self):
        common = self.schemas["common"]["$defs"]
        self.assertEqual(set(common["competency"]["enum"]), set(self.competencies))
        self.assertEqual(set(common["dimension"]["enum"]), set(self.dimensions))
        self.assertEqual(set(common["level"]["enum"]), set(BANDS))
        self.assertEqual(
            set(self.evidence_rules["observation_statuses"]),
            set(self.schemas["competency-evidence"]["properties"]["status"]["enum"]),
        )
        self.assertEqual(
            set(self.evidence_rules["sufficiency"]) - {"classification_scope"},
            set(common["sufficiency"]["enum"]),
        )
        for cid, competency in self.competencies.items():
            with self.subTest(competency=cid):
                self.assertEqual(set(competency["expects"]), set(BANDS))
                self.assertLessEqual(set(competency["related"]), set(self.competencies) - {cid})
                self.assertTrue(
                    any(cid in family["competencies"] for family in self.families.values())
                )
        competence_keys = (
            "name",
            "definition",
            "cefr_scales",
            "positive",
            "negative",
            "learner_difficulty",
            "sufficient_when",
            "related",
        )
        rubric_keys = (
            "title",
            "definition",
            "purpose",
            "indicators",
            "positive",
            "negative",
            "boundary",
            "evidence",
            "common_error",
            "insufficient",
        )
        for competency in self.competencies.values():
            self.assertTrue(all(competency[key] for key in competence_keys))
        for dim_id, dimension in self.dimensions.items():
            self.assertEqual(set(dimension["descriptors"]), set(BANDS))
            self.assertTrue(all(dimension[key] for key in rubric_keys))
            self.assertEqual(
                set(dimension["competencies"]),
                {cid for cid, row in self.competencies.items() if row["dimension"] == dim_id},
            )
        orthography = self.rubric["orthographic_reporting"]["competency"]
        self.assertEqual(
            [cid for cid, row in self.competencies.items() if row["dimension"] is None],
            [orthography],
        )

    def test_blueprints_are_complete_and_feasible(self):
        taxonomy = read_yaml("resources/task-taxonomy.yaml")["families"]
        self.assertEqual(ids(taxonomy, "id"), set(self.families))
        for family in taxonomy:
            self.assertLessEqual(set(family["competencies"]), set(self.competencies))
            self.assertLessEqual(set(family["levels"]), set(BANDS))
            self.assertEqual(
                set(family["levels"]),
                {key for key in BANDS if family["id"] in self.blueprints[key]["task_families"]},
            )
        for key, blueprint in self.blueprints.items():
            with self.subTest(blueprint=key):
                self.assertEqual(blueprint["target_level"], "A2" if key == "screening" else key)
                for field in (
                    "objectives",
                    "communicative_abilities",
                    "task_families",
                    "genres",
                    "purposes",
                    "audiences",
                    "minimum_evidence",
                    "difficulty_boundary",
                    "design_mistakes",
                    "prohibited",
                    "generation_constraints",
                    "review_requirements",
                ):
                    self.assertTrue(blueprint[field], field)
                self.assertEqual(
                    set(blueprint["demands"]),
                    {
                        "linguistic",
                        "vocabulary",
                        "grammar",
                        "discourse",
                        "register",
                        "cognitive",
                        "topic",
                    },
                )
                self.assertTrue(blueprint["response"]["characteristics"])
                words = blueprint["response"]["recommended_words"]
                self.assertLess(words["min"], words["max"])
                mandatory = set(blueprint["mandatory_competencies"])
                supporting = set(blueprint["supporting_competencies"])
                self.assertFalse(mandatory & supporting)
                self.assertLessEqual(mandatory | supporting, set(self.competencies))
                chosen = [self.families[fid] for fid in blueprint["task_families"]]
                if key != "screening":
                    self.assertEqual({row["mode"] for row in chosen}, {"interaction", "production"})
                    self.assertLessEqual(
                        set().union(*(set(row["competencies"]) for row in self.dimensions.values()))
                        & (mandatory | supporting),
                        set().union(*(set(family["competencies"]) for family in chosen)),
                    )
                for family in chosen:
                    self.assertIn(blueprint["target_level"], family["levels"])
                    self.assertLessEqual(mandatory, set(family["competencies"]))

    def check_candidate(self, task, blueprint):
        public = task["public"]
        private = task["private_metadata"]
        for field in ("task_id", "revision_id", "language"):
            self.assertEqual(public[field], private[field])
        self.assertEqual(private["skill_version"], self.version)
        self.assertEqual(private["blueprint_id"], blueprint["id"])
        self.assertEqual(private["blueprint_version"], blueprint["version"])
        self.assertEqual(private["target_level"], blueprint["target_level"])
        self.assertEqual(private["rubric_version"], self.rubric["version"])
        self.assertEqual(private["competency_version"], self.rubric["competency_version"])
        self.assertEqual(private["policy_version"], self.manifest["policy_version"])
        self.assertEqual(
            private["taxonomy_version"], read_yaml("resources/task-taxonomy.yaml")["version"]
        )
        if blueprint["id"] == "writing-screening":
            self.assertEqual(private["intended_use"], "screening")
            self.assertTrue(any(r["kind"] == "optional" for r in private["requirements"]))
        else:
            self.assertNotEqual(private["intended_use"], "screening")
        family = private["family_id"]
        self.assertIn(family, blueprint["task_families"])
        self.assertEqual(
            public["response_length_guidance"],
            {
                f"{key}_words": value
                for key, value in blueprint["response"]["recommended_words"].items()
            },
        )
        requirements = ids(private["requirements"], "id")
        self.assertTrue(any(row["kind"] == "required" for row in private["requirements"]))
        ids(public["materials"], "id")
        opportunities = private["opportunities"]
        self.assertLessEqual(
            ids(opportunities, "competency_id"), set(self.families[family]["competencies"])
        )
        self.assertEqual(
            {row["competency_id"] for row in opportunities if row["priority"] == "mandatory"},
            set(blueprint["mandatory_competencies"]),
        )
        for row in opportunities:
            self.assertLessEqual(set(row["requirement_ids"]), requirements)
            if row["priority"] == "supporting":
                self.assertIn(row["competency_id"], blueprint["supporting_competencies"])

    def test_examples_validate_at_all_levels_and_screening(self):
        self.assertEqual(
            {example["blueprint"] for example in self.tasks.values()}, {*BANDS, "screening"}
        )
        self.assertEqual(
            {example["task"]["public"]["language"] for example in self.tasks.values()}, {"en", "fr"}
        )
        for example_id, example in self.tasks.items():
            with self.subTest(example=example_id):
                task = example["task"]
                self.assertEqual(example_id, task["public"]["task_id"])
                self.validate("generated-task", task)
                self.check_candidate(task, self.blueprints[example["blueprint"]])
                self.assertTrue(example["illustrative_response"].strip())

    def test_invalid_fixtures_fail_at_the_designated_layer(self):
        cases = read_yaml("fixtures/invalid.yaml")["cases"]
        ids(cases, "id")
        for case in cases:
            with self.subTest(case=case["id"]):
                example = self.tasks[case["base"]]
                task = deepcopy(example["task"])
                cursor = task
                for key in case["path"][:-1]:
                    cursor = cursor[key]
                cursor[case["path"][-1]] = case["replacement"]
                if case["layer"] == "schema":
                    with self.assertRaises(ValidationError):
                        self.validate("generated-task", task)
                else:
                    self.validate("generated-task", task)
                    with self.assertRaises(AssertionError):
                        self.check_candidate(task, self.blueprints[example["blueprint"]])

    def check_review(self, task, review):
        self.validate("task-review", review)
        public = task["public"]
        private = task["private_metadata"]
        for key in ("task_id", "revision_id"):
            self.assertEqual(review[key], public[key])
        failed = {key for key, result in review["checks"].items() if result == "fail"}
        ids(review["findings"], "id")
        self.assertEqual(failed, {finding["check"] for finding in review["findings"]})
        for finding in review["findings"]:
            node = public
            for token in finding["public_path"].split("/")[1:]:
                token = token.replace("~1", "/").replace("~0", "~")
                node = node[int(token)] if isinstance(node, list) else node[token]
        if review["decision"] == "accepted":
            self.assertFalse(failed)
            self.assertEqual(review["observed_level"], private["target_level"])
            self.assertLessEqual(
                {
                    row["competency_id"]
                    for row in private["opportunities"]
                    if row["priority"] == "mandatory"
                },
                set(review["observed_competencies"]),
            )
        else:
            self.assertTrue(failed)
            if any(row["severity"] == "blocking" for row in review["findings"]):
                self.assertEqual(review["decision"], "rejected")

    def test_review_and_refinement_lineage(self):
        flow = self.workflow
        self.check_review(self.tasks["a1-en"]["task"], flow["accepted"])
        self.check_review(flow["draft_for_revision"], flow["revision_required"])
        self.check_review(flow["bad_candidate"], flow["rejected"])
        review = flow["revision_required"]
        result = flow["refinement"]
        self.validate("refinement", result)
        self.assertEqual(result["task_id"], review["task_id"])
        self.assertEqual(result["review_id"], review["review_id"])
        self.assertEqual(result["previous_revision_id"], review["revision_id"])
        self.assertNotEqual(result["new_revision_id"], result["previous_revision_id"])
        self.assertEqual(ids(result["changes"], "finding_id"), ids(review["findings"], "id"))
        self.assertEqual({change["outcome"] for change in result["changes"]}, {"addressed"})
        task = result["revised_task"]
        self.assertEqual(task["public"]["revision_id"], result["new_revision_id"])
        self.check_candidate(task, self.blueprints["A2"])
        self.check_review(task, flow["revision_re_review"])
        self.assertEqual(flow["revision_re_review"]["decision"], "accepted")
        self.assertNotEqual(flow["revision_re_review"]["review_id"], review["review_id"])

    def check_evaluation(self, rating, raw):
        task = self.tasks[rating["task_id"]]["task"]
        self.assertEqual(rating["language"], task["public"]["language"])
        self.assertEqual(rating["revision_id"], task["public"]["revision_id"])
        self.assertEqual(
            rating["instructions_version"], self.manifest["evaluation_instructions_version"]
        )
        requirements = ids(task["private_metadata"]["requirements"], "id")
        span_ids = ids(rating["spans"], "id")
        for quote in rating["spans"]:
            start, end = literal_span(raw, quote["quote"], quote["occurrence"])
            self.assertEqual(raw[start:end], quote["quote"])
        for node in walk(rating):
            if "span_ids" in node:
                self.assertLessEqual(set(node["span_ids"]), span_ids)
                self.assertLessEqual(set(node["requirement_ids"]), requirements)
        self.assertEqual(ids(rating["dimensions"], "dimension_id"), set(self.dimensions))
        self.assertEqual(
            ids(rating["competencies"], "competency_id"),
            ids(task["private_metadata"]["opportunities"], "competency_id"),
        )
        by_competency = {row["competency_id"]: row for row in rating["competencies"]}
        for row in rating["competencies"]:
            if row["demonstrated_level"] is not None:
                self.assertEqual(row["status"], "demonstrated")
                self.assertEqual(row["sufficiency"], "sufficient")
                self.assertTrue(any(item["anchors"]["span_ids"] for item in row["strengths"]))
        for row in rating["dimensions"]:
            for key, linked in (
                ("strengths", "strength_competencies"),
                ("weaknesses", "weakness_competencies"),
            ):
                self.assertLessEqual(
                    set(row[linked]), set(self.dimensions[row["dimension_id"]]["competencies"])
                )
                self.assertTrue(all(by_competency[cid][key] for cid in row[linked]))
            if row["demonstrated_level"] is not None:
                self.assertEqual(row["sufficiency"], "sufficient")
                self.assertTrue(row["anchors"]["span_ids"])
        if rating["response_status"] in {"empty", "skipped"}:
            self.assertEqual(rating["spans"], [])
            self.assertIsNone(rating["sample_level"])
            self.assertEqual(rating["sample_sufficiency"], "none")
            self.assertTrue(all(row["demonstrated_level"] is None for row in rating["dimensions"]))

    def test_evidence_adjudication_and_feedback(self):
        for case in self.evidence:
            with self.subTest(case=case["id"]):
                self.validate("evaluation", case["evaluation"])
                self.check_evaluation(case["evaluation"], case["response"])
                if "independent_evaluation" not in case:
                    continue
                for schema in ("independent_evaluation", "adjudication", "summary", "feedback"):
                    self.validate(
                        {
                            "independent_evaluation": "independent-evaluation",
                            "summary": "assessment-summary",
                        }.get(schema, schema),
                        case[schema],
                    )
                first = case["evaluation"]
                second = case["independent_evaluation"]
                self.check_evaluation(second, case["response"])
                adjudication = case["adjudication"]
                self.assertEqual(first["evaluation_id"], adjudication["primary_evaluation_id"])
                self.assertEqual(second["evaluation_id"], adjudication["independent_evaluation_id"])
                self.assertNotEqual(first["evaluation_id"], second["evaluation_id"])
                for key in ("response_id", "task_id", "revision_id"):
                    self.assertEqual(first[key], second[key])
                    self.assertEqual(first[key], adjudication[key])
                span_ids = {
                    rating["evaluation_id"]: ids(rating["spans"], "id")
                    for rating in (first, second)
                }
                summary = case["summary"]
                for resolution in adjudication["resolutions"]:
                    for evidence in resolution["evidence"]:
                        self.assertIn(evidence["span_id"], span_ids[evidence["evaluation_id"]])
                    if resolution["decision"] in {"collect_evidence", "unresolved"}:
                        self.assertIn(resolution["scope"], summary["unresolved_scopes"])
                self.assertEqual(summary["status"], "provisional")
                feedback = case["feedback"]
                self.assertEqual(feedback["attempt_id"], summary["attempt_id"])
                self.assertNotEqual(feedback["support_language"], summary["language"])
                public_evidence_ids = {
                    f"{evaluation_id}-{span_id}"
                    for evaluation_id, quotes in span_ids.items()
                    for span_id in quotes
                }
                for row in feedback["strengths"] + feedback["priorities"]:
                    self.assertLessEqual(set(row["verified_evidence_ids"]), public_evidence_ids)

    def test_spans_are_exact_unique_and_unicode_safe(self):
        self.assertEqual(literal_span("✉️ ça va, ça va", "ça va", 2), (10, 15))
        self.assertEqual(literal_span("aaaa", "aa", 2), (2, 4))
        for raw, quote, occurrence in [
            ("Ça va", "ça va", None),
            ("é", "e\N{COMBINING ACUTE ACCENT}", None),
            ("ça va, ça va", "ça va", None),
            ("text", "t", 3),
            (" ", " ", 1),
        ]:
            with self.subTest(raw=raw, quote=quote, occurrence=occurrence):
                with self.assertRaises(ValueError):
                    literal_span(raw, quote, occurrence)

    def test_matrix_case_references(self):
        matrix = read_yaml("fixtures/matrix.yaml")
        self.assertTrue(matrix["synthetic"])
        ids(matrix["cases"], "id")
        evidence_keys = ids(self.evidence, "id")
        exercised = set()
        for case in matrix["cases"]:
            with self.subTest(case=case["id"]):
                example = self.tasks[case["task"]]
                exercised.add(example["blueprint"])
                self.assertTrue(case["expected"])
                given = case["input"]
                if given["source"] == "task_workflow":
                    self.assertIn(given["key"], self.workflow)
                elif given["source"] == "evidence_workflow":
                    self.assertIn(given["key"], evidence_keys)
                else:
                    self.assertIn(given["source"], {"inline", "task_example"})
        self.assertEqual(exercised, {*BANDS, "screening"})


if __name__ == "__main__":
    unittest.main()
