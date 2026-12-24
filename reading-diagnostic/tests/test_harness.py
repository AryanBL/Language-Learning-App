from __future__ import annotations

import json
import sys
import tempfile
import threading
import time
import unittest
from datetime import UTC, datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from harness.app import _write_summary  # noqa: E402
from harness.compose import ComposeStack  # noqa: E402
from harness.config import SolverSettings  # noqa: E402
from harness.diagnostic import ReadingDiagnostic  # noqa: E402
from harness.http import HttpResponse  # noqa: E402
from harness.records import RunDirectory  # noqa: E402
from harness.render import render_module  # noqa: E402
from harness.solver import Solver, SolverAnswer, parse_answer, solver_input  # noqa: E402


def module():
    return {
        "language": "en",
        "target_band": "B1",
        "passages": [
            {
                "id": "p1",
                "title": "A walk outside",
                "target_band": "B1",
                "word_count": 12,
                "paragraphs": [
                    {"id": "a", "text": "Mira walked to the green park today."}
                ],
            }
        ],
        "groups": [],
        "scoring_units": [
            {
                "id": "u1",
                "passage_id": "p1",
                "family": "MULTIPLE_CHOICE",
                "prompt": "Where did Mira walk?",
                "response": {
                    "options": [
                        {"id": "OPT_PARK", "text": "To a park"},
                        {"id": "OPT_HOME", "text": "To a home"},
                    ]
                },
            },
            {
                "id": "u2",
                "passage_id": "p1",
                "family": "SHORT_ANSWER",
                "prompt": "Which colour is named?",
                "response": {"max_words": 2},
            },
        ],
        # A private key is never accepted by the renderer's public fields.
        "private_answers": [{"unit_id": "u1", "answer": "OPT_PARK"}],
    }


class RenderAndAnswerTests(unittest.TestCase):
    def test_render_has_learner_content_and_no_private_key(self):
        rendered = render_module(module(), stage=1)
        self.assertIn("Mira walked to the green park today.", rendered)
        self.assertIn("Where did Mira walk?", rendered)
        self.assertIn("To a park", rendered)
        self.assertIn("Write no more than 2 words.", rendered)
        self.assertNotIn("private_answers", rendered)
        self.assertNotIn("OPT_PARK", rendered)

    def test_solver_input_contains_no_private_fields(self):
        supplied = solver_input(module())
        encoded = json.dumps(supplied)
        self.assertNotIn("private_answers", encoded)
        first, second = supplied["questions"]
        self.assertEqual(first["answer_kind"], "option_id")
        self.assertEqual(first["allowed_answers"][0]["id"], "OPT_PARK")
        self.assertEqual(second["answer_kind"], "written")
        self.assertEqual(second["max_words"], 2)

    def test_parse_accepts_fenced_json(self):
        content = (
            "```json\n"
            + json.dumps(
                {
                    "answers": {"u1": "OPT_PARK", "u2": "green"},
                    "rationales": {"u1": "Mira went to the park."},
                }
            )
            + "\n```"
        )
        answers, rationales = parse_answer(content, module())
        self.assertEqual(answers, {"u1": "OPT_PARK", "u2": "green"})
        self.assertEqual(rationales["u1"], "Mira went to the park.")

    def test_parse_rejects_option_text_and_word_limit(self):
        with self.assertRaisesRegex(ValueError, "must be one of"):
            parse_answer(
                json.dumps({"answers": {"u1": "To a park", "u2": "green"}}),
                module(),
            )
        with self.assertRaisesRegex(ValueError, "maximum is 2"):
            parse_answer(
                json.dumps({"answers": {"u1": "OPT_PARK", "u2": "dark green park"}}),
                module(),
            )


class FakeApi:
    def __init__(self):
        self.calls = []
        self.active_module = module()
        self.public_module = {
            key: value for key, value in module().items() if key != "private_answers"
        }

    def request(self, method, path, *, body=None, timeout=None):
        self.calls.append((method, path, body))
        if path.endswith("/start"):
            now = datetime.now(UTC)
            response = {
                "id": "attempt-1",
                "reading": {
                    "state": "in_progress",
                    "stage": 1,
                    "delivery_id": "delivery-1",
                    "module": self.public_module,
                    "revision": 0,
                    "server_now": now.isoformat(),
                    "deadline_at": (now + timedelta(minutes=10)).isoformat(),
                },
            }
        elif method == "PATCH":
            response = {"revision": 1}
        elif path.endswith("/submit"):
            response = {
                "id": "attempt-1",
                "reading": {"state": "complete", "result": {"level": "B1"}},
            }
        else:
            raise AssertionError(f"Unexpected request {method} {path}")
        text = json.dumps(response)
        return HttpResponse(200, {}, response, text)


class FakeSolver:
    def __init__(self, api):
        self.api = api
        self.modules = []

    def solve(self, module, *, stage, deadline):
        self.modules.append(module)
        # The module can only exist after the start request has begun the timer.
        assert self.api.calls[-1][1].endswith("/start")
        return SolverAnswer(
            {"u1": "OPT_PARK", "u2": "green"}, {"u1": "stated directly"}, 1
        )


