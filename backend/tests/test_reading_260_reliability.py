import json
import os
import socket
from copy import deepcopy

import httpx
import psycopg
import pytest
from psycopg.rows import dict_row
from pydantic import SecretStr

from app.assessment.reading import bank, ledger, refinement, reliability, reviewer_benchmark, scope
from app.assessment.reading.fixtures import blind_draft
from app.assessment.text_ai.configuration import ProviderError
from app.config import CustomProvider, get_settings
from app.migrate import migrate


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
            content.complete(scope.PassageResponse, "generate", data, "")
        return
    raw, _, _ = content.complete(scope.PassageResponse, "generate", data, "")
    passage = bank._validate_response(scope.PassageResponse, raw)
    if invalid == "bad_identifier":
        with pytest.raises(bank.DraftFailure, match="schema_validation"):
            bank._check_segment_slots(passage, data)
        return
    bank._check_segment_slots(passage, data)
    assert bank.passage_length_ok(
        bank._passage_metrics(raw["passages"])["passage_words"],
        data["slots"][0]["words"]["min"],
        data["slots"][0]["words"]["max"],
    ) == (invalid is None)
    (entry,) = content.metadata["inference_attempts"]
    assert entry["requested_model"] == content.settings.reading_generation_model
    assert entry["actual_model"] == "recorded-actual-model"
    assert entry["upstream_provider"] == "Recorded Upstream"


@pytest.mark.parametrize("scenario", ["extra", "nested", "missing", "metadata"])
def test_unallocated_question_key_is_normalized_or_retried(monkeypatch, scenario):
    from test_reading_attempt_logging import Content, journal_events, read_journal, root
    from test_reading_reviewer_refinement import RecordingBank

    packets = []

    class QuestionContent(Content):
        def complete(self, schema, operation, data, system):
            payload, model, usage = super().complete(schema, operation, data, system)
            if data.get("segment") != "questions":
                return payload, model, usage
            packet = deepcopy(data)
            packets.append(packet)
            questions = {row["slot"]: {**row} for row in payload["questions"]}
            if len(packets) == 1:
                if scenario == "nested":
                    q8, q9, q10 = (questions.pop(f"q-a-{i}") for i in (8, 9, 10))
                    q9["q-a-10"] = q10
                    q8["q-a-9"] = q9
                    questions["q-a-7"]["q-a-8"] = q8
                elif scenario == "extra":
                    questions["q-a-1-note"] = "placeholder"
                elif scenario == "metadata":
                    for row in questions.values():
                        if isinstance(row.get("options"), list):
                            row["options"] = [
                                {**option, "candidate_id": "extra"} for option in row["options"]
                            ]
                            break
                else:
                    questions.pop("q-a-10")
            passage, = payload["passages"]
            groups = {g["ref"]: g for g in passage["groups"]} or []
            if scenario == "metadata":
                answer = {
                    "questions": {
                        **questions, "rationale": payload["rationale"], "groups": groups,
                    },
                }
            else:
                answer = {
                    "questions": questions, "rationale": payload["rationale"],
                    "groups": groups,
                }

            async def exchange(config, body, metadata, max_bytes, deadline):
                assert body["response_format"]["type"] == "json_object"
                return 200, _reply(json.dumps(answer))

            return _content(mode="json_object", exchange=exchange).complete(
                schema, operation, data, system,
            )

    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "8")
    content = QuestionContent()
    result = bank.generate(RecordingBank(), "en", "C1", content, fixture=True)
    assert "rejection_adjudication" not in content.calls
    assert result.module_id, result.reasons
    assert content.calls.count("passage") == 1
    if scenario == "missing":
        ((path, _),) = read_journal(root())
        rejected = next(
            event["data"] for event in journal_events(path) if event["code"] == "allocation"
        )
        defect, = rejected["defects"]
        assert defect["observed"]["missing_keys"] == ["q-a-10"]
        assert content.calls.count("questions") == 2
    else:
        assert content.calls.count("questions") == 1


