"""Load exactly the assets selected by the reading skill's runtime contract."""

import json
from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from itertools import combinations_with_replacement, product
from pathlib import Path
from random import SystemRandom
from types import MappingProxyType
from typing import Annotated, Literal, get_args

import yaml  # type: ignore[import-untyped]
from pydantic import Field, ValidationError
from yaml.nodes import MappingNode  # type: ignore[import-untyped]

from app.assessment.contracts import BANDS, Band, Contract, Language
from app.assessment.reading import policy_v6
from app.assessment.reading.contracts import EXTRACTIVE, Competency, ExtractiveFamily, Family
from app.assessment.reading.profiles import WEIGHTED_SKILLS
from app.assessment.reading.text import ReadingError, require
from app.footprints import traced

ROOT = Path(__file__).resolve().parents[2] / "skills" / "reading-diagnostic"
LEGACY_SKILL = "1.0.0"

ADAPTIVE_SKILLS = ("2.2.0", "2.3.0", *sorted(WEIGHTED_SKILLS))
FLEXIBLE_SKILLS = ("2.1.0", *ADAPTIVE_SKILLS)
SCOPED_SKILLS = ("2.3.0", *sorted(WEIGHTED_SKILLS))
DRAFT_EXAMPLES = {op: f"examples/drafts/{op}.json" for op in ("generate", "review", "refine")}
OPERATIONS = {
    "generate": "instructions/generate-module.md",
    "review": "instructions/review-module.md",
    "refine": "instructions/refine-module.md",
}
LANGUAGES = {"en": "english"}
EXAMPLES = {("en", "B1"): "b1-en"}
REFERENCES = tuple(
    "references/" + name + ".md"
    for name in (
        "question-types",
        "item-writing-rules",
        "fairness-and-accessibility",
        "cefr-reading-framework",
    )
)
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
    difficulty_quota: list[Positive] = Field(default_factory=list, exclude_if=lambda v: not v)
    difficulty_bands: dict[Competency, Band] = Field(
        default_factory=dict, exclude_if=lambda v: not v
    )
    paragraphs: Bounds | None = Field(default=None, exclude_if=lambda v: v is None)
    blocks: list[str] = Field(default_factory=list, exclude_if=lambda v: not v)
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

    def compile(self, *, omit_example=False, families=()):
        compiled = []
        for fragment in self.instruction_fragments:
            if fragment.role == "families":
                rules = parse(fragment.content)
                compiled.extend(f"{f}: {rules[f]}" for f in sorted(set(families)))
                continue
            if fragment.role == "duplicate_reference" or (
                fragment.role == "example" and omit_example
            ):
                continue
            if fragment.role == "example" and fragment.sources[0] in DRAFT_EXAMPLES.values():
                records = json.loads(fragment.content)
                if self.operation == "generate":
                    priority = (
                        "TRUE_FALSE_NOT_GIVEN",
                        "REFERENCE_IDENTIFICATION",
                        "MATCHING_HEADINGS",
                        "SHORT_ANSWER",
                        "MULTIPLE_CHOICE",
                    )
                    records = sorted(
                        records, key=lambda row: priority.index(row["example"]["family"])
                    )
                    enabled = set(families)
                    if "SENTENCE_COMPLETION" in enabled:
                        enabled.add("SHORT_ANSWER")
                    records = [
                        row for row in records if not enabled or row["example"]["family"] in enabled
                    ][:2]
                if not records:
                    continue
                examples = json.dumps(records, ensure_ascii=False, separators=(",", ":"))
                compiled.append("Fictional response fragments. Use fresh content and actual slots.")
                compiled.append(examples)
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


class Allocation(Contract):
    genre: str
    topic: str
    families: list[Family]
    competencies: list[Competency]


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
    "MULTIPLE_CHOICE": ("R01", "R03", "R04", "R07", "R08", "R09"),
    "TRUE_FALSE_NOT_GIVEN": ("R02", "R07", "R08"),
    "REFERENCE_IDENTIFICATION": ("R06",),
    "MATCHING_HEADINGS": ("R05",),
    "SHORT_ANSWER": ("R02",),
    "SENTENCE_COMPLETION": ("R02",),
}


def _assign_skills(row, spec, blueprint):
    choices = [[c for c in COMPATIBLE[f] if c in spec.allowed_competencies] for f in row]
    quota = policy_v6.QUOTAS.get(blueprint.id) if spec.difficulty_bands else None
    return [
        values
        for values in product(*choices)
        if all(n == 1 or c in {"R02", "R05", "R06"} for c, n in Counter(values).items())
        and covers(values, blueprint.groups(spec.band))
        and (
            quota is None
            or Counter(spec.difficulty_bands[c] for c in values) == quota
        )
    ]


