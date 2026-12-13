"""Pre-generate, independently review, and freeze modules outside learner requests."""

from dataclasses import asdict, dataclass
from time import monotonic
from typing import Any, Protocol
from uuid import uuid4

from psycopg import Error as DatabaseError
from psycopg.types.json import Jsonb
from pydantic import ValidationError

from app.assessment.reading import configuration
from app.assessment.reading.assembly import (
    Assembly,
    assemble,
    assemble_review,
    enforce_preservation,
    repair_scope,
    slot_table,
)
from app.assessment.reading.contracts import (
    BLUEPRINT_VERSION,
    CONTRACT_VERSION,
    Candidate,
    PublicModule,
    Review,
)
from app.assessment.reading.defects import Defect, DraftFailure, schema_defects
from app.assessment.reading.draft_contracts import (
    DRAFT_VERSION,
    GenerationDraft,
    RefinementDraft,
    ReviewDraft,
)
from app.assessment.reading.duplicates import (
    DuplicateRejection,
    SemanticProvider,
    check_duplicates,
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
            return transport.complete(
                schema,
                operation,
                {key: value for key, value in data.items() if key != "_candidate_id"},
                system,
                config,
                self.metadata,
                adapt_schema=_strict_schema,
                reading_metadata=True,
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


def _config(ctx):
    blueprint = ctx.blueprint
    return {
        "language": ctx.language,
        "target_band": blueprint.target_band,
        "skill_version": ctx.skill_version,
        "blueprint_id": ctx.blueprint_id,
        "blueprint_version": ctx.blueprint_version,
        "draft_version": DRAFT_VERSION,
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
        "draft_contract_version": DRAFT_VERSION,
        "draft_contract_id": f"reading-{ctx.operation}-draft",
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


def _validation_defect(exc, stage, assembly: Assembly):
    return DraftFailure(Defect(stage, str(exc), assembly.entity(exc.entity)))


def _review_defects(review, assembly, error):
    if (
        error.entity is None
        and review.findings
        and str(error) == "review_" + review.findings[0].dimension
    ):
        return DraftFailure(
            *(
                Defect(
                    "review",
                    "review_" + finding.dimension,
                    assembly.entity(identifier) if identifier else "module",
                )
                for finding in review.findings
                for identifier in (finding.affected_ids or [None])
            )
        )
    return _validation_defect(error, "review", assembly)


def _check_bank_compatibility(db, config, module_id):
    row = db.execute(
        "SELECT reading_module_compatible(m, %s) AS compatible FROM reading_modules m WHERE id=%s",
        (config, module_id),
    ).fetchone()
    if not row or not row["compatible"]:
        raise DraftFailure(Defect("bank_acceptance", "configuration"))


def _approve(db, assembly, sample, semantic, provenance, config, module_id):
    candidate = assembly.candidate
    public = candidate.public
    try:
        with db.transaction():
            # Serialize acceptance per language so a concurrent candidate sees the same bank.
            db.execute(
                "SELECT pg_advisory_xact_lock(%s,%s)",
                (14270823, 1 if public.language == "en" else 2),
            )
            originals = [
                PublicModule.model_validate(row["public_module"])
                for row in db.execute(
                    "SELECT public_module FROM reading_modules WHERE language=%s "
                    "AND accepted_at IS NOT NULL",
                    (public.language,),
                ).fetchall()
            ]
            if sample:
                check_duplicates(public, [sample], None)
            duplicate = check_duplicates(public, originals, semantic)
            provenance["stages"].update(duplicate_check="passed", bank_acceptance="passed")
            changed = db.execute(
                """UPDATE reading_modules SET status='accepted',accepted_at=now(),
                   candidate=NULL,public_module=%s,frozen_keys=%s,module_hash=%s,
                   passage_hashes=%s,semantic_clusters=%s,duplicate_checks=%s,provenance=%s
                   WHERE id=%s AND status='validating'""",
                (
                    Jsonb(public.model_dump()),
                    Jsonb([key.model_dump() for key in candidate.private_answers]),
                    duplicate.module_hash,
                    duplicate.passage_hashes,
                    duplicate.clusters,
                    Jsonb(asdict(duplicate)),
                    Jsonb(provenance),
                    module_id,
                ),
            )
            if changed.rowcount != 1:
                raise DraftFailure(Defect("bank_acceptance", "bank_write_failed"))
            _check_bank_compatibility(db, config, module_id)
    except DatabaseError:
        raise DraftFailure(Defect("bank_acceptance", "bank_write_failed")) from None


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
    slots = slot_table(ctx, allocations)
    snapshot = Jsonb(configuration.current_config(language).model_dump(mode="json"))
    archived_example = next(
        (
            f
            for f in contexts["review"].instruction_fragments
            if f.role in {"duplicate_reference", "example"}
            and f.sources[0].endswith("-public.json")
        ),
        None,
    )
    sample = (
        PublicModule.model_validate_json(archived_example.content.split("\n", 1)[1])
        if archived_example
        else None
    )
    trace_id = str(uuid4())
    reasons: list[str] = []
    feedback: list[Defect] = []
    previous: GenerationDraft | None = None
    previous_assembly: Assembly | None = None
    previous_id: str | None = None
    permitted_scope: set[str] = set()
    review_findings: list[dict] = []
    calls = 0
    trace_calls: list[dict] = []
    trace_started = monotonic()
    for attempt in range(settings.reading_generation_attempts):
        if calls + 2 > settings.reading_max_calls_per_module:
            break
        scope = permitted_scope
        op: Operation = "refine" if scope else "generate"
        module_id = str(uuid4())
        provenance = {
            "trace_id": trace_id,
            "retry_count": attempt,
            "fixture": fixture,
            "routing_policy": configuration.CURRENT_ROUTING,
            "scoring_policy": configuration.CURRENT_SCORING,
            "competency_groups": ctx.blueprint.module_competency_groups,
            "calls": [],
            "stages": {},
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

        def ask(schema, operation, data):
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
                    {**_config(context), **data},
                    context.compile(families={f for row in allocations for f in row.families}),
                )
                call.update(model=model, usage=usage, outcome="returned")
                try:
                    output = schema.model_validate(raw)
                except ValidationError as exc:
                    errors = schema_defects(schema, exc, "draft_schema")
                    call["schema_errors"] = [
                        {"path": item.path, "type": item.observed} for item in errors
                    ]
                    call.update(outcome="schema_validation", validation_failure="schema_validation")
                    raise DraftFailure(*errors) from None
                provenance["stages"][f"{operation}_draft"] = "passed"
                return output
            except ProviderError as exc:
                call.update(exc.metadata, outcome=exc.code)
                stage = "provider_transport"
                if exc.code == "invalid_json":
                    stage = "json_decoding"
                elif isinstance(content, ConfiguredContent) and content.metadata.get(
                    "response_json_decoded"
                ):
                    stage = "draft_schema"
                raise DraftFailure(Defect(stage, exc.code)) from None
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

        def record_failure(exc):
            items = [defect.record() for defect in exc.defects]
            call = trace_calls[-1]
            call["defects"] = items
            call["failure_stage"] = exc.defects[0].stage
            call["validation_failure"] = str(exc)
            provenance["stages"][exc.defects[0].stage] = "failed"

        def finalize(outcome):
            provenance.update(
                outcome=outcome,
                trace_usage=summarize(trace_calls),
                trace_time_to_complete_ms=round((monotonic() - trace_started) * 1000),
            )

        draft = None
        result = None
        reviewer_response_failed = False
        findings: list[dict] = []
        try:
            details: dict[str, Any] = {
                "_candidate_id": module_id,
                "slots": slots,
                "previous_content": list(previous_content),
            }
            if feedback:
                details["defects"] = [defect.record() for defect in feedback]
            if op == "refine":
                assert previous is not None
                details.update(
                    previous_draft=previous.model_dump(),
                    repair_scope=sorted(scope),
                    blind_findings=review_findings,
                )
            schema = RefinementDraft if op == "refine" else GenerationDraft
            draft = ask(schema, op, details)
            if op == "refine":
                assert previous is not None
                enforce_preservation(previous, draft, scope)
            original = previous_assembly if op == "refine" else None
            try:
                result = assemble(
                    draft,
                    ctx,
                    slots,
                    module_id,
                    previous=original,
                    previous_draft=previous if op == "refine" else None,
                    replaces=previous_id if op == "refine" else None,
                )
            except ValidationError as exc:
                raise DraftFailure(*schema_defects(Candidate, exc, "canonical_schema")) from None
            provenance["stages"].update(
                reference_resolution="passed", assembly="passed", canonical_schema="passed"
            )
            candidate = result.candidate
            db.execute(
                "UPDATE reading_modules SET status='validating',candidate=%s WHERE id=%s",
                (Jsonb(candidate.model_dump()), module_id),
            )
            try:
                if op != "refine" or original is not None:
                    _check_refinement(original.candidate if original else None, candidate)
                elif candidate.generation.replaces_candidate_id != previous_id:
                    raise ReadingError("refinement_lineage")
                validate_candidate(candidate, ctx, allocations)
            except ReadingError as exc:
                raise _validation_defect(exc, "educational_validation", result) from None
            provenance["stages"]["educational_validation"] = "passed"
            if op == "refine":
                provenance["stages"]["refinement"] = "validated"
            projection = result.public_projection()
            for review_attempt in range(2):
                try:
                    review_draft = ask(ReviewDraft, "review", {"public": projection})
                    try:
                        review = assemble_review(review_draft, result)
                    except ValidationError as exc:
                        raise DraftFailure(
                            *schema_defects(Review, exc, "canonical_schema")
                        ) from None
                except DraftFailure as exc:
                    record_failure(exc)
                    if (
                        review_attempt == 0
                        and calls < settings.reading_max_calls_per_module
                        and str(exc) not in PERMANENT_ERRORS
                    ):
                        continue
                    reviewer_response_failed = True
                    raise
                break
            db.execute(
                "UPDATE reading_modules SET blind_review=%s WHERE id=%s",
                (Jsonb(review.model_dump()), module_id),
            )
            provenance["stages"]["review_assembly"] = "passed"
            try:
                validate_review(candidate, review)
            except ReadingError as exc:
                findings = [
                    {
                        "dimension": item.dimension,
                        "affected": item.affected,
                        "reason": item.reason[:300],
                    }
                    for item in review_draft.findings[:8]
                ]
                raise _review_defects(review, result, exc) from None
            provenance["stages"]["review"] = "passed"
            finalize("accepted")
            _approve(db, result, sample, semantic, provenance, snapshot, module_id)
            return GenerationResult(trace_id, module_id, tuple(reasons))
        except (DraftFailure, DuplicateRejection) as exc:
            error = (
                DraftFailure(Defect("duplicate_check", str(exc)))
                if isinstance(exc, DuplicateRejection)
                else exc
            )
            reasons.append(str(error))
            record_failure(error)
            finalize("rejected")
            provenance.update(
                rejection_reasons=reasons.copy(),
                defects=[defect.record() for defect in error.defects],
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
            if reviewer_response_failed or str(exc) in PERMANENT_ERRORS:
                break
            permitted = {"reference_resolution", "educational_validation", "review", "refinement"}
            if error.defects[0].stage == "refinement" or (op == "refine" and draft is None):
                # Keep the last trusted source when the attempted replacement drifted.
                feedback = [*feedback, *error.defects][:8]
                continue
            if draft is not None and all(
                defect.stage in permitted and defect.entity is not None for defect in error.defects
            ):
                previous, previous_assembly, previous_id = draft, result, module_id
                permitted_scope = repair_scope(list(error.defects), slots)
                review_findings = findings
            else:
                previous, previous_assembly, previous_id, review_findings = None, None, None, []
                permitted_scope = set()
            feedback = list(error.defects)
    return GenerationResult(trace_id, None, tuple(reasons or ["call_budget"]))
