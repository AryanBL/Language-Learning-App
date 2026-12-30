import importlib.util
import json
from pathlib import Path
from subprocess import CompletedProcess

import pytest

from app.assessment.reading.contracts import (
    Candidate,
    Evidence,
    ExtractiveResponse,
    Normalization,
    PrivateAnswer,
    PublicModule,
    ShortAnswer,
    Span,
)
from app.assessment.reading.text import matches
from app.assessment.reading.validation import normalize_count_variants


@pytest.mark.parametrize(
    ("question", "answers", "evidence", "extra"),
    [
        (
            "How many researchers participated?", ["12 researchers"], "12 researchers attended.",
            "12",
        ),
        ("How many researchers participated?", ["12 researchers", "12"], "12 researchers", None),
        ("Who attended?", ["12 researchers"], "12 researchers", None),
        ("How many researchers attended?", ["12 to 15 researchers"], "12 to 15 researchers", None),
        ("How many researchers attended?", ["12.5 researchers"], "12.5 researchers", None),
        ("How many researchers attended?", ["1/2 researchers"], "1/2 researchers", None),
        ("How many researchers attended?", ["-12 researchers"], "-12 researchers", None),
        ("How many researchers attended?", ["1,200 researchers"], "1,200 researchers", None),
        ("How many researchers attended?", ["twelve researchers"], "twelve researchers", None),
        ("How many researchers attended?", ["12 researchers in 2 teams"], "12 researchers", None),
        (
            "How many researchers and assistants attended?", ["12 researchers"],
            "12 researchers", None,
        ),
        ("How many kilograms were collected?", ["12 kilograms"], "12 kilograms", None),
        ("How many researchers attended?", ["12 researchers"], "About 12 researchers", None),
        ("How many researchers attended?", ["12 researchers"], "0.12 researchers", None),
        ("How many researchers attended?", ["12 researchers"], "12 staff members", None),
        (
            "How many researchers attended?", ["12 researchers", "13 researchers"],
            "12 researchers", None,
        ),
    ],
)
def test_safe_count_variants(question, answers, evidence, extra):
    unit = ShortAnswer.model_construct(
        id="item", prompt=question, response=ExtractiveResponse(max_words=2),
    )
    key = PrivateAnswer.model_construct(
        unit_id="item", answer=answers,
        evidence=Evidence.model_construct(anchors=[Span.model_construct(text=evidence)]),
        normalization=Normalization(ignore_case=True, surrounding_punctuation=""),
    )
    candidate = Candidate.model_construct(
        public=PublicModule.model_construct(scoring_units=[unit]), private_answers=[key],
    )
    records = []
    normalized = normalize_count_variants(candidate, records)
    if extra:
        assert normalized.private_answers[0].answer == [*answers, extra]
        assert matches(normalized.private_answers[0], extra)
        assert matches(normalized.private_answers[0], answers[0])
        assert records[0]["question"] == unit.id
    else:
        assert normalized is candidate
        assert records == []
    second_pass = []
    assert normalize_count_variants(normalized, second_pass) is normalized
    assert second_pass == []
    assert candidate.private_answers[0].answer == answers








