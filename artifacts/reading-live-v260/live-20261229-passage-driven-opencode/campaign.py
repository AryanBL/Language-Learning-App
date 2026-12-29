#!/usr/bin/env python3
"""Passage-driven Reading v2.6.0 live campaign runner (2026-12-29).

Uses the unmodified production Reading pipeline. Every inference POST is checked
against the per-assessment retry policy (at most two retries beyond the normal
mandatory stages) and persisted in a sanitized ledger before dispatch.
Credentials are loaded from key.txt only in process memory.
"""

from __future__ import annotations

import argparse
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
ATTEMPT_ROOT = CAMPAIGN_DIR / "attempts"
DSN = "postgresql://language:language_dev_only@127.0.0.1:6432/language"
PROVIDER = os.environ.get("CAMPAIGN_PROVIDER", "opencode")
MODEL = os.environ.get("CAMPAIGN_MODEL", "deepseek-v4.1-flash-free")
OUTPUT_MODE = os.environ.get("CAMPAIGN_OUTPUT_MODE", "prompt_json")
KEY_LABEL = os.environ.get("CAMPAIGN_KEY_LABEL", "opencode1")
BASE_URL = os.environ.get(
    "CAMPAIGN_BASE_URL",
    "https://opencode.ai/inference/openai/v1" if PROVIDER == "opencode" else "https://api.kilo.ai/api/gateway",
)
PRIOR_LEDGER_PATH = ROOT / "artifacts/reading-live-v260/live-20261229-passage-driven/ledger.json"
MAX_RETRIES_PER_ASSESSMENT = 2
MAX_POSTS = 40  # safety cap; the retry guard is the binding limit
CAMPAIGN_ID = "free-provider-live-20261229-passage-driven-opencode"
MANDATORY_STAGES = ("passage", "question_feasibility", "opportunity_review", "questions", "review")
TARGET_COMMIT = "3267d1ddba5f2d20d17f3aa052f9d01de1dbe234"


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


def _provider_key():
    for line in (ROOT / "key.txt").read_text(encoding="utf-8").splitlines():
        parts = line.strip().split(None, 1)
        if len(parts) >= 2 and parts[1].strip().lower() == KEY_LABEL:
            return parts[0]
    raise RuntimeError(f"{KEY_LABEL} credential not found in key.txt")


def _get_json(url, token=None, timeout=30):
    headers = {"Accept": "application/json", "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) reading-campaign/1.0"}
    if token:
        headers["Authorization"] = "Bearer " + token
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8", "replace")), None
    except urllib.error.HTTPError as exc:
        return exc.code, None, f"HTTP {exc.code}"
    except Exception as exc:
        return None, None, f"{type(exc).__name__}: {str(exc)[:160]}"


