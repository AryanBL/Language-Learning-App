#!/usr/bin/env python3
"""Reviewer benchmark runner for the Reading v2.6.0 post-fix campaign.

Runs reviewer benchmark cases against a live provider through the production
ConfiguredContent pipeline, tracking every inference POST against the campaign
budget, and evaluating results using the production _evaluate logic.
"""

import json
import os
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "backend"))

from app.assessment.reading import bank, configuration  # noqa: E402
from app.assessment.reading.diagnostic import disposable_bank  # noqa: E402
from app.assessment.reading.reviewer_benchmark import CASES, _assemble, _evaluate, _source  # noqa: E402
from app.assessment.text_ai import transport  # noqa: E402
from app.config import get_settings  # noqa: E402

CAMPAIGN_DIR = Path(__file__).resolve().parent
LEDGER_PATH = CAMPAIGN_DIR / "ledger.json"
MAX_POSTS = 60


def now_iso():
    return datetime.now(UTC).isoformat()


def load_ledger():
    if LEDGER_PATH.exists():
        return json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    return {
        "campaign_id": "reviewer-post-fix-20261227",
        "started_at": now_iso(),
        "max_posts": MAX_POSTS,
        "tested_commit": "cd01e4cb2110c126e3776f30c3866aeb2c929d30",
        "requests": [],
    }


def save_ledger(ledger):
    LEDGER_PATH.write_text(json.dumps(ledger, indent=2), encoding="utf-8")


def remaining_budget(ledger):
    return MAX_POSTS - len(ledger["requests"])


def classify_http(status):
    if status == 200:
        return "http_200"
    if status == 400:
        return "http_400"
    if status == 402:
        return "http_402"
    if status == 404:
        return "http_404"
    if status == 429:
        return "http_429"
    return f"http_{status or 'unknown'}"


class BudgetExceeded(RuntimeError):
    pass


def make_counted_exchange(ledger, role, provider, model):
    """Return an async exchange function that counts every dispatch."""

    async def exchange(config, body, metadata, max_bytes, deadline):
        if remaining_budget(ledger) <= 0:
            raise BudgetExceeded(
                f"Campaign budget exhausted ({MAX_POSTS} POSTs); refusing dispatch"
            )
        attempt = {
            "campaign_id": ledger["campaign_id"],
            "request_id": str(__import__("uuid").uuid4()),
            "attempt_number": len(ledger["requests"]) + 1,
            "timestamp": now_iso(),
            "provider": provider,
            "requested_model": model,
            "role": role,
            "operation": metadata.get("operation"),
            "wire_mode": metadata.get("output_mode"),
            "reasoning_settings": metadata.get("reasoning"),
            "completion_limit": max_bytes,
            "http_status": None,
            "latency_ms": None,
            "finish_reason": None,
            "input_tokens": None,
            "output_tokens": None,
            "reasoning_tokens": None,
            "total_tokens": None,
            "reported_cost": None,
            "response_classification": "initiated",
            "first_validation_failure": None,
            "final_operation_outcome": None,
        }
        ledger["requests"].append(dict(attempt))
        save_ledger(ledger)

        started = time.monotonic()
        try:
            status, response = await transport._exchange(
                config, body, metadata, max_bytes, deadline
            )
            attempt["http_status"] = status
            attempt["latency_ms"] = round((time.monotonic() - started) * 1000)
            attempt["response_classification"] = classify_http(status)
            try:
                body_text = response.decode("utf-8", "surrogateescape")
                data = json.loads(body_text)
                if isinstance(data, dict):
                    usage = data.get("usage", {})
                    attempt["input_tokens"] = usage.get("prompt_tokens")
                    attempt["output_tokens"] = usage.get("completion_tokens")
                    attempt["total_tokens"] = usage.get("total_tokens")
                    choices = data.get("choices", [])
                    if choices:
                        attempt["finish_reason"] = choices[0].get("finish_reason")
            except Exception:
                pass
            return status, response
        except Exception as exc:
            attempt["http_status"] = None
            attempt["latency_ms"] = round((time.monotonic() - started) * 1000)
            attempt["response_classification"] = "error"
            raise
        finally:
            for i, req in enumerate(ledger["requests"]):
                if req["request_id"] == attempt["request_id"]:
                    ledger["requests"][i] = attempt
                    break
            save_ledger(ledger)

    return exchange


def run_benchmark_case(case_index, provider, model, output_mode, ledger):
    """Run a single reviewer benchmark case via the production pipeline."""

    old_env = {}
    for key, value in {
        "READING_REVIEW_PROVIDER": provider,
        "READING_REVIEW_MODEL": model,
        "READING_REVIEW_OUTPUT_MODE": output_mode,
    }.items():
        old_env[key] = os.environ.get(key)
        if value:
            os.environ[key] = value
        else:
            os.environ.pop(key, None)

    try:
        settings = get_settings()
        configuration.require_active_skill(settings.reading_timed_skill)

        source = _source()
        ctx, allocations, slots, raw = source
        case = CASES[case_index]
        clean = _assemble(raw, ctx, allocations, slots)

        content = bank.ConfiguredContent(
            exchange=make_counted_exchange(ledger, "review", provider, model),
            replay=False,
        )

        def reviewer(schema, operation, data, system):
            raw, _model, usage = content.complete(schema, operation, data, system)
            return raw, usage

        return _evaluate(case, reviewer, source, clean)
    except BudgetExceeded:
        return {
            "case": CASES[case_index].name,
            "case_index": case_index,
            "budget_exceeded": True,
        }
    finally:
        for key, value in old_env.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Run reviewer benchmark case")
    parser.add_argument("case_index", type=int, help="Index of benchmark case to run")
    parser.add_argument("--provider", required=True, help="Provider name")
    parser.add_argument("--model", required=True, help="Model identifier")
    parser.add_argument("--output-mode", default="strict_json_schema", help="Output mode")
    args = parser.parse_args()

    ledger = load_ledger()
    print(f"Budget: {len(ledger['requests'])}/{MAX_POSTS} used, {remaining_budget(ledger)} remaining")

    result = run_benchmark_case(args.case_index, args.provider, args.model, args.output_mode, ledger)
    print(json.dumps(result, indent=2))
