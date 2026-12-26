"""Synthetic V2 modules for contract and application tests only."""

import json
from dataclasses import asdict
from typing import Literal
from uuid import uuid4

from psycopg.types.json import Jsonb

from app.assessment.reading import bank, policy_v3, policy_v4, policy_v5, policy_v6
from app.assessment.reading.assembly import assemble, slot_table
from app.assessment.reading.configuration import (
    BLUEPRINT_IDS,
    CURRENT_CONTRACT,
    AssessmentConfig,
    BlueprintPin,
)
from app.assessment.reading.contracts import BLUEPRINT_VERSION, RUBRIC, Candidate
from app.assessment.reading.draft_contracts_v2 import Generation
from app.assessment.reading.duplicates import check_duplicates
from app.assessment.reading.fixtures import (
    ReadingFixture,
    blind_result,
    draft_from_candidate,
    timed_draft,
)
from app.assessment.reading.fixtures import synthetic as synthetic
from app.assessment.reading.profiles import WEIGHTED_SKILLS, is_weighted
from app.assessment.reading.skill import (
    ROOT,
    SkillSources,
    load_blueprint_contexts,
    load_reading_skill,
)
from app.config import get_settings

VERSION = "1.0.0"


def authored(example):
    public = json.loads((ROOT / "examples/valid" / f"{example}-public.json").read_text())
    payload = json.loads((ROOT / "examples/valid" / f"{example}-private.json").read_text())
    payload.pop("generation_metadata")
    for key in payload["private_answers"]:
        key["evidence"] = {
            "searched_paragraph_ids": [],
            "support_absent": None,
            "contradiction_absent": None,
            **key["evidence"],
        }
        key.setdefault("normalization", None)
        if key["normalization"]:
            key["normalization"]["surrounding_punctuation"] = ""
    return Candidate.model_validate(
        {
            **payload,
            "public": public,
            "generation": {"rationale": "Authored skill example", "replaces_candidate_id": None},
        }
    )


def correct_responses(candidate):
    return {
        entry["unit_id"]: {"status": "answered", "answer": entry["answer"]}
        for entry in blind_result(candidate)["units"]
    }


class SegmentedProvider:
    def __init__(self, *, seed=None):
        self.fixture = ReadingFixture()
        self.seed = seed
        self.calls = []

    def complete(self, schema, operation, data, system):
        self.calls.append((operation, data, system))
        if self.seed is not None and operation == "generate":
            data = {**data, "_candidate_id": self.seed}
        return self.fixture.complete(operation, data), "offline-test", {"total_tokens": 1}


def seed_historical(
    db, language, blueprint, *, skill_version=None, seed=None, semantic=None, fixture=True,
):
    """Populate an isolated schema with frozen historical records for reader tests."""
    snapshot = historical_config(language, skill_version=skill_version)
    version = snapshot.blueprint_version
    ctx = load_reading_skill(
        "generate", language, blueprint, version, skill_version=skill_version,
    )
    review = load_reading_skill(
        "review", language, blueprint, version, skill_version=skill_version,
    )
    module_id = str(uuid4())
    allocations = bank.select_allocations(ctx.blueprint, randomize=True)
    slots = slot_table(ctx, allocations)
    if version == "2.0.0":
        draft = Generation.model_validate(timed_draft({
            **bank._config(ctx), "slots": slots, "_candidate_id": module_id,
        }))
    else:
        source = synthetic(ctx, seed=seed, allocations=allocations, candidate_id=module_id)
        draft = draft_from_candidate(source, slots)
    candidate = assemble(draft, ctx, slots, module_id).candidate
    duplicate = check_duplicates(candidate.public, [], semantic)
    provenance = {
        "fixture": fixture,
        "routing_policy": snapshot.routing_policy,
        "scoring_policy": snapshot.scoring_policy,
        "competency_groups": ctx.blueprint.module_competency_groups,
        "calls": [{**bank._trace(context), "outcome": "returned"} for context in (ctx, review)],
    }
    db.execute(
        """INSERT INTO reading_modules (id,language,blueprint_id,blueprint_version,
           skill_version,blueprint_hash,status,provenance)
           VALUES (%s,%s,%s,%s,%s,%s,'candidate',%s)""",
        (module_id, language, blueprint, version, ctx.skill_version,
         snapshot.blueprint_hashes[blueprint], Jsonb(provenance)),
    )
    db.execute("UPDATE reading_modules SET status='validating' WHERE id=%s", (module_id,))
    db.execute(
        """UPDATE reading_modules SET status='accepted',accepted_at=now(),
           public_module=%s,frozen_keys=%s,blind_review=%s,duplicate_checks=%s,
           module_hash=%s,passage_hashes=%s,semantic_clusters=%s WHERE id=%s""",
        (Jsonb(candidate.public.model_dump()),
         Jsonb([key.model_dump() for key in candidate.private_answers]),
         Jsonb(blind_result(candidate)), Jsonb(asdict(duplicate)), duplicate.module_hash,
         duplicate.passage_hashes, duplicate.clusters, module_id),
    )
    return module_id, candidate


def stock(db, language, blueprint, seed=1, *, semantic=None):
    return seed_historical(db, language, blueprint, seed=seed, semantic=semantic)


def historical_config(language, *, skill_version=None) -> AssessmentConfig:
    from app.assessment.reading import configuration

    timed = skill_version in ("2.0.0", "2.1.0", "2.2.0", "2.3.0", *WEIGHTED_SKILLS)
    version = "2.0.0" if timed else BLUEPRINT_VERSION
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
                raise ValueError("conflicting_definition")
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
        skill_version=sources.files["VERSION"][0] if not timed else skill_version,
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
        routing_policy=engine.VERSION if timed else configuration.CURRENT_ROUTING,
        scoring_policy=engine.SCORING_VERSION if timed else configuration.CURRENT_SCORING,
        source_manifest=manifest,
        blueprints=blueprints,
    )
