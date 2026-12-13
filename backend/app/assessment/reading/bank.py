"""Pre-generate, independently review, and freeze modules outside learner requests."""

from dataclasses import asdict, dataclass
from time import monotonic
from typing import Any, Protocol
from uuid import uuid4

from psycopg.types.json import Jsonb
from pydantic import ValidationError

from app.assessment.reading import configuration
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
from app.assessment.reading.fixtures import ReadingFixture
from app.assessment.reading.skill import Operation, load_blueprint_contexts, select_allocations
from app.assessment.reading.text import ReadingError, require
from app.assessment.reading.validation import validate_candidate, validate_review
from app.assessment.text_ai import transport
from app.assessment.text_ai.configuration import (
    PERMANENT_ERRORS,
    ProviderError,
    reading_providers,
    resolve_reading,
)
from app.assessment.text_ai.usage import summarize
from app.config import get_settings

SCHEMA_IDS = dict(
    generate="reading-module-candidate",
    refine="reading-module-candidate",
    review="reading-module-review",
)


class ContentProvider(Protocol):
    def complete(self, schema, operation, data, system) -> tuple[dict, str, dict]: ...


def structured_schema(model):
    return _strict_schema(model.model_json_schema())


def _strict_schema(schema):
    """Adapt Pydantic's discriminated unions to the strict transport subset."""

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

    return adapt(schema)


class ConfiguredContent:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.fixture = ReadingFixture()
        self.metadata: dict[str, Any] = {}

    def complete(self, schema, operation, data, system):
        self.metadata = {}
        try:
            config = resolve_reading(self.settings, operation)
            self.metadata.update(config.metadata(), request_attempted=False)
            fixture_operations = reading_providers(self.settings)
            if "fixture" in fixture_operations and len(fixture_operations) > 1:
                raise ProviderError("configuration", "mixed_fixture_operations")
            if config.provider == "fixture":
                self.metadata["actual_model"] = config.model
                return self.fixture.complete(operation, data), config.model, {}
            if schema is Candidate and config.output_mode == "prompt_json":
                system += (
                    "\n\nKeep the candidate envelope nested. Put language, target_band, "
                    "blueprint_id, blueprint_version, passages, scoring_units and groups "
                    "inside public. Put the eight private_answers alongside public. For "
                    "SHORT_ANSWER and SENTENCE_COMPLETION, answer is an array of extracts, "
                    "even for a single extract. For the other families use the exact "
                    "selected ID or TRUE/FALSE/NOT_GIVEN code as specified by the family. "
                    "For REFERENCE_IDENTIFICATION, response.expression is a span object "
                    "with id, passage_id, paragraph_id, start, end and text. Include "
                    "required nullable fields with explicit null values when unused."
                )
            return transport.complete(
                schema,
                operation,
                data,
                system,
                config,
                self.metadata,
                adapt_schema=_strict_schema,
            )
        except ProviderError as exc:
            self.metadata.update(exc.metadata)
            if exc.parameter:
                self.metadata["error_parameter"] = exc.parameter
            raise


# Older operators and tests can keep importing the original public name.
OpenAIContent = ConfiguredContent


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
    contexts = load_blueprint_contexts(language, blueprint_id, BLUEPRINT_VERSION)
    ctx = contexts["generate"]
    allocations = select_allocations(ctx.blueprint, randomize=True)
    trace_id = str(uuid4())
    reasons: list[str] = []
    last: Candidate | None = None
    last_review: Review | None = None
    calls = 0
    trace_calls: list[dict] = []
    trace_started = monotonic()
    for attempt in range(settings.reading_generation_attempts):
        if calls + 2 > settings.reading_max_calls_per_module:
            break
        module_id = str(uuid4())
        op: Operation = "generate" if last is None else "refine"
        provenance = {
            "trace_id": trace_id,
            "retry_count": attempt,
            "fixture": fixture,
            "routing_policy": configuration.CURRENT_ROUTING,
            "scoring_policy": configuration.CURRENT_SCORING,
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
            call = {
                **_trace(context),
                "request_attempted": False,
                "retry_count": sum(item["operation"] == operation for item in trace_calls),
            }
            provenance["calls"].append(call)
            trace_calls.append(call)
            start = monotonic()
            try:
                raw, model, usage = content.complete(
                    schema,
                    operation,
                    {**_config(context, allocations), **data},
                    context.compile(omit_example=omit_example),
                )
                call.update(model=model, usage=usage)
                try:
                    output = schema.model_validate(raw)
                except ValidationError as exc:
                    errors = exc.errors(
                        include_url=False, include_context=False, include_input=False
                    )
                    # The final path segment of an extra field comes from the response.
                    call["schema_errors"] = [
                        {
                            "path": error["loc"][:-1]
                            if error["type"] == "extra_forbidden"
                            else error["loc"],
                            "type": error["type"],
                        }
                        for error in errors[:8]
                    ]
                    raise
                call["outcome"] = "returned"
                return output
            except (ValidationError, ValueError, KeyError, TypeError, IndexError, AttributeError):
                code = (
                    "schema_validation"
                    if isinstance(content, ConfiguredContent)
                    else "invalid_output"
                )
                call.update(outcome=code, validation_failure="schema_validation")
                raise ReadingError(code) from None
            except ProviderError as exc:
                call.update(exc.metadata, outcome=exc.code)
                if exc.code in ("invalid_json", "invalid_output"):
                    call["validation_failure"] = exc.code
                raise ReadingError(exc.code) from None
            finally:
                if isinstance(content, ConfiguredContent):
                    call.update(content.metadata)
                if call.get("provider") == "fixture":
                    provenance["fixture"] = True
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
            elif trace_calls and trace_calls[-1].get("schema_errors"):
                details["previous_schema_errors"] = trace_calls[-1]["schema_errors"]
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
                provenance.update(
                    outcome="accepted",
                    trace_usage=summarize(trace_calls),
                    trace_time_to_complete_ms=round((monotonic() - trace_started) * 1000),
                )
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
            if trace_calls and trace_calls[-1]["outcome"] == "returned":
                trace_calls[-1]["validation_failure"] = str(exc)
            provenance.update(
                outcome="rejected",
                rejection_reasons=reasons.copy(),
                trace_usage=summarize(trace_calls),
                trace_time_to_complete_ms=round((monotonic() - trace_started) * 1000),
            )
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
            if str(exc) in PERMANENT_ERRORS:
                break
    return GenerationResult(trace_id, None, tuple(reasons or ["call_budget"]))
