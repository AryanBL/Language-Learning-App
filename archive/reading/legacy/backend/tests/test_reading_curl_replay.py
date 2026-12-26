"""Offline diagnostic parity tests with sanitized historical and synthetic drafts."""

import importlib.util
import json
import socket
from copy import deepcopy
from pathlib import Path

import pytest
from app.assessment.reading import bank
from app.assessment.reading.assembly import assemble, check_draft_allocation, slot_table
from app.assessment.reading.defects import DraftFailure
from app.assessment.reading.fixtures import (
    blind_draft,
    draft_from_candidate,
    synthetic,
    timed_draft,
)
from app.assessment.reading.skill import load_reading_skill, select_allocations
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "reading_v2_curl_test",
    ROOT / "reading_v2_curl_test.py",
)
assert SPEC is not None and SPEC.loader is not None
curl = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(curl)
HISTORICAL = json.loads(
    (Path(__file__).parent / "fixtures" / "reading_curl_slot_failures.json").read_text()
)


@pytest.fixture(autouse=True)
def prohibit_network(monkeypatch):
    def forbidden(*args, **kwargs):
        pytest.fail("The offline diagnostic attempted a network request")

    monkeypatch.setattr(socket, "getaddrinfo", forbidden)
    monkeypatch.setattr(socket.socket, "connect", forbidden)
    monkeypatch.setattr(curl.Runner, "curl", forbidden)


def envelope(draft, model="offline/example", provider="Offline fixture"):
    return {
        "model": model,
        "provider": provider,
        "choices": [{"finish_reason": "stop", "message": {"content": json.dumps(draft)}}],
    }


def save_artifacts(folder, request, response):
    folder.mkdir()
    curl.write_json(folder / "01-generation.request.json", request)
    curl.write_json(folder / "01-generation.response.json", response)
    curl.write_json(folder / "results.json", [{"operation": "01-generation", "http_status": 200}])


def read_result(folder):
    return json.loads((folder / "results.json").read_text())


@pytest.mark.parametrize(
    ("name", "count", "code", "first_path"),
    [
        ("muse_ember", 4, "too_short", ["questions"]),
        ("intellect_4", 1, "string_pattern_mismatch", ["passages", 1, "paragraphs", 0, "ref"]),
    ],
)
def test_historical_rejection(tmp_path, name, count, code, first_path):
    source, output = tmp_path / "source", tmp_path / "output"
    entry = HISTORICAL["responses"][name]
    # The tracked Muse request and the Intellect request use the same schema.
    original = ROOT / "artifacts" / "reading-curl-test" / "20261213T184541216926Z"
    request = curl.load_file(original / "01-generation.request.json")
    request.update(model=entry["model"], provider={"only": [entry["route"]]})
    request["messages"] = [{"role": "user", "content": json.dumps(HISTORICAL["packet"])}]
    save_artifacts(source, request, envelope(entry["draft"], entry["model"], entry["provider"]))
    original_files = {file.name: file.read_bytes() for file in source.iterdir()}

    assert curl.main(["--replay", str(source), "--output-dir", str(output)]) == 1
    result = read_result(output)
    assert result["http_attempts"]["total"] == 0
    assert result["stages"]["generation transmitted schema"]["passed"]
    schema = result["stages"]["generation draft schema"]
    assert schema["code"] == "schema_validation"
    assert schema["details"][0]["observed"] == code
    assert schema["details"][0]["path"] == first_path
    slots = result["configuration"]["slots_on_wire"]["questions"]
    assert slots["observed_order"] == slots["expected_order"][:count]
    assert slots["missing"] == slots["expected_order"][count:]
    assert result["stages"]["independent review"]["passed"] is None
    assert not result["status"].startswith("PASS")
    assert {file.name: file.read_bytes() for file in source.iterdir()} == original_files
    expected_repairs = (
        [["questions", 3, "normalization", "surrounding_punctuation"]]
        if name == "muse_ember"
        else []
    )
    assert result["stages"]["generation shape and draft repair"]["details"]["repair_paths"] == (
        expected_repairs
    )


@pytest.fixture
def screening():
    ctx = load_reading_skill("generate", "en", "screening", "1.0.0", skill_version="1.1.0")
    allocations = select_allocations(ctx.blueprint)
    slots = slot_table(ctx, allocations)
    draft = draft_from_candidate(synthetic(ctx, allocations=allocations), slots)
    return ctx, slots, draft