def test_reference_authoring_retry_names_forbidden_evidence():
    _, _, slots, raw = reviewer_benchmark._source()
    question = next(row for row in raw["questions"] if row["family"] == "REFERENCE_IDENTIFICATION")
    response = {
        "passages": [{"slot": raw["passages"][0]["slot"], "groups": []}],
        "questions": [{**question, "evidence": {"kind": "text", "sentence_ids": ["b1"]}}],
        "rationale": "Keep the approved reference.",
    }
    with pytest.raises(bank.DraftFailure, match="schema_validation") as failure:
        bank._validate_response(scope.QuestionResponse, response)
    data = {"slots": slots, "frozen_passages": raw["passages"]}
    defects = bank._response_records(failure.value, response, data).defects
    correction, = bank._author_feedback(defects, data)
    assert correction["path"][-2:] == ["REFERENCE_IDENTIFICATION", "evidence"]
    assert correction["required_correction"].startswith("Remove the evidence field")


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
        content.complete(scope.PassageResponse, "generate", data, "")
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
            content.complete(scope.PassageResponse, "generate", data, "")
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


@pytest.mark.parametrize(
    ("provider", "status", "response", "outcome"),
    [
        ("gemini", 400, [{
            "error": {"code": 400, "status": "INVALID_ARGUMENT", "message":
                      "Thinking level MINIMAL is not supported for this model."},
        }], "unsupported_parameters"),
        ("kilo", 404, {"error": "The requested model is currently unavailable.",
                       "error_type": "unavailable_model"}, "provider_error"),
    ],
)
def test_recorded_compatibility_error_does_not_change_requested_model(
    provider, status, response, outcome,
):
    seen = []

    async def exchange(config, body, metadata, max_bytes, deadline):
        seen.append(config.model)
        metadata.update(request_attempted=True, http_attempts=1, http_status=status)
        return status, json.dumps(response).encode()

    data, _ = _passage()
    model = "gemini-3.8-flash" if provider == "gemini" else "test-model:free"
    content = _content(exchange=exchange)
    content.settings = content.settings.model_copy(update={
        "reading_generation_provider": provider,
        "reading_generation_model": model,
        "reading_generation_reasoning_effort": "minimal" if provider == "gemini" else "",
        "ai_custom_providers": {
            "gemini": CustomProvider(
                base_url="https://generativelanguage.googleapis.com/v1beta/openai",
            ),
            "kilo": CustomProvider(base_url="https://api.kilo.ai/api/gateway"),
        },
    })
    with pytest.raises(ProviderError, match=outcome) as error:
        content.complete(scope.PassageResponse, "generate", data, "")
    if provider == "gemini":
        assert error.value.parameter == "reasoning_effort"
    assert seen == [model]
    assert bank._request_charge(content.metadata, 1) == 1


@pytest.mark.parametrize("failure", ["rate_limit", "timeout", "provider_error"])
def test_provider_cooldown_admission_charges_only_dispatched_posts(database, failure):
    migrate(database)
    data, passage = _passage()
    dispatched = []

    async def exchange(config, body, metadata, max_bytes, deadline):
        dispatched.append(config.model)
        metadata.update(request_attempted=True, http_attempts=1)
        if len(dispatched) > 1:
            metadata["http_status"] = 200
            return 200, _reply(json.dumps(passage))
        if failure == "timeout":
            raise ProviderError("timeout")
        status = 429 if failure == "rate_limit" else 503
        metadata["http_status"] = status
        return status, json.dumps({
            "error": {
                "message": "Provider returned error", "code": status,
                "metadata": {"retry_after_seconds": 180},
            },
        }).encode()

    content = _content(exchange=exchange)
    content.settings = content.settings.model_copy(update={
        "reading_provider_failure_threshold": 1 if failure != "rate_limit" else 2,
        "reading_free_spacing_seconds": 0,
    })
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        content.db = db
        content.deadline = bank.monotonic() + 10
        with pytest.raises(ProviderError, match=failure):
            content.complete(scope.PassageResponse, "generate", data, "")
        assert bank._request_charge(content.metadata, 1) == 1
        with pytest.raises(ProviderError, match="circuit_open") as blocked:
            content.complete(scope.PassageResponse, "generate", data, "")
        assert blocked.value.metadata["circuit_reason"] == failure
        assert bank._request_charge(content.metadata, 1) == 0
        assert len(dispatched) == 1
        if failure == "rate_limit":
            assert 170 < blocked.value.metadata["retry_after"] <= 180
        db.execute(
            "UPDATE reading_provider_cooldowns SET available_at=clock_timestamp()",
        )
        content.complete(scope.PassageResponse, "generate", data, "")
        assert len(dispatched) == 2
        state = db.execute("SELECT blocked,failures FROM reading_provider_cooldowns").fetchone()
        assert state == {"blocked": False, "failures": 0}


