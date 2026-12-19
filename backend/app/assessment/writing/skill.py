"""Resolve a pinned, offline-validated writing skill and project operation contexts."""

import json
from functools import lru_cache
from hashlib import sha256
from pathlib import Path, PurePosixPath
from typing import Any

import yaml
from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError, ValidationError

from app.assessment.contracts import BANDS
from app.assessment.writing.text_ai.configuration import OPERATION_PREFIX, Operation, validate

ROOT = Path(__file__).resolve().parents[2] / "skills" / "writing-diagnostic"
RUNTIME_VERSION = "1.0.0"
VERSION_FIELDS = (
    "skill_version",
    "contracts_version",
    "evaluation_instructions_version",
    "policy_version",
)
AI_OPERATIONS = tuple(OPERATION_PREFIX)
RUNTIME_FILES = (
    "ai.py",
    "bank.py",
    "evaluation.py",
    "policy.py",
    "report.py",
    "skill.py",
    "validation.py",
    "fixtures.py",
)
LEGACY_RUNTIME_HASH = "364c9e53c9abdc3c630f6892a47ce85a0597385922e1cd1c835725957ece5f24"
# Pre-Nemotron runtime: same assessment contracts, scoring and routing rules.
PRE_NEMOTRON_RUNTIME_HASH = "11d423332ca78011392d3d6dae1e7ec20990a983603d21f55e88863f15a9c324"
PRE_INDEXED_RUNTIME_HASH = "2eb083e5432f175cdc281e9f0313f1f3fe3c03567915699579dd13b250eff529"
MODEL_SETTINGS = {"max_completion_tokens": 7200, "deadline_seconds": 35, "attempts": 2}
SCHEMA_PREFIX = "https://schemas.language-learning-app.invalid/writing-diagnostic/v1/"


class SkillError(ValueError):
    """The skill contract or a requested projection cannot be resolved."""


def digest(value: Any) -> str:
    return sha256(
        json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


class UniqueYamlLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep=deep)
        if len(result) != len(node.value):
            raise SkillError("Duplicate YAML keys")
        return result


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise SkillError("Duplicate JSON keys")
    return result