def run_provider_checks():
    """Non-inference free eligibility check for the selected catalogue route."""
    token = _provider_key()
    checks = {
        "campaign_id": CAMPAIGN_ID,
        "checked_at_utc": now_utc(),
        "checked_at_local": local_now(),
        "provider": PROVIDER,
        "credential_label": KEY_LABEL,
        "base_url": BASE_URL,
        "configured_model": MODEL,
        "inference_posts_dispatched": 0,
        "checks": {},
    }
    status, models, error = _get_json(f"{BASE_URL}/models", token)
    row = None
    count = None
    if status == 200 and isinstance(models, dict):
        rows = models.get("data") or []
        count = len(rows)
        row = next((r for r in rows if isinstance(r, dict) and r.get("id") == MODEL), None)
    checks["checks"]["models"] = {
        "method": "GET",
        "url": f"{BASE_URL}/models",
        "http_status": status,
        "model_count": count,
        "configured_model_present": row is not None,
        "error": error,
    }
    if row is not None:
        def _zero(value):
            try:
                return float(value) == 0.0
            except (TypeError, ValueError):
                return False
        pricing = row.get("pricing") if isinstance(row.get("pricing"), dict) else None
        cost = row.get("cost") if isinstance(row.get("cost"), dict) else None
        if pricing is not None:
            input_price = pricing.get("prompt")
            output_price = pricing.get("completion")
            internal_price = pricing.get("internal_reasoning", "0")
            free_confirmed = _zero(input_price) and _zero(output_price) and _zero(internal_price)
            evidence = {
                "model_id": row.get("id"),
                "name": row.get("name"),
                "pricing": pricing,
                "prompt_price_is_zero": _zero(input_price),
                "completion_price_is_zero": _zero(output_price),
                "internal_reasoning_price_is_zero": _zero(internal_price),
                "free_confirmed": free_confirmed,
                "context_length": row.get("context_length"),
                "supported_parameters": row.get("supported_parameters"),
                "note": "Read-only catalogue check; no inference probe was sent.",
            }
        else:
            cost = cost or {}
            text_cost = cost.get("text") if isinstance(cost.get("text"), dict) else {}
            input_cost = text_cost.get("input") if isinstance(text_cost.get("input"), dict) else {}
            output_cost = text_cost.get("output") if isinstance(text_cost.get("output"), dict) else {}
            input_price = input_cost.get("price")
            output_price = output_cost.get("price")
            cache = input_cost.get("cache") if isinstance(input_cost.get("cache"), dict) else {}
            cache_zero = all(_zero(v) for v in cache.values()) if cache else True
            free_confirmed = _zero(input_price) and _zero(output_price) and cache_zero and row.get("type") == "chat"
            evidence = {
                "model_id": row.get("id"),
                "name": row.get("name"),
                "type": row.get("type"),
                "cost": cost,
                "pricing": {"prompt": input_price, "completion": output_price},
                "prompt_price_is_zero": _zero(input_price),
                "completion_price_is_zero": _zero(output_price),
                "cache_prices_are_zero": cache_zero,
                "free_confirmed": free_confirmed,
                "note": "Read-only catalogue check; no inference probe was sent.",
            }
        checks["checks"]["free_eligibility"] = evidence
    save_json(PROVIDER_CHECKS_PATH, checks)
    return checks


def prepare_environment():
    """Inject key.txt credential and route/limits into process env only."""
    token = _provider_key()
    env_file = _dotenv_values(ROOT / ".env")
    providers = json.loads(env_file.get("AI_CUSTOM_PROVIDERS") or "{}")
    credentials = json.loads(env_file.get("AI_CREDENTIALS") or "{}")
    providers[PROVIDER] = {
        "base_url": BASE_URL,
        "model": MODEL,
        "adapter": "custom",
        "max_tokens_field": "max_tokens",
    }
    # Replace only the selected provider's aliases with key.txt credentials, in memory.
    credentials[PROVIDER] = {
        "generate": token,
        "review": token,
        "refine": token,
        "report": token,
        "solver": token,
    }
    os.environ["AI_CUSTOM_PROVIDERS"] = json.dumps(providers, separators=(",", ":"))
    os.environ["AI_CREDENTIALS"] = json.dumps(credentials, separators=(",", ":"))
    for stage in ("GENERATION", "REVIEW", "REFINEMENT", "REPORT", "SOLVER"):
        os.environ[f"READING_{stage}_PROVIDER"] = PROVIDER
        os.environ[f"READING_{stage}_MODEL"] = MODEL
        os.environ[f"READING_{stage}_OUTPUT_MODE"] = OUTPUT_MODE
        os.environ[f"READING_{stage}_THINKING"] = os.environ.get("CAMPAIGN_THINKING", "false")
        os.environ[f"READING_{stage}_REASONING_EFFORT"] = os.environ.get("CAMPAIGN_REASONING_EFFORT", " ")
        os.environ[f"READING_{stage}_THINKING_BUDGET"] = " "
        os.environ[f"READING_{stage}_CREDENTIAL_ALIAS"] = {
            "GENERATION": "generate",
            "REVIEW": "review",
            "REFINEMENT": "refine",
            "REPORT": "report",
            "SOLVER": "solver",
        }[stage]
    for key in (
        "READING_PASSAGE_MODEL",
        "READING_PASSAGE_REPAIR_MODEL",
        "READING_QUESTIONS_MODEL",
        "READING_GENERATION_FALLBACK_MODEL",
    ):
        os.environ[key] = " "
    os.environ["READING_ATTEMPT_LOG_DIRECTORY"] = str(ATTEMPT_ROOT)
    os.environ["RUN_LIVE_AI_TESTS"] = "1"
    # No app source or .env changes. Keep the reviewed production budgets.
    return token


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
        "branch": "reading-skill-revise",
        "tested_commit": TARGET_COMMIT,
        "provider": PROVIDER,
        "model": MODEL,
        "base_url": BASE_URL,
        "output_mode": OUTPUT_MODE,
        "max_retries_per_assessment": MAX_RETRIES_PER_ASSESSMENT,
        "max_posts": MAX_POSTS,
        "retry_policy": (
            "First request of each normal mandatory stage (passage, question_feasibility, "
            "opportunity_review, questions, review) is mandatory. Every other inference POST "
            "for the assessment, including corrective repairs/refinements, repeated stages, "
            "candidate retries and transport retries, counts as a retry. Maximum two retries "
            "per assessment; dispatch is refused at the third."
        ),
        "prior_campaign_retry_seed": {
            "ledger": str(PRIOR_LEDGER_PATH),
            "note": "B2 retry count is cumulative across the earlier failed passage-driven attempts on this branch.",
        },
        "requests": [],
        "blocked_dispatches": [],
        "phases": [],
    }