def test_passage_preflight_skips_known_unavailable_questions_route(database):
    migrate(database)
    data, _ = _passage()
    content = _content(
        mode="json_object", exchange=lambda *_: pytest.fail("No passage request should be sent"),
    )
    content.settings = content.settings.model_copy(
        update={"reading_questions_model": "nvidia/nemotron-3.5-lightning:free"},
    )
    questions = bank.resolve_content(
        bank.content_settings(content.settings, "generate", segment="questions"), "generate",
    )
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        content.db = db
        content.deadline = bank.monotonic() + 10
        route = reliability.route_identity(questions)
        lease = reliability.acquire(db, route, 0, content.deadline)
        reliability.report(db, route, 0, lease, ProviderError("rate_limit"))
        with pytest.raises(ProviderError, match="circuit_open") as blocked:
            content.complete(scope.PassageResponse, "generate", data, "")
        assert blocked.value.metadata["preflight_stage"] == "questions"
        assert bank._request_charge(content.metadata, 1) == 0


def test_budget_uses_recorded_dispatches_when_transport_counters_disagree():
    assert bank._request_charge({"http_attempts": 0, "request_attempted": True}, 1) == 1
    assert bank._request_charge({"http_attempts": 1, "inference_attempts": [{}, {}]}, 1) == 2
    assert bank._request_charge({"request_attempted": False}, 1) == 0
    assert bank._request_charge({}, 1) == 1


@pytest.mark.parametrize(
    ("header", "expected"), [("120", 120), ("-5", 0), ("NaN", 0), ("1e99", 2**31 - 1)],
)
def test_retry_after_rejects_malformed_values_and_bounds_huge_delays(header, expected):
    assert reliability.retry_after(header) == expected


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
        content.complete(scope.PassageResponse, "generate", data, "")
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
        content.complete(scope.PassageResponse, "generate", data, "")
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


@pytest.mark.parametrize("delta", [-100, 300])
def test_targeted_passage_assembly_and_scope(delta):
    data, raw = _passage()
    plan = data["slots"][0]
    advice = bank._development_plan(plan, 8)
    assert len(advice["paragraphs"]) == 8
    assert sum(row["advisory_words"] for row in advice["paragraphs"]) == 750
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
    assert not bank.passage_length_ok(counts["passage_words"], 600, 950)
    scope_plan = bank._repair_plan(plan, original["passages"][0], counts)
    assert scope_plan["minimum_change"] == max(
        600 - counts["passage_words"], counts["passage_words"] - 950,
    )
    assert sum(row["change"] for row in scope_plan["paragraphs"]) == scope_plan["target_change"]
    assert scope_plan["unchanged_words"] + sum(
        row["target_words"] for row in scope_plan["paragraphs"]
    ) == 750
    repair_data = data | {"passage_repair": scope_plan, "segment": "length_repair"}
    refs = {row["ref"] for row in scope_plan["paragraphs"]}
    assert "d" in refs
    assert all((row["change"] < 0) == (delta > 0) for row in scope_plan["paragraphs"])
    replacements = [p for p in raw["passages"][0]["paragraphs"] if p["ref"] in refs]
    passage = scope.PassageResponse.model_validate(original)
    patch = scope.ParagraphRepair.model_validate({"replacements": replacements})
    repaired = bank._apply_passage_repair(passage, patch, repair_data)
    actual = bank._passage_metrics(repaired.model_dump()["passages"])["passage_words"]
    assert bank.passage_length_ok(actual, 600, 950)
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