def make_request(slots, schema):
    return {
        "model": "offline/example",
        "messages": [{"role": "user", "content": json.dumps({**curl.SCREENING, "slots": slots})}],
        "response_format": {
            "type": "json_schema",
            "json_schema": {"strict": True, "schema": schema},
        },
    }


@pytest.mark.parametrize("representation", ["list", "reversed", "keyed", "keys_only"])
def test_equivalent_replays_reach_same_projection(tmp_path, screening, representation):
    ctx, slots, draft = screening
    raw = draft.model_dump()
    if representation == "reversed":
        raw["questions"].reverse()
    if representation in {"keyed", "keys_only"}:
        raw["questions"] = {item["slot"]: item for item in reversed(raw["questions"])}
        if representation == "keys_only":
            for item in raw["questions"].values():
                item.pop("slot")
    schema = curl.wire_schema(
        bank.GenerationDraft,
        slots,
        profile=bank.for_skill(ctx.skill_version),
    )
    source, output = tmp_path / "source", tmp_path / "output"
    save_artifacts(source, make_request(slots, schema), envelope(raw))

    assert curl.main(["--replay", str(source), "--output-dir", str(output)]) == 2
    result = read_result(output)
    assert result["status"] == "LOCALLY VALIDATED / AWAITING INDEPENDENT REVIEW"
    assert result["stages"]["allocation validation"]["passed"]
    assert result["stages"]["deterministic assessment validation"]["passed"]
    assert result["stages"]["independent review"]["passed"] is None
    assembled = assemble(draft, ctx, slots, "curl-diagnostic")
    assert curl.load_file(output / "public-projection.json") == assembled.public_projection()
    records = result["stages"]["generation shape and draft repair"]["details"]["records"]
    if representation == "keys_only":
        assert sum(
            isinstance(record, dict) and record["rule"] == "bind_enclosing_slot"
            for record in records
        ) == len(draft.questions)
    normalized = bank._repair_draft(
        bank._unpack_generation_slots(
            deepcopy(raw),
            slots,
            records=[],
        )
    )
    assert bank._repair_draft(deepcopy(normalized)) == normalized


@pytest.mark.parametrize(
    ("mutation", "code"),
    [
        ("duplicate", "duplicate_reference"),
        ("unexpected", "allocation"),
        ("wrong_family", "allocation"),
        ("passage", "schema_validation"),
        ("unbound", "schema_validation"),
        ("conflict", "invalid_reference"),
        ("malformed_extra", "schema_validation"),
    ],
)
def test_structural_errors_are_blocking(screening, mutation, code):
    _, slots, draft = screening
    raw = draft.model_dump()
    questions = raw["questions"]
    if mutation == "duplicate":
        questions[-1]["slot"] = questions[0]["slot"]
    elif mutation == "unexpected":
        questions[-1]["slot"] = "q-extra"
    elif mutation == "wrong_family":
        other = next(q for q in questions if q["family"] != questions[0]["family"])
        questions[0] = {**other, "slot": questions[0]["slot"]}
    elif mutation == "passage":
        questions[0]["passage"] = "passage-b"
    elif mutation == "unbound":
        questions[0].pop("slot")
    else:
        raw["questions"] = {q["slot"]: q for q in questions}
        if mutation == "conflict":
            questions[0]["slot"] = questions[-1]["slot"]
        else:
            raw["questions"]["q-extra"] = None
    with pytest.raises(DraftFailure, match=code):
        repaired = bank._repair_draft(bank._unpack_generation_slots(raw, slots, records=[]))
        typed = bank._validate_response(bank.GenerationDraft, repaired)
        check_draft_allocation(typed, slots)


def test_wrong_matching_group_cannot_be_rebound(screening):
    _, slots, draft = screening
    slots = deepcopy(slots)
    matching = next(q for p in slots for q in p["questions"] if q["family"] == "MATCHING_HEADINGS")
    matching["group"] = "headings-planned"
    with pytest.raises(DraftFailure, match="allocation") as caught:
        check_draft_allocation(draft, slots)
    assert caught.value.defects[0].observed == "wrong_group"


