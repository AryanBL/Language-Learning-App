#!/usr/bin/env python3
"""Compare three Reading V2 response schemas through direct OpenRouter cURL.

Offline validation (no network):
  python reading_schema_comparison.py --offline-fixture artifacts/reading-backend-diagnostics/current-backend-model-io.json

Live inference is opt-in and limited to three POSTs per run (one per schema):
  python reading_schema_comparison.py --live

Requires curl and jsonschema. Uses the archived legacy screening request.
"""
import argparse
import copy
import csv
import datetime as dt
import json
import os
import pathlib
import re
import subprocess
import sys
import time
from urllib.parse import quote

import reading_v2_curl_test as base

API = base.BASE
MAX_POSTS = 6
EXPERIMENTS = ("A", "B", "C")
LEGACY_REQUEST = (
    base.ROOT / "artifacts" / "reading-curl-test" / "20261213T184541216926Z"
    / "01-generation.request.json"
)


def load_key(path):
    value = os.environ.get("OPENROUTER_API_KEY")
    if value:
        return value
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        match = re.match(r"^\s*(?:export\s+)?OPENROUTER_API_KEY\s*=\s*(.*?)\s*$", line)
        if match:
            value = match.group(1).strip().strip('"\'')
            if value and not value.startswith("#"):
                return value
    raise RuntimeError("OPENROUTER_API_KEY not found in .env or environment")


def make_bodies():
    original = base.load_file(LEGACY_REQUEST)
    ctx = json.loads(original["messages"][1]["content"])
    question_slots = [q for p in ctx["slots"] for q in p["questions"]]
    families = {q["slot"]: q["family"] for q in question_slots}
    bodies = {}
    for label in EXPERIMENTS:
        body = copy.deepcopy(original)
        schema = body["response_format"]["json_schema"]["schema"]
        if label in ("B", "C"):
            schema["properties"]["passages"].update(minItems=len(ctx["slots"]), maxItems=len(ctx["slots"]))
            schema["properties"]["questions"].update(minItems=len(question_slots), maxItems=len(question_slots))
        if label == "C":
            # Each item is bound to its predetermined slot and family. The base
            # family definitions retain their strict object shapes.
            alternatives = []
            for slot, family in families.items():
                family_def = {
                    "MULTIPLE_CHOICE": "DraftMultipleChoice",
                    "TRUE_FALSE_NOT_GIVEN": "DraftTFNG",
                    "MATCHING_HEADINGS": "DraftMatching",
                    "SENTENCE_COMPLETION": "DraftExtractive",
                    "SHORT_ANSWER": "DraftExtractive",
                    "REFERENCE_IDENTIFICATION": "DraftReference",
                }[family]
                # Inline the strict family object; provider structured outputs
                # reject composition keywords such as oneOf/allOf.
                definition = copy.deepcopy(schema["$defs"][family_def])
                definition["properties"]["slot"] = {"const": slot}
                definition["properties"]["family"] = {"const": family}
                alternatives.append(definition)
            schema["properties"]["questions"]["items"] = {"anyOf": alternatives}
        bodies[label] = body
    return bodies


