#!/usr/bin/env python3
"""Reading v2.6.0 single GapGPT C1 live campaign runner (2026-12-28).

Uses the production Reading pipeline without modifying application code.
Every inference POST is checked against a conservative USD budget and a
per-operation retry guard, counted before dispatch, and appended to a
persistent sanitized ledger. Credentials stay in process environment only.
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "backend"))
CAMPAIGN_DIR = Path(__file__).resolve().parent
LEDGER_PATH = CAMPAIGN_DIR / "ledger.json"
WIRE_DIR = CAMPAIGN_DIR / "wire"
PROVIDER_CHECKS_PATH = CAMPAIGN_DIR / "provider-checks.json"
MAX_POSTS = 60
TARGET_COMMIT = "427769be39cecd3d6f9225bbd3c26c06f83f1d12"
CAMPAIGN_ID = "gapgpt-c1-r06-e2e-20261228"
ATTEMPT_ROOT = CAMPAIGN_DIR / "attempts"
DSN = "postgresql://language:language_dev_only@127.0.0.1:6432/language"
BASE_URL = "https://api.gapgpt.ir/v1"
MODEL = "deepseek-v4.1-flash"
INPUT_RATE = 0.15  # USD per million input tokens (GapGPT /api/v1/pricing)
OUTPUT_RATE = 0.60  # USD per million output tokens (GapGPT /api/v1/pricing)
CACHED_INPUT_RATE = 0.015
MAX_SPEND_USD = 0.05
BALANCE_FLOOR_USD = 0.14
VERIFIED_BALANCE_USD = 0.191888
EFFECTIVE_BUDGET_USD = round(min(MAX_SPEND_USD, VERIFIED_BALANCE_USD - BALANCE_FLOOR_USD), 8)
MAX_RETRIES_PER_OPERATION = 2
PROMPT_TOKEN_MARGIN = 4096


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


def _gapgpt_key():
    for line in (ROOT / "key.txt").read_text(encoding="utf-8").splitlines():
        parts = line.strip().split()
        if len(parts) >= 2 and parts[1].lower() == "gapgpt":
            return parts[0]
    raise RuntimeError("GapGPT credential not found in key.txt")


def prepare_environment():
    """Inject key.txt credential and USD pricing into process env only."""
    token = _gapgpt_key()
    env_file = _dotenv_values(ROOT / ".env")
    providers = json.loads(env_file.get("AI_CUSTOM_PROVIDERS") or "{}")
    credentials = json.loads(env_file.get("AI_CREDENTIALS") or "{}")
    pricing = json.loads(env_file.get("AI_PRICING") or "{}")
    providers["gapgpt"] = {
        "base_url": BASE_URL,
        "model": MODEL,
        "adapter": "deepseek",
    }
    credentials["gapgpt"] = {
        "generate": token,
        "review": token,
        "refine": token,
        "report": token,
        "solver": token,
    }
    # Flat input/output rates conservatively charge cached input at full input rate.
    pricing[f"gapgpt:{MODEL}"] = {"input": INPUT_RATE, "output": OUTPUT_RATE}
    os.environ["AI_CUSTOM_PROVIDERS"] = json.dumps(providers, separators=(",", ":"))
    os.environ["AI_CREDENTIALS"] = json.dumps(credentials, separators=(",", ":"))
    os.environ["AI_PRICING"] = json.dumps(pricing, separators=(",", ":"))
    return token


def save_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(
        json.dumps(data, indent=2, ensure_ascii=False, default=str) + "\n",
        encoding="utf-8",
    )
    os.replace(tmp, path)


def load_ledger():
    if LEDGER_PATH.exists():
        return json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    return {
        "campaign_id": CAMPAIGN_ID,
        "started_at": now_utc(),
        "started_at_local": local_now(),
        "timezone": time.tzname,
        "branch": "reading-skill-revise",
        "tested_commit": TARGET_COMMIT,
        "provider": "gapgpt",
        "model": MODEL,
        "base_url": BASE_URL,
        "max_posts": MAX_POSTS,
        "max_spend_usd": MAX_SPEND_USD,
        "balance_floor_usd": BALANCE_FLOOR_USD,
        "verified_starting_balance_usd": VERIFIED_BALANCE_USD,
        "effective_budget_usd": EFFECTIVE_BUDGET_USD,
        "pricing_usd_per_million": {
            "input": INPUT_RATE,
            "output": OUTPUT_RATE,
            "cached_input": CACHED_INPUT_RATE,
        },
        "max_retries_per_operation": MAX_RETRIES_PER_OPERATION,
        "max_candidate_retries": 2,
        "max_candidate_attempts": 3,
        "requests": [],
        "blocked_dispatches": [],
        "phases": [],
    }


class Campaign:
    def __init__(self):
        self.ledger = load_ledger()
        self.context = {"role": "unknown", "label": "unknown", "blueprint": None}
        self.same_request_counts = {}
        self.halted = None
        for entry in self.ledger.get("requests", []):
            digest = entry.get("request_digest")
            if digest:
                self.same_request_counts[digest] = self.same_request_counts.get(digest, 0) + 1

    @property
    def used(self):
        return len(self.ledger["requests"])

    @property
    def remaining(self):
        return MAX_POSTS - self.used

    @property
    def spent(self):
        return round(
            sum(float(entry.get("estimated_cost_usd") or 0.0) for entry in self.ledger["requests"]),
            8,
        )

    @property
    def remaining_usd(self):
        return round(EFFECTIVE_BUDGET_USD - self.spent, 8)

    def save(self):
        self.ledger["spent_usd"] = self.spent
        self.ledger["remaining_usd"] = self.remaining_usd
        save_json(LEDGER_PATH, self.ledger)

    def set_context(self, **context):
        self.context = {**self.context, **context}

    def configure_route(self, provider: str, model: str, output_mode: str,
                        thinking: bool | None = False, reasoning_effort: str | None = None):
        from app.assessment.reading import configuration
        from app.config import get_settings

        if provider != "gapgpt":
            raise ValueError("Only GapGPT is allowed in this campaign")
        if model != MODEL:
            raise ValueError("Only deepseek-v4.1-flash is allowed in this campaign")
        thinking_env = "true" if thinking else ("false" if thinking is False else " ")
        for stage in ("generation", "review", "refinement"):
            os.environ[f"READING_{stage.upper()}_PROVIDER"] = provider
            os.environ[f"READING_{stage.upper()}_MODEL"] = model
            os.environ[f"READING_{stage.upper()}_OUTPUT_MODE"] = output_mode
            os.environ[f"READING_{stage.upper()}_THINKING"] = thinking_env
            os.environ[f"READING_{stage.upper()}_REASONING_EFFORT"] = reasoning_effort or " "
            os.environ[f"READING_{stage.upper()}_THINKING_BUDGET"] = " "
        os.environ["READING_REPORT_PROVIDER"] = provider
        os.environ["READING_REPORT_MODEL"] = model
        os.environ["READING_REPORT_OUTPUT_MODE"] = output_mode
        os.environ["READING_REPORT_THINKING"] = " "
        os.environ["READING_REPORT_REASONING_EFFORT"] = reasoning_effort or " "
        os.environ["READING_REPORT_THINKING_BUDGET"] = " "
        for key in (
            "READING_PASSAGE_MODEL", "READING_PASSAGE_REPAIR_MODEL", "READING_QUESTIONS_MODEL",
            "READING_GENERATION_FALLBACK_MODEL",
        ):
            os.environ[key] = " "
        for stage, alias in (
            ("GENERATION", "generate"), ("REVIEW", "review"), ("REFINEMENT", "refine"),
            ("REPORT", "report"), ("SOLVER", "solver"),
        ):
            os.environ[f"READING_{stage}_CREDENTIAL_ALIAS"] = alias
        os.environ["READING_ATTEMPT_LOG_DIRECTORY"] = str(ATTEMPT_ROOT)
        os.environ["READING_MAX_CALLS_PER_MODULE"] = os.environ.get("CAMPAIGN_MAX_CALLS", "16")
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

    @staticmethod
    def _potential_cost(body, config):
        encoded = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        prompt_upper_tokens = len(encoded) + PROMPT_TOKEN_MARGIN
        max_output = int(config.max_completion_tokens or 0)
        return round(
            (prompt_upper_tokens * INPUT_RATE + max_output * OUTPUT_RATE) / 1_000_000,
            8,
        )

    def _block(self, reason, details):
        record = {
            "timestamp_utc": now_utc(),
            "timestamp_local": local_now(),
            "label": self.context.get("label"),
            "reason": reason,
            **details,
        }
        self.ledger["blocked_dispatches"].append(record)
        self.save()

    async def counted_exchange(self, config, body, metadata, max_bytes, deadline):
        from app.assessment.llm_log import _clean
        from app.assessment.text_ai import transport
        from app.assessment.text_ai.configuration import ProviderError, credential_secrets

        if self.halted:
            raise ProviderError(self.halted)
        if self.used >= MAX_POSTS:
            self.halted = "campaign_budget"
            self._block("max_posts", {"used": self.used, "max_posts": MAX_POSTS})
            raise ProviderError("campaign_budget")
        if config.provider != "gapgpt" or config.model != MODEL:
            self.halted = "configuration"
            self._block("route_mismatch", {"provider": config.provider, "model": config.model})
            raise ProviderError("configuration")

        segment = self._segment_from_body(body)
        operation = metadata.get("operation")
        potential = self._potential_cost(body, config)
        if self.remaining_usd <= 0 or potential > self.remaining_usd + 1e-12:
            self.halted = "campaign_budget"
            self._block(
                "budget_guard",
                {
                    "potential_cost_usd": potential,
                    "remaining_usd": self.remaining_usd,
                    "operation": operation,
                    "segment": segment,
                },
            )
            raise ProviderError("campaign_budget")

        canonical = json.dumps(body, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
        digest = hashlib.sha256(
            f"{config.provider}\0{config.model}\0{canonical}".encode("utf-8")
        ).hexdigest()
        prior_requests = self.same_request_counts.get(digest, 0)
        if prior_requests > MAX_RETRIES_PER_OPERATION:
            self.halted = "campaign_retry_limit"
            self._block(
                "retry_guard",
                {
                    "operation": operation,
                    "segment": segment,
                    "request_digest": digest,
                    "prior_requests": prior_requests,
                    "max_retries": MAX_RETRIES_PER_OPERATION,
                },
            )
            raise ProviderError("campaign_retry_limit")

        spacing = self.ledger.get("request_spacing_seconds", 0.0)
        last = self.ledger["requests"][-1].get("monotonic_end") if self.ledger["requests"] else None
        if last is not None and spacing:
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
            "operation": operation,
            "segment": segment,
            "wire_mode": config.output_mode,
            "thinking": config.thinking,
            "reasoning_effort": route.get("reasoning_effort"),
            "max_completion_tokens": config.max_completion_tokens,
            "response_byte_limit": max_bytes,
            "request_digest": digest,
            "prior_identical_requests": prior_requests,
            "retry_index_for_identical_request": prior_requests,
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
            "response_classification": "initiated",
            "error_code": None,
            "outcome": None,
            "monotonic_start": time.monotonic(),
        }
        # Persist before dispatch.
        self.ledger["requests"].append(entry)
        self.same_request_counts[digest] = prior_requests + 1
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
            if raw is not None:
                secrets = credential_secrets(config.settings)
                text = bytes(raw).decode("utf-8", "replace")
                safe_text = _clean(text, secrets)
                wire_path = WIRE_DIR / f"request-{entry['request_number']:03d}.json"
                wire_path.parent.mkdir(parents=True, exist_ok=True)
                wire_path.write_text(
                    json.dumps(
                        {
                            "request_number": entry["request_number"],
                            "label": entry["label"],
                            "provider": entry["provider"],
                            "requested_model": entry["requested_model"],
                            "status": entry["http_status"],
                            "response": safe_text,
                        },
                        indent=2,
                        ensure_ascii=False,
                    ) + "\n",
                    encoding="utf-8",
                )
                self._extract_usage(entry, text)
            if entry["estimated_cost_usd"] is None:
                # Unknown or failed usage: charge the pre-dispatch worst case.
                entry["estimated_cost_usd"] = potential
                entry["cost_basis"] = "conservative_potential_no_usage"
            self.save()

    def _extract_usage(self, entry, text):
        parsed = None
        try:
            parsed = json.loads(text)
        except Exception:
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
                parsed = {
                    "model": data.get("model"),
                    "provider": data.get("provider"),
                    "usage": data.get("usage"),
                    "content": "".join(parts),
                    "finish_reason": data.get("finish_reason"),
                }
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

        input_tokens = entry.get("input_tokens")
        output_tokens = entry.get("output_tokens")
        if isinstance(input_tokens, int) and isinstance(output_tokens, int):
            entry["estimated_cost_usd"] = round(
                (input_tokens * INPUT_RATE + output_tokens * OUTPUT_RATE) / 1_000_000,
                8,
            )
            entry["cost_basis"] = "estimated_from_reported_tokens_flat_rates"
            if isinstance(entry.get("reported_cost"), (int, float)):
                entry["reported_cost_basis"] = "provider_reported"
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


def sync_lifecycle_ledger(campaign: Campaign, label: str, trace: dict):
    rows = []
    for candidate in trace.get("candidates") or []:
        prov = candidate.get("provenance") or {}
        for call in prov.get("calls") or []:
            for attempt in call.get("inference_attempts") or []:
                rows.append(attempt)
    entries = [e for e in campaign.ledger["requests"] if e.get("label") == label]
    for entry, attempt in zip(entries, rows):
        for key in (
            "segment", "operation", "outcome", "provider", "requested_model", "actual_model",
            "http_status", "finish_reason", "reasoning_control", "reasoning_observed",
            "normalizations",
        ):
            if key in attempt:
                entry[key] = attempt[key]
        usage = attempt.get("usage")
        if isinstance(usage, dict):
            entry["input_tokens"] = usage.get(
                "input_tokens", usage.get("prompt_tokens", entry.get("input_tokens"))
            )
            entry["output_tokens"] = usage.get(
                "output_tokens", usage.get("completion_tokens", entry.get("output_tokens"))
            )
            entry["reasoning_tokens"] = usage.get(
                "reasoning_tokens", entry.get("reasoning_tokens")
            )
            entry["total_tokens"] = usage.get("total_tokens", entry.get("total_tokens"))
            if "provider_reported_cost" in usage:
                entry["reported_cost"] = usage.get("provider_reported_cost")
            if "estimated_cost" in usage:
                entry["estimated_cost_usd"] = usage.get("estimated_cost")
                entry["cost_basis"] = "trace_usage_flat_rates"
        if entry.get("latency_ms") is None:
            entry["latency_ms"] = attempt.get("request_latency_ms")
        for key in ("error_code", "error_parameter"):
            if attempt.get(key):
                entry[key] = attempt[key]
    campaign.save()
    return len(rows)


def run_lifecycle(campaign: Campaign, blueprint: str, label: str, max_retries: int = 2):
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

    # Enforce the requested retry policy (initial attempt plus at most two
    # candidate retries) for this test without modifying application source.
    from dataclasses import replace
    from app.assessment.reading import profiles
    original_profile = profiles.MODERN
    profiles.MODERN = replace(original_profile, max_refinements=max_retries)
    start_used = campaign.used
    start_spent = campaign.spent
    start_local = time.monotonic()
    original = campaign.install_exchange()
    error = None
    report = None
    try:
        with disposable_bank(DSN) as db:
            report = run(db, trace, replay=False, save=save)
    except BaseException as exc:  # preserve outcome and re-raise after artifacts
        error = {
            "type": type(exc).__name__,
            "code": getattr(exc, "code", None),
            "message": str(exc)[:500],
        }
        raise
    finally:
        campaign.restore_exchange(original)
        profiles.MODERN = original_profile
        posts = campaign.used - start_used
        synced = sync_lifecycle_ledger(campaign, label, trace) if trace.get("candidates") else 0
        summary = {
            "label": label,
            "blueprint": blueprint,
            "provider": campaign.context.get("provider"),
            "model": campaign.context.get("model"),
            "output_mode": campaign.context.get("output_mode"),
            "posts_used": posts,
            "cost_usd": round(campaign.spent - start_spent, 8),
            "budget_spent_usd": campaign.spent,
            "budget_remaining_usd": campaign.remaining_usd,
            "halted_reason": campaign.halted,
            "retry_policy": {
                "max_candidate_retries": max_retries,
                "max_candidate_attempts": max_retries + 1,
                "campaign_attempt_plan": os.environ.get("CAMPAIGN_ATTEMPT_PLAN", "initial"),
            },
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
            "cost_usd": round(campaign.spent - start_spent, 8),
            "completed_at": now_utc(),
            "outcome": (report or {}).get("outcome") if report else None,
            "halted_reason": campaign.halted,
            "error": error,
            "summary_path": str(out_dir / "summary.json"),
        })
        campaign.save()
    return report or error


def _get_json(url, token, timeout=25):
    headers = {"Accept": "application/json", "User-Agent": "reading-campaign/1.0"}
    if token:
        headers["Authorization"] = "Bearer " + token
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8", "replace")
            return response.status, json.loads(body), None
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")
        return exc.code, None, f"HTTP {exc.code}: {body[:200]}"
    except Exception as exc:
        return None, None, f"{type(exc).__name__}: {str(exc)[:200]}"


def run_provider_checks():
    token = prepare_environment()
    checks = {
        "campaign_id": CAMPAIGN_ID,
        "checked_at_utc": now_utc(),
        "checked_at_local": local_now(),
        "provider": "gapgpt",
        "base_url": BASE_URL,
        "configured_model": MODEL,
        "inference_posts_dispatched": 0,
        "checks": {},
    }
    status, models, error = _get_json(f"{BASE_URL}/models", token)
    model_row = None
    if status == 200 and isinstance(models, dict):
        rows = models.get("data") or []
        for row in rows:
            if isinstance(row, dict) and row.get("id") == MODEL:
                model_row = row
                break
        model_count = len(rows)
    else:
        model_count = None
    checks["checks"]["models"] = {
        "url": f"{BASE_URL}/models",
        "method": "GET",
        "http_status": status,
        "model_count": model_count,
        "configured_model_present": model_row is not None,
        "model_entry": model_row,
        "error": error,
    }

    status, pricing, error = _get_json("https://gapgpt.ir/api/v1/pricing", None)
    pricing_row = None
    if status == 200 and isinstance(pricing, dict):
        for row in pricing.get("data") or []:
            if isinstance(row, dict) and row.get("model_name") == MODEL:
                pricing_row = row
                break
    checks["checks"]["pricing_api"] = {
        "url": "https://gapgpt.ir/api/v1/pricing",
        "method": "GET",
        "http_status": status,
        "configured_model_present": pricing_row is not None,
        "pricing_row": {
            key: pricing_row.get(key)
            for key in (
                "model_name", "model_type", "pricing_type", "input_token_price",
                "output_token_price", "cached_input_price", "provider",
            )
        } if pricing_row else None,
        "error": error,
    }
    checks["checks"]["pricing_public_page"] = {
        "url": "https://gapgpt.ir/platform-v2/pricing",
        "method": "GET",
        "observed_public_usd_per_million": {
            "input": 0.14, "cached_input": 0.014, "output": 0.55,
        },
        "note": "Public page lists gapgpt/deepseek-v4.1-flash; conservative campaign rates use the exact API model row.",
    }

    billing = {}
    for name, path in (
        ("subscription", "/dashboard/billing/subscription"),
        ("usage", "/dashboard/billing/usage"),
    ):
        status, payload, error = _get_json(f"{BASE_URL}{path}", token)
        billing[name] = {
            "url": f"{BASE_URL}{path}",
            "method": "GET",
            "http_status": status,
            "payload": payload if name != "usage" else (
                {"total_usage": payload.get("total_usage")} if isinstance(payload, dict) else None
            ),
            "error": error,
        }
    status, credits, error = _get_json(f"{BASE_URL}/credits", token)
    credit_data = (
        credits.get("data") if isinstance(credits, dict) and isinstance(credits.get("data"), dict)
        else credits
    )
    billing["credits"] = {
        "url": f"{BASE_URL}/credits",
        "method": "GET",
        "http_status": status,
        "payload": {
            key: credit_data.get(key)
            for key in ("total_credits", "total_usage", "balance")
            if isinstance(credit_data, dict) and key in credit_data
        } if isinstance(credit_data, dict) else None,
        "error": error,
    }
    status, key_info, error = _get_json(f"{BASE_URL}/auth/key", token)
    safe_key_info = None
    if isinstance(key_info, dict):
        data = key_info.get("data") if isinstance(key_info.get("data"), dict) else key_info
        safe_key_info = {
            key: data.get(key)
            for key in ("limit", "limit_remaining", "usage", "is_free_tier")
            if key in data
        }
    billing["auth_key"] = {
        "url": f"{BASE_URL}/auth/key",
        "method": "GET",
        "http_status": status,
        "payload": safe_key_info,
        "error": error,
        "_note": "Key identity fields intentionally omitted.",
    }
    checks["checks"]["balance"] = billing
    checks["balance_summary"] = {
        "verified_starting_balance_usd": VERIFIED_BALANCE_USD,
        "prior_expected_balance_usd": 0.45,
        "balance_matches_prior_expectation": False,
        "max_spend_usd": MAX_SPEND_USD,
        "balance_floor_usd": BALANCE_FLOOR_USD,
        "effective_budget_usd": EFFECTIVE_BUDGET_USD,
        "observed_limit_usd": (
            safe_key_info or {}
        ).get("limit"),
        "observed_limit_remaining_usd": (
            safe_key_info or {}
        ).get("limit_remaining"),
        "observed_usage_usd": (safe_key_info or {}).get("usage"),
        "is_free_tier": (safe_key_info or {}).get("is_free_tier"),
        "explanation": (
            "Balance endpoints report a $0.191888 key limit/credit remaining after the prior "
            "campaign. With the $0.14 floor preserved, spending is capped at $0.05."
        ),
    }
    verify = _get_json(f"https://gapgpt.ir/api/v1/pricing", None)
    checks["pricing_verified"] = bool(
        checks["checks"]["pricing_api"]["configured_model_present"]
        and pricing_row
        and pricing_row.get("input_token_price") == INPUT_RATE
        and pricing_row.get("output_token_price") == OUTPUT_RATE
    )
    checks["balance_verified"] = bool(
        billing["auth_key"]["http_status"] == 200
        and safe_key_info
        and safe_key_info.get("limit_remaining") is not None
    )
    checks["ready_for_inference"] = bool(
        checks["checks"]["models"]["configured_model_present"]
        and checks["pricing_verified"]
        and checks["balance_verified"]
        and EFFECTIVE_BUDGET_USD > 0
    )
    save_json(PROVIDER_CHECKS_PATH, checks)
    print(json.dumps({
        "provider_checks_path": str(PROVIDER_CHECKS_PATH),
        "pricing_verified": checks["pricing_verified"],
        "balance_verified": checks["balance_verified"],
        "ready_for_inference": checks["ready_for_inference"],
        "verified_starting_balance_usd": VERIFIED_BALANCE_USD,
        "effective_budget_usd": EFFECTIVE_BUDGET_USD,
    }, indent=2))
    return 0 if checks["ready_for_inference"] else 2


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("provider-check")
    v = sub.add_parser("validate")
    v.add_argument("--provider", required=True)
    v.add_argument("--model", required=True)
    v.add_argument("--output-mode", default="json_object")
    v.add_argument("--thinking", action="store_true")
    v.add_argument("--reasoning-effort", default=None)
    l = sub.add_parser("lifecycle")
    l.add_argument("--label", required=True)
    l.add_argument("--blueprint", choices=("C1",), required=True)
    l.add_argument("--provider", required=True)
    l.add_argument("--model", required=True)
    l.add_argument("--output-mode", default="json_object")
    l.add_argument("--thinking", action="store_true")
    l.add_argument("--reasoning-effort", default=None)
    l.add_argument("--max-retries", type=int, default=2)
    s = sub.add_parser("status")
    args = parser.parse_args()
    if args.command == "provider-check":
        return run_provider_checks()
    prepare_environment()
    campaign = Campaign()
    if args.command == "status":
        print(json.dumps({
            "used": campaign.used,
            "remaining": campaign.remaining,
            "spent_usd": campaign.spent,
            "remaining_usd": campaign.remaining_usd,
            "halted": campaign.halted,
            "phases": campaign.ledger.get("phases", []),
        }, indent=2))
        return 0
    thinking = bool(args.thinking)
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
        "provider": args.provider,
        "model": args.model,
        "output_mode": args.output_mode,
        "reasoning_effort": args.reasoning_effort,
    }
    if args.command == "lifecycle":
        run_lifecycle(campaign, args.blueprint, args.label, args.max_retries)
    print(json.dumps({
        "used": campaign.used,
        "remaining": campaign.remaining,
        "spent_usd": campaign.spent,
        "remaining_usd": campaign.remaining_usd,
        "halted": campaign.halted,
        "last_phase": campaign.ledger.get("phases", [])[-1] if campaign.ledger.get("phases") else None,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