@pytest.mark.parametrize(
    ("counts", "expected_bases", "error"),
    [
        ([403, 458, 750], [403, 458], None),
        ([247, 532, 553], [247, 532], "passage_length"),
        ([1060, 1020, 750], [1060, 1020], None),
        ([458, 403, 750], [458, 458], None),
        ([458, 403, 458], [458, 458], "passage_repair_no_progress"),
    ],
)
def test_passage_repair_uses_best_measured_draft_and_stops(counts, expected_bases, error):
    data, raw = _passage()
    plan = data["slots"][0]
    original = raw["passages"][0]

    def passage_with_count(count):
        size, remainder = divmod(count, len(original["paragraphs"]))
        paragraphs = [
            {"ref": row["ref"], "text": " ".join(
                row["text"].split()[:size + (index < remainder)]
                + ["word"] * max(0, size + (index < remainder) - len(row["text"].split()))
            )}
            for index, row in enumerate(original["paragraphs"])
        ]
        return scope.PassageResponse.model_validate(
            {"passages": [{**original, "paragraphs": paragraphs}]},
        )

    bases = []
    responses = iter(counts[1:])

    def ask(schema, operation, packet):
        assert schema is scope.ParagraphRepair and operation == "generate"
        audit = packet["passage_repair"]
        bases.append(audit["original_words"])
        assert audit["target_words"] == 750
        if len(bases) == 2:
            assert audit["last_attempt"]["passage_words"] == counts[1]
        return passage_with_count(next(responses))

    def repair():
        return bank._repair_passage(
            ask, lambda _: True, lambda *args, **kwargs: None, data,
            get_settings().model_copy(update={"reading_length_repairs": 2}),
            plan, passage_with_count(counts[0]),
        )

    if error:
        with pytest.raises(bank.DraftFailure, match=error):
            repair()
    else:
        repaired = repair()
        assert bank._passage_metrics(repaired.model_dump()["passages"])["passage_words"] == 750
    assert bases == expected_bases


def test_passage_no_progress_retries_until_configured_exhaustion():
    data, raw = _passage()
    plan = data["slots"][0]
    original = raw["passages"][0]
    counts = [458, 403, 403, 403]
    responses = iter(counts[1:])
    bases = []

    def passage_with_count(count):
        size, remainder = divmod(count, len(original["paragraphs"]))
        paragraphs = [
            {"ref": row["ref"], "text": " ".join(["word"] * (size + (index < remainder)))}
            for index, row in enumerate(original["paragraphs"])
        ]
        return scope.PassageResponse.model_validate(
            {"passages": [{**original, "paragraphs": paragraphs}]},
        )

    def ask(schema, operation, packet):
        bases.append(packet["passage_repair"]["original_words"])
        return passage_with_count(next(responses))

    settings = get_settings().model_copy(update={"reading_length_repairs": 3})
    with pytest.raises(bank.DraftFailure, match="passage_repair_no_progress"):
        bank._repair_passage(
            ask, lambda _: True, lambda *args, **kwargs: None, data, settings, plan,
            passage_with_count(counts[0]),
        )
    assert bases == [458, 458, 458]