@pytest.fixture
def monitor():
    path = Path(__file__).resolve().parents[2] / "scripts" / "monitor_reading_worker.py"
    spec = importlib.util.spec_from_file_location("monitor_reading_worker", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_monitor_reports_docker_failure_as_unknown(monitor, monkeypatch, capsys):
    def run(*args, **kwargs):
        assert kwargs["cwd"] == monitor.ROOT
        return CompletedProcess(args, 1, "", "Docker daemon unavailable")

    monkeypatch.setattr(monitor.subprocess, "run", run)
    assert monitor.main() == 2
    data = json.loads(capsys.readouterr().out)
    assert data["container"] == "unknown"
    assert data["error"] == "Docker daemon unavailable"


@pytest.mark.parametrize(
    ("output", "state"),
    [
        ("", "stopped"),
        ('{"Service":"reading-worker","State":"exited","ExitCode":1}', "exited"),
        ("unrecognized", "unknown"),
    ],
)
def test_monitor_container_states(monitor, monkeypatch, capsys, output, state):
    monkeypatch.setattr(monitor, "compose", lambda *_: output)
    assert monitor.main() == (2 if state == "unknown" else 1)
    assert json.loads(capsys.readouterr().out)["container"] == state


@pytest.mark.parametrize(
    ("activity", "routes", "waiting_only", "expected", "code"),
    [
        ([], [], False, "idle", 0),
        ([], [], True, "no_compatible_inventory_demand", 0),
        (["accepted"], [], False, "recent_inventory_replenishment", 0),
        (["rejected", "rejected"], [], False, "repeated_candidate_rejections", 1),
        ([], ["payment_required"], False, "provider_configuration_blocked", 1),
        ([], ["empty_response"], False, "provider_cooldown", 0),
        (["candidate"], [], False, "recent_candidate_processing", 0),
    ],
)
def test_monitor_only_runs_read_only_commands(
    monitor, monkeypatch, capsys, activity, routes, waiting_only, expected, code,
):
    calls = []

    def compose(*args):
        calls.append(args)
        if args[0] == "ps":
            return '[{"Service":"reading-worker","State":"running"}]'
        return json.dumps({
            "inventory": [{"compatible": 2, "target": 2}],
            "configuration_errors": [], "waiting_bands": [], "pending_candidates": 0,
            "waiting_only": waiting_only,
            "routes": [{"failure_code": code, "cooling_down": True} for code in routes],
            "recent_activity": [
                {"status": status, "recent": True, "failure_category": "educational"}
                for status in activity
            ],
        })

    monkeypatch.setattr(monitor, "compose", compose)
    assert monitor.main() == code
    assert json.loads(capsys.readouterr().out)["operation"] == expected
    assert calls == [
        ("ps", "--all", "--format", "json", "reading-worker"),
        ("exec", "-T", "reading-worker", "python", "-m", "app.assessment.reading", "worker-health"),
    ]






def test_monitor_reports_missing_executable_and_configuration(
    monitor, monkeypatch, capsys, tmp_path,
):
    def missing(*args, **kwargs):
        raise FileNotFoundError("docker")

    monkeypatch.setattr(monitor.subprocess, "run", missing)
    assert monitor.main() == 2
    assert "Docker executable is unavailable" in capsys.readouterr().out
    monkeypatch.setattr(monitor, "CONFIG", tmp_path / "missing.yaml")
    assert monitor.main() == 2
    assert "Compose configuration missing" in capsys.readouterr().out


@pytest.mark.parametrize("recorded_compound", [False, True])
def test_count_normalization_preserves_candidate_extractive_validation(monkeypatch,
                                                                      recorded_compound):
    from types import SimpleNamespace

    from app.assessment.reading import validation
    from app.assessment.reading.contracts import Paragraph, Passage

    prose = "12 researchers attended the experiment."
    prompt = "How many researchers attended?"
    answer, bare_count = "12 researchers", "12"
    if recorded_compound:
        prose = ("The proposal was modest: keep three branches open until seven on weeknights "
                 "instead of five.")
        prompt = ("According to the proposal, how many branches were to stay open later, and until "
                  "what time on weeknights?")
        answer, bare_count = "three branches open until seven on weeknights", "three"
    passage = Passage.model_construct(id="p1", paragraphs=[Paragraph(id="a", text=prose)])
    unit = ShortAnswer.model_construct(
        id="item", passage_id="p1", competency="R02", prompt=prompt,
        response=ExtractiveResponse(max_words=12 if recorded_compound else 2),
    )
    key = PrivateAnswer(
        unit_id="item", answer=[answer], justification="The passage gives the answer explicitly.",
        evidence=Evidence(
            anchors=[Span(id="span", passage_id="p1", paragraph_id="a", start=0, end=len(prose),
                          text=prose)],
            searched_paragraph_ids=[], support_absent=None, contradiction_absent=None,
        ),
        normalization=Normalization(ignore_case=True, surrounding_punctuation=""),
    )
    candidate = Candidate.model_construct(
        skill_version="2.6.0", contract_version="2.6.0", private_answers=[key],
        public=PublicModule.model_construct(scoring_units=[unit], passages=[passage], groups=[]),
    )
    context = SimpleNamespace(
        skill_version="2.6.0", blueprint=SimpleNamespace(
            version="2.0.0", allow_surrounding_punctuation_normalization=False,
        ),
    )
    # Exercise the real key, grounding, leakage and word-limit checks on this isolated item.
    monkeypatch.setattr(validation, "validate_public", lambda *args, **kwargs: None)
    with pytest.raises(validation.ReadingError, match="count_variant") as failure:
        validation.validate_candidate(candidate, context)
    assert failure.value.observed == {
        "prompt": prompt, "answer_variants": [answer], "standalone_count": bare_count,
    }
    normalized = normalize_count_variants(candidate, [])
    if recorded_compound:
        assert normalized.private_answers[0].answer == [answer]
        unit.prompt = "What change in weekday opening hours did the proposal call for?"
    validation.validate_candidate(normalized, context)
    normalized.private_answers[0].answer.append("13")
    with pytest.raises(ValueError, match="extract_not_in_passage"):
        validation.validate_candidate(normalized, context)
    normalized.private_answers[0].answer.pop()
    unit.response.max_words = 1
    with pytest.raises(ValueError, match="extractive_key"):
        validation.validate_candidate(normalized, context)