class Campaign:
    def __init__(self):
        self.ledger = load_ledger()
        self.context = {"role": "unknown", "label": "unknown", "blueprint": None}
        self.halted = None
        self.assessment_state = {}
        self.blueprint_retries = {}
        self.prior_retry_contributions = {}
        for entry in self.ledger.get("requests", []):
            label = entry.get("label")
            if not label:
                continue
            state = self.assessment_state.setdefault(label, {"seen": {}, "retry_count": 0})
            stage = entry.get("segment") or entry.get("operation") or "unknown"
            classification = entry.get("request_classification")
            if classification == "mandatory":
                state["seen"][stage] = state["seen"].get(stage, 0) + 1
            elif classification == "retry":
                state["retry_count"] += 1
                blueprint = entry.get("blueprint")
                if blueprint:
                    self.blueprint_retries[blueprint] = self.blueprint_retries.get(blueprint, 0) + 1
        if PRIOR_LEDGER_PATH.exists():
            try:
                prior = json.loads(PRIOR_LEDGER_PATH.read_text(encoding="utf-8"))
            except Exception:
                prior = {}
            for entry in prior.get("requests", []):
                if entry.get("request_classification") == "retry" and entry.get("blueprint"):
                    blueprint = entry["blueprint"]
                    self.blueprint_retries[blueprint] = self.blueprint_retries.get(blueprint, 0) + 1
                    self.prior_retry_contributions[blueprint] = self.prior_retry_contributions.get(blueprint, 0) + 1

    @property
    def used(self):
        return len(self.ledger["requests"])

    def save(self):
        save_json(LEDGER_PATH, self.ledger)

    def set_context(self, **context):
        self.context = {**self.context, **context}

    def validate_route(self):
        from app.assessment.reading.__main__ import inspect_operations
        from app.config import get_settings
        get_settings.cache_clear()
        settings = get_settings()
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
    def _classify(label, stage):
        state = Campaign._state_for_label.get(label) if hasattr(Campaign, "_state_for_label") else None
        return stage

    async def counted_exchange(self, config, body, metadata, max_bytes, deadline):
        from app.assessment.llm_log import _clean
        from app.assessment.text_ai import transport
        from app.assessment.text_ai.configuration import ProviderError, credential_secrets

        if self.halted:
            raise ProviderError(self.halted)
        if self.used >= MAX_POSTS:
            self.halted = "campaign_budget"
            self.ledger["blocked_dispatches"].append({
                "timestamp_utc": now_utc(), "timestamp_local": local_now(),
                "reason": "max_posts", "label": self.context.get("label"),
            })
            self.save()
            raise ProviderError("campaign_budget")
        if config.provider != PROVIDER or config.model != MODEL:
            self.halted = "configuration"
            self.ledger["blocked_dispatches"].append({
                "timestamp_utc": now_utc(), "timestamp_local": local_now(),
                "reason": "route_mismatch", "label": self.context.get("label"),
                "provider": config.provider, "model": config.model,
            })
            self.save()
            raise ProviderError("configuration")

        label = self.context.get("label") or "unknown"
        operation = metadata.get("operation")
        segment = self._segment_from_body(body) or operation or "unknown"
        state = self.assessment_state.setdefault(label, {"seen": {}, "retry_count": 0})
        seen_count = state["seen"].get(segment, 0)
        if segment in MANDATORY_STAGES and seen_count == 0:
            classification = "mandatory"
        else:
            classification = "retry"
        blueprint = self.context.get("blueprint")
        prior_blueprint_retries = self.blueprint_retries.get(blueprint, 0)
        retry_index = prior_blueprint_retries + (1 if classification == "retry" else 0)
        if classification == "retry" and prior_blueprint_retries >= MAX_RETRIES_PER_ASSESSMENT:
            self.halted = "campaign_retry_limit"
            record = {
                "timestamp_utc": now_utc(),
                "timestamp_local": local_now(),
                "label": label,
                "blueprint": blueprint,
                "reason": "retry_limit",
                "segment": segment,
                "operation": operation,
                "prior_retry_count": prior_blueprint_retries,
                "max_retries": MAX_RETRIES_PER_ASSESSMENT,
            }
            self.ledger["blocked_dispatches"].append(record)
            self.save()
            raise ProviderError("campaign_retry_limit")

        # Gentle pacing for a shared free route.
        spacing = 3.0
        last = self.ledger["requests"][-1].get("monotonic_end") if self.ledger["requests"] else None
        if last is not None:
            wait = spacing - (time.monotonic() - last)
            if wait > 0:
                time.sleep(wait)
        request_id = str(uuid4())
        route = config.metadata()
        canonical = json.dumps(body, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
        digest = hashlib.sha256(f"{config.provider}\0{config.model}\0{canonical}".encode()).hexdigest()
        entry = {
            "campaign_id": self.ledger["campaign_id"],
            "request_id": request_id,
            "request_number": self.used + 1,
            "timestamp_utc": now_utc(),
            "timestamp_local": local_now(),
            "provider": route.get("provider"),
            "credential_label": KEY_LABEL,
            "adapter": route.get("adapter"),
            "requested_model": route.get("requested_model"),
            "role": self.context.get("role"),
            "label": label,
            "blueprint": self.context.get("blueprint"),
            "operation": operation,
            "segment": segment,
            "request_digest": digest,
            "request_classification": classification,
            "assessment_retry_index": retry_index,
            "assessment_retry_count_before": prior_blueprint_retries,
            "lifecycle_retry_count_before": state["retry_count"],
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
            "error_code": None,
            "outcome": None,
            "response_classification": "initiated",
            "monotonic_start": time.monotonic(),
        }
        self.ledger["requests"].append(entry)
        state["seen"][segment] = seen_count + 1
        if classification == "retry":
            state["retry_count"] += 1
            self.blueprint_retries[blueprint] = prior_blueprint_retries + 1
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
                safe_text = _clean(text, secrets)
                wire_path = WIRE_DIR / f"request-{entry['request_number']:03d}.json"
                wire_path.parent.mkdir(parents=True, exist_ok=True)
                wire_path.write_text(json.dumps({
                    "request_number": entry["request_number"],
                    "label": label,
                    "provider": entry["provider"],
                    "requested_model": entry["requested_model"],
                    "segment": segment,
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
                    "model": data.get("model"), "provider": data.get("provider"),
                    "usage": data.get("usage"), "content": "".join(parts),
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
    matched = 0
    for index, entry in enumerate(entries):
        if index >= len(rows):
            break
        attempt = rows[index]
        matched += 1
        for key in (
            "segment", "operation", "outcome", "provider", "requested_model", "actual_model",
            "http_status", "finish_reason", "reasoning_control", "reasoning_observed",
            "normalizations",
        ):
            if key in attempt and attempt[key] is not None:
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
    campaign.ledger.setdefault("sync_matches", {})[label] = {
        "ledger_requests": len(entries), "trace_inference_attempts": len(rows), "matched": matched,
    }
    campaign.save()
    return matched


def run_lifecycle(campaign: Campaign, blueprint: str, label: str):
    from app.assessment.llm_log import _clean
    from app.assessment.reading import configuration
    from app.assessment.reading.diagnostic import BUDGET_FIELDS, TRACE_FORMAT, disposable_bank, run
    from app.assessment.text_ai.configuration import credential_secrets
    from app.config import get_settings

    campaign.set_context(role=f"lifecycle:{blueprint}", label=label, blueprint=blueprint)
    settings = get_settings()
    out_dir = CAMPAIGN_DIR / "lifecycles" / label
    suffix = 2
    while out_dir.exists():
        out_dir = CAMPAIGN_DIR / "lifecycles" / f"{label}-run{suffix}"
        suffix += 1
    out_dir.mkdir(parents=True, exist_ok=False)
    trace = {
        "format": TRACE_FORMAT,
        "finished": False,
        "entry_point": "generate",
        "recorded_at": now_utc(),
        "blueprint": blueprint,
        "snapshot": configuration.current_config("en").model_dump(mode="json"),
        "budgets": {key: getattr(settings, key) for key in BUDGET_FIELDS},
        "passage_plans": [],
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
    except BaseException as exc:
        error = {
            "type": type(exc).__name__,
            "code": getattr(exc, "code", None),
            "message": str(exc)[:500],
        }
    finally:
        campaign.restore_exchange(original)
        posts = campaign.used - start_used
        entries = [e for e in campaign.ledger["requests"] if e.get("label") == label]
        synced = sync_lifecycle_ledger(campaign, label, trace) if trace.get("candidates") else 0
        state = campaign.assessment_state.get(label, {"seen": {}, "retry_count": 0})
        summary = {
            "label": label,
            "blueprint": blueprint,
            "provider": campaign.context.get("provider"),
            "model": campaign.context.get("model"),
            "output_mode": campaign.context.get("output_mode"),
            "posts_used": posts,
            "mandatory_requests": sum(1 for e in entries if e.get("request_classification") == "mandatory"),
            "retry_requests": sum(1 for e in entries if e.get("request_classification") == "retry"),
            "segments": [e.get("segment") for e in entries],
            "retry_indices": [e.get("assessment_retry_index") for e in entries],
            "elapsed_ms": round((time.monotonic() - start_local) * 1000),
            "report": report,
            "error": error,
            "halted_reason": campaign.halted,
            "synced_attempts": synced,
            "attempt_log_root": str(ATTEMPT_ROOT),
            "attempt_log_ids": sorted({
                (candidate.get("provenance") or {}).get("attempt_log_id")
                for candidate in trace.get("candidates") or []
                if (candidate.get("provenance") or {}).get("attempt_log_id")
            }),
            "selected_passage_plan": trace.get("passage_plans"),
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
            "retry_requests": summary["retry_requests"],
            "completed_at": now_utc(),
            "completed_at_local": local_now(),
            "outcome": (report or {}).get("outcome") if report else None,
            "error": error,
            "halted_reason": campaign.halted,
            "summary_path": str(out_dir / "summary.json"),
        })
        campaign.save()
    return report or error


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("provider-checks")
    v = sub.add_parser("validate")
    sub.add_parser("status")
    l = sub.add_parser("lifecycle")
    l.add_argument("--label", required=True)
    l.add_argument("--blueprint", choices=("B2", "C1"), required=True)
    args = parser.parse_args()
    prepare_environment()
    if args.command == "provider-checks":
        checks = run_provider_checks()
        print(json.dumps({
            "saved": str(PROVIDER_CHECKS_PATH),
            "free_confirmed": checks["checks"].get("free_eligibility", {}).get("free_confirmed"),
            "model_present": checks["checks"]["models"]["configured_model_present"],
            "http_status": checks["checks"]["models"]["http_status"],
        }, indent=2))
        return 0
    campaign = Campaign()
    if args.command == "status":
        print(json.dumps({
            "used": campaign.used,
            "phases": campaign.ledger.get("phases", []),
            "blocked": campaign.ledger.get("blocked_dispatches", []),
            "assessment_state": campaign.assessment_state,
            "blueprint_retry_counts": campaign.blueprint_retries,
            "prior_retry_contributions": campaign.prior_retry_contributions,
        }, indent=2))
        return 0
    checks = json.loads(PROVIDER_CHECKS_PATH.read_text()) if PROVIDER_CHECKS_PATH.exists() else None
    free_ok = bool(
        checks and checks.get("checks", {}).get("free_eligibility", {}).get("free_confirmed")
    )
    if not free_ok:
        print("Free eligibility has not been confirmed by provider-checks; refusing inference.", file=sys.stderr)
        return 2
    if args.command == "validate":
        print(json.dumps(campaign.validate_route(), indent=2))
        return 0
    campaign.context = {
        "provider": PROVIDER, "model": MODEL, "output_mode": OUTPUT_MODE,
        "reasoning_effort": None,
    }
    run_lifecycle(campaign, args.blueprint, args.label)
    print(json.dumps({
        "used": campaign.used,
        "last_phase": campaign.ledger.get("phases", [])[-1] if campaign.ledger.get("phases") else None,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
