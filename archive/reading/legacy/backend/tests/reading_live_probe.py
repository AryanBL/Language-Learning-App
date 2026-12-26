"""Opt-in development probe. Run from backend after fixture verification."""

import argparse
import json
import os
from dataclasses import asdict, dataclass
from secrets import token_urlsafe
from time import monotonic
from unittest.mock import patch
from uuid import uuid4

import httpx
import psycopg
from psycopg import sql
from psycopg.conninfo import make_conninfo
from psycopg.rows import dict_row

from app.assessment.reading import bank
from app.assessment.text_ai import transport
from app.assessment.text_ai.configuration import ProviderError, resolve_reading
from app.config import get_settings
from app.migrate import migrate

BASE = "https://openrouter.ai/api/v1"
MODEL = "meta/muse-ember-1.1:free"
STAGES = {
    "generation": (0.25, "low", 120, 180),
    "review": (None, "medium", 180, 240),
    "refinement": (0.3, "low", 120, 180),
}


def preflight(key, route):
    with httpx.Client(timeout=12, follow_redirects=False) as http:
        listed = http.get(f"{BASE}/models").raise_for_status().json()["data"]
        model = next((record for record in listed if record["id"] == MODEL), None)
        endpoints = http.get(f"{BASE}/models/{MODEL}/endpoints").raise_for_status().json()
        selected = next(
            (row for row in endpoints["data"]["endpoints"] if row["tag"] == route), None
        )
        if (
            not model
            or not selected
            or any(
                row["pricing"].get(field) not in {"0", 0}
                for row in (model, selected)
                for field in ("prompt", "completion")
            )
        ):
            raise SystemExit("Required model route did not verify at zero cost.")
        supported = set(selected["supported_parameters"])
        if not {"reasoning", "temperature", "max_tokens", "structured_outputs"} <= supported:
            raise SystemExit("Required model route lacks a requested parameter.")
        if not {"low", "medium"} <= set(model.get("reasoning", {}).get("supported_efforts", [])):
            raise SystemExit("Required reasoning levels did not verify.")
        quota = (
            http.get(f"{BASE}/key", headers={"Authorization": "Bearer " + key})
            .raise_for_status()
            .json()["data"]
            .get("free_model_daily_requests", {})
        )
        remaining = quota.get("remaining")
        if type(remaining) is not int or remaining < 2:
            raise SystemExit("Verified free allowance cannot cover generation and review.")
        return min(12, remaining)


@dataclass
class Budget:
    limit: int
    count: int = 0
    stopped: bool = False

    def claim(self):
        if self.stopped or self.count >= self.limit:
            raise ProviderError("configuration", "live_probe_budget")
        self.count += 1


def operation_settings():
    settings = {}
    for operation, (temperature, effort, timeout, deadline) in STAGES.items():
        settings.update(
            {
                f"reading_{operation}_{name}": value
                for name, value in {
                    "provider": "openrouter",
                    "model": MODEL,
                    "temperature": temperature,
                    "reasoning_effort": effort,
                    "thinking": None,
                    "thinking_budget": None,
                    "max_completion_tokens": 12000,
                    "timeout_seconds": timeout,
                    "deadline_seconds": deadline,
                    "output_mode": "strict_json_schema",
                    "top_p": None,
                    "top_k": None,
                    "frequency_penalty": None,
                    "presence_penalty": None,
                }.items()
            }
        )
    return settings


