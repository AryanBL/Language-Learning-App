"""Immutable attempt snapshots and retained implementations for reading."""

from dataclasses import dataclass
from types import ModuleType
from typing import Literal

from fastapi import HTTPException
from psycopg.types.json import Jsonb
from pydantic import TypeAdapter, ValidationError

from app.assessment.contracts import BANDS, Contract, Language
from app.assessment.reading import policy, policy_v3, policy_v4, policy_v5, policy_v6, text
from app.assessment.reading.contracts import (
    BLUEPRINT_VERSION,
    CONTRACT_VERSION,
    RUBRIC,
    AssessmentVersions,
    PrivateAnswer,
    PublicModule,
)
from app.assessment.reading.profiles import WEIGHTED_SKILLS, is_weighted
from app.assessment.reading.skill import Blueprint, SkillSources, load_blueprint_contexts
from app.config import get_settings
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
    snapshot_version: Literal[1, 2, 3, 4, 5]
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
ROUTING_POLICIES = {"reading-routing-2": policy, policy_v3.VERSION: policy_v3}
SCORING_POLICIES = {"reading-objective-1": text, policy_v3.SCORING_VERSION: policy_v3}
OUTPUT_CONTRACTS = {"1.0.0": OutputContract(PublicModule, TypeAdapter(list[PrivateAnswer]))}
ROUTING_POLICIES[policy_v4.VERSION] = policy_v4
SCORING_POLICIES[policy_v4.SCORING_VERSION] = policy_v4
ROUTING_POLICIES[policy_v5.VERSION] = policy_v5
SCORING_POLICIES[policy_v5.SCORING_VERSION] = policy_v5
ROUTING_POLICIES[policy_v6.VERSION] = policy_v6
SCORING_POLICIES[policy_v6.SCORING_VERSION] = policy_v6
OUTPUT_CONTRACTS["2.3.0"] = OUTPUT_CONTRACTS["2.2.0"] = OUTPUT_CONTRACTS["2.0.0"] = OutputContract(
    PublicModule, TypeAdapter(list[PrivateAnswer])
)
OUTPUT_CONTRACTS[policy_v6.SKILL] = OUTPUT_CONTRACTS["2.3.0"]
OUTPUT_CONTRACTS["2.6.0"] = OUTPUT_CONTRACTS["2.3.0"]


@traced
def current_config(language: Language, *, skill_version: str | None = None) -> AssessmentConfig:
    timed = skill_version in ("2.0.0", "2.1.0", "2.2.0", "2.3.0", *WEIGHTED_SKILLS) or (
        skill_version is None and get_settings().reading_diagnostic_v3_enabled
    )
    version = "2.0.0" if timed else BLUEPRINT_VERSION
    if timed and skill_version is None:
        skill_version = get_settings().reading_timed_skill
    adaptive = skill_version == "2.2.0"
    phased = skill_version == "2.3.0"
    weighted = is_weighted(skill_version)
    ids = policy_v6.BLUEPRINTS if weighted else policy_v5.BANDS if phased else BLUEPRINT_IDS
    engine = (
        policy_v6 if weighted else policy_v5 if phased else policy_v4 if adaptive else policy_v3
    )
    snapshot_version: Literal[1, 2, 3, 4, 5] = (
        policy_v6.SNAPSHOT if weighted else 4 if phased else 3 if adaptive else 2 if timed else 1
    )
    blueprints = {}
    manifest: dict[str, str] = {}
    sources = SkillSources(skill_version)
    for identifier in ids:
        contexts = load_blueprint_contexts(
            language, identifier, version, skill_version=skill_version, sources=sources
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
        phase_settings=policy_v5.settings(get_settings()) if phased else None,
        snapshot_version=snapshot_version,
        timing_policy=engine.TIMING if timed else None,
        language=language,
        skill_version=contexts["generate"].skill_version,
        skill_hash=manifest["SKILL.md"],
        blueprint_version=version,
        blueprint_hashes={key: manifest[f"blueprints/{key}.yaml"] for key in ids},
        competency_version=blueprints[ids[0]].definition.competency_version,
        competency_hash=manifest["references/competencies.yaml"],
        output_contract_version=skill_version
        if weighted
        else "2.3.0"
        if phased
        else "2.2.0"
        if adaptive
        else "2.0.0"
        if timed
        else CURRENT_CONTRACT,
        routing_policy=engine.VERSION if timed else CURRENT_ROUTING,
        scoring_policy=engine.SCORING_VERSION if timed else CURRENT_SCORING,
        source_manifest=manifest,
        blueprints=blueprints,
    )


@traced
def resolve(snapshot, language, rubric) -> Runtime:
    try:
        config = AssessmentConfig.model_validate(snapshot)
        ids = BLUEPRINT_IDS
        if config.snapshot_version == policy_v6.SNAPSHOT:
            ids = policy_v6.BLUEPRINTS
            text.require(
                config.phase_settings is None
                and config.skill_version == config.output_contract_version
                and config.skill_version in WEIGHTED_SKILLS
                and config.routing_policy == policy_v6.VERSION
                and config.scoring_policy == policy_v6.SCORING_VERSION
                and config.timing_policy == policy_v6.TIMING
                and config.blueprint_version == "2.0.0",
                "incompatible_snapshot",
            )
        elif config.snapshot_version == 4:
            ids = policy_v5.BANDS
            text.require(
                config.phase_settings
                and config.skill_version == config.output_contract_version == "2.3.0"
                and config.routing_policy == policy_v5.VERSION
                and config.scoring_policy == policy_v5.SCORING_VERSION
                and config.timing_policy == policy_v5.TIMING
                and config.blueprint_version == "2.0.0",
                "incompatible_snapshot",
            )
        elif config.snapshot_version == 3:
            text.require(
                (
                    config.skill_version,
                    config.output_contract_version,
                    config.routing_policy,
                    config.scoring_policy,
                    config.timing_policy,
                    config.blueprint_version,
                )
                == (
                    "2.2.0",
                    "2.2.0",
                    policy_v4.VERSION,
                    policy_v4.SCORING_VERSION,
                    policy_v4.TIMING,
                    "2.0.0",
                ),
                "incompatible_snapshot",
            )
        elif config.snapshot_version == 2:
            text.require(
                (
                    config.timing_policy,
                    config.routing_policy,
                    config.scoring_policy,
                    config.output_contract_version,
                    config.blueprint_version,
                )
                == (
                    policy_v3.TIMING,
                    policy_v3.VERSION,
                    policy_v3.SCORING_VERSION,
                    "2.0.0",
                    "2.0.0",
                ),
                "incompatible_snapshot",
            )
            text.require(config.skill_version in ("2.0.0", "2.1.0"), "incompatible_snapshot")
        routing = ROUTING_POLICIES[config.routing_policy]
        scoring = SCORING_POLICIES[config.scoring_policy]
        output = OUTPUT_CONTRACTS[config.output_contract_version]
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