class FlowStateTests(unittest.TestCase):
    def test_module_is_read_after_start_and_passages_are_saved(self):
        with tempfile.TemporaryDirectory() as temporary:
            run = RunDirectory(Path(temporary))
            api = FakeApi()
            solver = FakeSolver(api)
            diagnostic = object.__new__(ReadingDiagnostic)
            diagnostic.records = run
            diagnostic.api = api
            diagnostic.solver = solver
            diagnostic.attempt_id = "attempt-1"
            diagnostic.stage_records = []
            diagnostic.passages = {}
            diagnostic.evaluation_wait_seconds = 1
            diagnostic.settings = SimpleNamespace(
                evaluation_wait_seconds=1,
                content_wait_seconds=1,
                report_wait_seconds=1,
            )
            pending = {
                "id": "attempt-1",
                "reading": {
                    "version": 5,
                    "state": "ready_to_start",
                    "stage": 1,
                    "delivery_id": "delivery-1",
                },
            }
            self.assertIs(diagnostic._assign_stage(pending, 1), pending)
            self.assertEqual(api.calls, [])
            diagnostic._answer_stage(pending)
            self.assertEqual(api.calls[0][1], "/api/attempts/attempt-1/reading/v4/phases/1/start")
            self.assertEqual(solver.modules[0]["scoring_units"][0]["id"], "u1")
            self.assertTrue((run.path / "passages.md").is_file())
            self.assertIn("Mira walked", (run.path / "phase-1.md").read_text())
            self.assertIn(
                "Mira walked",
                (run.path / "diagnostic/stages/stage-01/passages.md").read_text(),
            )
            self.assertEqual(diagnostic.stage_records[0]["answers"]["u1"], "OPT_PARK")

    def test_generation_summary_includes_rejected_candidates(self):
        with tempfile.TemporaryDirectory() as temporary:
            run = RunDirectory(Path(temporary))
            stack = object.__new__(ComposeStack)
            rows = [
                dict(
                    band="B2",
                    status="rejected",
                    last_rejection="schema_validation",
                    latency_ms=3000,
                    call_counts={"passage": 1, "questions": 2},
                ),
                dict(
                    band="B2",
                    status="accepted",
                    last_rejection=None,
                    latency_ms=12400,
                    call_counts={"passage": 1, "questions": 1, "review": 1},
                ),
                dict(
                    band="C1",
                    status="rejected",
                    last_rejection="passage_length",
                    latency_ms=8100,
                    call_counts={"passage": 1, "length_repair": 2},
                ),
            ]
            stack.run_command = lambda *args, **kwargs: SimpleNamespace(
                returncode=0, stdout="\n".join(map(json.dumps, rows))
            )
            _write_summary(
                run,
                started_at="start",
                status="failed",
                error="assignment timed out",
                completed=None,
                diagnostic=None,
                generation=stack.generation_status(),
                index=None,
            )
            summary = (run.path / "summary.md").read_text()
            self.assertIn(
                "| B2 | 2 | schema_validation | 12.40 s | passage 2, questions 3, review 1 |",
                summary,
            )
            self.assertIn(
                "| C1 | 1 | passage_length | — | length_repair 2, passage 1 |", summary
            )


class FakeAnswerer(BaseHTTPRequestHandler):
    calls: list[dict] = []

    def do_POST(self):  # noqa: N802
        length = int(self.headers["Content-Length"])
        request = json.loads(self.rfile.read(length))
        type(self).calls.append(
            {"request": request, "authorization": self.headers.get("Authorization")}
        )
        if len(type(self).calls) == 1:
            content = json.dumps(
                {"answers": {"u1": "OPT_PARK", "u2": "dark green park"}}
            )
        else:
            content = json.dumps(
                {
                    "answers": {"u1": "OPT_PARK", "u2": "green"},
                    "rationales": {"u1": "The first sentence states it."},
                }
            )
        body = json.dumps({"choices": [{"message": {"content": content}}]}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_args):
        pass


class SolverTransportTests(unittest.TestCase):
    def test_repair_attempts_and_raw_records(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), FakeAnswerer)
        FakeAnswerer.calls = []
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as temporary:
                run = RunDirectory(Path(temporary))
                solver = Solver(
                    SolverSettings(
                        base_url=f"http://127.0.0.1:{server.server_address[1]}/v1",
                        model="fake-answerer",
                        api_key="must-not-be-recorded",
                        max_attempts=3,
                    ),
                    run,
                )
                answer = solver.solve(module(), stage=1, deadline=time.monotonic() + 20)
                self.assertEqual(answer.attempts, 2)
                self.assertEqual(answer.answers["u2"], "green")
                self.assertEqual(len(FakeAnswerer.calls), 2)
                self.assertEqual(
                    FakeAnswerer.calls[0]["authorization"],
                    "Bearer must-not-be-recorded",
                )
                first = json.loads(
                    (
                        run.path / "llm/solver/stage-01/attempt-01/response.json"
                    ).read_text()
                )
                self.assertIn("maximum is 2", first["validation_error"])
                second_request = (
                    run.path / "llm/solver/stage-01/attempt-02/request.json"
                ).read_text()
                self.assertNotIn("must-not-be-recorded", second_request)
                self.assertIn("local format validation", second_request)
                self.assertTrue((run.path / "llm/solver/stage-01/input.json").is_file())
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