@traced
def select_allocations(blueprint: Blueprint, *, randomize=False) -> list[Allocation]:
    """Choose feasible passage and unit quotas before any model request."""
    if blueprint.version == "2.0.0":
        from .allocation import allocate

        return allocate(blueprint, randomize)
    specs = blueprint.specs
    families = [
        [
            values
            for values in combinations_with_replacement(spec.family_max_units_per_passage, 4)
            if family_counts(values, spec)
        ]
        for spec in specs
    ]
    genres_topics = [list(product(spec.genre_purposes, spec.allowed_topics)) for spec in specs]
    rng = SystemRandom()
    if randomize:
        for rows, texts in zip(families, genres_topics, strict=True):
            rng.shuffle(rows)
            rng.shuffle(texts)
    options: dict[tuple, list] = {}
    for chosen_families in product(*families):
        if not family_mix(sum(chosen_families, ()), blueprint):
            continue
        matches = []
        for index, row in enumerate(chosen_families):
            key = (index, row)
            if key not in options:
                options[key] = _assign_skills(row, specs[index], blueprint)
                if randomize:
                    rng.shuffle(options[key])
            matches.append(options[key])
        chosen_competencies = next(
            (
                p
                for p in product(*matches)
                if covers(sum(p, ()), blueprint.module_competency_groups)
            ),
            None,
        )
        if chosen_competencies:
            break
    else:
        raise ReadingError("invalid_blueprint")
    chosen_text = next(
        (p for p in product(*genres_topics) if p[0][0] != p[1][0] and p[0][1] != p[1][1]), None
    )
    if chosen_text is None or chosen_competencies is None:
        raise ReadingError("invalid_blueprint")
    return [
        Allocation(genre=genre, topic=topic, families=list(family), competencies=list(competency))
        for (genre, topic), family, competency in zip(
            chosen_text, chosen_families, chosen_competencies, strict=True
        )
    ]


def _validate_blueprint(blueprint: Blueprint, taxonomy: Taxonomy, identifier, version):
    require(
        blueprint.scoring_unit_count == 8
        and all(s.scoring_units_per_passage == 4 for s in blueprint.specs),
        "invalid_blueprint",
    )
    ids = {row.id for row in taxonomy.competencies}
    require(len(ids) == len(taxonomy.competencies), "duplicate_competency")
    require(ids == set(get_args(Competency)), "invalid_competency")
    require(blueprint.version == version, "version")
    require(
        blueprint.id == identifier and blueprint.competency_version == taxonomy.version,
        "conflicting_definition",
    )
    screening = identifier == "screening"
    require(
        blueprint.target_band == (None if screening else identifier)
        and [spec.band for spec in blueprint.specs]
        == (["A2", "B1"] if screening else [identifier, identifier])
        and blueprint.intended_use == ("routing evidence only" if screening else "full module")
        and sorted(row.band for row in blueprint.band_requirements)
        == (["A2", "B1"] if screening else [])
        and bool(blueprint.module_competency_groups) != screening,
        "invalid_blueprint",
    )
    for spec in blueprint.specs:
        require(
            spec.words.min > 0
            and spec.words.includes(spec.words.target)
            and spec.extractive_units_per_passage.min > 0
            and spec.extractive_units_per_passage.max <= 4
            and bool(spec.genre_purposes)
            and all(spec.genre_purposes.values())
            and bool(spec.allowed_topics)
            and all(spec.allowed_topics)
            and bool(spec.complexity)
            and bool(spec.allowed_competencies)
            and len(set(spec.allowed_competencies)) == len(spec.allowed_competencies)
            and max(spec.family_max_units_per_passage.values(), default=0) <= 4
            and set(spec.extractive_max_words)
            == set(spec.family_max_units_per_passage) & EXTRACTIVE,
            "invalid_blueprint",
        )
    for bounds in (blueprint.selected_units, blueprint.extractive_units):
        require(0 < bounds.min <= bounds.max <= 8, "invalid_blueprint")
    for group in (
        *blueprint.module_competency_groups,
        *(g for row in blueprint.band_requirements for g in row.competency_groups),
    ):
        require(bool(group) and len(group) == len(set(group)), "invalid_competency")
    select_allocations(blueprint)


