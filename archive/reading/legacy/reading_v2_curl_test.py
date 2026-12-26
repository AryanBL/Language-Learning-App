#!/usr/bin/env python3
"""Run the legacy 1.1.0 English screening diagnostic or replay saved completions.

Use the backend Python environment. Live mode has a two-inference-POST budget.
Replay takes an artifact directory and writes a separate report without networking.
"""

import argparse
import datetime as dt
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time
from collections import Counter
from copy import deepcopy
from decimal import Decimal, InvalidOperation
from types import SimpleNamespace
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent
BASE = "https://openrouter.ai/api/v1"

# The direct two-POST mode keeps its legacy screening scope.
SCREENING = {
    "operation": "generate",
    "language": "en",
    "target_band": None,
    "skill_version": "1.1.0",
    "blueprint_id": "screening",
    "blueprint_version": "1.0.0",
    "draft_version": "1.0.0",
    "previous_content": [],
}


class Blocked(Exception):
    def __init__(self, message, code="configuration"):
        super().__init__(message)
        self.code = code


def require(condition, message, code="configuration"):
    if not condition:
        raise Blocked(message, code)


def zero(value):
    try:
        return value is not None and not isinstance(value, bool) and Decimal(str(value)) == 0
    except (InvalidOperation, ValueError):
        return False


def load_key(env_file):
    key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not key and env_file.is_file():
        for line in env_file.read_text(encoding="utf-8-sig").splitlines():
            m = re.match(r"^\s*(?:export\s+)?OPENROUTER_API_KEY\s*=\s*(.*)$", line)
            if m:
                value = m[1].strip()
                if value.startswith(('"', "'")):
                    end = value.find(value[0], 1)
                    require(end > 0, "Unclosed quoted API key in .env")
                    key = value[1:end]
                else:
                    key = re.split(r"\s+#", value, maxsplit=1)[0].strip()
    require(
        key and re.fullmatch(r"[A-Za-z0-9._\-]+", key),
        "Set a valid OPENROUTER_API_KEY in the process environment or .env.",
    )
    return key


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_file(path):
    if not path.is_file():
        raise Blocked(f"Missing artifact {path.name}", "missing_artifact")
    return json.loads(path.read_text(encoding="utf-8-sig"))


def schema_mode(body):
    format_ = body.get("response_format", {})
    if format_.get("type") == "json_schema":
        return "strict_json_schema" if format_["json_schema"].get("strict") else "json_schema"
    return format_.get("type", "prompt_json")


def load_allocation(packet):
    from app.assessment.reading.assembly import slot_table
    from app.assessment.reading.skill import Allocation, load_reading_skill

    require(
        packet.get("operation") == "generate" and not packet.get("segment"),
        "Replay requires a full generation request",
        "unsupported_artifact",
    )
    ctx = load_reading_skill(
        "generate",
        packet["language"],
        packet["blueprint_id"],
        packet["blueprint_version"],
        skill_version=packet["skill_version"],
    )
    allocations = [
        Allocation(
            genre=p["genre"],
            topic=p["topic"],
            families=[q["family"] for q in p["questions"]],
            competencies=[q["competency"] for q in p["questions"]],
        )
        for p in packet["slots"]
    ]
    slots = slot_table(ctx, allocations)
    require(
        packet["target_band"] == ctx.blueprint.target_band,
        "Saved target band differs from the versioned blueprint",
        "artifact_configuration",
    )
    for saved, resolved in zip(packet["slots"], slots, strict=True):
        # The legacy capture omitted inherited word limits. Existing fields,
        # including the complete question plan, must agree with the saved version.
        require(
            all(resolved.get(field) == value for field, value in saved.items()),
            f"Saved allocation differs from its blueprint at {saved['slot']}",
            "artifact_configuration",
        )
    return ctx, allocations, slots


