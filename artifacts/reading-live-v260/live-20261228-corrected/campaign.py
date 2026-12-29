#!/usr/bin/env python3
"""Reading v2.6.0 free-provider live campaign runner (2026-12-28).

Uses the production Reading pipeline without modifying application code.
Every inference POST is counted before dispatch and appended to a persistent
sanitized ledger. Credentials stay in process memory/environment only.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import re
import sys
import time
from copy import deepcopy
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "backend"))
CAMPAIGN_DIR = Path(__file__).resolve().parent
LEDGER_PATH = CAMPAIGN_DIR / "ledger.json"
WIRE_DIR = CAMPAIGN_DIR / "wire"
MAX_POSTS = 60
TESTED_COMMIT = "9c58fc8a40537bf0029890920a16debddbb23450"
CAMPAIGN_ID = "free-provider-live-20261228-corrected"
ATTEMPT_ROOT = CAMPAIGN_DIR / "attempts"
DSN = "postgresql://language:language_dev_only@127.0.0.1:6432/language"
PERMANENT_STOP = {
    "payment_required",
    "invalid_credentials",
    "quota_exhausted",
    "promotion_quota_exhausted",
    "unsupported_model",
    "configuration",
    "unsupported_parameters",
    "routing_parameters_unsupported",
    "response_format_unsupported",
    "rate_limit",
    "campaign_budget",
    "connection",
    "dns_failure",
    "provider_error",
    "oversize",
    "invalid_response",
    "model_refusal",
}


def now_utc():
    return datetime.now(UTC).isoformat()


def local_now():
    return datetime.now().astimezone().isoformat()


def _dotenv_values(path: Path):
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, value = stripped.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def _key_values():
    values = {}
    for line in (ROOT / "key.txt").read_text(encoding="utf-8").splitlines():
        parts = line.strip().split()
        if not parts:
            continue
        label = " ".join(parts[1:]).lower()
        if label == "gemini":
            values["gemini"] = parts[0]
        elif label.startswith("openrouter"):
            values.setdefault(label, parts[0])
    return values


def prepare_environment():
    """Merge the new Gemini free route into process env without editing .env/key.txt."""
    keys = _key_values()
    env_file = _dotenv_values(ROOT / ".env")
    providers = json.loads(env_file.get("AI_CUSTOM_PROVIDERS") or "{}")
    credentials = json.loads(env_file.get("AI_CREDENTIALS") or "{}")
    gemini_url = "https://generativelanguage.googleapis.com/v1beta/openai"
    providers["gemini"] = {
        "base_url": gemini_url,
        "model": "gemini-3.8-flash",
        "adapter": "custom",
        "max_tokens_field": "max_tokens",
    }
    token = keys.get("gemini")
    if not token:
        raise RuntimeError("Gemini credential not found in key.txt")
    credentials["gemini"] = {
        "generate": token,
        "review": token,
        "refine": token,
        "report": token,
        "solver": token,
    }
    os.environ["AI_CUSTOM_PROVIDERS"] = json.dumps(providers, separators=(",", ":"))
    os.environ["AI_CREDENTIALS"] = json.dumps(credentials, separators=(",", ":"))


def save_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def load_ledger():
    if LEDGER_PATH.exists():
        return json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    return {
        "campaign_id": CAMPAIGN_ID,
        "started_at": now_utc(),
        "started_at_local": local_now(),
        "timezone": time.tzname,
        "max_posts": MAX_POSTS,
        "tested_commit": TESTED_COMMIT,
        "branch": "reading-skill-revise",
        "requests": [],
        "phases": [],
    }


class BudgetExhausted(RuntimeError):
    pass


class Campaign:
    def __init__(self):
        self.ledger = load_ledger()
        self.context = {"role": "unknown", "label": "unknown", "blueprint": None}
        self.inflight = {}

    @property
    def used(self):
        return len(self.ledger["requests"])

    @property
    def remaining(self):
        return MAX_POSTS - self.used

    def save(self):
        save_json(LEDGER_PATH, self.ledger)

    def set_context(self, **context):
        self.context = {**self.context, **context}

    def configure_route(self, provider: str, model: str, output_mode: str,
                        thinking: bool | None = False, reasoning_effort: str | None = None):
        """Set explicit stage routes for the current phase without editing .env."""
        from app.assessment.reading import configuration
        from app.config import get_settings

        if thinking is None and provider == "gemini":
            thinking_env = " "
        else:
            thinking_env = "true" if thinking else ("false" if thinking is False else " ")
        for stage in ("generation", "review", "refinement"):
            os.environ[f"READING_{stage.upper()}_PROVIDER"] = provider
            os.environ[f"READING_{stage.upper()}_MODEL"] = model
            os.environ[f"READING_{stage.upper()}_OUTPUT_MODE"] = output_mode
            os.environ[f"READING_{stage.upper()}_THINKING"] = thinking_env
            os.environ[f"READING_{stage.upper()}_REASONING_EFFORT"] = (
                reasoning_effort or " "
            )
            os.environ[f"READING_{stage.upper()}_THINKING_BUDGET"] = " "
        os.environ["READING_REPORT_PROVIDER"] = provider
        os.environ["READING_REPORT_MODEL"] = model
        os.environ["READING_REPORT_OUTPUT_MODE"] = output_mode
        os.environ["READING_REPORT_THINKING"] = " "
        os.environ["READING_REPORT_REASONING_EFFORT"] = reasoning_effort or " "
        os.environ["READING_REPORT_THINKING_BUDGET"] = " "
        # Avoid per-passage model overrides carried in local environment.
        for key in ("READING_PASSAGE_MODEL", "READING_PASSAGE_REPAIR_MODEL", "READING_QUESTIONS_MODEL",
                    "READING_GENERATION_FALLBACK_MODEL"):
            os.environ[key] = " "
        if provider == "openrouter":
            # Use OPENROUTER_API_KEY directly; blank env aliases override .env.
            for stage in ("GENERATION", "REVIEW", "REFINEMENT", "REPORT", "SOLVER"):
                os.environ[f"READING_{stage}_CREDENTIAL_ALIAS"] = " "
        elif provider in ("kilo", "gemini"):
            for stage, alias in (("GENERATION", "generate"), ("REVIEW", "review"),
                                 ("REFINEMENT", "refine"), ("REPORT", "report"),
                                 ("SOLVER", "solver")):
                os.environ[f"READING_{stage}_CREDENTIAL_ALIAS"] = alias
        else:
            raise ValueError(f"Unsupported campaign provider {provider}")
        os.environ["READING_ATTEMPT_LOG_DIRECTORY"] = str(ATTEMPT_ROOT)
        os.environ["RUN_LIVE_AI_TESTS"] = "1"
        get_settings.cache_clear()
        settings = get_settings()
        configuration.require_active_skill(settings.reading_timed_skill)
        return settings

    def validate_route(self, provider: str, model: str, output_mode: str,
                       thinking: bool | None = False, reasoning_effort: str | None = None):
        from app.assessment.reading.__main__ import inspect_operations

        settings = self.configure_route(provider, model, output_mode, thinking, reasoning_effort)
        output, valid = inspect_operations(settings)
        return {"valid": valid, "operations": output}

    async def counted_exchange(self, config, body, metadata, max_bytes, deadline):
        if self.used >= MAX_POSTS:
            from app.assessment.text_ai.configuration import ProviderError
            raise ProviderError("campaign_budget")
        from app.assessment.llm_log import _clean
        from app.assessment.text_ai import transport
        from app.assessment.text_ai.configuration import ProviderError, credential_secrets

        # Pacing to respect free-tier requests/min limits.
        spacing = 5.5 if config.provider == "gemini" else 2.2
        last = self.ledger["requests"][-1].get("monotonic_end") if self.ledger["requests"] else None
        if last is not None:
            wait = spacing - (time.monotonic() - last)
            if wait > 0:
                time.sleep(wait)
        request_id = str(uuid4())
        route = config.metadata()
        entry = {
            "campaign_id": self.ledger["campaign_id"],
            "request_id": request_id,
            "request_number": self.used + 1,
            "timestamp_utc": now_utc(),
            "timestamp_local": local_now(),
            "provider": route.get("provider"),
            "adapter": route.get("adapter"),
            "requested_model": route.get("requested_model"),
            "role": self.context.get("role"),
            "label": self.context.get("label"),
            "blueprint": self.context.get("blueprint"),
            "operation": metadata.get("operation"),
            "segment": None,
            "wire_mode": config.output_mode,
            "thinking": config.thinking,
            "reasoning_effort": route.get("reasoning_effort"),
            "max_completion_tokens": config.max_completion_tokens,
            "response_byte_limit": max_bytes,
            "http_status": None,
            "latency_ms": None,
            "finish_reason": None,
            "actual_model": None,
            "input_tokens": None,
            "output_tokens": None,
            "reasoning_tokens": None,
            "total_tokens": None,
            "reported_cost": None,
            "response_classification": "initiated",
            "error_code": None,
            "outcome": None,
            "monotonic_start": time.monotonic(),
        }
        # Persist before dispatch.
        self.ledger["requests"].append(entry)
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
            raise
        finally:
            elapsed = round((time.monotonic() - started) * 1000)
            entry["latency_ms"] = metadata.get("request_latency_ms") or elapsed
            entry["http_status"] = status if status is not None else metadata.get("http_status")
            entry["error_code"] = error_code
            entry["monotonic_end"] = time.monotonic()
            if error_code:
                entry["response_classification"] = f"error:{error_code}"
            elif entry["http_status"] == 200:
                entry["response_classification"] = "http_200"
            else:
                entry["response_classification"] = f"http_{entry['http_status']}"
            if raw is not None:
                secrets = credential_secrets(config.settings)
                text = bytes(raw).decode("utf-8", "replace")
                # Save sanitized wire body privately for benchmark evidence.
                safe_text = _clean(text, secrets)
                wire_path = WIRE_DIR / f"request-{entry['request_number']:03d}.json"
                wire_path.parent.mkdir(parents=True, exist_ok=True)
                wire_path.write_text(json.dumps({
                    "request_number": entry["request_number"],
                    "label": entry["label"],
                    "provider": entry["provider"],
                    "requested_model": entry["requested_model"],
                    "status": entry["http_status"],
                    "response": safe_text,
                }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
                self._extract_usage(entry, text)
            self.save()

    def _extract_usage(self, entry, text):
        parsed = None
        try:
            parsed = json.loads(text)
        except Exception:
            # Kilo strict-schema calls may stream server-sent events.
            events = []
            for line in text.splitlines():
                line = line.strip()
                if not line.startswith("data:"):
                    continue
                payload = line[5:].strip()
                if payload == "[DONE]":
                    continue
                try:
                    events.append(json.loads(payload))
                except Exception:
                    continue
            if events:
                data = {}
                parts = []
                for event in events:
                    if not isinstance(event, dict):
                        continue
                    for key in ("model", "provider", "usage"):
                        if event.get(key) is not None:
                            data[key] = event[key]
                    for choice in event.get("choices") or []:
                        if isinstance(choice, dict):
                            if choice.get("finish_reason"):
                                data["finish_reason"] = choice["finish_reason"]
                            delta = choice.get("delta") or {}
                            if isinstance(delta.get("content"), str):
                                parts.append(delta["content"])
                parsed = {"model": data.get("model"), "provider": data.get("provider"),
                          "usage": data.get("usage"), "content": "".join(parts),
                          "finish_reason": data.get("finish_reason")}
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
        if isinstance(parsed.get("finish_reason"), str):
            entry["finish_reason"] = parsed["finish_reason"]
        choices = parsed.get("choices")
        if isinstance(choices, list) and choices and isinstance(choices[0], dict):
            if choices[0].get("finish_reason"):
                entry["finish_reason"] = choices[0]["finish_reason"]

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


def sync_lifecycle_ledger(campaign: Campaign, label: str, trace: dict):
    """Attach per-attempt provenance (segment/outcome/usage) from the production trace."""
    rows = []
    for candidate in trace.get("candidates") or []:
        prov = candidate.get("provenance") or {}
        for call in prov.get("calls") or []:
            for attempt in call.get("inference_attempts") or []:
                rows.append(attempt)
    entries = [e for e in campaign.ledger["requests"] if e.get("label") == label]
    for entry, attempt in zip(entries, rows):
        for key in ("segment", "operation", "outcome", "provider", "requested_model",
                    "actual_model", "http_status", "finish_reason", "reasoning_control",
                    "reasoning_observed", "normalizations"):
            if key in attempt:
                entry[key] = attempt[key]
        usage = attempt.get("usage")
        if isinstance(usage, dict):
            entry["input_tokens"] = usage.get("input_tokens", usage.get("prompt_tokens", entry.get("input_tokens")))
            entry["output_tokens"] = usage.get("output_tokens", usage.get("completion_tokens", entry.get("output_tokens")))
            entry["reasoning_tokens"] = usage.get("reasoning_tokens", entry.get("reasoning_tokens"))
            entry["total_tokens"] = usage.get("total_tokens", entry.get("total_tokens"))
            if "provider_reported_cost" in usage:
                entry["reported_cost"] = usage.get("provider_reported_cost")
        if entry.get("latency_ms") is None:
            entry["latency_ms"] = attempt.get("request_latency_ms")
        for key in ("error_code", "error_parameter"):
            if attempt.get(key):
                entry[key] = attempt[key]
    campaign.save()
    return len(rows)


def run_lifecycle(campaign: Campaign, blueprint: str, label: str):
    from app.assessment.llm_log import _clean
    from app.assessment.reading import configuration
    from app.assessment.reading.diagnostic import BUDGET_FIELDS, TRACE_FORMAT, disposable_bank, run
    from app.assessment.text_ai.configuration import credential_secrets
    from app.config import get_settings

    campaign.set_context(role=f"lifecycle:{blueprint}", label=label, blueprint=blueprint)
    settings = get_settings()
    out_dir = CAMPAIGN_DIR / "lifecycles" / label
    out_dir.mkdir(parents=True, exist_ok=True)
    trace = {
        "format": TRACE_FORMAT,
        "finished": False,
        "entry_point": "generate",
        "recorded_at": now_utc(),
        "blueprint": blueprint,
        "snapshot": configuration.current_config("en").model_dump(mode="json"),
        "budgets": {key: getattr(settings, key) for key in BUDGET_FIELDS},
        "allocations": [],
        "exchanges": [],
        "candidate_ids": [],
    }
    trace_path = out_dir / "trace.json"

    def save():
        trace_path.write_text(
            json.dumps(_clean(trace, credential_secrets(settings)), default=str, indent=2) + "\n",
            encoding="utf-8",
        )

    start_used = campaign.used
    start_local = time.monotonic()
    original = campaign.install_exchange()
    error = None
    report = None
    try:
        with disposable_bank(DSN) as db:
            report = run(db, trace, replay=False, save=save)
    except BaseException as exc:  # preserve outcome and re-raise after artifacts
        error = {"type": type(exc).__name__, "code": getattr(exc, "code", None),
                 "message": str(exc)[:500]}
        raise
    finally:
        campaign.restore_exchange(original)
        posts = campaign.used - start_used
        synced = sync_lifecycle_ledger(campaign, label, trace) if trace.get("candidates") else 0
        summary = {
            "label": label,
            "blueprint": blueprint,
            "provider": campaign.context.get("provider"),
            "model": campaign.context.get("model"),
            "output_mode": campaign.context.get("output_mode"),
            "posts_used": posts,
            "elapsed_ms": round((time.monotonic() - start_local) * 1000),
            "report": report,
            "error": error,
            "synced_attempts": synced,
            "attempt_log_root": str(ATTEMPT_ROOT),
            "attempt_log_ids": sorted({
                (candidate.get("provenance") or {}).get("attempt_log_id")
                for candidate in trace.get("candidates") or []
                if (candidate.get("provenance") or {}).get("attempt_log_id")
            }),
        }
        safe_summary = _clean(summary, credential_secrets(settings))
        save_json(out_dir / "summary.json", safe_summary)
        try:
            save()
        except Exception:
            pass
        campaign.ledger["phases"].append({
            "kind": "lifecycle",
            "label": label,
            "blueprint": blueprint,
            "provider": campaign.context.get("provider"),
            "model": campaign.context.get("model"),
            "output_mode": campaign.context.get("output_mode"),
            "posts_used": posts,
            "completed_at": now_utc(),
            "outcome": (report or {}).get("outcome") if report else None,
            "error": error,
            "summary_path": str(out_dir / "summary.json"),
        })
        campaign.save()
    return report or error


def run_benchmark(campaign: Campaign, label: str, provider: str, model: str, output_mode: str,
                  case_filter: list[str] | None = None):
    from app.assessment.llm_log import _clean
    from app.assessment.reading import bank, reviewer_benchmark
    from app.assessment.reading.defects import DraftFailure
    from app.assessment.text_ai import transport
    from app.assessment.text_ai.configuration import ProviderError, credential_secrets
    from app.config import get_settings

    out_dir = CAMPAIGN_DIR / "benchmark" / label
    out_dir.mkdir(parents=True, exist_ok=True)
    settings = get_settings()
    secrets = credential_secrets(settings)
    source = reviewer_benchmark._source()
    ctx, allocations, slots, raw_source = source
    clean = reviewer_benchmark._assemble(raw_source, ctx, allocations, slots)

    original = campaign.install_exchange()
    results = []
    stop_reason = None
    try:
        for case in reviewer_benchmark.CASES:
            if case_filter and case.name not in case_filter:
                continue
            if campaign.remaining <= 0:
                stop_reason = "global_budget"
                break
            campaign.set_context(role="reviewer_benchmark", label=label, blueprint="B2",
                                 provider=provider, model=model, output_mode=output_mode, case=case.name)
            start_used = campaign.used
            captured = {}
            content = bank.ConfiguredContent(
                exchange=lambda config, body, metadata, max_bytes, deadline: campaign.counted_exchange(
                    config, body, metadata, max_bytes, deadline
                ),
                replay=False,
            )

            def reviewer(schema, operation, data, system):
                value, actual_model, usage = content.complete(schema, operation, data, system)
                captured["decoded_value"] = deepcopy(value)
                captured["model"] = actual_model
                captured["usage"] = deepcopy(usage)
                captured["metadata"] = deepcopy(content.metadata)
                return value, usage

            try:
                result = reviewer_benchmark._evaluate(case, reviewer, source, clean, None)
            except Exception as exc:
                result = {
                    "case": case.name,
                    "error_source": "runner",
                    "review_error": type(exc).__name__,
                    "posts_used": campaign.used - start_used,
                }
            posts = campaign.used - start_used
            result["posts_used"] = posts
            record = {
                "case": case.name,
                "result": result,
                "decoded_value": captured.get("decoded_value"),
                "model": captured.get("model"),
                "usage": captured.get("usage"),
                "configured_metadata": captured.get("metadata"),
            }
            safe_record = _clean(record, secrets)
            save_json(out_dir / f"{case.name}.case.json", safe_record)
            results.append({
                "case": case.name,
                "runs": [result],
                "decision_consistency": reviewer_benchmark._rate(0, 0),
            })
            print(f"benchmark {label} case={case.name} posts={posts} decision={result.get('decision')} "
                  f"error_source={result.get('error_source')} review_error={result.get('review_error')}",
                  flush=True)
            if result.get("error_source") == "provider" and result.get("review_error") in PERMANENT_STOP:
                stop_reason = f"provider_error:{result.get('review_error')}"
                break
    finally:
        campaign.restore_exchange(original)
        aggregate = reviewer_benchmark.summarize(results) if results else None
        summary = {
            "label": label,
            "provider": provider,
            "model": model,
            "output_mode": output_mode,
            "stop_reason": stop_reason,
            "aggregate": aggregate,
            "cases": results,
            "completed_at": now_utc(),
        }
        safe_summary = _clean(summary, secrets)
        save_json(out_dir / "results.json", safe_summary)
        posts_used = sum(row["runs"][0].get("posts_used", 0) for row in results)
        campaign.ledger["phases"].append({
            "kind": "reviewer_benchmark",
            "label": label,
            "provider": provider,
            "model": model,
            "output_mode": output_mode,
            "posts_used": posts_used,
            "completed_at": now_utc(),
            "stop_reason": stop_reason,
            "aggregate": aggregate,
            "results_path": str(out_dir / "results.json"),
        })
        campaign.save()
    return results


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    v = sub.add_parser("validate")
    v.add_argument("--provider", required=True)
    v.add_argument("--model", required=True)
    v.add_argument("--output-mode", default="strict_json_schema")
    v.add_argument("--thinking", action="store_true")
    v.add_argument("--reasoning-effort", default=None)
    b = sub.add_parser("benchmark")
    b.add_argument("--label", required=True)
    b.add_argument("--provider", required=True)
    b.add_argument("--model", required=True)
    b.add_argument("--output-mode", default="strict_json_schema")
    b.add_argument("--thinking", action="store_true")
    b.add_argument("--reasoning-effort", default=None)
    b.add_argument("--cases", nargs="*")
    l = sub.add_parser("lifecycle")
    l.add_argument("--label", required=True)
    l.add_argument("--blueprint", choices=("B2", "C1"), required=True)
    l.add_argument("--provider", required=True)
    l.add_argument("--model", required=True)
    l.add_argument("--output-mode", default="strict_json_schema")
    l.add_argument("--thinking", action="store_true")
    l.add_argument("--reasoning-effort", default=None)
    s = sub.add_parser("status")
    args = parser.parse_args()
    prepare_environment()
    campaign = Campaign()
    if args.command == "status":
        print(json.dumps({
            "used": campaign.used, "remaining": campaign.remaining,
            "phases": campaign.ledger.get("phases", []),
        }, indent=2))
        return 0
    thinking = None if args.provider in ("gemini", "openrouter") and not args.thinking else bool(args.thinking)
    campaign.configure_route(
        args.provider, args.model, args.output_mode, thinking, args.reasoning_effort
    )
    if args.command == "validate":
        result = campaign.validate_route(
            args.provider, args.model, args.output_mode, thinking, args.reasoning_effort
        )
        print(json.dumps(result, indent=2))
        return 0 if result["valid"] else 2
    campaign.context = {
        "provider": args.provider, "model": args.model, "output_mode": args.output_mode,
        "reasoning_effort": args.reasoning_effort,
    }
    if args.command == "benchmark":
        run_benchmark(campaign, args.label, args.provider, args.model, args.output_mode, args.cases)
    elif args.command == "lifecycle":
        campaign.context["provider"] = args.provider
        campaign.context["model"] = args.model
        campaign.context["output_mode"] = args.output_mode
        campaign.context["reasoning_effort"] = args.reasoning_effort
        run_lifecycle(campaign, args.blueprint, args.label)
    print(json.dumps({
        "used": campaign.used, "remaining": campaign.remaining,
        "last_phase": campaign.ledger.get("phases", [])[-1] if campaign.ledger.get("phases") else None,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
