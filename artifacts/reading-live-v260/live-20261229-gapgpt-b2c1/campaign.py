#!/usr/bin/env python3
"""Full Reading v2.6.0 GapGPT B2/C1 end-to-end live campaign (2026-12-29).

Uses the unmodified production Reading v2.6.0 pipeline (passage generation,
opportunity discovery, independent qualification/allocation, question
authoring, distractor/e2e validation, independent review, targeted repair and
final backend approval) against a disposable PostgreSQL schema.

Provider configuration comes from root key.txt (GapGPT only). Credentials are
loaded into process memory only and never written to artifacts. At most two
retries per assessment (blueprint) are allowed; every inference POST is counted
before dispatch and recorded in a sanitized ledger. No application source,
schema, prompt, blueprint or repository configuration is modified.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import socket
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
DSN = "postgresql://language:language_dev_only@127.0.0.1:6432/language"
PROVIDER = "gapgpt"
MAX_RETRIES_PER_ASSESSMENT = 2
MAX_POSTS = 80  # safety cap only; the per-assessment retry guard is binding
CAMPAIGN_ID = "gapgpt-b2c1-20261229"
MANDATORY_STAGES = (
    "passage",
    "question_feasibility",
    "opportunity_review",
    "questions",
    "review",
)
TARGET_COMMIT = "4dff9773a48420c3ddb576d17ccb7a93834537a5"
INPUT_RATE = 0.15  # USD/M, verified GapGPT deepseek-v4.1-flash rate
OUTPUT_RATE = 0.60
CACHED_INPUT_RATE = 0.015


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


def _gapgpt_config():
    for line in (ROOT / "key.txt").read_text(encoding="utf-8").splitlines():
        parts = line.strip().split()
        if len(parts) >= 4 and parts[1].lower() == "gapgpt":
            return {"key": parts[0], "base_url": parts[2], "model": parts[3]}
    raise RuntimeError("GapGPT credential, base URL and model not found in key.txt")


CONFIG = _gapgpt_config()
MODEL = CONFIG["model"]
BASE_URL = CONFIG["base_url"]


def _install_gapgpt_resolver_workaround():
    """Skip the broken A record for api.gapgpt.ir (TLS EOF after ~5s).

    DNS returned both 185.143.233.235 and 185.143.234.235. The .233 address
    failed the TLS handshake consistently while .234 succeeded. This patch is
    process-local only (no system or repository configuration change).
    """
    original = socket.getaddrinfo
    broken = {"185.143.233.235"}

    def getaddrinfo(host, port, *args, **kwargs):
        rows = original(host, port, *args, **kwargs)
        if host in ("api.gapgpt.ir", b"api.gapgpt.ir"):
            working = [row for row in rows if row[4][0] not in broken]
            if working:
                return working
        return rows

    socket.getaddrinfo = getaddrinfo


def prepare_environment():
    _install_gapgpt_resolver_workaround()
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
        "provider": PROVIDER,
        "model": MODEL,
        "base_url": BASE_URL,
        "output_mode": "json_object",
        "thinking": False,
        "pricing_usd_per_million": {
            "input": INPUT_RATE,
            "output": OUTPUT_RATE,
            "cached_input": CACHED_INPUT_RATE,
        },
        "max_retries_per_assessment": MAX_RETRIES_PER_ASSESSMENT,
        "max_posts": MAX_POSTS,
        "retry_policy": (
            "Maximum two candidate retries per assessment (initial candidate plus at "
            "most two retries, i.e. three candidate attempts total, matching the "
            "GapGPT R06 campaign policy). Within a candidate, the production pipeline "
            "performs its configured passage-length repairs and bounded stage attempts. "
            "Candidate retries are bounded by setting max_refinements to the remaining "
            "retry allowance at runtime and by refusing fresh lifecycle launches beyond "
            "three candidate attempts per blueprint."
        ),
        "requests": [],
        "blocked_dispatches": [],
        "phases": [],
    }


class Campaign:
    def __init__(self):
        self.ledger = load_ledger()
        self.context = {
            "role": "unknown",
            "label": "unknown",
            "blueprint": None,
            "provider": PROVIDER,
            "model": MODEL,
            "output_mode": "json_object",
        }
        self.halted = None
        self.assessment_state = {}
        # Production candidate attempts are authoritative. A passage HTTP retry
        # after a transport failure belongs to the same candidate attempt; only
        # candidate objects recorded in lifecycle traces count as attempts.
        self.candidate_attempts = {}
        for phase in self.ledger.get("phases", []):
            if phase.get("kind") != "lifecycle":
                continue
            blueprint = phase.get("blueprint")
            summary_path = phase.get("summary_path")
            count = 0
            if summary_path:
                try:
                    summary = json.loads(Path(summary_path).read_text(encoding="utf-8"))
                    count = int(summary.get("candidate_attempts_this_lifecycle") or 0)
                except Exception:
                    count = 0
            if blueprint:
                self.candidate_attempts[blueprint] = (
                    self.candidate_attempts.get(blueprint, 0) + count
                )
        self.ledger["candidate_attempts_by_blueprint"] = dict(self.candidate_attempts)
        for key, count in self.candidate_attempts.items():
            self.assessment_state[key] = {
                "candidate_attempts": count,
                "retry_count": max(0, count - 1),
            }

    @property
    def used(self):
        return len(self.ledger["requests"])

    def save(self):
        save_json(LEDGER_PATH, self.ledger)

    def set_context(self, **context):
        self.context = {**self.context, **context}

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
            self.halted = "campaign_budget"
            self.ledger["blocked_dispatches"].append({
                "timestamp_utc": now_utc(),
                "timestamp_local": local_now(),
                "reason": "max_posts",
                "label": self.context.get("label"),
            })
            self.save()
            raise ProviderError("campaign_budget")
        if config.provider != PROVIDER or config.model != MODEL:
            self.halted = "configuration"
            self.ledger["blocked_dispatches"].append({
                "timestamp_utc": now_utc(),
                "timestamp_local": local_now(),
                "reason": "route_mismatch",
                "label": self.context.get("label"),
                "provider": config.provider,
                "model": config.model,
            })
            self.save()
            raise ProviderError("configuration")

        label = self.context.get("label") or "unknown"
        blueprint = self.context.get("blueprint")
        operation = metadata.get("operation")
        segment = self._segment_from_body(body) or operation or "unknown"
        state = self.assessment_state.setdefault(
            blueprint or label, {"candidate_attempts": 0, "retry_count": 0}
        )
        prior_attempts = self.candidate_attempts.get(blueprint, 0)
        if segment == "passage":
            candidate_attempt_index = prior_attempts + 1
            classification = (
                "candidate_initial" if candidate_attempt_index == 1 else "candidate_retry"
            )
        elif operation == "refine":
            candidate_attempt_index = prior_attempts
            classification = "candidate_retry"
        else:
            candidate_attempt_index = prior_attempts
            classification = "stage_request"
        retry_index = max(0, candidate_attempt_index - 1)

        spacing = 5.0
        last = self.ledger["requests"][-1].get("monotonic_end") if self.ledger["requests"] else None
        if last is not None:
            wait = spacing - (time.monotonic() - last)
            if wait > 0:
                time.sleep(wait)
        request_id = str(uuid4())
        route = config.metadata()
        canonical = json.dumps(body, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
        digest = hashlib.sha256(
            f"{config.provider}\0{config.model}\0{canonical}".encode()
        ).hexdigest()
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
            "label": label,
            "blueprint": blueprint,
            "operation": operation,
            "segment": segment,
            "request_digest": digest,
            "request_classification": classification,
            "assessment_candidate_attempt": candidate_attempt_index,
            "assessment_retry_index": retry_index,
            "assessment_retry_count_before": max(0, prior_attempts - 1),
            "lifecycle_retry_count_before": state.get("retry_count", 0),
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
            "estimated_cost_usd": None,
            "cost_basis": None,
            "error_code": None,
            "error_parameter": None,
            "outcome": None,
            "response_classification": "initiated",
            "monotonic_start": time.monotonic(),
        }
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
            entry["error_parameter"] = metadata.get("error_parameter")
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
            text = None
            if raw is not None:
                text = bytes(raw).decode("utf-8", "replace")
                safe_response = _clean(text, secrets)
                self._extract_usage(entry, text)
            wire_path = WIRE_DIR / f"request-{entry['request_number']:03d}.json"
            save_json(wire_path, {
                "request_number": entry["request_number"],
                "label": label,
                "blueprint": blueprint,
                "provider": entry["provider"],
                "requested_model": entry["requested_model"],
                "segment": segment,
                "classification": classification,
                "status": entry["http_status"],
                "request": safe_request,
                "response": safe_response,
            })
            if entry["estimated_cost_usd"] is None:
                input_tokens = entry.get("input_tokens")
                output_tokens = entry.get("output_tokens")
                if isinstance(input_tokens, int) and isinstance(output_tokens, int):
                    entry["estimated_cost_usd"] = round(
                        (input_tokens * INPUT_RATE + output_tokens * OUTPUT_RATE)
                        / 1_000_000,
                        8,
                    )
                    entry["cost_basis"] = "estimated_from_reported_tokens_flat_rates"
                else:
                    entry["cost_basis"] = "no_usage_returned"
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
        if entry.get("latency_ms") is None:
            entry["latency_ms"] = attempt.get("request_latency_ms")
        for key in ("error_code", "error_parameter"):
            if attempt.get(key):
                entry[key] = attempt[key]
    campaign.ledger.setdefault("sync_matches", {})[label] = {
        "ledger_requests": len(entries),
        "trace_inference_attempts": len(rows),
        "matched": matched,
    }
    campaign.save()
    return matched


def run_lifecycle(campaign: Campaign, blueprint: str, label: str):
    from app.assessment.llm_log import _clean
    from app.assessment.reading import configuration
    from app.assessment.reading.diagnostic import (
        BUDGET_FIELDS,
        TRACE_FORMAT,
        disposable_bank,
        run,
    )
    from app.assessment.reading.__main__ import inspect_operations
    from app.assessment.text_ai.configuration import credential_secrets
    from app.config import get_settings

    prior_candidate_attempts = campaign.candidate_attempts.get(blueprint, 0)
    if prior_candidate_attempts >= 1 + MAX_RETRIES_PER_ASSESSMENT:
        record = {
            "timestamp_utc": now_utc(),
            "timestamp_local": local_now(),
            "label": label,
            "blueprint": blueprint,
            "reason": "candidate_retry_limit",
            "prior_candidate_attempts": prior_candidate_attempts,
            "max_candidate_attempts": 1 + MAX_RETRIES_PER_ASSESSMENT,
        }
        campaign.ledger["blocked_dispatches"].append(record)
        campaign.halted = "campaign_retry_limit"
        campaign.save()
        raise RuntimeError("candidate_retry_limit")
    max_refinements = max(0, MAX_RETRIES_PER_ASSESSMENT - prior_candidate_attempts)
    campaign.set_context(role=f"lifecycle:{blueprint}", label=label, blueprint=blueprint)
    get_settings.cache_clear()
    settings = get_settings()
    route_output, route_valid = inspect_operations(settings)
    if not route_valid:
        raise RuntimeError("Configured GapGPT route failed local operation inspection")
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
    from dataclasses import replace
    from app.assessment.reading import profiles
    original_profile = profiles.MODERN
    profiles.MODERN = replace(original_profile, max_refinements=max_refinements)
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
        profiles.MODERN = original_profile
        posts = campaign.used - start_used
        entries = [e for e in campaign.ledger["requests"] if e.get("label") == label]
        synced = sync_lifecycle_ledger(campaign, label, trace) if trace.get("candidates") else 0
        state = campaign.assessment_state.get(
            blueprint or label, {"candidate_attempts": 0, "retry_count": 0}
        )
        summary = {
            "label": label,
            "blueprint": blueprint,
            "provider": campaign.context.get("provider"),
            "model": campaign.context.get("model"),
            "output_mode": campaign.context.get("output_mode"),
            "posts_used": posts,
            "prior_candidate_attempts": prior_candidate_attempts,
            "candidate_attempts_this_lifecycle": len(trace.get("candidates") or []),
            "max_refinements_applied": max_refinements,
            "candidate_retry_index": prior_candidate_attempts,
            "mandatory_requests": sum(
                1 for e in entries if e.get("request_classification") == "mandatory"
            ),
            "retry_requests": sum(
                1 for e in entries if e.get("request_classification") == "retry"
            ),
            "segments": [e.get("segment") for e in entries],
            "retry_indices": [e.get("assessment_retry_index") for e in entries],
            "elapsed_ms": round((time.monotonic() - start_local) * 1000),
            "report": report,
            "error": error,
            "halted_reason": campaign.halted,
            "synced_attempts": synced,
            "route_validation": {
                "valid": route_valid,
                "operations": route_output,
            },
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
    sub.add_parser("status")
    lifecycle = sub.add_parser("lifecycle")
    lifecycle.add_argument("--label", required=True)
    lifecycle.add_argument("--blueprint", choices=("B2", "C1"), required=True)
    args = parser.parse_args()
    prepare_environment()
    campaign = Campaign()
    if args.command == "status":
        print(json.dumps({
            "used": campaign.used,
            "phases": campaign.ledger.get("phases", []),
            "blocked": campaign.ledger.get("blocked_dispatches", []),
            "assessment_state": campaign.assessment_state,
        }, indent=2))
        return 0
    campaign.set_context(
        provider=PROVIDER,
        model=MODEL,
        output_mode="json_object",
        reasoning_effort=None,
    )
    run_lifecycle(campaign, args.blueprint, args.label)
    print(json.dumps({
        "used": campaign.used,
        "last_phase": campaign.ledger.get("phases", [])[-1]
        if campaign.ledger.get("phases") else None,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