def test_actionable_allocation_error_and_keyed_schema(tmp_path, screening):
    ctx, slots, draft = screening
    raw = draft.model_dump()
    correct_slot = raw["questions"][-1]["slot"]
    raw["questions"][-1]["slot"] = "q-extra"
    generic = bank.structured_schema(bank.GenerationDraft)
    assert Draft202012Validator(generic).is_valid(raw)
    strict = curl.wire_schema(
        bank.GenerationDraft,
        slots,
        profile=bank.for_skill(ctx.skill_version),
    )
    keyed = {q["slot"]: q for q in raw["questions"]}
    validator = Draft202012Validator(
        {
            **strict["properties"]["questions"],
            "$defs": strict["$defs"],
        }
    )
    assert {error.validator for error in validator.iter_errors(keyed) if not error.path} == {
        "required",
        "additionalProperties",
    }
    source, output = tmp_path / "source", tmp_path / "output"
    save_artifacts(source, make_request(slots, generic), envelope(raw))
    assert curl.main(["--replay", str(source), "--output-dir", str(output)]) == 1
    result = read_result(output)
    assert result["stages"]["generation transmitted schema"]["passed"]
    assert result["stages"]["generation draft schema"]["passed"]
    assert result["stages"]["allocation validation"]["details"][0]["entity"] == correct_slot
    assert result["configuration"]["slots_on_wire"]["questions"]["unexpected"] == ["q-extra"]


def test_normalization_cannot_bypass_educational_validation(tmp_path, screening):
    ctx, slots, draft = screening
    raw = draft.model_dump()
    extractive = next(q for q in raw["questions"] if q["family"] == "SENTENCE_COMPLETION")
    extractive["answer"] = ["unsupported"]
    raw["questions"] = {q["slot"]: q for q in raw["questions"]}
    for item in raw["questions"].values():
        del item["slot"]
    schema = curl.wire_schema(
        bank.GenerationDraft,
        slots,
        profile=bank.for_skill(ctx.skill_version),
    )
    source, output = tmp_path / "source", tmp_path / "output"
    save_artifacts(source, make_request(slots, schema), envelope(raw))
    assert curl.main(["--replay", str(source), "--output-dir", str(output)]) == 1
    stages = read_result(output)["stages"]
    assert stages["allocation validation"]["passed"]
    assert stages["canonical projection and evidence binding"]["passed"]
    assert stages["deterministic assessment validation"]["code"] == "extract_not_in_passage"


def test_modern_full_generation_replay_preserves_weighted_allocation(tmp_path):
    ctx = load_reading_skill("generate", "en", "B2", "2.0.0", skill_version="2.6.0")
    slots = slot_table(ctx, select_allocations(ctx.blueprint))
    packet = {
        **curl.SCREENING,
        "skill_version": ctx.skill_version,
        "blueprint_id": ctx.blueprint_id,
        "target_band": ctx.blueprint.target_band,
        "blueprint_version": ctx.blueprint_version,
        "draft_version": "2.0.0",
        "slots": slots,
    }
    request = {
        "model": "offline/example",
        "response_format": {"type": "json_object"},
        "messages": [{"role": "user", "content": json.dumps(packet)}],
    }
    draft = timed_draft({**packet, "_candidate_id": "offline-curl"})
    source, output = tmp_path / "source", tmp_path / "output"
    save_artifacts(source, request, envelope(draft.model_dump()))

    assert curl.main(["--replay", str(source), "--output-dir", str(output)]) == 2
    result = read_result(output)
    assert result["configuration"]["validation_profile"] == "2.6.0"
    assert result["stages"]["generation transmitted schema"]["passed"] is None
    assert result["stages"]["deterministic assessment validation"]["passed"]
    public = curl.load_file(output / "public-projection.json")
    assert public["passages"][0]["sentences"]
    assert [q["difficulty"] for q in public["questions"]] == [
        q["difficulty"] for p in slots for q in p["questions"]
    ]


def test_duplicate_json_keys_rejected(tmp_path, screening):
    ctx, slots, draft = screening
    response = envelope(draft.model_dump())
    message = response["choices"][0]["message"]
    message["content"] = message["content"].replace('"questions":', '"questions": [], "questions":')
    source, output = tmp_path / "source", tmp_path / "output"
    schema = curl.wire_schema(
        bank.GenerationDraft,
        slots,
        profile=bank.for_skill(ctx.skill_version),
    )
    save_artifacts(source, make_request(slots, schema), response)
    assert curl.main(["--replay", str(source), "--output-dir", str(output)]) == 1
    assert read_result(output)["stages"]["generation JSON decoding"]["code"] == "invalid_json"