class SkillSources:
    """Share immutable file contents only while building one configuration snapshot."""

    def __init__(self, skill_version: str | None):
        root = ROOT / "versions" / LEGACY_SKILL if skill_version == LEGACY_SKILL else ROOT
        self.root = root.resolve()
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
    skill_version: str | None = None,
    sources: SkillSources | None = None,
) -> ReadingSkillContext:
    require(operation in OPERATIONS, "operation")
    require(language in LANGUAGES, "language")
    require(blueprint_id in (*BANDS, "screening"), "blueprint")
    files = sources or SkillSources(skill_version)
    manifest: dict[str, str] = {}

    def read(name: str):
        content, manifest[name] = files.read(name)
        return content

    if blueprint_version == "2.0.0":
        from .allocation import timed_blueprint

        require(
            skill_version in (None, "2.0.0", *FLEXIBLE_SKILLS), "unsupported_skill_version"
        )
        base = f"blueprints/{blueprint_id}.yaml"
        selected = skill_version or "2.0.0"
        if selected == "2.3.0":
            require(blueprint_id in ("B2", "C1", "C2", "A2"), "blueprint")
        if selected in WEIGHTED_SKILLS:
            require(blueprint_id in policy_v6.BLUEPRINTS, "blueprint")
        prefix = f"versions/{selected}/"
        design = "versions/2.0.0/design.yaml"
        adaptive = selected in ADAPTIVE_SKILLS
        definition = parse(read(base))
        if adaptive:
            design = prefix + "design.yaml"
            require(read(prefix + "VERSION").strip() == selected, "unsupported_skill_version")
            if blueprint_id == "screening":
                definition["passage_specs"] = parse(files.read("blueprints/B1.yaml")[0])[
                    "passage_specs"
                ]
                definition["band_requirements"] = []
            else:
                definition["passage_count"] = definition["passage_specs"][0]["count"] = 1
        rows = parse(read(design))[blueprint_id]
        if selected in WEIGHTED_SKILLS:
            spec = definition["passage_specs"][0]
            spec["allowed_competencies"] = list(rows[0]["difficulty_bands"])
            spec["complexity"] = (
                "Open with short everyday sentences and two prominent concrete facts. "
                "Develop increasingly nuanced claims, qualifications and perspectives so "
                "the text also supports the C1 and C2 question slots."
            )
        bp = timed_blueprint(definition, rows)
        if selected == "2.3.0":
            from .policy_v5 import QUOTAS

            quota = bp.specs[0].difficulty_quota
            require(
                tuple(quota) == QUOTAS[blueprint_id] and sum(quota) == bp.scoring_unit_count,
                "difficulty_mix",
            )
        if selected in WEIGHTED_SKILLS:
            allocation = select_allocations(bp)[0]
            bands = bp.specs[0].difficulty_bands
            require(
                bp.scoring_unit_count == policy_v6.UNITS_PER_PASSAGE
                and bands.keys() == set(allocation.competencies)
                and Counter(bands[c] for c in allocation.competencies)
                == policy_v6.QUOTAS[blueprint_id],
                "difficulty_mix",
            )
        paths = [
            prefix + "SKILL.md",
            prefix + operation + ".md",
            "references/competencies.yaml",
            "references/item-writing-rules.md",
            "references/fairness-and-accessibility.md",
            "references/cefr-reading-framework.md",
            f"references/{LANGUAGES[language]}-guidelines.md",
        ]
        if selected in FLEXIBLE_SKILLS:
            paths = [*paths[:2], paths[-1]]
        if adaptive:
            paths.append(prefix + "difficulty.md")
        parts = [Fragment("instruction", (path,), read(path)) for path in paths]
        if selected in FLEXIBLE_SKILLS:
            taxonomy = parse(read("references/competencies.yaml"))
            competencies = {c for s in bp.specs for c in s.allowed_competencies}
            parts.append(
                Fragment(
                    "instruction",
                    ("references/competencies.yaml",),
                    "\n".join(
                        f"{c['id']}: {c['operation']}"
                        for c in taxonomy["competencies"]
                        if c["id"] in competencies
                    ),
                )
            )
            levels = prefix + "levels.yaml"
            descriptors = parse(read(levels))
            bands = BANDS if selected in WEIGHTED_SKILLS else tuple(s.band for s in bp.specs)
            for band in dict.fromkeys(bands):
                parts.append(Fragment("instruction", (levels,), f"{band}: {descriptors[band]}"))
            families = prefix + "families.yaml"
            parts.append(Fragment("families", (families,), read(families)))
        # Pin the effective, expanded blueprint (including its inherited genre rules).
        manifest[base] = sha256(bp.model_dump_json().encode()).hexdigest()
        manifest["SKILL.md"] = manifest[paths[0]]
        digest = sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()
        return ReadingSkillContext(
            "reading-diagnostic",
            selected,
            operation,
            language,
            blueprint_id,
            blueprint_version,
            tuple(parts),
            MappingProxyType(manifest),
            digest,
            bp.model_dump_json(),
        )
    version = read("VERSION")
    require(skill_version is None or skill_version == version, "unsupported_skill_version")
    name = "reading-diagnostic"
    skill = read("SKILL.md").split("---", 2)
    require(len(skill) == 3 and not skill[0] and bool(skill[2].strip()), "invalid_skill")
    header = parse(skill[1])
    require(
        isinstance(header, dict)
        and header.get("name") == name
        and header.get("metadata") == {"version": version}
        and bool(header.get("description")),
        "conflicting_definition",
    )
    bp_source = f"blueprints/{blueprint_id}.yaml"
    taxonomy_source = "references/competencies.yaml"
    try:
        blueprint = Blueprint.model_validate(parse(read(bp_source)))
        taxonomy = Taxonomy.model_validate(parse(read(taxonomy_source)))
    except ValidationError:
        raise ReadingError("invalid_blueprint") from None
    _validate_blueprint(blueprint, taxonomy, blueprint_id, blueprint_version)
    operation_source = OPERATIONS[operation]
    guide = f"references/{LANGUAGES[language]}-guidelines.md"
    fragments = [
        Fragment("skill", ("SKILL.md",), skill[2].strip()),
        Fragment("operation", (operation_source,), read(operation_source)),
        Fragment("blueprint", (bp_source,), read(bp_source)),
        Fragment("competencies", (taxonomy_source,), read(taxonomy_source)),
        Fragment("question_families", REFERENCES, "\n\n".join(map(read, REFERENCES))),
        Fragment("language", (guide,), read(guide)),
    ]
    if example := EXAMPLES.get((language, blueprint_id)):
        path = f"examples/valid/{example}-public.json"
        data = read(path)
        # Import here to keep versioned runtime models independent of loading.
        from app.assessment.reading.contracts import PublicModule

        try:
            sample = PublicModule.model_validate_json(data)
            require(
                (sample.language, sample.blueprint_id, sample.blueprint_version)
                == (language, blueprint_id, blueprint_version),
                "invalid_example",
            )
        except ValidationError:
            raise ReadingError("invalid_example") from None
        role = "example" if version == LEGACY_SKILL else "duplicate_reference"
        fragments.append(Fragment(role, (path,), "Illustrative public data.\n" + data))
    if version != LEGACY_SKILL:
        draft_path = DRAFT_EXAMPLES[operation]
        draft_examples = _draft_examples(operation, read(draft_path))
        fragments.append(Fragment("example", (draft_path,), draft_examples))
    digest = sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()
    return ReadingSkillContext(
        name,
        version,
        operation,
        language,
        blueprint_id,
        blueprint_version,
        tuple(fragments),
        MappingProxyType(manifest),
        digest,
        blueprint.model_dump_json(),
    )


