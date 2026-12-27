import json
import os
import socket
from copy import deepcopy

import httpx
import pytest
from pydantic import SecretStr

from app.assessment.reading import bank, ledger, reviewer_benchmark, scope
from app.assessment.reading.fixtures import blind_draft
from app.assessment.text_ai.configuration import ProviderError
from app.config import CustomProvider, get_settings


def _content(
    *,
    mode="strict_json_schema",
    model="nvidia/nemotron-3.5-super-vl:free",
    thinking=None,
    exchange=None,
):
    content = bank.ConfiguredContent(exchange=exchange)
    content.settings = get_settings().model_copy(
        update={
            "reading_generation_provider": "openrouter",
            "reading_generation_model": model,
            "reading_generation_output_mode": mode,
            "reading_generation_thinking": thinking,
            "openrouter_api_key": SecretStr("bench-secret-do-not-log"),
        }
    )
    return content


def _passage():
    ctx, _, slots, raw = reviewer_benchmark._source()
    data = bank._config(ctx) | {"segment": "passage", "slots": slots}
    passage = {k: v for k, v in raw["passages"][0].items() if k != "groups"}
    return data, {"passages": [passage]}


def _reply(value, *, reason="stop", usage=None):
    return json.dumps(
        {
            "model": "recorded-actual-model",
            "provider": "Recorded Upstream",
            "usage": usage or {},
            "choices": [{"finish_reason": reason, "message": {"content": value}}],
        }
    ).encode()


@pytest.mark.parametrize(
    ("mode", "wire_format"),
    [
        ("strict_json_schema", "json_schema"),
        ("json_object", "json_object"),
        ("prompt_json", None),
    ],
)
@pytest.mark.parametrize("invalid", [None, "duplicate_member", "bad_identifier", "short"])
def test_wire_modes_share_decoding_and_validation(mode, wire_format, invalid):
    data, value = _passage()
    if invalid == "bad_identifier":
        value["passages"][0]["paragraphs"][1]["ref"] = "a"
    if invalid == "short":
        value["passages"][0]["paragraphs"][0]["text"] = "Short."
    wire_value = json.dumps(value)
    if invalid == "duplicate_member":
        wire_value = '{"passages":[],' + wire_value[1:]

    async def exchange(config, body, metadata, max_bytes, deadline):
        metadata.update(request_attempted=True, http_attempts=1, http_status=200)
        assert body.get("response_format", {}).get("type") == wire_format
        assert body["model"] == config.model
        return 200, _reply(wire_value)

    content = _content(mode=mode, exchange=exchange)
    if invalid == "duplicate_member":
        with pytest.raises(ProviderError, match="invalid_json"):
            content.complete(scope.Passage230, "generate", data, "")
        return
    raw, _, _ = content.complete(scope.Passage230, "generate", data, "")
    passage = bank._validate_response(scope.Passage230, raw)
    if invalid == "bad_identifier":
        with pytest.raises(bank.DraftFailure, match="schema_validation"):
            bank._check_segment_slots(passage, data)
        return
    bank._check_segment_slots(passage, data)
    assert bank.passage_length_ok(
        bank._passage_metrics(raw["passages"])["passage_words"],
        600,
        750,
    ) == (invalid is None)
    (entry,) = content.metadata["inference_attempts"]
    assert entry["requested_model"] == content.settings.reading_generation_model
    assert entry["actual_model"] == "recorded-actual-model"
    assert entry["upstream_provider"] == "Recorded Upstream"