def slot_diagnostics(raw, slots):
    question_passages = {q["slot"]: p["slot"] for p in slots for q in p["questions"]}
    result = {}
    for field, expected in (
        ("passages", {p["slot"]: p for p in slots}),
        ("questions", {q["slot"]: q for p in slots for q in p["questions"]}),
    ):
        source = raw.get(field, [])
        if isinstance(source, dict):
            rows = list(source.items())
        elif isinstance(source, list):
            rows = [(None, item) for item in source]
        else:
            rows = []
        refs = []
        conflicts = []
        missing_ids = []
        mismatches = []
        for index, (key, item) in enumerate(rows):
            row = item if isinstance(item, dict) else {}
            embedded = row.get("slot")
            ref = key if key is not None else embedded
            if isinstance(ref, str):
                refs.append(ref)
            if "slot" not in row:
                missing_ids.append(key if key is not None else index)
            elif key is not None and embedded != key:
                conflicts.append({"key": key, "embedded": embedded})
            if isinstance(ref, str) and ref in expected:
                assignments = dict(expected[ref])
                if field == "questions" and "passage" in row:
                    assignments["passage"] = question_passages[ref]
                if "group" not in row and not str(row.get("family", "")).startswith("MATCHING_"):
                    assignments.pop("group", None)
                for name in ("family", "group", "passage"):
                    if name in assignments and row.get(name) != assignments[name]:
                        mismatches.append(
                            {
                                "slot": ref,
                                "field": name,
                                "expected": assignments[name],
                                "actual": row.get(name),
                            }
                        )
        result[field] = {
            "expected_order": list(expected),
            "observed_order": refs,
            "count": len(rows),
            "missing": sorted(expected.keys() - set(refs)),
            "unexpected": sorted(set(refs) - expected.keys()),
            "duplicates": sorted(ref for ref, count in Counter(refs).items() if count > 1),
            "missing_embedded_ids": missing_ids,
            "conflicting_ids": conflicts,
            "mismatches": mismatches,
        }
    return result


def changed_paths(before, after, path=()):
    if before == after:
        return []
    if isinstance(before, dict) and isinstance(after, dict):
        return [
            change
            for key in sorted(before.keys() | after.keys())
            for change in (
                [(*path, key)]
                if key not in before or key not in after
                else changed_paths(before[key], after[key], (*path, key))
            )
        ]
    if isinstance(before, list) and isinstance(after, list) and len(before) == len(after):
        return [
            change
            for index, (left, right) in enumerate(zip(before, after, strict=True))
            for change in changed_paths(left, right, (*path, index))
        ]
    return [path]


def wire_schema(model, slots, *, review=False, public=(), profile):
    from app.assessment.reading import bank

    questions = public if review else [q for p in slots for q in p["questions"]]
    return bank._strict_schema(
        bank._slot_schema(
            model.model_json_schema(),
            questions,
            review=review,
            passages=() if review else slots,
            word_pattern=profile.per_paragraph_word_limits,
            sentence_evidence=profile.require_sentence_ids,
        ),
        keep_constraints=True,
    )


def reasoning_preflight(info, endpoint, effort):
    params = endpoint.get("supported_parameters")
    if isinstance(params, list) and "reasoning" not in params:
        raise Blocked("Endpoint does not advertise reasoning control", "reasoning_unsupported")
    reasoning = info.get("reasoning")
    efforts = reasoning.get("supported_efforts") if isinstance(reasoning, dict) else None
    if isinstance(efforts, list) and effort not in efforts:
        raise Blocked(
            "Requested effort is absent from the advertised effort list", "reasoning_unsupported"
        )
    require(
        isinstance(params, list) and isinstance(efforts, list),
        "Reasoning effort not verified by provider metadata",
        "reasoning_unverified",
    )


def transport_failure(curl_exit, http_status):
    if curl_exit:
        return "dns_failure" if curl_exit == 6 else "network_failure"
    return {402: "payment_required", 404: "provider_unavailable", 429: "rate_limit"}.get(
        http_status,
        "provider_http_error",
    )


