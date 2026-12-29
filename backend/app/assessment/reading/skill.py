"""Load exactly the assets selected by the reading skill's runtime contract."""

import json
from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from types import MappingProxyType
from typing import Annotated, Literal, get_args

import yaml  # type: ignore[import-untyped]
from pydantic import Field, ValidationError
from yaml.nodes import MappingNode  # type: ignore[import-untyped]

from app.assessment.contracts import BANDS, Band, Contract, Language
from app.assessment.reading import policy_v6
from app.assessment.reading.contracts import (
    BLUEPRINT_VERSION,
    EXTRACTIVE,
    Competency,
    ExtractiveFamily,
    Family,
)
from app.assessment.reading.text import ReadingError, require
from app.footprints import traced

ROOT = Path(__file__).resolve().parents[2] / "skills" / "reading-diagnostic"
SKILL_VERSION = "2.6.0"
# Both policies share a version with older files. Verify the committed bytes as well.
BLUEPRINT_HASHES = MappingProxyType({
    "B2": "3e0a14142083c657c52790e25c2fa1637793957d0ce30701f34228c0aff605ae",
    "C1": "3d175bf372b3cd4a47745164bbbc897956a4c0e2343ed518bada608c80a404d9",
})
PREFIX = f"versions/{SKILL_VERSION}/"
OPERATIONS = {op: PREFIX + op + ".md" for op in ("generate", "review", "refine")}
LANGUAGES = {"en": "english"}
Operation = Literal["generate", "review", "refine"]
Nonnegative = Annotated[int, Field(ge=0)]
Positive = Annotated[int, Field(gt=0)]


