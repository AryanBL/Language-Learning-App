"""Offline allocation, wire-schema and validation checks for T3.3."""

import asyncio
import contextlib
import copy
import io
import json
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from statistics import mean
from types import SimpleNamespace
from unittest.mock import patch

import httpx

import test_muse_experiments as muse
from app.assessment.contracts import BANDS
from app.assessment.reading.bank import _strict_schema
from app.assessment.reading.draft_contracts import GenerationDraft
from app.assessment.reading.contracts import BLUEPRINT_VERSION
from app.assessment.reading.skill import LANGUAGES, covers, family_counts, family_mix, load_reading_skill
from app.assessment.text_ai.adapters import ADAPTERS
from test_muse_t32_offline import fixture_output


def arguments(language="en", blueprint="screening", seed=42):
    return SimpleNamespace(test="T3.3", language=language, blueprint=blueprint, seed=seed, model=None)


def sweep_allocations():
    rows = []
    for language in LANGUAGES:
        for blueprint in ("screening", *BANDS):
            stats = {"language": language, "blueprint": blueprint}
            bp = load_reading_skill("generate", language, blueprint, BLUEPRINT_VERSION).blueprint
            for test, allocator, compatibility in (
                ("T3.2", muse._joint_allocations, muse.COMPATIBILITY),
                ("T3.3", muse._t33_allocations, muse.T33_COMPATIBILITY),
            ):
                distinct = []
                layouts = set()
                family_totals = Counter()
                pairs = Counter()
                for seed in range(100):
                    allocations = allocator(bp, seed)
                    for a, spec in zip(allocations, bp.specs, strict=True):
                        assert len(a.families) == len(a.competencies) == 4
                        assert family_counts(a.families, spec)
                        assert covers(a.competencies, bp.groups(spec.band))
                        assert a.genre in spec.genre_purposes and a.topic in spec.allowed_topics
                        for f, c in zip(a.families, a.competencies, strict=True):
                            assert c in spec.allowed_competencies and f in compatibility[c]
                            pairs[f, c] += 1
                    left, right = allocations
                    assert left.genre != right.genre and left.topic != right.topic
                    families = left.families + right.families
                    competencies = left.competencies + right.competencies
                    assert family_mix(families, bp)
                    assert covers(competencies, bp.module_competency_groups)
                    distinct.append(len(set(competencies)))
                    layouts.add(tuple(tuple(sorted(zip(a.families, a.competencies, strict=True)))
                                      for a in allocations))
                    family_totals.update(families)
                stats[test] = {
                    "feasible": len(distinct),
                    "distinct_competencies_mean": mean(distinct),
                    "distinct_competencies_range": [min(distinct), max(distinct)],
                    "layouts": len(layouts),
                    "families": dict(sorted(family_totals.items())),
                    "r03_families": {f: n for (f, c), n in sorted(pairs.items()) if c == "R03"},
                }
            rows.append(stats)
    return rows