@traced
def load_blueprint_contexts(
    language: Language,
    blueprint_id: str,
    version: str,
    *,
    skill_version: str | None = None,
    sources: SkillSources | None = None,
):
    sources = sources or SkillSources(skill_version)
    operations: tuple[Operation, ...] = ("generate", "review", "refine")
    contexts = {
        op: load_reading_skill(
            op, language, blueprint_id, version, skill_version=skill_version, sources=sources
        )
        for op in operations
    }
    operation_assets = {*OPERATIONS.values(), *DRAFT_EXAMPLES.values()}
    operation_assets.update(f"versions/{contexts[op].skill_version}/{op}.md" for op in operations)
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


def _draft_examples(operation: Operation, data: str) -> str:
    from pydantic import TypeAdapter

    from app.assessment.reading.draft_contracts import DraftFinding, Question, ReviewItem

    try:
        records = json.loads(data)
        require(isinstance(records, list) and 1 <= len(records) <= 6, "invalid_example")
        for record in records:
            category = record["type"]
            allowed = {
                "generate": {"question"},
                "review": {"review_item", "finding"},
                "refine": {"question", "defect"},
            }
            require(category in allowed[operation], "invalid_example")
            payload = record["example"]
            if category == "defect":
                require(
                    set(payload) == {"code", "stage", "entity", "expected"}
                    and all(isinstance(value, str) for value in payload.values()),
                    "invalid_example",
                )
            else:
                model = {"question": Question, "review_item": ReviewItem, "finding": DraftFinding}
                TypeAdapter(model[category]).validate_python(payload)
    except (ValueError, KeyError, TypeError):
        raise ReadingError("invalid_example") from None
    return json.dumps(records, ensure_ascii=False, separators=(",", ":"))