@pytest.mark.parametrize(("initial", "expected"), [
    (592, 600), (599, 600), (600, None), (750, None),
    (800, None), (950, None), (951, 950),
])
def test_passage_length_boundaries_and_small_scoped_repairs(initial, expected):
    data, raw = _passage()
    plan = data["slots"][0]
    paragraph_rows = raw["passages"][0]["paragraphs"]

    def repetitive_english(count):
        phrase = "The local library is open to everyone in town".split()
        return " ".join((phrase * count)[:count])

    def passage_with_count(count):
        size, remainder = divmod(count, len(paragraph_rows))
        value = deepcopy(raw)
        for index, row in enumerate(value["passages"][0]["paragraphs"]):
            row["text"] = repetitive_english(size + (index < remainder))
        return scope.PassageResponse.model_validate(value)

    calls = []

    def ask(schema, operation, packet):
        audit = packet["passage_repair"]
        calls.append(audit)
        assert expected is not None
        assert audit["original_words"] == initial
        assert audit["minimum_change"] == abs(initial - expected)
        assert audit["target_words"] == (610 if initial < 600 else 940)
        assert len(audit["paragraphs"]) == 1
        prompt = bank._segment_prompt("length_repair", packet)
        assert "600–950" in prompt
        distance = "shortfall" if initial < 600 else "excess"
        assert f"{distance} is {abs(initial - expected)}" in prompt
        # Return the boundary count, even though the repair request targeted a different count.
        original = packet["previous_passages"][0]
        ref = audit["paragraphs"][0]["ref"]
        paragraph = next(row for row in original["paragraphs"] if row["ref"] == ref)
        measured = bank.word_count(paragraph["text"]) + expected - initial
        patch = schema.model_validate({
            "replacements": [{"ref": ref, "text": repetitive_english(measured)}],
        })
        return bank._apply_passage_repair(candidate, patch, packet)

    candidate = passage_with_count(initial)
    repaired = bank._repair_passage(
        ask, lambda _: True, lambda *args, **kwargs: None, data,
        get_settings(), plan, candidate,
    )
    assert bank._passage_metrics(repaired.model_dump()["passages"])["passage_words"] == (
        expected or initial
    )
    assert len(calls) == int(expected is not None)
    # Length approval alone cannot freeze repetitive prose or reach question generation.
    with pytest.raises(bank.DraftFailure, match="repeated_paragraph"):
        bank._index_passage(repaired, data)


def test_benchmark_blind_contract_and_measurement():
    ctx, _, _, raw = reviewer_benchmark._source()
    solved = blind_draft(scope.GenerationResponse.model_validate(raw))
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
    assert runs["implausible_distractor"]["runs"][0]["decision"] == "correct_acceptance"
    assert runs["implausible_distractor"]["runs"][0]["findings"]["false_negative"] == 1
    assert runs["multiple_answers"]["runs"][0]["false_acceptance"]["value"] == 1
    assert len(seen) == 2 * (len(reviewer_benchmark.CASES) - 1)


def test_split_benchmark_uses_same_blind_packet_and_decisions():
    _, _, _, raw = reviewer_benchmark._source()
    solved = blind_draft(scope.GenerationResponse.model_validate(raw))
    cases = reviewer_benchmark.CASES
    calls = []

    def combined(schema, operation, packet, system):
        assert operation == "review"
        calls.append((operation, packet))
        return deepcopy(solved), {}

    def solve(schema, operation, packet, system):
        assert operation == "solve"
        calls.append((operation, packet))
        return {"units": deepcopy(solved["units"])}, {}

    def criticize(schema, operation, packet, system):
        assert operation == "critique"
        calls.append((operation, packet))
        return {k: deepcopy(solved[k]) for k in ("quality", "findings")}, {}

    single = reviewer_benchmark.summarize(reviewer_benchmark.run(combined, cases))
    split = reviewer_benchmark.summarize(reviewer_benchmark.run(solve, cases, critic=criticize))
    assert single == split
    count = len(cases) - 1  # The invalid citation case is rejected before inference.
    assert len(calls) == 3 * count
    for (operation, packet), (_, solve_packet), (_, critic_packet) in zip(
        calls[:count], calls[count::2], calls[count + 1::2], strict=True,
    ):
        assert operation == "review"
        assert packet == solve_packet == critic_packet


def test_offline_guard_blocks_real_external_dns():
    assert os.environ["RUN_LIVE_AI_TESTS"] == "0"
    with pytest.raises(AssertionError, match="external DNS"):
        socket.getaddrinfo("provider.invalid", 443)


