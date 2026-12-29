#!/usr/bin/env python3
"""One-passage live C1 test of the committed Reading v2.6.0 passage stage.

Uses the unmodified production Reading v2.6.0 prompt assembly, passage schema,
passage-length validation and scoped length repair from
app.assessment.reading.bank. Stops immediately after the passage passes
validation (or the attempt definitively fails); no question, feasibility,
opportunity-review, distractor, review or refinement stage is invoked.
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import os
import sys
import time
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "backend"))
CAMPAIGN_DIR = Path(__file__).resolve().parent
LEDGER_PATH = CAMPAIGN_DIR / "ledger.json"
WIRE_DIR = CAMPAIGN_DIR / "wire"
ATTEMPT_ROOT = CAMPAIGN_DIR / "attempts"
RESULT_PATH = CAMPAIGN_DIR / "passage-result.json"
CAMPAIGN_ID = "gapgpt-c1-passage-20261229"
TARGET_COMMIT = "d8950bf552a5e374eeada14ce045f9c01d51f8ac"
MAX_POSTS = 8
PROMPT_TOKEN_MARGIN = 4096


def now_utc():
    return datetime.now(UTC).isoformat()


def local_now():
    return datetime.now().astimezone().isoformat()


def save_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(
        json.dumps(data, indent=2, ensure_ascii=False, default=str) + "\n", encoding="utf-8"
    )
    os.replace(tmp, path)


def _dotenv_values(path: Path):
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, value = stripped.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def _gapgpt_config():
    for line in (ROOT / "key.txt").read_text(encoding="utf-8").splitlines():
        parts = line.strip().split()
        if len(parts) >= 4 and parts[1].lower() == "gapgpt":
            return {"key": parts[0], "base_url": parts[2], "model": parts[3]}
    raise RuntimeError("GapGPT credential, base URL and model not found in key.txt")


CONFIG = _gapgpt_config()
PROVIDER = "gapgpt"
MODEL = CONFIG["model"]
BASE_URL = CONFIG["base_url"]
INPUT_RATE = 0.15  # prior verified GapGPT deepseek-v4.1-flash rate, USD/M
OUTPUT_RATE = 0.60
CACHED_INPUT_RATE = 0.015


def prepare_environment():
    token = CONFIG["key"]
    env_file = _dotenv_values(ROOT / ".env")
    providers = json.loads(env_file.get("AI_CUSTOM_PROVIDERS") or "{}")
    credentials = json.loads(env_file.get("AI_CREDENTIALS") or "{}")
    pricing = json.loads(env_file.get("AI_PRICING") or "{}")
    providers[PROVIDER] = {
        "base_url": BASE_URL,
        "model": MODEL,
        "adapter": "deepseek",
    }
    credentials[PROVIDER] = {
        "generate": token,
        "review": token,
        "refine": token,
        "report": token,
        "solver": token,
    }
    pricing[f"{PROVIDER}:{MODEL}"] = {"input": INPUT_RATE, "output": OUTPUT_RATE}
    os.environ["AI_CUSTOM_PROVIDERS"] = json.dumps(providers, separators=(",", ":"))
    os.environ["AI_CREDENTIALS"] = json.dumps(credentials, separators=(",", ":"))
    os.environ["AI_PRICING"] = json.dumps(pricing, separators=(",", ":"))
    for stage, alias in (
        ("GENERATION", "generate"),
        ("REVIEW", "review"),
        ("REFINEMENT", "refine"),
        ("REPORT", "report"),
        ("SOLVER", "solver"),
    ):
        os.environ[f"READING_{stage}_PROVIDER"] = PROVIDER
        os.environ[f"READING_{stage}_MODEL"] = MODEL
        os.environ[f"READING_{stage}_OUTPUT_MODE"] = "json_object"
        os.environ[f"READING_{stage}_THINKING"] = "false"
        os.environ[f"READING_{stage}_REASONING_EFFORT"] = " "
        os.environ[f"READING_{stage}_THINKING_BUDGET"] = " "
        os.environ[f"READING_{stage}_CREDENTIAL_ALIAS"] = alias
    for key in (
        "READING_PASSAGE_MODEL",
        "READING_PASSAGE_REPAIR_MODEL",
        "READING_QUESTIONS_MODEL",
        "READING_GENERATION_FALLBACK_MODEL",
    ):
        os.environ[key] = " "
    os.environ["READING_ATTEMPT_LOG_DIRECTORY"] = str(ATTEMPT_ROOT)
    os.environ["RUN_LIVE_AI_TESTS"] = "1"
    return token


def load_ledger():
    if LEDGER_PATH.exists():
        return json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    return {
        "campaign_id": CAMPAIGN_ID,
        "started_at": now_utc(),
        "started_at_local": local_now(),
        "branch": "reading-skill-revise",
        "tested_commit": TARGET_COMMIT,
        "scope": "C1 passage generation and validation only",
        "provider": PROVIDER,
        "model": MODEL,
        "base_url": BASE_URL,
        "max_posts": MAX_POSTS,
        "pricing_note": "Flat rates from prior verified GapGPT pricing; reported cost used when returned.",
        "requests": [],
        "blocked_dispatches": [],
    }


class Ledger:
    def __init__(self):
        self.data = load_ledger()
        self.halted = None

    @property
    def used(self):
        return len(self.data["requests"])

    def save(self):
        save_json(LEDGER_PATH, self.data)

    @staticmethod
    def _segment_from_body(body):
        try:
            messages = body.get("messages") or []
            if len(messages) >= 2:
                user = json.loads(messages[1].get("content") or "{}")
                return user.get("segment") or user.get("operation")
        except Exception:
            pass
        return None

    async def counted_exchange(self, config, body, metadata, max_bytes, deadline):
        from app.assessment.llm_log import _clean
        from app.assessment.text_ai import transport
        from app.assessment.text_ai.configuration import ProviderError, credential_secrets

        if self.halted:
            raise ProviderError(self.halted)
        if self.used >= MAX_POSTS:
            self.halted = "max_posts"
            self.data["blocked_dispatches"].append({
                "timestamp_utc": now_utc(), "timestamp_local": local_now(),
                "reason": "max_posts",
            })
            self.save()
            raise ProviderError("max_posts")
        if config.provider != PROVIDER or config.model != MODEL:
            self.halted = "configuration"
            self.data["blocked_dispatches"].append({
                "timestamp_utc": now_utc(), "timestamp_local": local_now(),
                "reason": "route_mismatch",
                "provider": config.provider, "model": config.model,
            })
            self.save()
            raise ProviderError("configuration")
        segment = self._segment_from_body(body)
        encoded = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        potential = round(
            (
                ((len(encoded) + PROMPT_TOKEN_MARGIN) * INPUT_RATE)
                + int(config.max_completion_tokens or 0) * OUTPUT_RATE
            )
            / 1_000_000,
            8,
        )
        canonical = json.dumps(body, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
        digest = hashlib.sha256(
            f"{config.provider}\0{config.model}\0{canonical}".encode()
        ).hexdigest()
        request_number = self.used + 1
        entry = {
            "campaign_id": CAMPAIGN_ID,
            "request_id": str(uuid4()),
            "request_number": request_number,
            "timestamp_utc": now_utc(),
            "timestamp_local": local_now(),
            "provider": PROVIDER,
            "adapter": config.adapter,
            "requested_model": MODEL,
            "segment": segment,
            "operation": metadata.get("operation"),
            "wire_mode": config.output_mode,
            "thinking": config.thinking,
            "reasoning_effort": metadata.get("reasoning_effort"),
            "max_completion_tokens": config.max_completion_tokens,
            "request_digest": digest,
            "potential_cost_usd": potential,
            "estimated_cost_usd": None,
            "cost_basis": None,
            "http_status": None,
            "latency_ms": None,
            "finish_reason": None,
            "actual_model": None,
            "input_tokens": None,
            "output_tokens": None,
            "reasoning_tokens": None,
            "total_tokens": None,
            "reported_cost": None,
            "error_code": None,
            "outcome": None,
            "response_classification": "initiated",
            "monotonic_start": time.monotonic(),
        }
        self.data["requests"].append(entry)
        self.save()
        started = time.monotonic()
        raw = None
        status = None
        error_code = None
        try:
            real = getattr(self, "_real_exchange", None) or transport._exchange
            status, raw = await real(config, body, metadata, max_bytes, deadline)
            return status, raw
        except ProviderError as exc:
            error_code = exc.code
            status = exc.metadata.get("http_status", metadata.get("http_status"))
            if error_code == "payment_required" or status == 402:
                self.halted = "payment_required"
            raise
        finally:
            elapsed = round((time.monotonic() - started) * 1000)
            entry["latency_ms"] = metadata.get("request_latency_ms") or elapsed
            entry["http_status"] = status if status is not None else metadata.get("http_status")
            if entry["http_status"] == 402:
                self.halted = "payment_required"
            entry["error_code"] = error_code
            entry["monotonic_end"] = time.monotonic()
            if error_code:
                entry["response_classification"] = f"error:{error_code}"
            elif entry["http_status"] == 200:
                entry["response_classification"] = "http_200"
            else:
                entry["response_classification"] = f"http_{entry['http_status']}"
            secrets = credential_secrets(config.settings)
            safe_request = _clean(body, secrets)
            safe_response = None
            if raw is not None:
                text = bytes(raw).decode("utf-8", "replace")
                safe_response = _clean(text, secrets)
                self._extract_usage(entry, text)
            wire_path = WIRE_DIR / f"request-{request_number:03d}.json"
            save_json(wire_path, {
                "request_number": request_number,
                "provider": PROVIDER,
                "requested_model": MODEL,
                "segment": segment,
                "status": entry["http_status"],
                "request": safe_request,
                "response": safe_response,
            })
            if entry["estimated_cost_usd"] is None:
                entry["estimated_cost_usd"] = potential
                entry["cost_basis"] = "conservative_potential_no_usage"
            self.save()

    def _extract_usage(self, entry, text):
        parsed = None
        try:
            parsed = json.loads(text)
        except Exception:
            return
        if not isinstance(parsed, dict):
            return
        usage = parsed.get("usage") if isinstance(parsed.get("usage"), dict) else {}
        entry["input_tokens"] = usage.get("prompt_tokens")
        entry["output_tokens"] = usage.get("completion_tokens")
        entry["total_tokens"] = usage.get("total_tokens")
        details = usage.get("completion_tokens_details")
        if isinstance(details, dict):
            entry["reasoning_tokens"] = details.get("reasoning_tokens")
        cost = usage.get("cost")
        if isinstance(cost, (int, float)) and not isinstance(cost, bool):
            entry["reported_cost"] = cost
        if isinstance(parsed.get("model"), str):
            entry["actual_model"] = parsed["model"]
        if isinstance(parsed.get("provider"), str):
            entry["upstream_provider"] = parsed["provider"]
        choices = parsed.get("choices")
        if isinstance(choices, list) and choices and isinstance(choices[0], dict):
            if choices[0].get("finish_reason"):
                entry["finish_reason"] = choices[0]["finish_reason"]
        inp, out = entry.get("input_tokens"), entry.get("output_tokens")
        if isinstance(inp, int) and isinstance(out, int):
            entry["estimated_cost_usd"] = round(
                (inp * INPUT_RATE + out * OUTPUT_RATE) / 1_000_000, 8
            )
            entry["cost_basis"] = "estimated_from_reported_tokens_flat_rates"
        else:
            entry["estimated_cost_usd"] = None

    def install_exchange(self):
        from app.assessment.text_ai import transport

        original = transport._exchange
        self._real_exchange = original

        async def wrapper(config, body, metadata, max_bytes, deadline):
            return await self.counted_exchange(config, body, metadata, max_bytes, deadline)

        transport._exchange = wrapper
        return original

    def restore_exchange(self, original):
        from app.assessment.text_ai import transport

        transport._exchange = original


def _run_passage_only():
    from time import monotonic

    from app.assessment.llm_log import _clean
    from app.assessment.reading import attempt_log, bank, preflight, reliability, scope
    from app.assessment.reading.defects import Defect, DraftFailure
    from app.assessment.reading.skill import load_blueprint_contexts
    from app.assessment.text_ai.configuration import ProviderError, credential_secrets
    from app.config import get_settings

    prepare_environment()
    get_settings.cache_clear()
    settings = get_settings()
    secrets = credential_secrets(settings)
    ledger = Ledger()
    started_utc = now_utc()
    started_monotonic = monotonic()

    ctx = load_blueprint_contexts(
        "en", "C1", "2.6.0", skill_version=settings.reading_timed_skill
    )["generate"]
    blueprint = ctx.blueprint
    metadata = bank.passage_plan(blueprint, randomize=True)
    slots = bank.slot_table(ctx, [metadata])
    plan = slots[0]
    reading_operations = dict(
        line.split(": ", 1)
        for fragment in ctx.instruction_fragments
        if fragment.sources == ("references/competencies.yaml",)
        for line in fragment.content.splitlines()
    )
    details = {
        "_candidate_id": str(uuid4()),
        "slots": slots,
        "skill_version": ctx.skill_version,
        "previous_content": [],
        "assessment_contract": preflight.passage_requirements(blueprint, reading_operations),
    }
    bounds = plan["paragraphs"]
    paragraph_count = (bounds["min"] + bounds["max"]) // 2
    passage_blueprint = {
        "level": plan["band"],
        **bank._development_plan(plan, paragraph_count),
        "assessment_contract": details["assessment_contract"],
    }
    system = "Write a natural reading-assessment passage. " + "\n".join(
        f.content
        for f in ctx.instruction_fragments
        if f.sources[0].endswith("levels.yaml")
    )
    route = bank.resolve_content(
        bank.content_settings(settings, "generate", segment="passage"), "generate"
    )
    route_metadata = route.metadata()
    journal = attempt_log.AttemptLog.create(
        settings.reading_attempt_log_directory,
        secrets=secrets,
        reading_skill_version=ctx.skill_version,
        blueprint_version=blueprint.version,
        cefr_level="C1",
        language="en",
    )
    token = attempt_log.CURRENT.set(journal)
    result = {
        "campaign_id": CAMPAIGN_ID,
        "started_at_utc": started_utc,
        "started_at_local": local_now(),
        "tested_commit": TARGET_COMMIT,
        "provider": PROVIDER,
        "model": MODEL,
        "base_url": BASE_URL,
        "blueprint": "C1",
        "skill_version": ctx.skill_version,
        "blueprint_version": blueprint.version,
        "passage_plan": metadata.model_dump(),
        "paragraph_requirements": bounds,
        "word_requirements": plan["words"],
        "route": route_metadata,
        "attempt_log_id": journal.id,
        "attempt_root": str(ATTEMPT_ROOT),
        "outcomes": [],
        "passage": None,
        "validation": {},
        "repairs": [],
        "error": None,
    }
    calls = 0
    requests_count = 0
    call_counts: dict[str, int] = {}
    deadline = monotonic() + settings.reading_module_deadline_seconds
    http_limit = settings.reading_max_http_attempts or settings.reading_max_calls_per_module
    content = bank.ConfiguredContent()
    content.deadline = deadline
    content.db = None
    original_exchange = ledger.install_exchange()
    passage = None
    index = None
    final_status = "failed"
    try:
        attempt_log.record("configuration", "assessment-contract", status="passed", data={
            "module_id": details["_candidate_id"],
            "blueprint": "C1",
            "scope": "passage-only",
            "slots": slots,
            "stage_configuration": {k: v for k, v in route_metadata.items()},
            "budgets": {
                "operations": settings.reading_max_calls_per_module,
                "http": http_limit,
                "deadline_at": deadline,
            },
        }, section="Generation configuration")
        attempt_log.record(
            "passage",
            "passage-blueprint",
            data={"slot": plan["slot"], **passage_blueprint},
            section="Passage generation",
        )

        def room(count):
            return (
                calls + count <= settings.reading_max_calls_per_module
                and requests_count + count <= http_limit
                and monotonic() < deadline
            )

        def record_failure(exc, *, terminal=True):
            primary = exc.defects[0] if exc.defects else Defect("unknown", "unknown")
            entry = {
                "stage": primary.stage,
                "code": primary.code,
                "terminal": terminal,
                "defects": [d.record() for d in exc.defects],
            }
            result["outcomes"].append({"kind": "rejection", **entry})
            attempt_log.record(
                primary.stage,
                "validation-rejected",
                status="rejected",
                code=primary.code,
                data=entry,
                section="Rejection reasons",
            )

        def ask(schema, operation, data):
            nonlocal calls, requests_count
            segment = data.get("segment", operation)
            if not room(1):
                raise DraftFailure(Defect("budget", "call_budget"))
            calls += 1
            requests_count += 1
            call_counts[segment] = call_counts.get(segment, 0) + 1
            call = {
                "segment": segment,
                "operation": operation,
                "attempt": call_counts[segment],
                "schema": getattr(schema, "__name__", str(schema)),
                "usage": None,
                "model": None,
                "actual_model": None,
                "outcome": None,
                "request_attempts": 0,
                "passage_repair": (
                    json.loads(json.dumps(data["passage_repair"])) if segment == "length_repair" else None
                ),
            }
            result["outcomes"].append({"kind": "operation-started", **call})
            attempt_log.record(
                segment,
                "operation-started",
                status="running",
                data={
                    "module_id": details["_candidate_id"],
                    "operation": operation,
                    "request": {k: v for k, v in data.items() if not k.startswith("_")},
                },
                section=attempt_log.section_for(segment),
            )
            start = monotonic()
            raw = None
            try:
                full_data = {**bank._config(ctx), **data}
                with attempt_log.wire_stage(segment):
                    raw, model, usage = content.complete(schema, operation, full_data, system)
                call.update(model=model, actual_model=content.metadata.get("actual_model"), usage=usage)
                attempt_log.record(
                    segment,
                    "decoded-response",
                    data=raw,
                    section=attempt_log.section_for(segment),
                )
                normalizations = content.metadata.get("normalizations", [])
                output = bank._validate_response(schema, raw, records=normalizations)
                if segment == "length_repair":
                    original = scope.PassageResponse.model_validate(
                        {"passages": data["previous_passages"]}
                    )
                    output = bank._apply_passage_repair(original, output, data)
                    metrics = bank._passage_metrics(output.model_dump()["passages"])
                    repair_report = call["passage_repair"] or {}
                    repair_report.update(
                        returned_refs=[p.ref for p in output.replacements],
                        repaired_words=metrics["passage_words"],
                    )
                    result["repairs"].append(repair_report)
                else:
                    bank._check_segment_slots(output, data)
                call["outcome"] = "returned"
                call["request_attempts"] = content.metadata.get("http_attempts")
                call["latency_ms"] = round((monotonic() - start) * 1000)
                attempt_log.record(
                    segment,
                    "validated-response",
                    status="passed",
                    data=output,
                    section=attempt_log.section_for(segment),
                )
                attempt_log.record(
                    segment,
                    "operation-finished",
                    status="returned",
                    data={
                        **call,
                        "http_status": content.metadata.get("http_status"),
                        "finish_reason": content.metadata.get("finish_reason"),
                        "reasoning_control": content.metadata.get("reasoning_control"),
                        "reasoning_observed": content.metadata.get("reasoning_observed"),
                        "latency_ms": call["latency_ms"],
                    },
                    section=attempt_log.section_for(segment),
                )
                output_ledger = result["outcomes"][-1]
                output_ledger.update(call)
                return output
            except ProviderError as exc:
                stage = (
                    "json_decoding"
                    if exc.code in {"invalid_json", "duplicate_json_member"}
                    else "provider_transport"
                )
                call["outcome"] = exc.code
                call["error_code"] = exc.code
                call["error_parameter"] = exc.parameter
                call["http_status"] = content.metadata.get("http_status", exc.metadata.get("http_status"))
                call["request_attempts"] = content.metadata.get("http_attempts")
                call["latency_ms"] = round((monotonic() - start) * 1000)
                result["outcomes"][-1].update(call)
                attempt_log.record(
                    segment,
                    "operation-finished",
                    status=exc.code,
                    data=call,
                    section=attempt_log.section_for(segment),
                )
                raise DraftFailure(
                    Defect(stage, exc.code, observed={"parameter": exc.parameter})
                ) from None
            except DraftFailure as exc:
                call["outcome"] = str(exc)
                call["validation_failure"] = str(exc)
                call["request_attempts"] = content.metadata.get("http_attempts")
                call["latency_ms"] = round((monotonic() - start) * 1000)
                result["outcomes"][-1].update(call)
                attempt_log.record(
                    segment,
                    "operation-finished",
                    status="rejected",
                    data=call,
                    section=attempt_log.section_for(segment),
                )
                raise
            finally:
                content.persist_attempt = content.compatibility_room = None

        def request(schema, segment, data, attempts, reserve):
            data = {**data, "segment": segment, "_http_reserve": reserve}
            for attempt in range(attempts):
                if not room(1 + reserve):
                    break
                try:
                    return ask(schema, "generate", data)
                except DraftFailure as exc:
                    code = str(exc)
                    if code == "schema_validation":
                        defects = [defect.record() for defect in exc.defects]
                        data = {**data, "defects": defects}
                    retryable = (
                        {"schema_validation", "invalid_json"}
                        | bank.IMMEDIATE_RETRIES
                        | reliability.OPERATION_RETRIES
                    )
                    if attempt + 1 < attempts and code in retryable and room(1 + reserve):
                        record_failure(exc, terminal=False)
                        continue
                    raise
            raise DraftFailure(Defect("budget", "call_budget"))

        passage = request(
            scope.PassageResponse,
            "passage",
            {**details, "passage_plan": passage_blueprint},
            settings.reading_passage_attempts,
            bank.GENERATION_OPERATIONS - 1,
        )
        passage = bank._repair_passage(
            ask, room, record_failure, details, settings, plan, passage
        )
        _, index = bank._index_passage(passage, details)
        frozen = passage.model_dump()["passages"][0]
        word_count = bank.word_count
        paragraph_words = [word_count(p["text"]) for p in frozen["paragraphs"]]
        total_words = sum(paragraph_words)
        result["passage"] = {
            "title": frozen["title"],
            "paragraphs": frozen["paragraphs"],
            "word_count": total_words,
            "paragraph_count": len(frozen["paragraphs"]),
            "paragraph_words": paragraph_words,
            "passage_version": index.version,
        }
        result["validation"] = {
            "schema_valid": True,
            "slot_plan_valid": True,
            "paragraph_count_valid": bounds["min"] <= len(frozen["paragraphs"]) <= bounds["max"],
            "length_valid": bank.passage_length_ok(
                total_words, plan["words"]["min"], plan["words"]["max"]
            ),
            "passage_text_valid": True,
            "text_rules": [
                "non_empty_paragraphs",
                "answer_leakage",
                "passage_directive",
                "language_mismatch",
                "repeated_paragraph",
                "repeated_sentence",
            ],
        }
        attempt_log.record(
            "passage",
            "passage-frozen",
            status="passed",
            data=frozen,
            section="Passage generation",
        )
        final_status = "passed"
    except DraftFailure as exc:
        result["error"] = {
            "type": "DraftFailure",
            "code": str(exc),
            "stage": exc.defects[0].stage if exc.defects else None,
            "defects": [d.record() for d in exc.defects],
        }
        if result.get("passage") is None and passage is not None:
            try:
                raw_passage = passage.model_dump()["passages"][0]
                result["last_invalid_passage"] = raw_passage
            except Exception:
                pass
        final_status = "rejected" if result["validation"] == {} else "failed"
    except ProviderError as exc:
        result["error"] = {
            "type": "ProviderError",
            "code": exc.code,
            "parameter": exc.parameter,
            "metadata": exc.metadata,
        }
        attempt_log.record(
            "passage",
            "provider-error",
            status="failed",
            code=exc.code,
            data={"parameter": exc.parameter, "metadata": exc.metadata},
            section="Rejection reasons",
        )
        final_status = "failed"
    except Exception as exc:
        result["error"] = {
            "type": type(exc).__name__,
            "message": str(exc),
        }
        attempt_log.record(
            "passage",
            "unexpected-error",
            status="failed",
            code=type(exc).__name__,
            data={"message": str(exc)},
            section="Rejection reasons",
        )
        final_status = "failed"
    finally:
        ledger.restore_exchange(original_exchange)
        elapsed_ms = round((monotonic() - started_monotonic) * 1000)
        result["finished_at_utc"] = now_utc()
        result["finished_at_local"] = local_now()
        result["elapsed_ms"] = elapsed_ms
        result["logical_operations"] = calls
        result["logical_call_counts"] = call_counts
        result["http_requests"] = ledger.used
        result["ledger_halted"] = ledger.halted
        result["ledger_path"] = str(LEDGER_PATH)
        result["final_status"] = final_status
        try:
            journal.finish(final_status, reason=(
                result["error"]["code"] if result.get("error") else "passage_validated"
            ), provenance={
                "stages": {
                    "passage_draft": "passed" if passage is not None else "failed",
                    "passage_length_check": (
                        "passed" if (result.get("validation") or {}).get("length_valid") else "failed"
                    ),
                    "scope": "passage_only",
                },
                "content_operations": calls,
                "request_budget_used": requests_total(ledger),
            })
        except Exception as log_exc:
            result["attempt_log_finalize_error"] = f"{type(log_exc).__name__}: {log_exc}"
        finally:
            attempt_log.CURRENT.reset(token)
            journal.close()
        save_json(RESULT_PATH, _clean(result, secrets))
    return result


def requests_total(ledger):
    return ledger.used


def main():
    result = _run_passage_only()
    summary = {
        "final_status": result.get("final_status"),
        "passage_title": (result.get("passage") or {}).get("title"),
        "word_count": (result.get("passage") or {}).get("word_count"),
        "paragraph_count": (result.get("passage") or {}).get("paragraph_count"),
        "http_requests": result.get("http_requests"),
        "repairs": len(result.get("repairs") or []),
        "error": result.get("error"),
        "result_path": str(RESULT_PATH),
        "attempt_log_id": result.get("attempt_log_id"),
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0 if result.get("final_status") == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
