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
    "B2": "7355364d3fe282d93ba874f03faed3a4609faf53d79d7d90201bf5fbf2890aa7",
    "C1": "cf9206836e0fbe95ba427691f381879446ffe6d854c436c17ece57bc8f8947aa",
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
    difficulty_ranges: dict[Band, Bounds]
    paragraphs: Bounds
    band: Band
    count: Literal[1, 2]
    scoring_units_per_passage: Positive
    words: Words
    genre_purposes: dict[str, str]
    allowed_topics: list[str]
    complexity: str
    allowed_competencies: list[Competency]
    allowed_families: list[Family]
    extractive_max_words: dict[ExtractiveFamily, Positive]

    def accepts_difficulties(self, difficulties):
        counts = Counter(difficulties)
        return counts.keys() <= self.difficulty_ranges.keys() and all(
            limits.includes(counts[band]) for band, limits in self.difficulty_ranges.items()
        )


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
    min_scoring_unit_count: Positive | None = None
    require_independent_passages: Literal[True]
    passage_specs: list[PassageSpec]
    min_distinct_competencies: Positive
    min_distinct_families: Positive
    max_multiple_choice_units: Annotated[int, Field(ge=0, le=6)]
    extractive_units: Bounds
    evidence_minimum: EvidenceMinimum

    @property
    def scoring_unit_bounds(self) -> Bounds:
        return Bounds(
            min=self.min_scoring_unit_count or self.scoring_unit_count,
            max=self.scoring_unit_count,
        )

    @property
    def specs(self) -> list[PassageSpec]:
        return [spec for spec in self.passage_specs for _ in range(spec.count)]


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
        if self.operation == "review":
            # Runtime review guidance applies to both new and already pinned attempts.
            compiled.append(
                "Apply this grading policy to the review above. Keep the independent solve, "
                "unique answer and passage evidence requirements. Treat awkward wording, "
                "approximate CEFR estimates and weak alternatives as advisory when scoring "
                "and the intended reading operation are sound. Shared-bank options may be "
                "easy to rule out for members they were not written for. Ordinary elimination "
                "under a reuse rule does not establish leakage; identify the clue that gives "
                "away another answer. For fixed judgment labels, assess only the relation "
                "between the proposition and the passage.\n"
                "Use sentence IDs for full sentences. For a shorter excerpt, use exact text "
                "inside its cited sentence and add context only to distinguish repetitions. "
                "List equivalent extracts only if each appears as a contiguous source span "
                "within the word cap. Put distractor_check only in option_evaluations. "
                "On correction, return the whole review, with a unit for every slot and the "
                "root quality and findings fields."
            )
        return "\n\n".join(compiled)



def family_mix(families, blueprint: Blueprint):
    counts = Counter(families)
    extracts = sum(counts[family] for family in EXTRACTIVE)
    return (
        len(counts) >= blueprint.min_distinct_families
        and counts["MULTIPLE_CHOICE"] <= blueprint.max_multiple_choice_units
        and blueprint.extractive_units.includes(extracts)
    )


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
    "SHORT_ANSWER": ("R02", "R03", "R08"),
    "SENTENCE_COMPLETION": ("R02", "R03", "R08"),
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
        and bp.min_scoring_unit_count == policy_v6.MIN_UNITS_PER_PASSAGE
        and bp.scoring_unit_count == bp.specs[0].scoring_units_per_passage
        == policy_v6.UNITS_PER_PASSAGE,
        "invalid_blueprint",
    )
    spec = bp.specs[0]
    require(
        {band: (bounds.min, bounds.max) for band, bounds in spec.difficulty_ranges.items()}
        == policy_v6.DIFFICULTY_RANGES[blueprint_id]
        and (spec.words.min, spec.words.max, spec.words.target) == (600, 950, 750)
        and (spec.paragraphs.min, spec.paragraphs.max) == (7, 11)
        and (set(spec.allowed_families) & EXTRACTIVE)
        == spec.extractive_max_words.keys()
        and set(spec.allowed_competencies) == ids
        and (bp.min_distinct_competencies, bp.min_distinct_families, bp.max_multiple_choice_units)
        == (6, 2, 6)
        and (bp.extractive_units.min, bp.extractive_units.max) == (0, 4)
        and all(n == 12 for n in spec.extractive_max_words.values())
        and all(any(c in COMPATIBLE[f] for f in spec.allowed_families)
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
        Fragment("instruction", (levels,), f"{band}: {descriptors[band]}") for band in BANDS[1:]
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