class Bundle:
    def __init__(self, root: Path):
        self.root = root.resolve()
        self.hashes: dict[str, str] = {}
        try:
            self._initialize()
        except (
            OSError,
            UnicodeError,
            yaml.YAMLError,
            ValueError,
            KeyError,
            TypeError,
            AttributeError,
            IndexError,
            SchemaError,
        ) as exc:
            raise SkillError("Invalid writing skill bundle") from exc

    def _read(self, name: str):
        path = PurePosixPath(name)
        file = self.root.joinpath(path)
        if (
            path.is_absolute()
            or ".." in path.parts
            or "\\" in name
            or str(path) != name
            or file.resolve() != file
            or file.suffix not in ("", ".md", ".yaml", ".json")
        ):
            raise SkillError("Unsafe skill resource")
        raw = file.read_bytes()
        self.hashes[name] = sha256(raw).hexdigest()
        content = raw.decode("utf-8")
        if file.suffix == ".yaml":
            return yaml.load(content, Loader=UniqueYamlLoader)
        if file.suffix == ".json":
            return json.loads(content, object_pairs_hook=unique_object)
        return content

    def _initialize(self):
        manifest = self.manifest = self._read("manifest.yaml")
        self._read("SKILL.md")
        self.version = self._read("VERSION").strip()
        if self.version != RUNTIME_VERSION or any(
            manifest[key] != RUNTIME_VERSION for key in VERSION_FIELDS
        ):
            raise SkillError("Unsupported skill release")
        if (
            set(manifest["blueprints"]) != {"screening", *BANDS}
            or set(manifest["supported_languages"]) != {"en", "fr"}
            or set(manifest["operations"]) != {*AI_OPERATIONS, "summarize"}
        ):
            raise SkillError("Incomplete manifest")
        self.blueprints = {key: self._read(path) for key, path in manifest["blueprints"].items()}
        self.languages = {
            key: self._read(path) for key, path in manifest["supported_languages"].items()
        }
        self.resources = {key: self._read(path) for key, path in manifest["resources"].items()}
        self.competencies = self.resources["competencies"]["competencies"]
        self.dimensions = self.resources["analytic_rubric"]["dimensions"]
        self.families = {x["id"]: x for x in self.resources["task_family"]["families"]}
        if len(self.families) != len(self.resources["task_family"]["families"]):
            raise SkillError("Duplicate family")
        self.instructions = {
            op: self._read(manifest["operations"][op]["instruction"]) for op in AI_OPERATIONS
        }
        self.definitions = {}
        for file in sorted((self.root / "schemas").glob("*.schema.json")):
            schema = self._read(f"schemas/{file.name}")
            if schema["$id"] != SCHEMA_PREFIX + file.name:
                raise SkillError("Unregistered schema ID")
            Draft202012Validator.check_schema(schema)
            self.definitions[file.name] = schema
        self.schemas = {
            name: self._inline(document, name) for name, document in self.definitions.items()
        }
        self.operation_schemas = {
            op: entry["schema"].removeprefix("schemas/")
            for op, entry in manifest["operations"].items()
        }
        for op, name in self.operation_schemas.items():
            if manifest["operations"][op]["schema"] != f"schemas/{name}":
                raise SkillError("Unsafe schema path")
            Draft202012Validator.check_schema(self.schemas[name])
        for key, bp in self.blueprints.items():
            if (
                bp["id"] != f"writing-{key.lower()}"
                or bp["target_level"] != ("A2" if key == "screening" else key)
                or not set(bp["task_families"]) <= self.families.keys()
                or not set(bp["mandatory_competencies"] + bp["supporting_competencies"])
                <= self.competencies.keys()
                or bp["version"] != RUNTIME_VERSION
            ):
                raise SkillError("Invalid blueprint reference")
        if (
            any(
                not set(f["competencies"]) <= self.competencies.keys()
                or not set(f["levels"]) <= set(BANDS)
                for f in self.families.values()
            )
            or any(
                c["dimension"] not in {*self.dimensions, None, "orthography"}
                or not set(c["related"]) <= self.competencies.keys()
                or set(c["expects"]) != set(BANDS)
                for c in self.competencies.values()
            )
            or any(
                not set(d["competencies"]) <= self.competencies.keys()
                or set(d["descriptors"]) != set(BANDS)
                for d in self.dimensions.values()
            )
            or any(
                value["version"] != RUNTIME_VERSION
                for value in self.resources.values()
                if isinstance(value, dict)
            )
        ):
            raise SkillError("Invalid writing skill registry")

    def _inline(self, node, source, chain=(), dependencies=None):
        if isinstance(node, dict):
            if "$ref" in node:
                reference = node["$ref"]
                if reference in chain:
                    raise SkillError("Recursive writing schema")
                name, _, fragment = reference.partition("#")
                name = name or source
                if dependencies is not None:
                    dependencies.add(f"schemas/{name}")
                target = self.definitions[name]
                if fragment:
                    if not fragment.startswith("/"):
                        raise SkillError("Invalid schema pointer")
                    for part in fragment[1:].split("/"):
                        target = target[part.replace("~1", "/").replace("~0", "~")]
                return self._inline(target, name, (*chain, reference), dependencies)
            return {
                k: self._inline(v, source, chain, dependencies)
                for k, v in node.items()
                if k not in ("$id", "$schema", "$defs")
            }
        if isinstance(node, list):
            return [self._inline(x, source, chain, dependencies) for x in node]
        return node

    def validate(self, operation, payload):
        name = self.operation_schemas.get(operation, operation)
        try:
            Draft202012Validator(self.schemas[name]).validate(payload)
        except (KeyError, ValidationError, TypeError) as exc:
            raise SkillError("Invalid writing output contract") from exc

    def selection(self, key, family):
        bp = self.blueprints.get(key)
        if (
            bp is None
            or family not in bp["task_families"]
            or bp["target_level"] not in self.families[family]["levels"]
            or not set(bp["mandatory_competencies"]) <= set(self.families[family]["competencies"])
        ):
            raise SkillError("Invalid blueprint and family selection")
        return bp, self.families[family]

    def project(self, op, language, *, key=None, family=None, ids=(), scopes=()):
        if op not in self.operation_schemas or language not in self.languages:
            raise SkillError("Unsupported operation or language")
        op_entry = self.manifest["operations"][op]
        schema_name = self.operation_schemas[op]
        paths = {op_entry["schema"]}
        self._inline(self.definitions[schema_name], schema_name, dependencies=paths)
        if op != "summarize":
            paths.update((op_entry["instruction"], self.manifest["supported_languages"][language]))
        context = {}
        if op in ("generate", "review", "refine"):
            bp, entry = self.selection(key, family)
            ids = sorted(
                set(bp["mandatory_competencies"] + bp["supporting_competencies"])
                & set(entry["competencies"])
            )
            context.update(blueprint=bp, family=entry)
            paths.update(
                (self.manifest["blueprints"][key], self.manifest["resources"]["task_family"])
            )
            if op == "review":
                paths.add(self.manifest["resources"]["validation"])
                context["review_checks"] = (
                    self.resources["validation"]
                    .split("3. **Review and refinement.**", 1)[1]
                    .split("4. **Evidence.**", 1)[0]
                    .strip()
                )
        if op in ("evaluate", "independent_evaluation", "adjudicate", "summarize"):
            dims = set(self.dimensions)
            if op == "adjudicate" and all(s["kind"] != "sample" for s in scopes):
                dims = {
                    s["id"] if s["kind"] == "dimension" else self.competencies[s["id"]]["dimension"]
                    for s in scopes
                }
            context.update(
                rubric={k: self.dimensions[k] for k in sorted(dims & self.dimensions.keys())},
                evidence_rules=self.resources["evidence_rules"],
            )
            paths.update(
                self.manifest["resources"][k] for k in ("analytic_rubric", "evidence_rules")
            )
        if op == "summarize":
            paths.add(self.manifest["resources"]["assessment_policy"])
            context["policy"] = self.resources["assessment_policy"]
        if ids:
            if not set(ids) <= self.competencies.keys():
                raise SkillError("Unknown competency")
            context["competencies"] = {k: self.competencies[k] for k in sorted(set(ids))}
            paths.add(self.manifest["resources"]["competencies"])
        if op != "summarize":
            context["language_guidance"] = self.languages[language]
        return {
            "instruction": self.instructions.get(op, ""),
            "context": context,
            "schema": self.schemas[schema_name],
            "manifest": {path: self.hashes[path] for path in sorted(paths)},
        }

    def educational_snapshot(self):
        return {
            **{name: self.manifest[name] for name in VERSION_FIELDS},
            "resource_hashes": dict(sorted(self.hashes.items())),
            "bundle_hash": digest(self.hashes),
            "blueprints": {
                key: {
                    "id": bp["id"],
                    "version": bp["version"],
                    "hash": self.hashes[self.manifest["blueprints"][key]],
                }
                for key, bp in self.blueprints.items()
            },
            "versions": {
                key: self.resources[key]["version"]
                for key in ("task_family", "competencies", "analytic_rubric", "evidence_rules")
            },
            "runtime_version": RUNTIME_VERSION,
            "runtime_hash": runtime_hash(),
            "routing_version": RUNTIME_VERSION,
            "classification_version": RUNTIME_VERSION,
            "generation_version": RUNTIME_VERSION,
        }

    def snapshot(self, provider: str, models: dict[str, str]):
        """Original snapshot format retained for historical records."""
        if (
            set(models) != set(AI_OPERATIONS)
            or provider not in ("openai", "fixture")
            or any(not isinstance(model, str) or not model for model in models.values())
        ):
            raise SkillError("Unavailable model configuration")
        return {
            **self.educational_snapshot(),
            "runtime_hash": LEGACY_RUNTIME_HASH,
            "provider": provider,
            "models": models,
            "model_settings": dict(MODEL_SETTINGS),
        }

    def operation_snapshot(self, operations: dict[str, Operation]):
        if set(operations) != set(AI_OPERATIONS):
            raise SkillError("Missing writing operation settings")
        return {
            **self.educational_snapshot(),
            "snapshot_version": 2,
            "operations": {name: op.model_dump(mode="json") for name, op in operations.items()},
        }