@pytest.mark.parametrize(
    ("status", "code", "param", "message", "mode", "required", "retry"),
    [
        (400, "unsupported_parameter", "response_format", "", "strict_json_schema", False, True),
        (400, "unsupported_parameter", "reasoning_effort", "", "json_object", False, True),
        (400, "unsupported_parameter", "reasoning_effort", "", "json_object", True, False),
        (
            404,
            404,
            None,
            "No endpoints found that can handle the requested parameters.",
            "json_object",
            False,
            True,
        ),
        (400, "unsupported_parameter", "temperature", "", "json_object", False, True),
        *[
            (status, "unsupported_parameter", "response_format", "", "json_object", False, False)
            for status in (401, 402, 403, 429, 500)
        ],
        (404, "model_not_found", "response_format", "", "json_object", False, False),
        (400, "invalid_value", "response_format", "Missing schema", "json_object", False, False),
        (429, "PROMOTION_MODEL_LIMIT_REACHED", "reasoning", "", "json_object", False, False),
    ],
)
def test_one_compatibility_retry(status, code, param, message, mode, required, retry):
    data, value = _passage()
    sent = []

    async def exchange(config, body, metadata, max_bytes, deadline):
        sent.append(deepcopy(body))
        response_status = status if len(sent) == 1 else 200
        metadata.update(request_attempted=True, http_attempts=1, http_status=response_status)
        if response_status != 200:
            return response_status, json.dumps(
                {
                    "error": {"code": code, "param": param, "message": message},
                    "usage": {"prompt_tokens": 2},
                }
            ).encode()
        return 200, _reply(json.dumps(value), usage={"prompt_tokens": 5, "completion_tokens": 8})

    model = (
        "nvidia/nemotron-3.5-lightning:free"
        if param == "reasoning_effort" or status == 404
        else "nvidia/nemotron-3.5-super-vl:free"
    )
    content = _content(
        model=model,
        mode=mode,
        thinking=False if required else None,
        exchange=exchange,
    )
    content.settings = content.settings.model_copy(update={"reading_generation_temperature": 0.3})
    if param == "reasoning_effort":
        content.settings = content.settings.model_copy(update={
            "reading_generation_provider": "kilo",
            "ai_custom_providers": {
                "kilo": CustomProvider(base_url="https://api.kilo.ai/api/gateway"),
            },
        })
    if retry:
        content.complete(scope.Passage230, "generate", data, "")
        first, second = sent
        assert first["model"] == second["model"]
        assert first.get("provider") == second.get("provider")
        assert first["max_tokens"] == second["max_tokens"]
        if param == "reasoning_effort":
            assert first["reasoning"] == {"effort": "none"} and "reasoning" not in second
        if status == 404:
            assert first["response_format"]["type"] == "json_object"
            assert "response_format" not in second and "reasoning" not in second
        if mode == "strict_json_schema":
            assert second["response_format"]["type"] == "json_object"
        if param == "temperature":
            assert first["temperature"] == 0.3 and "temperature" not in second
    else:
        with pytest.raises(ProviderError):
            content.complete(scope.Passage230, "generate", data, "")
        assert len(sent) == 1
    entries = content.metadata["inference_attempts"]
    assert len(entries) == len(sent) == content.metadata["http_attempts"]
    summary = ledger.campaign([{"provenance": {"calls": [content.metadata]}}])
    assert sum(summary["http_attempts_by_stage"].values()) == len(sent)
    assert sum(route["http_attempts"] for route in summary["http_attempts_by_route"]) == len(sent)
    assert summary["resources"]["responses_received"] == len(sent)
    assert summary["resources"]["input_tokens"] == {
        "sum": 7 if retry else 2,
        "observations": len(sent),
    }


@pytest.mark.parametrize("room", [True, False])
def test_compatibility_stops_at_budget_or_one_retry(room):
    data, _ = _passage()
    sent = []

    async def exchange(config, body, metadata, max_bytes, deadline):
        sent.append(body)
        metadata.update(request_attempted=True, http_attempts=1, http_status=400)
        return 400, b'{"error":{"code":"unsupported_parameter","param":"response_format"}}'

    content = _content(exchange=exchange)
    content.compatibility_room = lambda: room
    with pytest.raises(ProviderError, match="response_format_unsupported"):
        content.complete(scope.Passage230, "generate", data, "")
    assert len(sent) == (2 if room else 1)


