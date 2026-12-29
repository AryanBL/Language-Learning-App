#!/usr/bin/env python3
"""Reading v2.6.0 post-fix reviewer campaign script.

Manages the 60-POST global inference budget, maintains a ledger, and
executes the campaign phases described in the evaluation specification.
All inference goes through the production pipeline; no credentials are
printed or stored.
"""

import json
import os
import sys
from datetime import UTC, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "backend"))

os.environ.setdefault("RUN_LIVE_AI_TESTS", "1")

from app.config import get_settings  # noqa: E402
from app.assessment.reading import bank, configuration  # noqa: E402
from app.assessment.reading.diagnostic import disposable_bank  # noqa: E402
from app.assessment.reading.profiles import MODERN  # noqa: E402
from app.assessment.reading.skill import Allocation, select_allocations  # noqa: E402
from app.migrate import migrate  # noqa: E402
from psycopg import sql  # noqa: E402
from psycopg.rows import dict_row  # noqa: E402
from psycopg.types.json import Jsonb  # noqa: E402
from uuid import UUID, uuid4  # noqa: E402

CAMPAIGN_DIR = Path(__file__).resolve().parent
LEDGER_PATH = CAMPAIGN_DIR / "ledger.json"
MANIFEST_PATH = CAMPAIGN_DIR / "manifest.json"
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


def record_request(ledger, entry):
    ledger["requests"].append(entry)
    save_ledger(ledger)
    return entry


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
    return f"http_{status}"


class BudgetExceeded(RuntimeError):
    pass