class Comparison:
    def __init__(self, args):
        self.args = args
        self.folder = args.output_dir
        self.events = []
        self.posts = 0
        self.key = None
        self.rows = []
        self.model = None

    def curl(self, method, url, *, auth=False, body=None, label=None, timeout=30):
        if method == "POST":
            if self.posts >= MAX_POSTS:
                raise RuntimeError(f"Hard limit of {MAX_POSTS} inference POSTs reached")
            self.posts += 1
        output = self.folder / (f"{label}.response.json" if label else ".metadata.tmp")
        cmd = ["curl", "--disable", "--config", "-", "--silent", "--show-error", "--proto", "=https",
               "--connect-timeout", "10", "--max-time", str(timeout), "--request", method,
               "--header", "Accept: application/json", "--output", str(output), "--write-out", "%{http_code}", url]
        if body is not None:
            req = self.folder / f"{label}.request.json"
            base.write_json(req, body)
            cmd += ["--header", "Content-Type: application/json", "--data-binary", "@" + str(req)]
        config = f'header = "Authorization: Bearer {self.key}"\n' if auth else ""
        start = time.monotonic()
        proc = subprocess.run(cmd, input=config, text=True, capture_output=True, check=False)
        elapsed = round(time.monotonic() - start, 3)
        status = int(proc.stdout) if proc.stdout.isdigit() else 0
        raw = output.read_text(encoding="utf-8", errors="replace") if output.exists() else ""
        if self.key:
            raw = raw.replace(self.key, "[REDACTED]")
        if label:
            output.write_text(raw, encoding="utf-8")
        elif output.exists():
            output.unlink()
        if proc.returncode or status != 200:
            message = ""
            try:
                error = json.loads(raw).get("error", {})
                message = error.get("message", "")
            except (ValueError, AttributeError):
                pass
            if label:
                self.events.append({"operation": "http_error", "experiment": label,
                                    "http_status": status, "curl_exit": proc.returncode,
                                    "latency_seconds": elapsed, "message": message})
            detail = f"{label or 'Preflight'} failed: curl={proc.returncode}, HTTP={status}"
            if message:
                detail += f" ({message})"
            raise RuntimeError(detail)
        return json.loads(raw), elapsed

    def preflight(self, body):
        model, route = body["model"], body["provider"]["only"][0]
        if not re.fullmatch(r"[\w.\-]+/[\w.\-]+:free", model):
            raise RuntimeError("An explicit :free model ID is required")
        catalog, _ = self.curl("GET", API + "/models")
        endpoint, _ = self.curl("GET", API + "/models/" + "/".join(quote(x, safe="") for x in model.split("/")) + "/endpoints")
        account, _ = self.curl("GET", API + "/key", auth=True)
        info = next((x for x in catalog["data"] if x.get("id") == model), None)
        route_info = next((x for x in endpoint["data"]["endpoints"] if x.get("tag") == route), None)
        if not info or not route_info:
            raise RuntimeError("Free model or selected route is not listed")
        for item in (info, route_info):
            prices = item.get("pricing", {})
            for field in ("prompt", "completion", "request", "internal_reasoning", "input_cache_read", "input_cache_write"):
                if field in prices and prices[field] is not None and not base.zero(prices[field]):
                    raise RuntimeError(f"Nonzero {field} price; inference blocked")
            if not all(base.zero(prices.get(k)) for k in ("prompt", "completion")):
                raise RuntimeError("Prompt/completion prices could not be verified as zero")
        params = set(route_info.get("supported_parameters", []))
        if not {"reasoning", "temperature", "max_tokens", "structured_outputs"} <= params:
            raise RuntimeError("Selected route does not advertise required inference parameters")
        if body["reasoning"]["effort"] not in info.get("reasoning", {}).get("supported_efforts", []):
            raise RuntimeError("Reasoning effort not confirmed by model metadata")
        ceiling = route_info.get("max_completion_tokens")
        if ceiling and body["max_tokens"] > int(ceiling):
            raise RuntimeError("Completion cap exceeds route limit")
        remaining = account["data"].get("free_model_daily_requests", {}).get("remaining")
        if type(remaining) is not int or remaining < len(self.args.experiments):
            raise RuntimeError("Insufficient verified free quota for all three inference calls")
        event = {"operation": "preflight", "model": model, "route": route,
                 "free_requests_remaining": remaining, "zero_price_verified": True,
                 "paid_fallback_disabled": body["provider"].get("allow_fallbacks") is False}
        self.events.append(event)

    def validate(self, label, envelope, body, latency=None, fixture=False):
        from jsonschema import Draft202012Validator
        choice = (envelope.get("choices") or [{}])[0]
        message = choice.get("message") or {}
        usage = envelope.get("usage") or {}
        event = {"experiment": label, "source": "fixture" if fixture else "curl",
                 "http_status": 200, "latency_seconds": latency,
                 "finish_reason": choice.get("finish_reason"), "model": envelope.get("model"),
                 "upstream": envelope.get("provider"), "prompt_tokens": usage.get("prompt_tokens"),
                 "completion_tokens": usage.get("completion_tokens"), "reasoning_tokens": (usage.get("completion_tokens_details") or {}).get("reasoning_tokens"),
                 "total_tokens": usage.get("total_tokens"), "cost": usage.get("cost")}
        try:
            draft = json.loads(message.get("content", ""))
            event["json_valid"] = True
        except (ValueError, TypeError):
            event.update(json_valid=False, schema_valid=False, validation_errors=["assistant content is not JSON"])
            self._save_result(label, event, None)
            return
        schema = body["response_format"]["json_schema"]["schema"]
        errors = list(Draft202012Validator(schema).iter_errors(draft))
        event["schema_valid"] = not errors
        event["validation_errors"] = ["/" + "/".join(map(str, e.absolute_path)) + ": " + e.message for e in errors[:20]]
        if event["cost"] is not None:
            event["zero_cost_reported"] = base.zero(event["cost"])
        self._save_result(label, event, draft)

    def _save_result(self, label, event, draft):
        self.events.append(event)
        self.rows.append(event)
        if draft is not None:
            base.write_json(self.folder / f"{label}.draft.json", draft)

    def run(self):
        bodies = make_bodies()
        self.model = bodies["A"]["model"]
        from jsonschema import Draft202012Validator
        for body in bodies.values():
            Draft202012Validator.check_schema(body["response_format"]["json_schema"]["schema"])
        fixtures = None
        if self.args.offline_fixture:
            capture = json.loads(self.args.offline_fixture.read_text(encoding="utf-8-sig"))
            if isinstance(capture, dict) and "choices" in capture:
                fixtures = capture
            else:
                if capture.get("live_inference_requests") != 0:
                    raise RuntimeError("Fixture capture must declare live_inference_requests: 0")
                fixture_call = next((c for c in capture.get("calls", []) if c.get("operation") == "generate" and c.get("fixture_response")), None)
                if not fixture_call:
                    raise RuntimeError("Fixture has no captured generation response")
                fixtures = fixture_call["fixture_response"]
            self.events.append({"operation": "offline", "network_calls": 0, "fixture": str(self.args.offline_fixture)})
        else:
            self.key = load_key(self.args.env_file)
            self.preflight(next(iter(bodies.values())))
        for label, body in bodies.items():
            if label not in self.args.experiments:
                continue
            if fixtures is not None:
                envelope = fixtures
                latency = None
                fixture = True
                base.write_json(self.folder / f"{label}.request.json", body)
                base.write_json(self.folder / f"{label}.response.json", envelope)
            else:
                envelope, latency = self.curl("POST", API + "/chat/completions", auth=True, body=body,
                                              label=label, timeout=180)
                fixture = False
            self.validate(label, envelope, body, latency, fixture)

    def write_outputs(self):
        fields = ["experiment", "source", "http_status", "latency_seconds", "finish_reason", "json_valid", "schema_valid",
                  "prompt_tokens", "completion_tokens", "reasoning_tokens", "total_tokens", "cost", "model", "upstream"]
        with (self.folder / "results.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(self.rows)
        summaries = {x["experiment"]: x for x in self.rows}
        descriptions = {
            "A": "Original array-based schema",
            "B": "Exact array-length constraints",
            "C": "Exact array lengths and slot-specific families",
        }
        lines = ["# Reading schema comparison", "", f"- Created (UTC): {dt.datetime.now(dt.timezone.utc).isoformat()}",
                 f"- Mode: {'offline fixture validation' if self.args.offline_fixture else 'live cURL'}",
                 f"- Inference POSTs: {self.posts + self.args.prior_post_attempts} total "
                 f"({self.posts} in this invocation; ceiling {MAX_POSTS} per invocation)",
                 f"- Model: `{self.model}`",
                 "- Archived inference settings (temperature 0.25, reasoning low, 12000 tokens)",
                 "- Provider restrictions: Meta route only; `allow_fallbacks=false`; zero-price caps retained", "",
                 "| Experiment | Schema change | JSON | Schema | Latency (s) | Prompt tokens | Completion tokens | Reasoning tokens | Total tokens | Cost |",
                 "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for label in EXPERIMENTS:
            row = summaries.get(label, {})
            vals = [label, descriptions[label], row.get("json_valid", "—"), row.get("schema_valid", "—"), row.get("latency_seconds") if row.get("latency_seconds") is not None else "unknown", row.get("prompt_tokens") if row.get("prompt_tokens") is not None else "unknown", row.get("completion_tokens") if row.get("completion_tokens") is not None else "unknown", row.get("reasoning_tokens") if row.get("reasoning_tokens") is not None else "unknown", row.get("total_tokens") if row.get("total_tokens") is not None else "unknown", row.get("cost") if row.get("cost") is not None else "unknown"]
            lines.append("| " + " | ".join(str(v) for v in vals) + " |")
        lines += ["", "## Validation details", "", "```json", json.dumps(self.events, ensure_ascii=False, indent=2), "```", "",
                  "Each response is validated against that experiment's transmitted schema. Offline fixture mode performs no inference. Live requests are not retried automatically; validation failures are retained in the row.",
                  "Offline fixture runs perform no network requests. Live runs require current model, endpoint pricing and free quota verification before the first inference POST; preflight requires quota for all three experiments. The script enforces a six POST maximum.", ""]
        (self.folder / "report.md").write_text("\n".join(lines), encoding="utf-8")
        base.write_json(self.folder / "results.json", self.events)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--offline-fixture", type=pathlib.Path, help="Replay a captured fixture without network access")
    mode.add_argument("--live", action="store_true", help="Run exactly three generation POSTs after free-only preflight")
    parser.add_argument("--env-file", type=pathlib.Path, default=pathlib.Path(".env"))
    parser.add_argument("--experiment", dest="experiments", action="append", choices=EXPERIMENTS,
                        help="Run only the selected experiment; may be repeated to resume a partial run")
    parser.add_argument("--prior-results", type=pathlib.Path,
                        help="Include prior experiment rows from a previous run's results.json in combined outputs")
    parser.add_argument("--prior-post-attempts", type=int, default=0,
                        help="Earlier inference POST attempts represented in a combined/resumed run")
    parser.add_argument("--output-dir", type=pathlib.Path, default=pathlib.Path("artifacts/reading-schema-comparison") / dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"))
    args = parser.parse_args()
    args.experiments = args.experiments or list(EXPERIMENTS)
    args.output_dir.mkdir(parents=True, exist_ok=False, mode=0o700)
    runner = Comparison(args)
    try:
        if args.prior_post_attempts < 0:
            raise RuntimeError("--prior-post-attempts cannot be negative")
        if args.prior_results:
            prior = json.loads(args.prior_results.read_text(encoding="utf-8-sig"))
            for row in prior:
                if row.get("experiment") in EXPERIMENTS and row.get("experiment") not in args.experiments:
                    runner.rows.append(row)
                    runner.events.append(row)
        if args.live and not __import__("shutil").which("curl"):
            raise RuntimeError("curl executable is missing")
        runner.run()
        status = "PASS" if all(r.get("schema_valid") for r in runner.rows) else "COMPLETED WITH SCHEMA VALIDATION FAILURES"
    except Exception as exc:
        status = "FAILED / BLOCKED"
        runner.events.append({"operation": "error", "detail": f"{type(exc).__name__}: {exc}"})
    runner.write_outputs()
    print(f"Status: {status}")
    print(f"Report: {args.output_dir / 'report.md'}")
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
