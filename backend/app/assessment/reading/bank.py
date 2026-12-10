"""Pre-generate, independently review, and freeze modules outside learner requests."""

from dataclasses import asdict, dataclass
from time import monotonic
from typing import Any, Protocol
from uuid import uuid4

import httpx
from psycopg.types.json import Jsonb
from pydantic import ValidationError

from app.assessment import provider
from app.assessment.reading import policy
from app.assessment.reading.contracts import (
    BLUEPRINT_VERSION,
    CONTRACT_VERSION,
    Candidate,
    PublicModule,
    Review,
)
from app.assessment.reading.duplicates import (
    NEAR_THRESHOLD,
    DuplicateRejection,
    SemanticProvider,
    check_duplicates,
    content_hash,
    similarity,
)
from app.assessment.reading.skill import Operation, load_reading_skill, select_allocations
from app.assessment.reading.text import SCORING_VERSION, ReadingError, require
from app.assessment.reading.validation import validate_candidate, validate_review
from app.config import get_settings

SCHEMA_IDS = dict(
    generate="reading-module-candidate",
    refine="reading-module-candidate",
    review="reading-module-review",
)


class ContentProvider(Protocol):
    def complete(self, schema, operation, data, system) -> tuple[dict, str, dict]: ...


def structured_schema(model):
    """Adapt Pydantic's discriminated union to Chat Completions' strict subset."""

    def adapt(value):
        if isinstance(value, list):
            return [adapt(item) for item in value]
        if not isinstance(value, dict):
            return value
        omit = {
            "discriminator",
            "pattern",
            "minLength",
            "maxLength",
            "minimum",
            "maximum",
            "minItems",
            "maxItems",
            "title",
            "default",
        }
        result = {
            ("anyOf" if key == "oneOf" else key): adapt(child)
            for key, child in value.items()
            if key not in omit and key != "const"
        }
        # Property and definition names are data, even when named like schema keywords.
        for key in ("properties", "$defs"):
            if key in value:
                result[key] = {field: adapt(child) for field, child in value[key].items()}
        if "const" in value:
            result["enum"] = [value["const"]]
        return result

    return adapt(model.model_json_schema())


class OpenAIContent:
    def complete(self, schema, operation, data, system):
        settings = get_settings()
        chosen = (
            settings.reading_review_model
            if operation == "review"
            else settings.reading_generation_model
        )
        try:
            return provider.completion(
                schema,
                operation,
                data,
                chosen or settings.openai_model or "unconfigured",
                system,
                output_schema=structured_schema(schema),
                max_completion_tokens=settings.reading_max_completion_tokens,
                timeout=settings.reading_call_timeout_seconds,
                deadline=settings.reading_call_timeout_seconds,
            )
        except httpx.TimeoutException:
            raise provider.ProviderError("timeout") from None
        except httpx.HTTPError:
            raise provider.ProviderError("connection") from None


@dataclass(frozen=True)
class GenerationResult:
    trace_id: str
    module_id: str | None
    reasons: tuple[str, ...]


def _config(ctx, allocations):
    blueprint = ctx.blueprint
    return {
        "language": ctx.language,
        "target_band": blueprint.target_band,
        "skill_version": ctx.skill_version,
        "blueprint_id": ctx.blueprint_id,
        "blueprint_version": ctx.blueprint_version,
        "allocations": [allocation.model_dump() for allocation in allocations],
        "contract_id": SCHEMA_IDS[ctx.operation],
        "contract_version": CONTRACT_VERSION,
    }


def _trace(ctx):
    return {
        "operation": ctx.operation,
        "skill_version": ctx.skill_version,
        "skill_hash": ctx.source_manifest["SKILL.md"],
        "source_hash": ctx.source_hash,
        "source_manifest": dict(ctx.source_manifest),
        "blueprint_version": ctx.blueprint_version,
        "blueprint_hash": ctx.source_manifest[f"blueprints/{ctx.blueprint_id}.yaml"],
        "competency_version": ctx.blueprint.competency_version,
        "contract_id": SCHEMA_IDS[ctx.operation],
        "contract_version": CONTRACT_VERSION,
    }


def _check_refinement(original, successor):
    if original is None:
        require(successor.generation.replaces_candidate_id is None, "refinement_lineage")
        return
    require(
        successor.generation.replaces_candidate_id == original.candidate_id, "refinement_lineage"
    )
    for before, after in (
        (original.public.passages, successor.public.passages),
        (original.public.scoring_units, successor.public.scoring_units),
        (original.public.groups, successor.public.groups),
    ):
        old = {entry.id: entry for entry in before}
        require(
            all(entry.id not in old or entry == old[entry.id] for entry in after),
            "refinement_reused_changed_id",
        )