@lru_cache(maxsize=1)
def runtime_hash():
    root = Path(__file__).parent
    return digest(
        {
            name: sha256((root / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
            for name in RUNTIME_FILES
        }
    )


@lru_cache(maxsize=8)
def bundle(root=ROOT) -> Bundle:
    return Bundle(root)


def resolve(snapshot) -> Bundle:
    try:
        active = bundle()
    except SkillError:
        active = None
    if active is None or snapshot.get("bundle_hash") != digest(active.hashes):
        key = snapshot.get("bundle_hash", "")
        if len(key) != 64 or any(c not in "0123456789abcdef" for c in key):
            raise SkillError("Missing historical writing configuration")
        active = bundle(ROOT.parent / "writing-diagnostic-releases" / key)
    try:
        version = snapshot.get("snapshot_version", 1)
        if version == 1:
            expected = active.snapshot(snapshot["provider"], snapshot["models"])
        elif version == 2:
            operations = {
                name: validate(Operation.model_validate(value))
                for name, value in snapshot["operations"].items()
            }
            expected = active.operation_snapshot(operations)
            compatible = (PRE_NEMOTRON_RUNTIME_HASH, PRE_INDEXED_RUNTIME_HASH)
            if snapshot.get("runtime_hash") in compatible:
                expected["runtime_hash"] = snapshot["runtime_hash"]
        else:
            raise SkillError("Unknown writing snapshot version")
    except (ValueError, KeyError, TypeError, AttributeError):
        raise SkillError("Unavailable pinned writing configuration") from None
    if expected != snapshot:
        raise SkillError("Incompatible historical writing configuration")
    return active