def test_benchmark_counts_correct_and_false_findings():
    _, _, _, raw = reviewer_benchmark._source()
    solve = blind_draft(scope.GenerationResponse.model_validate(raw))
    examples = tuple(
        case for case in reviewer_benchmark.CASES
        if case.name in {"clean", "implausible_distractor"}
    )

    def reviewer(schema, operation, packet, system):
        value = deepcopy(solve)
        value["quality"]["distractors_plausible"] = False
        value["findings"] = [{
            "dimension": "distractors", "severity": "major", "affected": ["q-a-5"],
            "reason": "A choice refers to a railway under the moon.",
        }]
        return value, {}

    clean, defective = [r["runs"][0] for r in reviewer_benchmark.run(reviewer, examples)]
    assert clean["false_rejection"]["value"] == 0
    assert clean["findings"] == {"true_positive": 0, "false_positive": 1, "false_negative": 0}
    assert defective["precision"]["value"] == defective["recall"]["value"] == 1
    assert defective["f1"]["value"] == defective["severity_accuracy"]["value"] == 1
    assert defective["mechanical_actionability"]["value"] == 1
    assert defective["accepted"] is True


def test_frozen_prose_is_immutable_even_for_a_group_scope():
    _, _, _, raw = reviewer_benchmark._source()
    original = scope.GenerationResponse.model_validate(raw)
    revised = original.model_copy(deep=True)
    revised.passages[0].groups[0].options[0].text = "A revised matching option."
    bank._check_frozen_prose(original, revised)
    revised.passages[0].paragraphs[0].text = "A different opening."
    with pytest.raises(bank.DraftFailure, match="refinement_scope"):
        bank._check_frozen_prose(original, revised)


def test_refinement_projects_away_out_of_scope_evidence_and_identity_changes():
    _, _, _, raw = reviewer_benchmark._source()
    previous = scope.GenerationResponse.model_validate(raw).model_dump()
    scope_slot = "q-a-1"
    question = next(q for q in previous["questions"] if q["slot"] == scope_slot)
    proposed = deepcopy(question)
    proposed["prompt"] += " Choose the best option."
    proposed["evidence"] = {
        "kind": "text", "anchors": [], "sentence_ids": ["a1"],
    }
    proposed["family"] = "SHORT_ANSWER"
    records = []
    defects = [{
        "slot_id": scope_slot, "code": "review_clarity",
        "editable_fields": [["prompt"]],
    }]
    successor = bank._merge_patch(
        {"questions": {scope_slot: proposed}}, previous, {scope_slot},
        records=records, defects=defects,
    )
    revised = next(q for q in successor["questions"] if q["slot"] == scope_slot)
    assert revised["prompt"] == proposed["prompt"]
    assert revised["evidence"] == question["evidence"]
    assert revised["family"] == question["family"]
    assert any(row.get("code") == "refinement_ignored_fields" for row in records)
    refinement.enforce_edit_scope(previous, successor, {scope_slot}, defects)
    assert next(
        q for q in previous["questions"] if q["slot"] == scope_slot
    ) == question


def _review_case():
    ctx, allocations, slots, raw = reviewer_benchmark._source()
    assembly = reviewer_benchmark._assemble(raw, ctx, allocations, slots)
    data = {"public": bank._review_projection(assembly, ctx.skill_version)}
    return ctx, assembly, data, blind_draft(scope.GenerationResponse.model_validate(raw))


def _key_review(raw, *, embed=False):
    keys = {}
    for unit in raw["units"]:
        row = dict(unit)
        slot = row["question"] if embed else row.pop("question")
        keys[slot] = row
    return {**raw, "units": keys}




@pytest.mark.parametrize("damage", ["quality", "findings"])
def test_review_metadata_nested_beside_units_is_relocated(damage):
    _, _, data, raw = _review_case()
    raw = _key_review(raw, embed=True)
    if damage == "quality":
        raw["units"]["quality"] = raw["quality"] | {"cefr_plausible": False}
    else:
        raw["units"]["findings"] = []
    raw.pop("quality" if damage == "quality" else "findings", None)
    draft = bank._validate_review_response(raw, data, [])
    assert len(draft.units) == len(data["public"]["questions"])
    assert {unit.question for unit in draft.units} == {
        question["slot"] for question in data["public"]["questions"]
    }


