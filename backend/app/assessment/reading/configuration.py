"""Immutable attempt snapshots and retained implementations for reading."""

from dataclasses import dataclass
from types import ModuleType
from typing import Literal

from fastapi import HTTPException
from psycopg.types.json import Jsonb
from pydantic import Field, TypeAdapter, ValidationError

from app.assessment.contracts import Contract, Language
from app.assessment.reading import policy_v6, text
from app.assessment.reading.contracts import (
    BLUEPRINT_VERSION,
    RUBRIC,
    AssessmentVersions,
    PrivateAnswer,
    PublicModule,
)
from app.assessment.reading.profiles import MODERN
from app.assessment.reading.skill import (
    Blueprint,
    SkillSources,
    load_blueprint_contexts,
)
from app.config import get_settings
from app.footprints import traced

CONFIGURATION_UNAVAILABLE = "Reading assessment configuration unavailable"
BLUEPRINT_IDS = policy_v6.BLUEPRINTS


class BlueprintPin(Contract):
    definition: Blueprint
    source_hashes: dict[str, str]


class AssessmentConfig(AssessmentVersions):
    snapshot_version: Literal[6]
    language: Language
    source_manifest: dict[str, str]
    blueprints: dict[str, BlueprintPin]
    delivery: Literal["single_c1"] | None = Field(default=None, exclude=True)

    def versions(self) -> AssessmentVersions:
        return AssessmentVersions.model_validate(
            self.model_dump(include=set(AssessmentVersions.model_fields))
        )


@dataclass(frozen=True)
class OutputContract:
    public: type[PublicModule]
    keys: TypeAdapter[list[PrivateAnswer]]


@dataclass(frozen=True)
class Runtime:
    config: AssessmentConfig
    routing: ModuleType
    scoring: ModuleType
    output: OutputContract


OUTPUT = OutputContract(PublicModule, TypeAdapter(list[PrivateAnswer]))


def require_active_skill(version: str) -> str:
    if version != MODERN.skill_version:
        raise text.ReadingError(
            f"Unsupported reading generation skill {version!r}. "
            f"Use {MODERN.skill_version} or remove READING_TIMED_SKILL."
        )
    return version


@traced
def current_config(language: Language, *, skill_version: str | None = None) -> AssessmentConfig:
    config, _ = load_current(language, skill_version=skill_version)
    return config


def load_current(language: Language, *, skill_version: str | None = None):
    skill_version = require_active_skill(
        get_settings().reading_timed_skill if skill_version is None else skill_version
    )
    version = BLUEPRINT_VERSION
    ids = policy_v6.BLUEPRINTS
    blueprints = {}
    by_band = {}
    manifest: dict[str, str] = {}
    sources = SkillSources()
    for identifier in ids:
        contexts = load_blueprint_contexts(
            language, identifier, version, skill_version=skill_version, sources=sources
        )
        by_band[identifier] = contexts
        for ctx in contexts.values():
            if any(
                manifest.get(path, digest) != digest for path, digest in ctx.source_manifest.items()
            ):
                raise text.ReadingError("conflicting_definition")
            manifest.update(ctx.source_manifest)
        blueprints[identifier] = BlueprintPin(
            definition=contexts["generate"].blueprint,
            source_hashes={op: ctx.source_hash for op, ctx in contexts.items()},
        )

    config = AssessmentConfig(
        rubric_version=RUBRIC,
        snapshot_version=policy_v6.SNAPSHOT,
        timing_policy=policy_v6.TIMING,
        language=language,
        skill_version=contexts["generate"].skill_version,
        skill_hash=manifest["SKILL.md"],
        blueprint_version=version,
        blueprint_hashes={key: manifest[f"blueprints/{key}.yaml"] for key in ids},
        competency_version=blueprints[ids[0]].definition.competency_version,
        competency_hash=manifest["references/competencies.yaml"],
        output_contract_version=skill_version,
        routing_policy=policy_v6.VERSION,
        scoring_policy=policy_v6.SCORING_VERSION,
        source_manifest=manifest,
        blueprints=blueprints,
    )
    return config, by_band


@traced
def resolve(snapshot, language, rubric, *, expected: AssessmentConfig | None = None) -> Runtime:
    try:
        config = AssessmentConfig.model_validate(snapshot)
        ids = BLUEPRINT_IDS
        text.require(
            config.skill_version == config.output_contract_version == MODERN.skill_version
            and config.routing_policy == policy_v6.VERSION
            and config.scoring_policy == policy_v6.SCORING_VERSION
            and config.timing_policy == policy_v6.TIMING
            and config.blueprint_version == BLUEPRINT_VERSION,
            "incompatible_snapshot",
        )
        if (
            config.rubric_version != rubric
            or config.language != language
            or set(config.blueprints) != set(ids)
            or set(config.blueprint_hashes) != set(ids)
            or any(
                pin.definition.id != name
                or pin.definition.version != config.blueprint_version
                or pin.definition.competency_version != config.competency_version
                or set(pin.source_hashes) != {"generate", "review", "refine"}
                for name, pin in config.blueprints.items()
            )
        ):
            raise text.ReadingError("incompatible_snapshot")
        if expected is None:
            expected = current_config(language, skill_version=config.skill_version)
        text.require(
            config.model_copy(update={"delivery": None})
            == expected.model_copy(update={"delivery": None}),
            "incompatible_snapshot",
        )
    except (ValidationError, KeyError, text.ReadingError):
        raise HTTPException(409, CONFIGURATION_UNAVAILABLE) from None
    return Runtime(config, policy_v6, policy_v6, OUTPUT)


@traced
def snapshot_for_start(rubric: str, language: Language) -> Jsonb | None:
    if rubric != RUBRIC:
        return None
    try:
        config = current_config(language)
        snapshot = config.model_dump(mode="json")
        snapshot["delivery"] = "single_c1"
        resolve(snapshot, language, rubric, expected=config)
        return Jsonb(snapshot)
    except (text.ReadingError, HTTPException):
        raise HTTPException(503, CONFIGURATION_UNAVAILABLE) from None


def check_context(config: AssessmentConfig, blueprint_id: str, context) -> None:
    pin = config.blueprints[blueprint_id]
    text.require(
        context.blueprint_id == blueprint_id
        and context.blueprint_version == config.blueprint_version
        and context.blueprint_hash == config.blueprint_hashes[blueprint_id]
        and context.skill_version == config.skill_version
        and context.language == config.language
        and context.source_hash == pin.source_hashes.get(context.operation)
        and context.blueprint == pin.definition,
        "incompatible_configuration",
    )
