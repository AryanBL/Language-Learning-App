"""Immutable attempt snapshots and retained implementations for reading."""

from dataclasses import dataclass
from types import ModuleType
from typing import Literal

from fastapi import HTTPException
from psycopg.types.json import Jsonb
from pydantic import TypeAdapter, ValidationError

from app.assessment.contracts import BANDS, Contract, Language
from app.assessment.reading import policy, text
from app.assessment.reading.contracts import (
    BLUEPRINT_VERSION,
    CONTRACT_VERSION,
    RUBRIC,
    AssessmentVersions,
    PrivateAnswer,
    PublicModule,
)
from app.assessment.reading.skill import Blueprint, load_blueprint_contexts
from app.footprints import traced

CONFIGURATION_UNAVAILABLE = "Reading assessment configuration unavailable"
BLUEPRINT_IDS = ("screening", *BANDS)
CURRENT_ROUTING = policy.VERSION
CURRENT_SCORING = text.SCORING_VERSION
CURRENT_CONTRACT = CONTRACT_VERSION


class BlueprintPin(Contract):
    definition: Blueprint
    source_hashes: dict[str, str]


class AssessmentConfig(AssessmentVersions):
    snapshot_version: Literal[1]
    language: Language
    source_manifest: dict[str, str]
    blueprints: dict[str, BlueprintPin]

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


# Keep registered modules and schemas intact. Deploy a new version by adding a
# registry entry and changing the current selection for new attempts only.
ROUTING_POLICIES = {"reading-routing-2": policy}
SCORING_POLICIES = {"reading-objective-1": text}
OUTPUT_CONTRACTS = {"1.0.0": OutputContract(PublicModule, TypeAdapter(list[PrivateAnswer]))}


@traced
def current_config(language: Language, *, skill_version: str | None = None) -> AssessmentConfig:
    blueprints = {}
    manifest: dict[str, str] = {}
    for identifier in BLUEPRINT_IDS:
        contexts = load_blueprint_contexts(
            language, identifier, BLUEPRINT_VERSION, skill_version=skill_version
        )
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

    return AssessmentConfig(
        rubric_version=RUBRIC,
        snapshot_version=1,
        language=language,
        skill_version=contexts["generate"].skill_version,
        skill_hash=manifest["SKILL.md"],
        blueprint_version=BLUEPRINT_VERSION,
        blueprint_hashes={key: manifest[f"blueprints/{key}.yaml"] for key in BLUEPRINT_IDS},
        competency_version=blueprints["screening"].definition.competency_version,
        competency_hash=manifest["references/competencies.yaml"],
        output_contract_version=CURRENT_CONTRACT,
        routing_policy=CURRENT_ROUTING,
        scoring_policy=CURRENT_SCORING,
        source_manifest=manifest,
        blueprints=blueprints,
    )


@traced
def resolve(snapshot, language, rubric) -> Runtime:
    try:
        config = AssessmentConfig.model_validate(snapshot)
        routing = ROUTING_POLICIES[config.routing_policy]
        scoring = SCORING_POLICIES[config.scoring_policy]
        output = OUTPUT_CONTRACTS[config.output_contract_version]
        if (
            config.rubric_version != rubric
            or config.language != language
            or set(config.blueprints) != set(BLUEPRINT_IDS)
            or set(config.blueprint_hashes) != set(BLUEPRINT_IDS)
            or any(
                pin.definition.id != name
                or pin.definition.version != config.blueprint_version
                or pin.definition.competency_version != config.competency_version
                or set(pin.source_hashes) != {"generate", "review", "refine"}
                for name, pin in config.blueprints.items()
            )
        ):
            raise text.ReadingError("incompatible_snapshot")
    except (ValidationError, KeyError, text.ReadingError):
        raise HTTPException(409, CONFIGURATION_UNAVAILABLE) from None
    return Runtime(config, routing, scoring, output)


@traced
def snapshot_for_start(rubric: str, language: Language) -> Jsonb | None:
    if rubric != RUBRIC:
        return None
    try:
        config = current_config(language)
        snapshot = config.model_dump(mode="json")
        resolve(snapshot, language, rubric)
        return Jsonb(snapshot)
    except (text.ReadingError, HTTPException):
        raise HTTPException(503, CONFIGURATION_UNAVAILABLE) from None