class T33OfflineTest(unittest.TestCase):
    def test_sweep(self):
        for row in sweep_allocations():
            with self.subTest(language=row["language"], blueprint=row["blueprint"]):
                baseline, revised = row["T3.2"], row["T3.3"]
                self.assertEqual(revised["feasible"], 100)
                self.assertGreaterEqual(revised["distinct_competencies_mean"],
                                        baseline["distinct_competencies_mean"])
                self.assertNotIn("SENTENCE_COMPLETION", revised["r03_families"])

    def test_terminal_schema_constraints_for_all_families(self):
        seen = set()
        config = SimpleNamespace(provider="openrouter", model=muse.MODEL, explicit_thinking=None,
                                 reasoning_effort="low", max_completion_tokens=12000,
                                 sampling={"temperature": 0.25}, output_mode="strict_json_schema")
        for blueprint in ("screening", *BANDS):
            args = arguments(blueprint=blueprint)
            ctx, _, record = muse._select_t32(args, t33=True)
            self.assertEqual(record, muse._select_t32(args, t33=True)[2])
            slots = record["slots"]
            schema = GenerationDraft.model_json_schema()
            muse._t2_object_schema(schema, slots, ctx.blueprint)
            muse._constrain_mc_refs(schema, slots)
            muse._constrain_t33_refs(schema, slots)
            body = ADAPTERS["openrouter"].body(config, [], GenerationDraft.__name__,
                                               schema, _strict_schema(schema))
            muse._inspect_t2_request(body, slots, ctx.blueprint)
            muse._inspect_mc_refs(body, slots)
            muse._inspect_t33_refs(body, slots)
            wire = body["response_format"]["json_schema"]["schema"]
            definitions = wire["$defs"]
            groups = definitions["DraftHeadingGroup"]["properties"]
            self.assertEqual(groups["ref"]["enum"], muse.GROUP_REFS)
            self.assertEqual(groups["headings"]["items"]["properties"]["ref"]["enum"], muse.HEADING_REFS)
            self.assertEqual(definitions["DraftParagraph"]["properties"]["ref"]["enum"],
                             muse.PARAGRAPH_REFS)
            for row in slots:
                for q in row["questions"]:
                    seen.add(q["family"])
                    fields = wire["properties"]["questions"]["properties"][q["slot"]]["properties"]
                    if q["family"] == "REFERENCE_IDENTIFICATION":
                        self.assertEqual(fields["options"]["items"]["properties"]["ref"]["enum"],
                                         ["a", "b", "c", "d"])
                        self.assertEqual(fields["answer"]["enum"], ["a", "b", "c", "d"])
                    if q["family"] == "MATCHING_HEADINGS":
                        self.assertEqual(fields["group"]["enum"], muse.GROUP_REFS)
                        self.assertEqual(fields["paragraph"]["enum"], muse.PARAGRAPH_REFS)
                        self.assertEqual(fields["answer"]["enum"], muse.HEADING_REFS)
        self.assertEqual(seen, set(muse.FAMILY_DEFS))

    def test_reference_resolution_still_checks_uniqueness_and_membership(self):
        ctx, allocations, record = muse._select_t32(arguments(blueprint="B2"), t33=True)
        slots = record["slots"]
        raw = fixture_output(slots, t33=True)
        draft = muse._reconstruct_t2_draft(raw, slots, ctx.blueprint)
        changes = {
            "REFERENCE_IDENTIFICATION": ("answer", "d", "invalid_reference"),
            "MATCHING_HEADINGS": ("group", "g2", "invalid_reference"),
        }
        for family, (field, value, code) in changes.items():
            modified = copy.deepcopy(draft)
            question = next(q for q in modified["questions"] if q["family"] == family)
            if family == "REFERENCE_IDENTIFICATION":
                question["options"] = question["options"][:2]
            question[field] = value
            result = muse._backend_validation(modified, ctx, slots, allocations, family, t33=True)
            self.assertEqual(result["pydantic"], "pass")
            self.assertEqual(result["reference_resolution"], "fail")
            self.assertIn((question["slot"], code),
                          {(error["entity"], error["code"]) for error in result["errors"]})
        question = next(q for q in draft["questions"] if q["family"] == "REFERENCE_IDENTIFICATION")
        question["options"][1]["ref"] = "a"
        result = muse._backend_validation(draft, ctx, slots, allocations, "duplicate", t33=True)
        self.assertIn((question["slot"], "duplicate_reference"),
                      {(error["entity"], error["code"]) for error in result["errors"]})

    def test_completion_checks_each_variant_without_rewriting(self):
        draft = {"questions": [
            {"family": "SENTENCE_COMPLETION", "slot": "q-a-1",
             "prompt": "The parcel is in the ____ room.",
             "answer": ["green", "the green", "green room"]},
            {"family": "SENTENCE_COMPLETION", "slot": "q-a-2",
             "prompt": "Le musée ouvre à ____.", "answer": ["neuf heures"]},
        ]}
        original = copy.deepcopy(draft)
        errors = muse._t33_completion_errors(draft)
        self.assertEqual([error["path"] for error in errors], [["answer", 1], ["answer", 2]])
        self.assertEqual(draft, original)

    def test_single_mocked_request_saves_artifacts(self):
        args = arguments(language="fr", blueprint="B2", seed=46)
        _, _, record = muse._select_t32(args, t33=True)
        raw = fixture_output(record["slots"], t33=True)
        usage = {"prompt_tokens": 10, "completion_tokens": 8, "total_tokens": 18,
                 "completion_tokens_details": {"reasoning_tokens": 2}}
        envelope = {"choices": [{"finish_reason": "stop", "message": {"content": json.dumps(raw)}}],
                    "usage": usage}
        calls = []
        real_client = httpx.AsyncClient

        def handler(request):
            calls.append(request)
            return httpx.Response(200, json=envelope)

        def client(**kwargs):
            self.assertEqual(kwargs["trust_env"], True)
            self.assertEqual(kwargs["follow_redirects"], False)
            return real_client(transport=httpx.MockTransport(handler), **kwargs)

        config = SimpleNamespace(
            provider="openrouter", model=muse.MODEL, endpoint=muse.ENDPOINT,
            credential=SimpleNamespace(get_secret_value=lambda: "offline-fixture"),
            output_mode="strict_json_schema", max_completion_tokens=12000,
            sampling={"temperature": 0.25}, reasoning_effort="low",
            timeout_seconds=5, deadline_seconds=20,
        )
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            paths = folder / "request.json", folder / "response.json"
            with (patch.object(httpx, "AsyncClient", client),
                  patch("app.config.get_settings", return_value=None),
                  patch("app.assessment.text_ai.configuration.resolve_reading", return_value=config),
                  patch.object(muse, "_artifact_paths", return_value=paths),
                  contextlib.redirect_stdout(io.StringIO())):
                self.assertEqual(asyncio.run(muse.run(args)), 0)
            self.assertEqual(len(calls), 1)
            body = json.loads(calls[0].content)
            self.assertEqual(json.loads(paths[0].read_text())["body"], body)
            self.assertEqual((body["model"], body["temperature"], body["max_tokens"], body["reasoning"]),
                             (muse.MODEL, 0.25, 12000, {"effort": "low"}))
            self.assertEqual(body["provider"], {"require_parameters": True, "allow_fallbacks": False,
                                               "max_price": {"prompt": 0, "completion": 0, "request": 0},
                                               "only": ["meta"]})
            self.assertIn("# T3.3 item checks", body["messages"][0]["content"])
            self.assertIn("R03: Ask what an identified word", body["messages"][0]["content"])
            self.assertEqual(json.loads((folder / "allocation.json").read_text()), record)
            response = json.loads(paths[1].read_text())
            self.assertEqual(json.loads(response["raw_body"]), envelope)
            self.assertEqual(response["usage"], usage)
            self.assertGreaterEqual(response["elapsed_request_seconds"], 0)
            reconstructed = json.loads((folder / "reconstructed-draft.json").read_text())
            for q in reconstructed["questions"]:
                self.assertEqual(q["prompt"], raw["questions"][q["slot"]]["prompt"])
            validation = json.loads((folder / "validation.json").read_text())
            self.assertEqual(validation["pydantic"], "pass")
            self.assertEqual(validation["candidate"], "not_run")
            self.assertEqual(validation["reference_resolution"], "fail")