def revision():
    git = shutil.which("git")
    if git:
        result = subprocess.run(
            [git, "rev-parse", "HEAD"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode == 0:
            return result.stdout.strip()
    return None


class Runner:
    def __init__(self, args):
        self.args = args
        self.folder = args.output_dir
        self.key = None
        self.requests = Counter()
        self.stages = {}
        self.active = "configuration"
        self.status = "FAILED / BLOCKED"
        self.events = []
        self.info = {
            "production_revision": revision(),
            "script_sha256": hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
        }

    def start(self, stage):
        self.active = stage

    def passed(self, details=None):
        self.stages[self.active] = {"passed": True, "details": details}

    def curl(self, method, url, *, auth=False, body=None, label=None, timeout=30):
        require(url.startswith(BASE + "/"), "Unexpected endpoint")
        operation = label or "preflight"
        if method == "POST":
            require(self.posts < 2, "Two-POST budget exhausted", "budget_exhausted")
        output = self.folder / (label + ".response.json" if label else ".metadata.tmp")
        command = [
            "curl",
            "--disable",
            "--config",
            "-",
            "--silent",
            "--show-error",
            "--proto",
            "=https",
            "--connect-timeout",
            "10",
            "--max-time",
            str(timeout),
            "--request",
            method,
            "--header",
            "Accept: application/json",
            "--output",
            str(output),
            "--write-out",
            "%{http_code}",
            url,
        ]
        if body is not None:
            request_path = self.folder / (label + ".request.json")
            write_json(request_path, body)
            command += [
                "--header",
                "Content-Type: application/json",
                "--data-binary",
                "@" + str(request_path),
            ]
        config = f'header = "Authorization: Bearer {self.key}"\n' if auth else ""
        start = time.monotonic()
        self.requests[operation] += 1
        proc = subprocess.run(command, input=config, text=True, capture_output=True, check=False)
        status = int(proc.stdout) if proc.stdout.isdigit() else 0
        raw = output.read_text(encoding="utf-8", errors="replace") if output.exists() else ""
        if self.key:
            raw = raw.replace(self.key, "[REDACTED]")
        if label:
            output.write_text(raw, encoding="utf-8")
        elif output.exists():
            output.unlink()
        self.events.append(
            {
                "operation": operation,
                "http_status": status,
                "curl_exit": proc.returncode,
                "latency_seconds": round(time.monotonic() - start, 3),
            }
        )
        require(
            not proc.returncode and status == 200,
            f"{operation} failed with cURL exit {proc.returncode} and HTTP {status}",
            transport_failure(proc.returncode, status),
        )
        return raw

    @property
    def posts(self):
        return self.requests["01-generation"] + self.requests["02-review"]

    def preflight(self, body, remaining_needed):
        self.start("generation preflight" if remaining_needed == 2 else "review preflight")
        model, route = body["model"], body["provider"]["only"][0]
        require(re.fullmatch(r"[\w.\-]+/[\w.\-]+:free", model), "Explicit :free model ID required")
        require(re.fullmatch(r"[\w.\-/]+", route), "Named upstream route required")
        catalog = json.loads(self.curl("GET", BASE + "/models"))
        model_path = "/".join(quote(part, safe="") for part in model.split("/"))
        endpoints = json.loads(self.curl("GET", f"{BASE}/models/{model_path}/endpoints"))
        account = json.loads(self.curl("GET", BASE + "/key", auth=True))
        info = next((x for x in catalog["data"] if x["id"] == model), None)
        endpoint = next((x for x in endpoints["data"]["endpoints"] if x["tag"] == route), None)
        require(
            info is not None and endpoint is not None,
            "Selected free model/route not found",
            "provider_unavailable",
        )
        for row in (info, endpoint):
            price = row.get("pricing", {})
            require(
                all(zero(price.get(k)) for k in ("prompt", "completion")),
                "Model or endpoint pricing not verified zero",
                "payment_required",
            )
            optional_prices = (
                "request",
                "internal_reasoning",
                "input_cache_read",
                "input_cache_write",
            )
            require(
                all(zero(price[k]) for k in optional_prices if price.get(k) is not None),
                "Additional pricing is not zero",
                "payment_required",
            )
        reasoning_preflight(info, endpoint, body["reasoning"]["effort"])
        require(
            {"temperature", "max_tokens", "structured_outputs"}
            <= set(endpoint["supported_parameters"]),
            "Endpoint lacks required advertised parameters",
            "capability_unsupported",
        )
        ceiling = endpoint.get("max_completion_tokens")
        require(not ceiling or body["max_tokens"] <= int(ceiling), "Invalid completion limit")
        remaining = account["data"].get("free_model_daily_requests", {}).get("remaining")
        require(
            type(remaining) is int and remaining >= remaining_needed,
            "Not enough verified free quota",
            "quota_exhausted",
        )
        self.passed(
            {"reasoning": "requested effort advertised", "remaining_free_requests": remaining}
        )

    def decode(self, raw, body, label, http_status):
        from app.assessment.text_ai.capabilities import GENERIC_CHAT
        from app.assessment.text_ai.configuration import ProviderError
        from app.assessment.text_ai.transport import _response
        from app.config import Settings
        from jsonschema import Draft202012Validator
        from referencing import Registry
        from referencing.exceptions import Unresolvable

        self.start(f"{label} response execution")
        mode = schema_mode(body)
        config = SimpleNamespace(
            provider="openrouter",
            capability=GENERIC_CHAT,
            settings=Settings.model_construct(),
            pricing=None,
            output_mode=mode,
            web_search=False,
        )
        metadata = {}
        try:
            draft, _, _ = _response(
                config,
                raw,
                http_status,
                metadata,
                "GenerationDraft",
                reading_metadata=True,
            )
        except ProviderError as exc:
            if exc.code == "invalid_json":
                self.passed()
                self.start(f"{label} JSON decoding")
            raise Blocked(exc.code, exc.code) from exc
        finally:
            self.info[f"{label}_provider_response"] = metadata
        reported_cost = (json.loads(raw).get("usage") or {}).get("cost")
        require(
            reported_cost is None or zero(reported_cost),
            "Provider reported nonzero inference cost",
            "payment_required",
        )
        self.passed()
        self.start(f"{label} JSON decoding")
        self.passed()
        wire = body.get("response_format", {}).get("json_schema")
        if wire:
            self.start(f"{label} transmitted schema")
            try:
                # Saved schemas can be untrusted. Resolve only in-document definitions.
                validator = Draft202012Validator(wire["schema"], registry=Registry())
                errors = list(validator.iter_errors(draft))
            except Unresolvable as exc:
                raise Blocked(
                    "Saved schema refers to an unavailable definition", "invalid_artifact_schema"
                ) from exc
            self.stages[f"{label} transmitted schema"] = {
                "passed": not errors,
                "details": [
                    {"path": list(error.absolute_path), "rule": error.validator}
                    for error in errors[:8]
                ],
            }
        return draft

    def generation(self, raw, body, packet, context, *, http_status=200):
        from app.assessment.reading import bank
        from app.assessment.reading.assembly import assemble, check_draft_allocation
        from app.assessment.reading.skill import FLEXIBLE_SKILLS, SCOPED_SKILLS
        from pydantic import ValidationError

        ctx, allocations, slots = context
        draft = self.decode(raw, body, "generation", http_status)
        self.info["slots_on_wire"] = slot_diagnostics(draft, slots)
        self.start("generation shape and draft repair")
        records = []
        shaped = draft
        wire = body.get("response_format", {}).get("json_schema", {}).get("schema", {})
        keyed = wire.get("properties", {}).get("questions", {}).get("type") == "object"
        if keyed and ctx.skill_version in FLEXIBLE_SKILLS:
            shaped = bank._normalize_generate_shape(shaped, slots, records=records)
        shaped = bank._unpack_generation_slots(shaped, slots, records=records)
        repaired = bank._repair_draft(deepcopy(shaped), records=records)
        provenance = {"normalizations": records}
        self.info["slots_after_normalization"] = slot_diagnostics(repaired, slots)
        self.passed(
            {
                "records": records,
                "shape_paths": changed_paths(draft, shaped),
                "repair_paths": changed_paths(shaped, repaired),
            }
        )
        self.start("generation draft schema")
        timed = packet["draft_version"] == "2.0.0"
        phased = ctx.skill_version in SCOPED_SKILLS
        require(
            packet["draft_version"] in ("1.0.0", "2.0.0")
            and timed == (ctx.blueprint_version == "2.0.0"),
            "Draft version does not match the saved blueprint",
            "artifact_configuration",
        )
        schema = (
            bank.scoped.Generation230
            if phased
            else (bank.timed.Generation if timed else bank.GenerationDraft)
        )
        typed = bank._validate_response(schema, repaired, records=records)
        self.passed()
        self.start("allocation validation")
        check_draft_allocation(typed, slots)
        self.passed()
        self.start("canonical projection and evidence binding")
        try:
            assembly = assemble(typed, ctx, slots, "curl-diagnostic")
        except ValidationError as exc:
            raise bank.DraftFailure(
                *bank.schema_defects(bank.Candidate, exc, "canonical_schema")
            ) from None
        self.passed()
        self.start("deterministic assessment validation")
        assembly = bank._validate_assembly(assembly, ctx, allocations, provenance, "generate")
        bank._check_refinement(None, assembly.candidate)
        self.passed({"normalizations": records})
        public = bank._review_projection(assembly, ctx.skill_version)
        write_json(self.folder / "public-projection.json", public)
        self.status = "LOCALLY VALIDATED / AWAITING INDEPENDENT REVIEW"
        return assembly, public

    def review(self, raw, body, assembly, public, skill_version, *, http_status=200):
        from app.assessment.reading import bank
        from app.assessment.reading.skill import SCOPED_SKILLS

        profile = bank.for_skill(skill_version)
        draft = self.decode(raw, body, "review", http_status)
        self.start("independent review")
        normalized = bank._unpack_slots(draft, "units", public["questions"], "question")
        normalized = bank._repair_draft(deepcopy(normalized), public)
        schema = bank._review_schema(
            profile,
            phased=skill_version in SCOPED_SKILLS,
            v3=assembly.candidate.public.blueprint_version == "2.0.0",
        )
        typed = bank._validate_response(schema, normalized)
        bank._check_review_contract(typed, profile)
        review = bank._assemble_review(typed, assembly, skill_version, {})
        try:
            bank.validate_review(assembly.candidate, review)
        except bank.ReadingError as exc:
            raise bank._validation_defect(exc, "independent_review", assembly) from None
        self.passed()
        self.status = "PASS (local diagnostic and independent review)"

    def body(self, operation, ctx, packet, schema):
        system = ctx.compile(omit_example=True)
        if operation == "generate":
            system += (
                "\nReturn passages and questions as objects keyed by the exact allocated slot. "
                "Each key and embedded slot must agree. Include every allocated slot exactly once. "
                "Keep each question's allocated family, passage and required matching group."
            )
        else:
            system += "\nReturn units keyed by the exact public question slot."
        body = {
            "model": self.args.model,
            "max_tokens": self.args.max_tokens,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": json.dumps(packet, ensure_ascii=False)},
            ],
            "provider": {
                "only": [self.args.route],
                "require_parameters": True,
                "allow_fallbacks": False,
                "max_price": {"prompt": 0, "completion": 0, "request": 0},
            },
            "reasoning": {
                "effort": self.args.generation_effort
                if operation == "generate"
                else self.args.review_effort
            },
            "response_format": {
                "type": "json_schema",
                "json_schema": {
                    "name": "GenerationDraft" if operation == "generate" else "ReviewDraft",
                    "strict": True,
                    "schema": schema,
                },
            },
        }
        if operation == "generate":
            body["temperature"] = self.args.temperature
        return body

    def set_configuration(self, packet, body):
        from app.assessment.reading.profiles import for_skill

        self.info.update(
            {
                key: packet.get(key)
                for key in (
                    "skill_version",
                    "blueprint_id",
                    "blueprint_version",
                    "draft_version",
                    "target_band",
                    "language",
                )
            }
        )
        self.info.update(
            validation_profile=for_skill(packet["skill_version"]).skill_version,
            assessment_policy_version=packet.get("assessment_policy_version", "unrecorded"),
            schema_mode=schema_mode(body),
            generation_mode=packet.get("segment") or "full",
            requested_model=body["model"],
            requested_routes=body.get("provider", {}).get("only"),
        )

    def replay(self, source):
        self.start("artifact loading")
        self.info["source"] = str(source.resolve())
        generation_body = load_file(source / "01-generation.request.json")
        raw = (source / "01-generation.response.json").read_bytes()
        historical = load_file(source / "results.json")
        event = next((event for event in historical if event["operation"] == "01-generation"), None)
        require(
            event and type(event.get("http_status")) is int,
            "Generation HTTP status is missing from results.json",
            "missing_artifact",
        )
        curl_exit = event.get("curl_exit", 0)
        require(
            curl_exit == 0,
            "Recorded cURL request failed",
            transport_failure(curl_exit, event["http_status"]),
        )
        self.passed()
        self.start("configuration")
        packet = json.loads(
            next(
                message["content"]
                for message in generation_body["messages"]
                if message["role"] == "user"
            )
        )
        self.set_configuration(packet, generation_body)
        context = load_allocation(packet)
        self.passed()
        assembly, public = self.generation(
            raw,
            generation_body,
            packet,
            context,
            http_status=event["http_status"],
        )
        review_event = next(
            (event for event in historical if event["operation"] == "02-review"), None
        )
        review_files = [source / f"02-review.{kind}.json" for kind in ("request", "response")]
        if review_event or any(path.exists() for path in review_files):
            self.start("review artifact loading")
            body = load_file(review_files[0])
            review_packet = json.loads(
                next(
                    message["content"] for message in body["messages"] if message["role"] == "user"
                )
            )
            require(
                review_packet["public"] == public
                and all(
                    review_packet[key] == packet[key]
                    for key in (
                        "language",
                        "skill_version",
                        "blueprint_id",
                        "blueprint_version",
                    )
                ),
                "Saved review input differs from canonical blind review input",
                "review_input_mismatch",
            )
            require(
                review_event and type(review_event.get("http_status")) is int,
                "Review HTTP status is missing from results.json",
                "missing_artifact",
            )
            self.passed()
            self.review(
                review_files[1].read_bytes(),
                body,
                assembly,
                public,
                packet["skill_version"],
                http_status=review_event["http_status"],
            )

    def run(self, offline_capture):
        from app.assessment.reading import bank
        from app.assessment.reading.assembly import slot_table
        from app.assessment.reading.skill import load_reading_skill, select_allocations

        packet = dict(SCREENING)
        ctx = load_reading_skill(
            "generate",
            packet["language"],
            packet["blueprint_id"],
            packet["blueprint_version"],
            skill_version=packet["skill_version"],
        )
        allocations = select_allocations(ctx.blueprint)
        slots = slot_table(ctx, allocations)
        context = ctx, allocations, slots
        profile = bank.for_skill(ctx.skill_version)
        packet["slots"] = slots
        schema = wire_schema(bank.GenerationDraft, slots, profile=profile)
        generation_body = self.body("generate", ctx, packet, schema)
        self.set_configuration(packet, generation_body)
        self.passed()
        if offline_capture:
            capture = load_file(offline_capture)
            require(
                capture.get("live_inference_requests") == 0, "Offline capture must be a fixture"
            )
            raw = json.dumps(capture["calls"][0]["fixture_response"])
            write_json(self.folder / "01-generation.request.json", generation_body)
        else:
            self.preflight(generation_body, 2)
            self.start("generation HTTP")
            raw = self.curl(
                "POST",
                BASE + "/chat/completions",
                auth=True,
                body=generation_body,
                label="01-generation",
                timeout=180,
            )
            self.passed()
        assembly, public = self.generation(raw, generation_body, packet, context)
        review_packet = {
            key: value for key, value in packet.items() if key not in {"slots", "previous_content"}
        }
        review_packet.update(operation="review", public=public)
        review_ctx = load_reading_skill(
            "review",
            ctx.language,
            ctx.blueprint_id,
            ctx.blueprint_version,
            skill_version=ctx.skill_version,
        )
        schema = wire_schema(
            bank.ReviewDraft, (), review=True, public=public["questions"], profile=profile
        )
        review_body = self.body("review", review_ctx, review_packet, schema)
        if offline_capture:
            raw = json.dumps(capture["calls"][1]["fixture_response"])
            write_json(self.folder / "02-review.request.json", review_body)
        else:
            self.preflight(review_body, 1)
            self.start("review HTTP")
            raw = self.curl(
                "POST",
                BASE + "/chat/completions",
                auth=True,
                body=review_body,
                label="02-review",
                timeout=240,
            )
            self.passed()
        self.review(raw, review_body, assembly, public, ctx.skill_version)

    def report(self):
        for stage in (
            "generation response execution",
            "generation JSON decoding",
            "generation transmitted schema",
            "generation shape and draft repair",
            "generation draft schema",
            "allocation validation",
            "canonical projection and evidence binding",
            "deterministic assessment validation",
            "independent review",
        ):
            self.stages.setdefault(stage, {"passed": None, "details": "not executed"})
        budget = {
            "preflight": self.requests["preflight"],
            "generation": self.requests["01-generation"],
            "review": self.requests["02-review"],
            "total": self.requests.total(),
            "unused_post_budget": 2 - self.posts,
        }
        payload = {
            "mode": "replay"
            if self.args.replay
            else "live"
            if self.args.live
            else "offline capture",
            "status": self.status,
            "configuration": self.info,
            "http_attempts": budget,
            "stages": self.stages,
            "requests": self.events,
        }
        serialized = json.dumps(payload, ensure_ascii=False, indent=2)
        if self.key:
            serialized = serialized.replace(self.key, "[REDACTED]")
        (self.folder / "results.json").write_text(serialized + "\n", encoding="utf-8")
        stages = [
            "| Stage | Passed | Failure code | Details |",
            "| --- | --- | --- | --- |",
        ]
        for stage, outcome in self.stages.items():
            detail = json.dumps(outcome.get("details"), ensure_ascii=False).replace("|", "\\|")
            stages.append(
                f"| {stage} | {outcome['passed']} | {outcome.get('code', '')} | {detail} |"
            )
        narrative = [
            "# Reading diagnostic cURL report",
            "",
            f"**{self.status}**",
            "",
            f"Mode is {payload['mode']}. Attempted HTTP requests total {budget['total']}. "
            f"Preflight {budget['preflight']}, generation {budget['generation']}, review "
            f"{budget['review']}. Unused inference POST budget {budget['unused_post_budget']}.",
            "",
            *[
                f"- {key.replace('_', ' ').capitalize()} `{value}`"
                for key, value in self.info.items()
                if not isinstance(value, dict)
            ],
            "",
            *stages,
            "",
            "See results.json for route, usage, slot diagnostics and normalization details.",
            "",
            "The two-POST mode covers one generation and one review. Preflight GETs have separate "
            "accounting. Recovery, refinement, retries and bank approval are outside "
            "this diagnostic.",
        ]
        if not self.stages["generation JSON decoding"]["passed"]:
            narrative.append("Model generation quality was not evaluated.")
        if not self.stages["independent review"]["passed"]:
            narrative.append("Educational quality has not been fully established.")
        report = "\n".join(narrative) + "\n"
        (self.folder / "report.md").write_text(
            report.replace(self.key, "[REDACTED]") if self.key else report,
            encoding="utf-8",
        )


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--live", action="store_true", help="Run the legacy 1.1.0 screening test")
    mode.add_argument("--replay", type=pathlib.Path, help="Replay a saved artifact directory")
    mode.add_argument("--offline-capture", type=pathlib.Path, help="Run a supplied fixture capture")
    parser.add_argument("--env-file", type=pathlib.Path, default=pathlib.Path(".env"))
    parser.add_argument("--output-dir", type=pathlib.Path)
    parser.add_argument("--model", default="meta/muse-ember-1.1:free")
    parser.add_argument("--route", default="meta")
    parser.add_argument("--max-tokens", type=int, default=12000)
    parser.add_argument("--temperature", type=float, default=0.25)
    parser.add_argument("--generation-effort", default="low")
    parser.add_argument("--review-effort", default="medium")
    args = parser.parse_args(argv)
    if args.output_dir is None:
        prefix = "replay-" if args.replay else ""
        stamp = dt.datetime.now(dt.UTC).strftime("%Y%m%dT%H%M%S%fZ")
        args.output_dir = ROOT / "artifacts" / "reading-curl-test" / (prefix + stamp)
    if args.replay and args.output_dir.resolve().is_relative_to(args.replay.resolve()):
        parser.error("Replay output must be outside the saved artifact directory")
    args.output_dir.mkdir(parents=True, exist_ok=False, mode=0o700)
    sys.path.insert(0, str(ROOT / "backend"))
    from app.assessment.reading.defects import DraftFailure

    runner = Runner(args)
    try:
        if args.replay:
            runner.replay(args.replay)
        else:
            require(0 <= args.temperature <= 2 and args.max_tokens > 0, "Invalid sampling or limit")
            if args.live:
                require(shutil.which("curl"), "curl executable is missing")
                runner.key = load_key(args.env_file)
            runner.run(args.offline_capture)
    except DraftFailure as exc:
        runner.status = "FAILED / BLOCKED"
        runner.stages[runner.active] = {
            "passed": False,
            "code": str(exc),
            "details": [d.record() for d in exc.defects],
        }
    except (Blocked, OSError, ValueError, KeyError, TypeError, StopIteration) as exc:
        runner.status = "FAILED / BLOCKED"
        code = (
            exc.code
            if isinstance(exc, Blocked)
            else ("missing_artifact" if isinstance(exc, FileNotFoundError) else "invalid_input")
        )
        runner.stages[runner.active] = {"passed": False, "code": code, "details": str(exc)}
    finally:
        runner.report()
        print("Report:", args.output_dir / "report.md")
        print("Status:", runner.status)
    if runner.status.startswith("PASS"):
        return 0
    return 2 if runner.status.startswith("LOCALLY VALIDATED") else 1


if __name__ == "__main__":
    sys.exit(main())