def test_mock_transport_records_dispatch_and_redacts_auth(monkeypatch):
    data, _ = _passage()
    dispatched = []
    transport = httpx.AsyncClient

    async def handler(request):
        assert request.headers["authorization"] == "Bearer bench-secret-do-not-log"
        return httpx.Response(
            200,
            content=_reply(
                "",
                reason="length",
                usage={
                    "completion_tokens": 8,
                    "completion_tokens_details": {"reasoning_tokens": 8},
                },
            ),
        )

    monkeypatch.setattr(
        bank.transport.httpx,
        "AsyncClient",
        lambda **kwargs: transport(
            **kwargs,
            transport=httpx.MockTransport(handler),
        ),
    )
    content = _content()
    content.persist_attempt = lambda rows: dispatched.append(deepcopy(rows))
    with pytest.raises(ProviderError, match="reasoning_only_truncated"):
        content.complete(scope.Passage230, "generate", data, "")
    assert [rows[0]["outcome"] for rows in dispatched] == [
        "interrupted",
        "interrupted",
        "reasoning_only_truncated",
    ]
    assert "bench-secret-do-not-log" not in json.dumps(content.metadata)


def test_stage_configuration_precedence_and_pin():
    settings = _content().settings
    common = settings.reading_generation_model
    assert (
        bank.content_settings(settings, "generate", segment="questions").reading_generation_model
        == common
    )
    changed = settings.model_copy(
        update={
            "reading_passage_model": "nvidia/nemotron-3.5-lightning:free",
            "reading_passage_repair_model": "recursive/flint-v1.1:free",
        }
    )
    assert bank.content_settings(
        changed, "generate", segment="passage"
    ).reading_generation_model == (changed.reading_passage_model)
    assert bank.content_settings(
        changed, "generate", segment="length_repair"
    ).reading_generation_model == (changed.reading_passage_repair_model)
    assert bank._stage_pins(settings)["questions"] == bank._stage_pins(changed)["questions"]
    assert bank._stage_pins(settings)["passage"] != bank._stage_pins(changed)["passage"]


@pytest.mark.parametrize("delta", [-100, 150])
def test_targeted_passage_assembly_and_scope(delta):
    data, raw = _passage()
    plan = data["slots"][0]
    advice = bank._development_plan(plan, 8)
    assert len(advice["paragraphs"]) == 8
    assert sum(row["advisory_words"] for row in advice["paragraphs"]) == 675
    assert any("position" in row["objective"] for row in advice["paragraphs"])
    original = deepcopy(raw)
    paragraph = original["passages"][0]["paragraphs"][3]
    text = paragraph["text"].split()
    if delta < 0:
        # Keep the identifier and make enough of the rest short to fail the total.
        paragraph["text"] = " ".join(text[:8])
        original["passages"][0]["paragraphs"][4]["text"] = "Context remains."
    else:
        paragraph["text"] += " word" * delta
    counts = bank._passage_metrics(original["passages"])
    assert not bank.passage_length_ok(counts["passage_words"], 600, 750)
    scope_plan = bank._repair_plan(plan, original["passages"][0], counts)
    repair_data = data | {"passage_repair": scope_plan, "segment": "length_repair"}
    refs = {row["ref"] for row in scope_plan["paragraphs"]}
    assert "d" in refs
    assert all((row["change"] < 0) == (delta > 0) for row in scope_plan["paragraphs"])
    replacements = [p for p in raw["passages"][0]["paragraphs"] if p["ref"] in refs]
    passage = scope.Passage230.model_validate(original)
    patch = scope.ParagraphRepair.model_validate({"replacements": replacements})
    repaired = bank._apply_passage_repair(passage, patch, repair_data)
    actual = bank._passage_metrics(repaired.model_dump()["passages"])["passage_words"]
    assert bank.passage_length_ok(actual, 600, 750)
    assert repaired.passages[0].title == passage.passages[0].title
    assert [p for p in repaired.passages[0].paragraphs if p.ref not in refs] == [
        p for p in passage.passages[0].paragraphs if p.ref not in refs
    ]
    for bad in (
        patch.replacements[1:],
        [*patch.replacements, patch.replacements[0]],
        [*patch.replacements[:-1], patch.replacements[0].model_copy(update={"ref": "z"})],
    ):
        with pytest.raises(bank.DraftFailure, match="schema_validation"):
            bank._apply_passage_repair(
                passage, patch.model_copy(update={"replacements": bad}), repair_data
            )