class UniqueKeys(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        require(isinstance(node, MappingNode), "malformed_yaml")
        keys = [self.construct_object(key, deep=deep) for key, _ in node.value]
        require(all(isinstance(key, str | int) for key in keys), "malformed_yaml")
        require(len(set(keys)) == len(keys), "conflicting_definition")
        return super().construct_mapping(node, deep=deep)


def parse(text):
    try:
        return yaml.load(text, Loader=UniqueKeys)
    except yaml.YAMLError:
        raise ReadingError("malformed_yaml") from None


class Bounds(Contract):
    min: Nonnegative
    max: Nonnegative

    def includes(self, value: int):
        return self.min <= value <= self.max


class Words(Bounds):
    target: Positive


class PassageSpec(Contract):
    difficulty_quota: dict[Band, Positive]
    paragraphs: Bounds
    band: Band
    count: Literal[1, 2]
    scoring_units_per_passage: Positive
    words: Words
    genre_purposes: dict[str, str]
    allowed_topics: list[str]
    complexity: str
    allowed_competencies: list[Competency]
    family_max_units_per_passage: dict[Family, Positive]
    extractive_units_per_passage: Bounds
    extractive_max_words: dict[ExtractiveFamily, Positive]


class BandRequirement(Contract):
    band: Band
    competency_groups: list[list[Competency]]


class EvidenceMinimum(Contract):
    anchored_spans_per_answer: Literal[1]
    separated_spans_for_R09: Literal[2]
    not_given_scope: Literal["all_paragraphs"]


class Blueprint(Contract):
    id: str
    version: str
    competency_version: str
    intended_use: Literal["routing evidence only", "full module"]
    target_band: Band | None
    passage_count: Literal[1, 2]
    scoring_unit_count: Positive
    require_independent_passages: Literal[True]
    passage_specs: list[PassageSpec]
    module_competency_groups: list[list[Competency]]
    band_requirements: list[BandRequirement] = Field(default_factory=list)
    min_distinct_families: Positive
    max_multiple_choice_units: Annotated[int, Field(ge=0, le=3)]
    selected_units: Bounds
    extractive_units: Bounds
    evidence_minimum: EvidenceMinimum
    allow_surrounding_punctuation_normalization: bool

    @property
    def specs(self) -> list[PassageSpec]:
        return [spec for spec in self.passage_specs for _ in range(spec.count)]

    def groups(self, band: Band):
        return next(
            (row.competency_groups for row in self.band_requirements if row.band == band), []
        )


class CompetencyDefinition(Contract):
    id: Competency
    name: str
    operation: str


class Taxonomy(Contract):
    version: str
    scope: str
    competencies: list[CompetencyDefinition]


@dataclass(frozen=True)
class Fragment:
    role: str
    sources: tuple[str, ...]
    content: str


@dataclass(frozen=True)
class ReadingSkillContext:
    skill_name: str
    skill_version: str
    operation: str
    language: Language
    blueprint_id: str
    blueprint_version: str
    instruction_fragments: tuple[Fragment, ...]
    source_manifest: MappingProxyType[str, str]
    source_hash: str
    _blueprint_json: str

    @property
    def blueprint(self) -> Blueprint:
        return Blueprint.model_validate_json(self._blueprint_json)

    @property
    def blueprint_hash(self) -> str:
        return self.source_manifest[f"blueprints/{self.blueprint_id}.yaml"]

    def compile(self, *, families=()):
        compiled = []
        for fragment in self.instruction_fragments:
            if fragment.role == "families":
                rules = parse(fragment.content)
                compiled.extend(f"{family}: {rules[family]}" for family in sorted(set(families)))
            else:
                compiled.append(fragment.content)
        return "\n\n".join(compiled)


def covers(ids, groups):
    return all(set(ids).intersection(group) for group in groups)


def family_mix(families, blueprint: Blueprint):
    counts = Counter(families)
    extracts = sum(counts[family] for family in EXTRACTIVE)
    return (
        len(counts) >= blueprint.min_distinct_families
        and counts["MULTIPLE_CHOICE"] <= blueprint.max_multiple_choice_units
        and blueprint.extractive_units.includes(extracts)
        and blueprint.selected_units.includes(blueprint.scoring_unit_count - extracts)
    )


def family_counts(families, spec: PassageSpec):
    counts = Counter(families)
    return all(
        count <= spec.family_max_units_per_passage.get(family, 0)
        for family, count in counts.items()
    ) and spec.extractive_units_per_passage.includes(sum(counts[family] for family in EXTRACTIVE))


class PassagePlan(Contract):
    genre: str
    topic: str


class Allocation(PassagePlan):
    families: list[Family]
    competencies: list[Competency]
    difficulties: list[Band]
    opportunity_ids: list[str]
    task_ids: list[str | None]


COMPATIBLE: dict[str, tuple[Competency, ...]] = {
    "VOCABULARY_IN_CONTEXT": ("R03",),
    "YES_NO_NOT_GIVEN": ("R07", "R08"),
    "MATCHING_INFORMATION": ("R02", "R04", "R05"),
    "MATCHING_FEATURES": ("R02", "R04", "R07"),
    "MATCHING_SENTENCE_ENDINGS": ("R04", "R05", "R06", "R08"),
    "SUMMARY_COMPLETION": ("R01", "R02", "R05", "R09"),
    "NOTE_COMPLETION": ("R02", "R05"),
    "TABLE_COMPLETION": ("R02", "R05"),
    "FLOWCHART_COMPLETION": ("R02", "R05", "R08"),
    "MULTIPLE_CHOICE": ("R01", "R02", "R03", "R04", "R05", "R07", "R08", "R09"),
    "TRUE_FALSE_NOT_GIVEN": ("R02", "R07", "R08"),
    "REFERENCE_IDENTIFICATION": ("R06",),
    "MATCHING_HEADINGS": ("R05",),
    "SHORT_ANSWER": ("R02",),
    "SENTENCE_COMPLETION": ("R02",),
}


class SkillSources:
    """Share immutable file contents only while building one configuration snapshot."""

    def __init__(self):
        self.root = ROOT.resolve()
        self.files: dict[str, tuple[str, str]] = {}

    def read(self, name: str) -> tuple[str, str]:
        if name not in self.files:
            path = (self.root / name).resolve()
            require(path.is_relative_to(self.root), "unsafe_path")
            try:
                raw = path.read_bytes()
                content = raw.decode("utf-8").strip()
            except (OSError, UnicodeError):
                raise ReadingError("missing_file") from None
            require(bool(content), "missing_file")
            self.files[name] = content, sha256(raw).hexdigest()
        return self.files[name]


def load_reading_skill(
    operation: Operation,
    language: Language,
    blueprint_id: str,
    blueprint_version: str,
    *,
    skill_version: str = SKILL_VERSION,
    sources: SkillSources | None = None,
) -> ReadingSkillContext:
    require(operation in OPERATIONS, "operation")
    require(language in LANGUAGES, "language")
    require(skill_version == SKILL_VERSION, "unsupported_skill_version")
    require(blueprint_version == BLUEPRINT_VERSION, "unsupported_blueprint_version")
    require(blueprint_id in policy_v6.BLUEPRINTS, "unsupported_blueprint")
    files = sources or SkillSources()
    manifest: dict[str, str] = {}

    def read(name: str):
        content, manifest[name] = files.read(name)
        return content

    require(read("VERSION") == read(PREFIX + "VERSION") == SKILL_VERSION,
            "unsupported_skill_version")
    base = f"blueprints/{blueprint_id}.yaml"
    taxonomy_source = "references/competencies.yaml"
    try:
        blueprint = read(base)
        if manifest[base] != BLUEPRINT_HASHES[blueprint_id]:
            raise ReadingError("unexpected_blueprint_hash", entity=blueprint_id, observed={
                "path": base, "expected": BLUEPRINT_HASHES[blueprint_id], "actual": manifest[base],
            })
        bp = Blueprint.model_validate(parse(blueprint))
        taxonomy = Taxonomy.model_validate(parse(read(taxonomy_source)))
    except ValidationError:
        raise ReadingError("invalid_blueprint") from None
    ids = {row.id for row in taxonomy.competencies}
    require(
        bp.id == bp.target_band == blueprint_id and bp.version == BLUEPRINT_VERSION
        and bp.competency_version == taxonomy.version and ids == set(get_args(Competency))
        and len(ids) == len(taxonomy.competencies)
        and bp.passage_count == len(bp.specs) == 1
        and bp.scoring_unit_count == bp.specs[0].scoring_units_per_passage
        == policy_v6.UNITS_PER_PASSAGE,
        "invalid_blueprint",
    )
    spec = bp.specs[0]
    require(
        spec.difficulty_quota == policy_v6.QUOTAS[blueprint_id]
        and sum(spec.difficulty_quota.values()) == spec.scoring_units_per_passage
        and (spec.words.min, spec.words.max, spec.words.target) == (600, 800, 675)
        and (spec.paragraphs.min, spec.paragraphs.max) == (7, 9)
        and (spec.family_max_units_per_passage.keys() & EXTRACTIVE)
        == spec.extractive_max_words.keys()
        and {c for group in bp.module_competency_groups for c in group}
        <= set(spec.allowed_competencies)
        and all(any(c in COMPATIBLE[f] for f in spec.family_max_units_per_passage)
                for c in spec.allowed_competencies),
        "invalid_blueprint",
    )
    paths = (
        PREFIX + "SKILL.md", OPERATIONS[operation],
        f"references/{LANGUAGES[language]}-guidelines.md", PREFIX + "difficulty.md",
    )
    parts = [Fragment("instruction", (path,), read(path)) for path in paths]
    parts.append(Fragment("instruction", (taxonomy_source,), "\n".join(
        f"{c.id}: {c.operation}" for c in taxonomy.competencies
        if c.id in spec.allowed_competencies
    )))
    levels = PREFIX + "levels.yaml"
    descriptors = parse(read(levels))
    parts.extend(
        Fragment("instruction", (levels,), f"{band}: {descriptors[band]}") for band in BANDS
    )
    families = PREFIX + "families.yaml"
    parts.append(Fragment("families", (families,), read(families)))
    manifest["SKILL.md"] = manifest[paths[0]]
    digest = sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()
    return ReadingSkillContext(
        "reading-diagnostic", SKILL_VERSION, operation, language, blueprint_id, BLUEPRINT_VERSION,
        tuple(parts), MappingProxyType(manifest), digest, bp.model_dump_json(),
    )


@traced
def load_blueprint_contexts(
    language: Language,
    blueprint_id: str,
    version: str,
    *,
    skill_version: str = SKILL_VERSION,
    sources: SkillSources | None = None,
):
    sources = sources or SkillSources()
    operations: tuple[Operation, ...] = ("generate", "review", "refine")
    contexts = {
        op: load_reading_skill(
            op, language, blueprint_id, version, skill_version=skill_version, sources=sources
        )
        for op in operations
    }
    operation_assets = set(OPERATIONS.values())
    generation = contexts["generate"]
    require(
        all(
            ctx.blueprint == generation.blueprint
            and {
                path: digest
                for path, digest in ctx.source_manifest.items()
                if path not in operation_assets
            }
            == {
                path: digest
                for path, digest in generation.source_manifest.items()
                if path not in operation_assets
            }
            for ctx in contexts.values()
        ),
        "conflicting_definition",
    )
    return contexts