def verify_screening_delivery(dsn, module_id, language, frontend_origin):
    """Use a fresh synthetic profile to exercise assignment and exposure in the probe schema."""
    from fastapi.testclient import TestClient

    from app.auth import service as auth
    from app.db import get_pool
    from app.main import app

    env = {"DATABASE_URL": dsn, "READING_DIAGNOSTIC_V2_ENABLED": "true"}
    with patch.dict(os.environ, env), patch.object(auth, "send_verification") as mailbox:
        get_settings.cache_clear()
        get_pool.cache_clear()
        try:
            with TestClient(app, headers={"Origin": frontend_origin}) as client:
                credentials = {
                    "email": f"probe-{uuid4().hex}@example.org",
                    "password": token_urlsafe(27),
                }
                if client.post("/api/auth/register", json=credentials).status_code != 201:
                    raise RuntimeError("Probe profile registration failed")
                token = mailbox.call_args.args[1]
                if client.post("/api/auth/verify", json={"token": token}).status_code != 200:
                    raise RuntimeError("Probe profile verification failed")
                if client.post("/api/auth/login", json=credentials).status_code != 200:
                    raise RuntimeError("Probe profile login failed")
                if language != "en":
                    raise RuntimeError("English is the only supported language")
                profile = client.post(
                    "/api/profiles",
                    json={
                        "learning_language": language,
                        "support_language": "en",
                    },
                ).json()["id"]

                def start():
                    response = client.post(
                        f"/api/profiles/{profile}/attempts",
                        json={
                            "skill": "reading",
                            "request_id": str(uuid4()),
                        },
                    )
                    if response.status_code != 200:
                        raise RuntimeError("Probe reading attempt could not start")
                    return response.json()["id"]

                attempt = start()
                assignment = client.post(
                    f"/api/attempts/{attempt}/reading/stage", json={"stage": 1}
                )
                if assignment.status_code != 200:
                    raise RuntimeError("Approved probe screening module could not be assigned")
                reading = assignment.json()["reading"]
                with psycopg.connect(dsn) as db:
                    row = db.execute(
                        "SELECT module_id FROM reading_deliveries WHERE id=%s",
                        (reading["delivery_id"],),
                    ).fetchone()
                if (
                    not row
                    or str(row[0]) != module_id
                    or len(reading["module"]["scoring_units"]) != 8
                ):
                    raise RuntimeError("Incorrect probe module or learner payload")
                archived = client.post(f"/api/attempts/{attempt}/reading/archive", json={})
                if archived.status_code != 200:
                    raise RuntimeError("Probe attempt could not be archived")
                repeat = client.post(f"/api/attempts/{start()}/reading/stage", json={"stage": 1})
                if repeat.status_code != 503:
                    raise RuntimeError("Probe screening module exposure was not enforced")
                return {
                    "assignment_status": assignment.status_code,
                    "retake_status": repeat.status_code,
                }
        finally:
            get_pool.cache_clear()
            get_settings.cache_clear()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--authorized", action="store_true")
    parser.add_argument("--route", choices=("meta", "google-vertex/global"), default="meta")
    parser.add_argument("--screening", choices=("en",))
    args = parser.parse_args()
    if not args.authorized or os.environ.get("RUN_LIVE_AI_TESTS") != "1":
        parser.error("Live testing requires explicit authorization and RUN_LIVE_AI_TESTS=1.")
    settings = get_settings()
    if settings.app_environment == "production":
        parser.error("Use a development or test application environment.")
    selected = settings.model_copy(update=operation_settings())
    configs = [resolve_reading(selected, op) for op in ("generate", "review", "refine")]
    credential = configs[0].credential
    if not credential or any(c.credential != credential for c in configs):
        parser.error("A single OpenRouter credential must be shared across the three operations.")
    if any(c.endpoint != f"{BASE}/chat/completions" for c in configs):
        parser.error("The probe requires the official OpenRouter Chat Completions endpoint.")
    try:
        budget = Budget(preflight(credential.get_secret_value(), args.route))
    except (httpx.HTTPError, ValueError, KeyError, TypeError):
        raise SystemExit("Could not verify OpenRouter pricing, parameters and quota.") from None
    original_exchange = transport._exchange

    async def exchange(config, body, metadata, max_bytes, deadline):
        if (
            config.endpoint != f"{BASE}/chat/completions"
            or body.get("model") != MODEL
            or body.get("models")
            or body.get("plugins")
            or config.credential != credential
            or monotonic() >= deadline
        ):
            raise ProviderError("configuration", "live_probe_route")
        body["provider"] = {
            "only": [args.route],
            "allow_fallbacks": False,
            "require_parameters": True,
        }
        budget.claim()
        print(json.dumps({"post": budget.count, "model": MODEL, "route": args.route}), flush=True)
        status, response = await original_exchange(config, body, metadata, max_bytes, deadline)
        if status in {401, 402, 403, 429}:
            budget.stopped = True
        if status == 200:
            try:
                cost = (json.loads(response).get("usage") or {}).get("cost")
                budget.stopped |= isinstance(cost, int | float) and cost > 0
            except (TypeError, ValueError, AttributeError):
                pass
        return status, response

    schema = f"reading_probe_{uuid4().hex}"
    with psycopg.connect(settings.dsn, autocommit=True) as db:
        db.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(schema)))
    dsn = make_conninfo(settings.dsn, options="-c search_path=" + schema)
    migrate(dsn)
    print(json.dumps({"inventory_schema": schema, "post_limit": budget.limit}), flush=True)
    sequence = (
        [(args.screening, "screening")]
        if args.screening
        else [
            ("en", "screening"),
            ("en", "A1"),
            ("en", "B1"),
            ("en", "C2"),
        ]
    )
    prior_approved = True
    repair_reserved = False
    repeated: set[tuple[str, str]] = set()
    with (
        psycopg.connect(dsn, autocommit=True, row_factory=dict_row) as db,
        patch.object(transport, "_exchange", exchange),
    ):
        for index, (language, blueprint) in enumerate(sequence):
            remaining = budget.limit - budget.count
            if budget.stopped or remaining < 2 or (blueprint == "C2" and not prior_approved):
                break
            extra = remaining - 2 * (len(sequence) - index)
            # One optional scoped repair while preserving the standard path for later samples.
            can_repair = extra >= 2 and not repair_reserved
            trial = selected.model_copy(
                update={
                    "reading_generation_attempts": 2 if can_repair else 1,
                    "reading_max_calls_per_module": min(remaining, 4 if can_repair else 2),
                }
            )
            with patch.object(bank, "get_settings", lambda: trial):
                result = bank.generate(db, language, blueprint, bank.ConfiguredContent())
            rows = db.execute(
                "SELECT id, status, provenance FROM reading_modules "
                "WHERE provenance->>'trace_id'=%s "
                "ORDER BY generated_at",
                (result.trace_id,),
            ).fetchall()
            print(
                json.dumps(
                    {"language": language, "blueprint": blueprint, **asdict(result), "rows": rows},
                    default=str,
                ),
                flush=True,
            )
            if result.module_id and blueprint == "screening":
                delivery = verify_screening_delivery(
                    dsn, result.module_id, language, selected.frontend_origin
                )
                print(json.dumps({"module_id": result.module_id, **delivery}), flush=True)
            prior_approved &= bool(result.module_id)
            repair_reserved |= len(rows) > 1
            fingerprints = {
                (defect["stage"], defect["code"])
                for row in rows
                for defect in row["provenance"].get("defects", [])
            }
            if repeated.intersection(fingerprints):
                break
            repeated.update(fingerprints)
    print(json.dumps({"posts_used": budget.count, "inventory_schema": schema}), flush=True)


if __name__ == "__main__":
    main()