def test_benchmark_blind_contract_and_measurement():
    ctx, _, _, raw = reviewer_benchmark._source()
    solved = blind_draft(scope.Generation230.model_validate(raw))
    seen = []

    def reviewer(schema, operation, packet, system):
        assert operation == "review"
        assert set(packet) == set(bank._config(ctx)) | {"public"}
        assert "private_answers" not in json.dumps(packet)
        assert all("answer" not in q and "evidence" not in q for q in packet["public"]["questions"])
        seen.append(packet)
        return deepcopy(solved), {"input_tokens": 9}

    runs = {r["case"]: r for r in reviewer_benchmark.run(reviewer, repeats=2)}
    clean = runs["clean"]["runs"][0]
    assert clean["answer_accuracy"]["value"] == clean["exact_evidence_accuracy"]["value"] == 1
    assert clean["precision"]["value"] is None
    assert clean["accepted"] is True
    assert runs["clean"]["decision_consistency"] == {
        "value": 1.0,
        "numerator": 1,
        "denominator": 1,
    }
    assert runs["invalid_evidence"]["runs"][0]["review_requested"] is False
    assert runs["wrong_key"]["runs"][0]["answer_agreement"]["value"] == 0.9
    assert runs["wrong_key"]["runs"][0]["accepted"] is False
    assert runs["advisory"]["runs"][0]["findings"]["false_negative"] == 1
    assert runs["implausible_distractor"]["runs"][0]["false_acceptance"]["value"] == 1
    assert len(seen) == 2 * (len(reviewer_benchmark.CASES) - 1)


def test_offline_guard_blocks_real_external_dns():
    assert os.environ["RUN_LIVE_AI_TESTS"] == "0"
    with pytest.raises(AssertionError, match="external DNS"):
        socket.getaddrinfo("provider.invalid", 443)


def test_benchmark_counts_correct_and_false_findings():
    _, _, _, raw = reviewer_benchmark._source()
    solve = blind_draft(scope.Generation230.model_validate(raw))
    examples = tuple(
        case for case in reviewer_benchmark.CASES
        if case.name in {"clean", "implausible_distractor"}
    )

    def reviewer(schema, operation, packet, system):
        value = deepcopy(solve)
        value["findings"] = [{
            "dimension": "distractors", "severity": "major", "affected": ["q-a-5"],
            "reason": "A choice refers to a railway under the moon.",
        }]
        return value, {}

    clean, defective = [r["runs"][0] for r in reviewer_benchmark.run(reviewer, examples)]
    assert clean["false_rejection"]["value"] == 1
    assert clean["findings"] == {"true_positive": 0, "false_positive": 1, "false_negative": 0}
    assert defective["precision"]["value"] == defective["recall"]["value"] == 1
    assert defective["f1"]["value"] == defective["severity_accuracy"]["value"] == 1
    assert defective["mechanical_actionability"]["value"] == 1


def test_frozen_prose_is_immutable_even_for_a_group_scope():
    _, _, _, raw = reviewer_benchmark._source()
    original = scope.Generation230.model_validate(raw)
    revised = original.model_copy(deep=True)
    revised.passages[0].groups[0].options[0].text = "A revised matching option."
    bank._check_frozen_prose(original, revised)
    revised.passages[0].paragraphs[0].text = "A different opening."
    with pytest.raises(bank.DraftFailure, match="refinement_scope"):
        bank._check_frozen_prose(original, revised)
