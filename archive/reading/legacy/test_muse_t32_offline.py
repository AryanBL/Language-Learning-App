"""Offline checks for T3.2. Run with the backend Python and unittest."""

import asyncio
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import httpx

import test_muse_experiments as muse
from app.assessment.contracts import BANDS
from app.assessment.reading.skill import LANGUAGES


EXAMPLES = (
    ("en", "screening", 42),
    ("fr", "screening", 43),
    ("en", "A1", 44),
    ("en", "C2", 45),
    ("fr", "B2", 46),
)


def fixture_output(slots, *, t33=False):
    paragraph, group = ("p1", "g1") if t33 else ("p", "g")
    heading_refs = muse.HEADING_REFS[:4] if t33 else muse.MC_REFS
    evidence = {"kind": "text", "anchors": [{"paragraph": paragraph, "text": "Missing excerpt."}]}
    options = [{"ref": ref, "text": ref} for ref in muse.MC_REFS]
    headings = [{"ref": ref, "text": ref} for ref in heading_refs]
    question_fields = {
        "MULTIPLE_CHOICE": {"options": options, "answer": "a", "evidence": evidence},
        "TRUE_FALSE_NOT_GIVEN": {"judgment": {"answer": "TRUE", "evidence": evidence}},
        "MATCHING_HEADINGS": {"group": group, "paragraph": paragraph,
                              "answer": heading_refs[0], "evidence": evidence},
        "SENTENCE_COMPLETION": {"answer": ["body"], "normalization": {"ignore_case": True},
                                "evidence": evidence},
        "SHORT_ANSWER": {"answer": ["body"], "normalization": {"ignore_case": True},
                         "evidence": evidence},
        "REFERENCE_IDENTIFICATION": {"options": options, "answer": "a",
                                     "expression": evidence["anchors"][0],
                                     "referent": evidence["anchors"][0], "additional_anchors": []},
    }
    return {
        "rationale": "Offline fixture",
        "passages": {row["slot"]: {
            "title": None, "paragraphs": [{"ref": paragraph, "text": "Passage body."}],
            "heading_groups": [{"ref": group, "reuse": True, "headings": headings}]
            if any(q["family"] == "MATCHING_HEADINGS" for q in row["questions"]) else [],
        } for row in slots},
        "questions": {q["slot"]: {"prompt": "Prompt", "justification": "Explanation",
                                **question_fields[q["family"]]}
                      for row in slots for q in row["questions"]},
    }


class T32OfflineTest(unittest.TestCase):
    def test_context_for_every_supported_blueprint_and_language(self):
        for language in LANGUAGES:
            for blueprint in ("screening", *BANDS):
                with self.subTest(language=language, blueprint=blueprint):
                    args = SimpleNamespace(language=language, blueprint=blueprint, seed=42)
                    ctx, _, record = muse._select_t32(args)
                    self.assertEqual((ctx.language, ctx.blueprint_id), (language, blueprint))
                    self.assertEqual(len(record["slots"]), 2)
                    prompt = muse._t3_skill(ctx, record["slots"])
                    specification = json.loads(prompt.split(f"# Selected {blueprint} blueprint\n")[1]
                                               .split("\n\n", 1)[0])
                    for spec, slot in zip(specification["passage_specs"], record["slots"], strict=True):
                        self.assertEqual(spec["count"], 1)
                        self.assertEqual(spec["genre_purposes"], {slot["genre"]: slot["purpose"]})
                        self.assertEqual(spec["allowed_topics"], [slot["topic"]])

    def test_example_requests_cover_every_family(self):
        seen = set()
        real_client = httpx.AsyncClient
        for language, blueprint, seed in EXAMPLES:
            with self.subTest(language=language, blueprint=blueprint, seed=seed):
                args = SimpleNamespace(test="T3.2", language=language, blueprint=blueprint,
                                       seed=seed, model=None)
                _, _, preview = muse._select_t32(args)
                body_log = []
                raw_content = json.dumps(fixture_output(preview["slots"]))
                usage = {"prompt_tokens": 10, "completion_tokens": 8, "total_tokens": 18,
                         "completion_tokens_details": {"reasoning_tokens": 2}}

                def handler(request):
                    body_log.append(json.loads(request.content))
                    return httpx.Response(200, json={
                        "choices": [{"finish_reason": "stop", "message": {"content": raw_content}}],
                        "usage": usage,
                    })

                def client(**kwargs):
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
                    request_path, response_path = folder / "request.json", folder / "response.json"
                    stdout = io.StringIO()
                    with (patch.object(httpx, "AsyncClient", client),
                          patch("app.config.get_settings", return_value=None),
                          patch("app.assessment.text_ai.configuration.resolve_reading", return_value=config),
                          patch.object(muse, "_artifact_paths", return_value=(request_path, response_path)),
                          contextlib.redirect_stdout(stdout)):
                        self.assertEqual(asyncio.run(muse.run(args)), 0)
                    self.assertEqual(len(body_log), 1)
                    body = body_log[0]
                    self.assertEqual(json.loads(request_path.read_text())["body"], body)
                    self.assertEqual(json.loads((folder / "allocation.json").read_text()), preview)
                    payload = json.loads(body["messages"][1]["content"])
                    self.assertEqual(payload["language"], language)
                    self.assertEqual(payload["slots"], preview["slots"])
                    response = json.loads(response_path.read_text())
                    self.assertEqual(response["usage"], usage)
                    self.assertGreaterEqual(response["elapsed_request_seconds"], 0)
                    self.assertEqual(stdout.getvalue().splitlines()[-1], raw_content)
                    draft = json.loads((folder / "reconstructed-draft.json").read_text())
                    self.assertEqual((len(draft["passages"]), len(draft["questions"])), (2, 8))
                    validation = json.loads((folder / "validation.json").read_text())
                    self.assertEqual(validation["pydantic"], "pass")
                    self.assertEqual(validation["assembly"], "fail")
                    self.assertIn("excerpt_not_found", {error["code"] for error in validation["errors"]})

                for passage in preview["slots"]:
                    for question in passage["questions"]:
                        family = question["family"]
                        seen.add(family)
                        self.assertIn(f"## {family}\n", body["messages"][0]["content"])
                        schema = body["response_format"]["json_schema"]["schema"]
                        properties = schema["properties"]["questions"]["properties"][question["slot"]]
                        if family == "REFERENCE_IDENTIFICATION":
                            self.assertTrue({"expression", "referent", "answer"}.issubset(properties["required"]))
        self.assertEqual(seen, set(muse.FAMILY_DEFS))