def test_missing_artifact_never_falls_back_to_live(tmp_path):
    output = tmp_path / "output"
    assert curl.main(["--replay", str(tmp_path / "missing"), "--output-dir", str(output)]) == 1
    result = read_result(output)
    assert result["stages"]["artifact loading"]["code"] == "missing_artifact"
    assert result["http_attempts"]["total"] == 0


def test_replay_does_not_resolve_external_schema_refs(tmp_path, screening):
    _, slots, draft = screening
    schema = {"$ref": "https://example.invalid/schema.json"}
    source, output = tmp_path / "source", tmp_path / "output"
    save_artifacts(source, make_request(slots, schema), envelope(draft.model_dump()))

    assert curl.main(["--replay", str(source), "--output-dir", str(output)]) == 1
    stages = read_result(output)["stages"]
    assert stages["generation transmitted schema"]["code"] == "invalid_artifact_schema"


@pytest.mark.parametrize(
    ("exit_code", "status", "code"),
    [
        (6, 0, "dns_failure"),
        (0, 402, "payment_required"),
        (0, 404, "provider_unavailable"),
        (0, 429, "rate_limit"),
    ],
)
def test_transport_classification(exit_code, status, code):
    assert curl.transport_failure(exit_code, status) == code


def test_reasoning_metadata_classification():
    endpoint = {"supported_parameters": ["reasoning"]}
    with pytest.raises(curl.Blocked) as missing:
        curl.reasoning_preflight({}, endpoint, "low")
    assert missing.value.code == "reasoning_unverified"
    with pytest.raises(curl.Blocked) as unsupported:
        curl.reasoning_preflight({"reasoning": {"supported_efforts": ["high"]}}, endpoint, "low")
    assert unsupported.value.code == "reasoning_unsupported"
    curl.reasoning_preflight({"reasoning": {"supported_efforts": ["low"]}}, endpoint, "low")


def test_two_post_mode_with_mocked_transport(tmp_path, monkeypatch, screening):
    _, slots, draft = screening
    model, route = "offline/example:free", "offline"
    info = {
        "id": model,
        "pricing": {"prompt": 0, "completion": 0},
        "reasoning": {"supported_efforts": ["low", "medium"]},
    }
    endpoint = {
        "tag": route,
        "pricing": {"prompt": 0, "completion": 0},
        "supported_parameters": ["reasoning", "temperature", "max_tokens", "structured_outputs"],
    }
    capture = []

    def fake_curl(runner, method, url, *, label=None, body=None, **kwargs):
        capture.append((method, url))
        runner.requests[label or "preflight"] += 1
        if url.endswith("/models"):
            result = {"data": [info]}
        elif url.endswith("/endpoints"):
            result = {"data": {"endpoints": [endpoint]}}
        elif url.endswith("/key"):
            result = {"data": {"free_model_daily_requests": {"remaining": 2}}}
        elif label == "01-generation":
            request = json.loads(body["messages"][1]["content"])
            assert request["slots"] == slots
            assert (
                body["response_format"]["json_schema"]["schema"]["properties"]["questions"][
                    "additionalProperties"
                ]
                is False
            )
            result = envelope(draft.model_dump(), model)
        else:
            request = json.loads(body["messages"][1]["content"])
            assert "private_answers" not in request["public"]
            result = envelope(blind_draft(draft), model)
        return json.dumps(result)

    monkeypatch.setattr(curl.Runner, "curl", fake_curl)
    monkeypatch.setattr(curl, "load_key", lambda _: "fake-key")
    monkeypatch.setattr(curl.shutil, "which", lambda _: None)
    # Use Runner directly to avoid requiring the cURL binary for mocked dispatch.
    args = curl.argparse.Namespace(
        output_dir=tmp_path,
        replay=None,
        live=True,
        model=model,
        route=route,
        max_tokens=12000,
        temperature=0.25,
        generation_effort="low",
        review_effort="medium",
    )
    runner = curl.Runner(args)
    runner.run(None)
    runner.report()
    assert [method for method, _ in capture].count("POST") == 2
    result = read_result(tmp_path)
    assert result["http_attempts"] == {
        "preflight": 6,
        "generation": 1,
        "review": 1,
        "total": 8,
        "unused_post_budget": 0,
    }
    assert result["stages"]["independent review"]["passed"]