@pytest.mark.parametrize(
    ("damage", "code", "path"),
    [
        ("identifier", "conflicting_review_identifier", ("units", "q-a-1", "question")),
        ("missing", "review_coverage", ("units",)),
        ("unexpected", "unexpected_review_unit", ("units", "<unexpected>")),
        ("duplicate", "duplicate_review_identifier", ("units", 10, "question")),
        ("string", "invalid_review_unit_type", ("units", "q-a-1")),
        ("wrapper", "schema_validation", ("findings",)),
        ("alias", "schema_validation", ("findings", 0, "dimension")),
        ("no_answer", "schema_validation", ("units", 0, "SHORT_ANSWER", "answer")),
        ("no_evidence", "schema_validation", ("units", 0, "SHORT_ANSWER", "evidence")),
        ("no_flag", "schema_validation", ("quality", "cefr_plausible")),
        ("no_findings", "schema_validation", ("findings",)),
        ("wrong_family", "allocation", ("units", 0, "family")),
    ],
)
def test_incomplete_or_conflicting_reviews_remain_blocking(damage, code, path):
    _, _, data, raw = _review_case()
    unit = raw["units"][0]
    if damage in {"identifier", "missing", "unexpected", "string"}:
        raw = _key_review(raw, embed=True)
    if damage == "identifier":
        raw["units"]["q-a-1"]["question"] = "q-a-2"
    elif damage == "missing":
        del raw["units"]["q-a-1"]
    elif damage == "unexpected":
        raw["units"]["q-a-11"] = unit
    elif damage == "duplicate":
        raw["units"].append(unit)
    elif damage == "string":
        raw["units"]["q-a-1"] = "King Street"
    elif damage == "wrapper":
        raw = {"review": raw, "quality": raw["quality"]}
    elif damage == "alias":
        raw["findings"] = [{"affected_ids": ["q-a-2"], "affected": ["q-a-1"]}]
    elif damage == "no_answer":
        del unit["answer"]
    elif damage == "no_evidence":
        del unit["evidence"]
    elif damage == "no_flag":
        del raw["quality"]["cefr_plausible"]
    elif damage == "no_findings":
        del raw["findings"]
    elif damage == "wrong_family":
        unit["family"] = "SENTENCE_COMPLETION"
    with pytest.raises(bank.DraftFailure, match=code) as exc:
        bank._validate_review_response(raw, data, [])
    defect = exc.value.defects[0]
    assert defect.path == path
    if damage == "missing":
        assert (defect.expected_count, defect.actual_count, defect.missing_ids) == (
            10, 9, ("q-a-1",),
        )
    if damage == "string":
        assert (defect.expected_type, defect.actual_type) == ("object", "string")
    if damage.startswith("no_"):
        assert defect.actual_type == "missing"