class CampaignContent:
    """Wrap ConfiguredContent to count every dispatch against the budget."""

    def __init__(self, ledger, role, blueprint, candidate_id=None):
        self.ledger = ledger
        self.role = role
        self.blueprint = blueprint
        self.candidate_id = candidate_id or str(uuid4())
        settings = get_settings()
        self._content = bank.ConfiguredContent(exchange=self._exchange, replay=False)
        self._pending = None

    def _exchange(self, config, body, metadata, max_bytes, deadline):
        if remaining_budget(self.ledger) <= 0:
            raise BudgetExceeded(
                f"Campaign budget exhausted ({MAX_POSTS} POSTs); refusing dispatch"
            )
        from app.assessment.text_ai import transport

        attempt = {
            "campaign_id": self.ledger["campaign_id"],
            "request_id": str(uuid4()),
            "attempt_number": len(self.ledger["requests"]) + 1,
            "timestamp": now_iso(),
            "provider": config.metadata().get("provider"),
            "requested_model": config.model,
            "role": self.role,
            "blueprint": self.blueprint,
            "candidate_id": self.candidate_id,
            "operation": None,
            "wire_mode": None,
            "reasoning_settings": None,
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
        # Record initiation before dispatch
        record_request(self.ledger, dict(attempt))
        import time

        started = time.monotonic()
        try:
            status, response = transport._exchange(
                config, body, metadata, max_bytes, deadline
            )
            attempt["http_status"] = status
            attempt["latency_ms"] = round((time.monotonic() - started) * 1000)
            attempt["response_classification"] = classify_http(status)
            # Try to extract usage from response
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
            attempt["error"] = str(exc)
            record_request(self.ledger, attempt)
            raise
        finally:
            # Update the recorded request with final info
            for i, req in enumerate(self.ledger["requests"]):
                if req["request_id"] == attempt["request_id"]:
                    self.ledger["requests"][i] = attempt
                    break
            save_ledger(self.ledger)

    def complete(self, schema, operation, packet, system=""):
        self._pending = {"operation": operation, "candidate_id": self.candidate_id}
        return self._content.complete(schema, operation, packet, system)


def load_trace(path):
    import json

    trace = json.loads(Path(path).read_text(encoding="utf-8"))
    return trace


def run_lifecycle(ledger, blueprint, provider, model, output_mode, reasoning_effort=None):
    """Run a complete lifecycle via the diagnostic script's live path.

    Returns the diagnostic summary and the number of POSTs used.
    """
    from app.assessment.reading.diagnostic import run, WireTrace

    # Temporarily override settings via environment
    old_env = {}
    for key, value in {
        "READING_GENERATION_PROVIDER": provider,
        "READING_GENERATION_MODEL": model,
        "READING_GENERATION_OUTPUT_MODE": output_mode,
        "READING_REVIEW_PROVIDER": provider,
        "READING_REVIEW_MODEL": model,
        "READING_REVIEW_OUTPUT_MODE": output_mode,
    }.items():
        old_env[key] = os.environ.get(key)
        if value:
            os.environ[key] = value
        else:
            os.environ.pop(key, None)
    if reasoning_effort:
        old_env["READING_GENERATION_REASONING_EFFORT"] = os.environ.get(
            "READING_GENERATION_REASONING_EFFORT"
        )
        old_env["READING_REVIEW_REASONING_EFFORT"] = os.environ.get(
            "READING_REVIEW_REASONING_EFFORT"
        )
        os.environ["READING_GENERATION_REASONING_EFFORT"] = reasoning_effort
        os.environ["READING_REVIEW_REASONING_EFFORT"] = reasoning_effort
    else:
        os.environ.pop("READING_GENERATION_REASONING_EFFORT", None)
        os.environ.pop("READING_REVIEW_REASONING_EFFORT", None)

    try:
        settings = get_settings()  # re-read with overrides
        configuration.require_active_skill(settings.reading_timed_skill)

        trace = {
            "format": 1,
            "finished": False,
            "entry_point": "generate",
            "recorded_at": now_iso(),
            "blueprint": blueprint,
            "snapshot": configuration.current_config("en").model_dump(mode="json"),
            "budgets": {
                key: getattr(settings, key)
                for key in (
                    "reading_max_calls_per_module",
                    "reading_max_http_attempts",
                    "reading_module_deadline_seconds",
                    "reading_passage_attempts",
                    "reading_question_attempts",
                    "reading_length_repairs",
                    "reading_recovery_max_attempts",
                    "reading_similarity_enabled",
                    "reading_free_spacing_seconds",
                    "reading_custom_spacing_seconds",
                    "reading_custom_retry_base_seconds",
                    "reading_provider_failure_threshold",
                    "reading_provider_cooldown_seconds",
                    "reading_provider_configuration_cooldown_seconds",
                )
            },
            "allocations": [],
            "exchanges": [],
            "candidate_ids": [],
        }

        def save():
            pass

        dsn = os.environ.get("PROFILE_TEST_DATABASE_URL")
        if not dsn:
            raise RuntimeError("PROFILE_TEST_DATABASE_URL not set")

        posts_before = len(ledger["requests"])

        with disposable_bank(dsn) as db:
            report = run(db, trace, replay=False, save=save)

        posts_used = len(ledger["requests"]) - posts_before
        return report, posts_used
    finally:
        # Restore environment
        for key, value in old_env.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


def run_benchmark_case(ledger, provider, model, output_mode, case_index, case_data):
    """Run a single reviewer benchmark case via the production pipeline.

    Returns the result dict and POSTs used.
    """
    from app.assessment.text_ai import transport
    from app.assessment.reading import draft_contracts_v3, scope
    from app.assessment.reading.reviewer_benchmark import _source, _assemble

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
        clean = _assemble(raw, ctx, allocations, slots)
        case = __import__(
            "app.assessment.reading.reviewer_benchmark", fromlist=["CASES"]
        ).CASES[case_index]

        # Build the review packet
        assembly = _assemble(raw, ctx, allocations, slots)
        packet = {"public": bank._review_projection(assembly, ctx.skill_version)}

        posts_before = len(ledger["requests"])

        content = bank.ConfiguredContent(
            exchange=lambda config, body, metadata, max_bytes, deadline: _counted_exchange(
                ledger, config, body, metadata, max_bytes, deadline,
                role="review", blueprint="B2", provider=provider, model=model
            ),
            replay=False,
        )

        schema_compile = bank.load_blueprint_contexts(
            "en", "B2", "2.0.0", skill_version=ctx.skill_version
        )["review"].compile(
            families={q["family"] for q in raw["questions"]}
        )

        value, usage = content.complete(
            draft_contracts_v3.Review,
            "review",
            bank._config(ctx) | packet,
            schema_compile,
        )

        posts_used = len(ledger["requests"]) - posts_before

        # Decode and validate
        records = []
        try:
            draft = bank._validate_review_response(value, packet, records, audit={})
            schema_valid = True
        except Exception as exc:
            schema_valid = False
            draft = None
            validation_error = str(exc)

        if schema_valid:
            try:
                bank._check_review_contract(draft, bank.for_skill(ctx.skill_version))
                review = bank._assemble_review(
                    draft, assembly, ctx.skill_version, {}
                )
                contract_valid = True
            except Exception as exc:
                contract_valid = False
                review_error = str(exc)
        else:
            contract_valid = False
            review = None
            review_error = validation_error

        return {
            "case": case.name,
            "posts_used": posts_used,
            "schema_valid": schema_valid,
            "contract_valid": contract_valid,
            "normalizations": records,
            "review_error": review_error if not contract_valid else None,
            "review": review.model_dump(mode="json") if review else None,
        }
    finally:
        for key, value in old_env.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


def _counted_exchange(ledger, config, body, metadata, max_bytes, deadline,
                      role, blueprint, provider, model):
    from app.assessment.text_ai import transport
    import time

    if remaining_budget(ledger) <= 0:
        raise BudgetExceeded("Campaign budget exhausted")

    attempt = {
        "campaign_id": ledger["campaign_id"],
        "request_id": str(uuid4()),
        "attempt_number": len(ledger["requests"]) + 1,
        "timestamp": now_iso(),
        "provider": provider,
        "requested_model": model,
        "role": role,
        "blueprint": blueprint,
        "candidate_id": str(uuid4()),
        "operation": None,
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

    record_request(ledger, dict(attempt))
    started = time.monotonic()
    try:
        status, response = transport._exchange(config, body, metadata, max_bytes, deadline)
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
        record_request(ledger, attempt)
        raise
    finally:
        for i, req in enumerate(ledger["requests"]):
            if req["request_id"] == attempt["request_id"]:
                ledger["requests"][i] = attempt
                break
        save_ledger(ledger)


if __name__ == "__main__":
    print("Campaign module. Import and use run_lifecycle / run_benchmark_case.")
    print(f"Max posts: {MAX_POSTS}")
    ledger = load_ledger()
    print(f"Posts already used: {len(ledger['requests'])}/{MAX_POSTS}")
    print(f"Remaining: {remaining_budget(ledger)}")