def generate(
    db,
    language,
    blueprint_id,
    content: ContentProvider,
    *,
    semantic: SemanticProvider | None = None,
    previous_content: tuple[str, ...] = (),
    fixture=False,
):
    settings = get_settings()
    operations: tuple[Operation, ...] = ("generate", "review", "refine")
    contexts = {
        op: load_reading_skill(op, language, blueprint_id, BLUEPRINT_VERSION) for op in operations
    }
    ctx = contexts["generate"]
    require(
        all(
            contexts[op].blueprint == ctx.blueprint
            and all(
                contexts[op].source_manifest[path] == digest
                for path, digest in ctx.source_manifest.items()
                if not path.startswith("instructions/")
            )
            for op in operations[1:]
        ),
        "conflicting_definition",
    )
    allocations = select_allocations(ctx.blueprint, randomize=True)
    trace_id = str(uuid4())
    reasons: list[str] = []
    last: Candidate | None = None
    last_review: Review | None = None
    calls = 0
    for attempt in range(settings.reading_generation_attempts):
        if calls + 2 > settings.reading_max_calls_per_module:
            break
        module_id = str(uuid4())
        op: Operation = "generate" if last is None else "refine"
        provenance = {
            "trace_id": trace_id,
            "retry_count": attempt,
            "fixture": fixture,
            "routing_policy": policy.VERSION,
            "scoring_policy": SCORING_VERSION,
            "competency_groups": ctx.blueprint.module_competency_groups,
            "calls": [],
        }
        db.execute(
            """INSERT INTO reading_modules(id,language,blueprint_id,blueprint_version,
               skill_version,blueprint_hash,status,provenance)
               VALUES (%s,%s,%s,%s,%s,%s,'candidate',%s)""",
            (
                module_id,
                language,
                blueprint_id,
                BLUEPRINT_VERSION,
                ctx.skill_version,
                ctx.source_manifest[f"blueprints/{blueprint_id}.yaml"],
                Jsonb(provenance),
            ),
        )

        def ask(schema, operation, data, *, omit_example=False):
            nonlocal calls
            calls += 1
            context = contexts[operation]
            call = _trace(context)
            provenance["calls"].append(call)
            start = monotonic()
            try:
                raw, model, usage = content.complete(
                    schema,
                    operation,
                    {**_config(context, allocations), **data},
                    context.compile(omit_example=omit_example),
                )
                call.update(model=model, usage=usage, outcome="returned")
                return schema.model_validate(raw)
            except (ValidationError, ValueError, KeyError, TypeError, IndexError, AttributeError):
                call["outcome"] = "invalid_output"
                raise ReadingError("invalid_output") from None
            except provider.ProviderError as exc:
                call["outcome"] = exc.code
                raise ReadingError(exc.code) from None
            finally:
                call["latency_ms"] = round((monotonic() - start) * 1000)
                db.execute(
                    "UPDATE reading_modules SET provenance=%s WHERE id=%s",
                    (Jsonb(provenance), module_id),
                )

        try:
            details: dict[str, Any] = {
                "candidate_id": module_id,
                "previous_content": list(previous_content),
            }
            if last is not None:
                details.update(
                    rejected_candidate=last.model_dump(),
                    rejection_reasons=reasons[-1:],
                    blind_review=last_review.model_dump() if last_review else None,
                )
            original = last
            candidate: Candidate = ask(Candidate, op, details)
            last = candidate
            last_review = None
            db.execute(
                "UPDATE reading_modules SET status='validating',candidate=%s WHERE id=%s",
                (Jsonb(candidate.model_dump()), module_id),
            )
            require(candidate.candidate_id == module_id, "candidate_id")
            _check_refinement(original, candidate)
            validate_candidate(candidate, ctx, allocations)
            # If a supplied example overlaps, omit it from the review context entirely.
            public = candidate.public
            example = next(
                (f for f in contexts["review"].instruction_fragments if f.role == "example"), None
            )
            omit = False
            if example:
                sample = PublicModule.model_validate_json(example.content.split("\n", 1)[1])
                omit = any(
                    content_hash(a.text) == content_hash(b.text)
                    or similarity(a.text, b.text) >= NEAR_THRESHOLD
                    for a in public.passages
                    for b in sample.passages
                )
            last_review = ask(Review, "review", {"public": public.model_dump()}, omit_example=omit)
            db.execute(
                "UPDATE reading_modules SET blind_review=%s WHERE id=%s",
                (Jsonb(last_review.model_dump()), module_id),
            )
            validate_review(candidate, last_review)
            with db.transaction():
                # Acceptance is serialized per language so concurrent generators see the same bank.
                db.execute(
                    "SELECT pg_advisory_xact_lock(%s,%s)", (14270823, 1 if language == "en" else 2)
                )
                originals = [
                    PublicModule.model_validate(row["public_module"])
                    for row in db.execute(
                        "SELECT public_module FROM reading_modules WHERE language=%s "
                        "AND accepted_at IS NOT NULL",
                        (language,),
                    ).fetchall()
                ]
                if example:
                    check_duplicates(public, [sample], None)
                duplicate = check_duplicates(public, originals, semantic)
                provenance["outcome"] = "accepted"
                db.execute(
                    """UPDATE reading_modules SET status='accepted',accepted_at=now(),
                       candidate=NULL,public_module=%s,frozen_keys=%s,module_hash=%s,
                       passage_hashes=%s,semantic_clusters=%s,duplicate_checks=%s,provenance=%s
                       WHERE id=%s AND status='validating'""",
                    (
                        Jsonb(public.model_dump()),
                        Jsonb([k.model_dump() for k in candidate.private_answers]),
                        duplicate.module_hash,
                        duplicate.passage_hashes,
                        duplicate.clusters,
                        Jsonb(asdict(duplicate)),
                        Jsonb(provenance),
                        module_id,
                    ),
                )
            return GenerationResult(trace_id, module_id, tuple(reasons))
        except ReadingError as exc:
            reasons.append(str(exc))
            provenance.update(outcome="rejected", rejection_reasons=reasons.copy())
            db.execute(
                """UPDATE reading_modules SET status='rejected',provenance=%s,duplicate_checks=%s
                   WHERE id=%s""",
                (
                    Jsonb(provenance),
                    Jsonb({"outcome": str(exc), "semantic_status": exc.semantic_status})
                    if isinstance(exc, DuplicateRejection)
                    else None,
                    module_id,
                ),
            )
    return GenerationResult(trace_id, None, tuple(reasons or ["call_budget"]))