@pytest.mark.parametrize(
    "mode", ["strict_json_schema", "json_schema", "json_object", "prompt_json", "function"],
)
def test_review_wire_modes_send_matching_schema_and_blind_full_context(mode):
    ctx, assembly, data, raw = _review_case()
    raw["units"][0] = {
        "question": raw["units"][0]["question"], "family": "UNSOLVED", "reason": "ambiguous",
        "explanation": "Two answer interpretations remain plausible.",
    }
    value = _key_review(raw)
    data["defects"] = [
        bank.Defect("draft_schema", "schema_validation", path=("findings",),
                    expected_type="array", actual_type="missing").record()
    ]

    async def exchange(config, body, metadata, max_bytes, deadline):
        packet = json.loads(body["messages"][-1]["content"])
        assert packet["public"] == bank._review_projection(assembly, ctx.skill_version)
        assert len(packet["public"]["passages"][0]["paragraphs"]) == 8
        assert len(packet["public"]["passages"][0]["sentences"]) == 8
        assert len(packet["public"]["questions"]) == 10
        assert packet["defects"] == json.loads(json.dumps(data["defects"]))
        forbidden = {"private_answers", "answer", "evidence", "justification", "ground_truth"}
        assert all(not forbidden & row.keys() for row in packet["public"]["questions"])
        prompt = body["messages"][0]["content"]
        assert "Always return findings" in prompt
        assert "units is an object keyed" in prompt
        if mode in {"strict_json_schema", "json_schema"}:
            schema = body["response_format"]["json_schema"]["schema"]
        elif mode == "function":
            schema = body["tools"][0]["function"]["parameters"]
        else:
            assert body.get("response_format") == (
                {"type": "json_object"} if mode == "json_object" else None
            )
            schema = json.loads(prompt.rsplit("\n", 1)[-1])
        assert set(schema["required"]) == {"units", "quality", "findings"}
        units = schema["properties"]["units"]
        assert set(units["required"]) == set(bank._review_scope(data))
        branches = units["properties"]["q-a-1"]["anyOf"]
        assert {"family", "answer", "evidence", "explanation"} <= set(branches[0]["required"])
        assert {"family", "reason", "explanation"} <= set(branches[1]["required"])
        quality = schema["$defs"]["ReviewQuality"]
        assert set(quality["required"]) == set(raw["quality"])
        assert len(quality["required"]) == 8
        finding = schema["$defs"]["Finding"]["properties"]
        targets = {q["slot"] for q in packet["public"]["questions"]} | {
            target for p in packet["public"]["passages"]
            for target in [p["slot"], *(group["ref"] for group in p["groups"])]
        }
        assert set(finding["affected"]["items"]["enum"]) == targets
        passage = packet["public"]["passages"][0]
        assert set(finding["evidence"]["items"]["enum"]) == (
            targets | {p["ref"] for p in passage["paragraphs"]} | set(passage["sentence_ids"])
        )
        assert finding["severity"]["enum"] == ["blocking", "major", "advisory"]
        if mode in {"json_schema", "json_object", "prompt_json"}:
            assert "scope" not in schema["$defs"]["Finding"]["required"]
        metadata.update(request_attempted=True, http_attempts=1, http_status=200)
        if mode == "function":
            response = json.loads(_reply("", reason="tool_calls"))
            response["choices"][0]["message"]["tool_calls"] = [{
                "type": "function",
                "function": {"name": "Review", "arguments": json.dumps(value)},
            }]
            return 200, json.dumps(response).encode()
        return 200, _reply(json.dumps(value))

    content = _content(exchange=exchange)
    content.settings = content.settings.model_copy(update={
        "reading_review_provider": "openrouter",
        "reading_review_model": "nvidia/nemotron-3.5-super-vl:free",
        "reading_review_output_mode": mode,
    })
    decoded, _, _ = content.complete(bank.reviewed.Review, "review", bank._config(ctx) | data, "")
    draft = bank._validate_review_response(decoded, data, [])
    assert draft.units[0].family == "UNSOLVED"


def test_review_duplicate_json_member_is_distinct_from_canonical_rejection():
    ctx, _, data, _ = _review_case()

    async def exchange(config, body, metadata, max_bytes, deadline):
        return 200, _reply('{"units":{"q-a-1":{},"q-a-1":{}}}')

    content = _content(exchange=exchange)
    content.settings = content.settings.model_copy(update={
        "reading_review_provider": "openrouter",
        "reading_review_model": "nvidia/nemotron-3.5-super-vl:free",
        "reading_review_output_mode": "json_object",
    })
    with pytest.raises(ProviderError, match="duplicate_json_member"):
        content.complete(bank.reviewed.Review, "review", bank._config(ctx) | data, "")


def test_review_does_not_invent_missing_reference_evidence():
    ctx, assembly, data, raw = _review_case()
    unit = next(unit for unit in raw["units"] if unit["family"] == "REFERENCE_IDENTIFICATION")
    options = next(
        q["options"] for q in data["public"]["questions"] if q["slot"] == unit["question"]
    )
    selected = next(o["text"] for o in options if o["ref"] == unit["answer"])
    unit["evidence"]["anchors"] = [
        anchor for anchor in unit["evidence"]["anchors"] if anchor["text"] == selected
    ]
    assert len(unit["evidence"]["anchors"]) == 1
    draft = bank._validate_review_response(raw, data, [])
    with pytest.raises(bank.DraftFailure, match="reference_target"):
        bank._assemble_review(draft, assembly, ctx.skill_version, {})
