from uuid import uuid4

import pytest
from test_reading_v2 import make_profile, start
from test_reading_v3 import stock
from test_reading_v3 import timed as timed_site  # noqa: F401

from app.config import get_settings


@pytest.fixture
def pilot(monkeypatch, request):
    client, db = request.getfixturevalue("timed_site")
    monkeypatch.setenv("READING_TIMED_SKILL", "2.3.0")
    if (
        getattr(request.node, "callspec", None)
        and request.node.callspec.params.get("case") == "expiry"
    ):
        monkeypatch.setenv("READING_OFFER_SECONDS", "1")
    get_settings.cache_clear()
    attempt = start(client, make_profile(client))
    return client, db, attempt


def test_stock(pilot):
    client, db, attempt = pilot
    for band in ("B2", "C1", "C2", "A2"):
        stock(db, band)


def answers(*modules):
    return {
        f"{i}_{k['unit_id']}": k["answer"][0] if isinstance(k["answer"], list) else k["answer"]
        for i, m in enumerate(modules, 1)
        for k in m["frozen_keys"]
    }


def open_base(pilot):
    client, db, attempt = pilot
    path = f"/api/attempts/{attempt}/reading/v4/phases"
    b = stock(db, "B2")
    assert client.post(path, json={"stage": 1}).status_code == 202
    for _ in range(10):
        c = stock(db, "C1")
        ready = client.post(path, json={"stage": 1}).json()["reading"]
        if ready["state"] == "ready_to_start":
            break
    body = dict(delivery_id=ready["delivery_id"], confirmed=True)
    view = client.post(path + "/1/start", json=body).json()["reading"]
    assert view["question_count"] == 26 and "difficulty" not in str(view) and "C2" not in str(view)
    assert not db.execute("SELECT FROM reading_prefetch").fetchone()
    return path, body, answers(b, c)


def complete(client, path, body, data):
    draft = dict(
        delivery_id=body["delivery_id"], request_id=str(uuid4()), base_revision=0, changes=data
    )
    for _ in range(2):
        save = client.patch(path + "/draft", json=draft)
        assert save.status_code == 200, save.text
    result = client.post(path + "/submit", json={**body, "expected_revision": 1})
    assert result.status_code == 200, result.text
    return result.json()["reading"]


def test_challenge(pilot):
    from concurrent.futures import ThreadPoolExecutor

    client, db, attempt = pilot
    path, body, data = open_base(pilot)
    c2 = stock(db, "C2")
    choice = complete(client, path + "/1", body, data)
    assert choice["state"] == "challenge_choice" and str(c2["id"]) not in str(choice)
    assert not db.execute("SELECT FROM reading_reports").fetchone()

    def choose(_):
        return client.post(path.replace("phases", "decision"), json={"decision": "start"}).json()[
            "reading"
        ]

    with ThreadPoolExecutor(2) as pool:
        x, y = pool.map(choose, range(2))
    assert x["delivery_id"] == y["delivery_id"] and x["stage"] == 2
    body["delivery_id"] = x["delivery_id"]
    result = complete(client, path + "/2", body, answers(c2))["result"]
    assert result["level"] == "C2" and result["base"]["placement"] == "C1"


def test_probe(pilot):
    client, db, attempt = pilot
    path, body, data = open_base(pilot)
    stock(db, "C2")
    view = complete(client, path + "/1", body, dict(list(data.items())[:5]))
    assert view["state"] == "ready_to_assign" and view["purpose"] == "probe"
    assert db.execute("SELECT status FROM reading_prefetch").fetchone()["status"] == "released"
    probe = stock(db, "A2")
    ready = client.post(path, json={"stage": 2}).json()["reading"]
    body["delivery_id"] = ready["delivery_id"]
    assert client.post(path + "/2/start", json=body).json()["reading"]["question_count"] == 6
    result = complete(client, path + "/2", body, answers(probe))["result"]
    assert result["level"] == "A2" and result["probe"]["correct"] == 6


@pytest.mark.parametrize(
    "case",
    ["wrong", "missing", "invalid", "late", "skip", "lost", "expiry", "abandon", "incomplete"],
)
def test_gate_and_fallback(pilot, case):
    client, db, attempt = pilot
    path, body, data = open_base(pilot)
    if case != "late":
        c2 = stock(db, "C2")
    if case == "wrong":
        data[next(iter(data))] = "wrong"
    if case == "invalid":
        data[next(iter(data))] = "this cannot meet any valid word limit or choice"
    if case == "missing":
        data.popitem()
    view = complete(client, path + "/1", body, data)
    if case in {"wrong", "invalid", "missing", "late"}:
        assert view["state"] == "complete" and "challenge" not in view["result"]
    else:
        assert view["state"] == "challenge_choice"
        if case == "lost":
            db.execute("UPDATE reading_modules SET status='retired' WHERE id=%s", (c2["id"],))
        if case == "expiry":
            import time

            time.sleep(1.05)
        action = "skip" if case == "skip" else "start"
        view = client.post(path.replace("phases", "decision"), json={"decision": action}).json()[
            "reading"
        ]
        if case == "abandon":
            view = client.post(f"/api/attempts/{attempt}/reading/archive", json={}).json()[
                "reading"
            ]
        if case == "incomplete":
            body["delivery_id"] = view["delivery_id"]
            data = answers(c2)
            data.popitem()
            view = complete(client, path + "/2", body, data)
    assert view["result"]["level"] == "C1"
    assert db.execute("SELECT count(*) n FROM reading_reports").fetchone()["n"] == 1


def test_scoped_review(pilot):
    from app.assessment.reading import bank
    from app.assessment.reading.fixtures import ReadingFixture

    client, db, attempt = pilot
    fixture = ReadingFixture()
    calls = []

    class Provider:
        def complete(self, schema, operation, data, system):
            calls.append(operation)
            if operation == "refine":
                assert len(data["previous_draft"]["passages"][0]["paragraphs"]) < 8
                assert len(data["previous_draft"]["questions"]) == 1
                patch = data["previous_draft"]["questions"]
                patch[0]["prompt"] += " Please identify the detail."
                return {"questions": patch}, "test", {}
            value = fixture.complete(operation, data)
            if operation == "review":
                assert "answer" not in data["public"]["questions"][0]
                assert len(data["public"]["questions"]) == 12
                if "solve_scope" not in data:
                    item = next(
                        q for q in data["public"]["questions"] if q["family"] == "SHORT_ANSWER"
                    )
                    value["findings"] = [
                        dict(
                            dimension="difficulty",
                            affected=[item["slot"]],
                            reason="operation mismatch",
                        )
                    ]
                    value["difficulty_fit"] = False
                else:
                    assert len(data["solve_scope"]) == 1
            return value, "test", {}

    result = bank.generate(db, "en", "B2", Provider(), fixture=True)
    assert result.module_id, result.reasons
    generation_calls = 2 if get_settings().reading_segmented_generation else 1
    assert calls == ["generate"] * generation_calls + ["review", "refine", "review"]
    row = db.execute(
        "SELECT provenance,blind_review FROM reading_modules WHERE id=%s", (result.module_id,)
    ).fetchone()
    patch, review = row["provenance"]["calls"]
    assert patch["packet_chars"] < patch["full_chars"] and review["solve_count"] == 1
    assert len(row["blind_review"]["units"]) == 12


def test_quotas_and_retrieval():
    from collections import Counter

    from app.assessment.reading import assembly, fixtures, policy_v5, scope, skill, validation
    from app.assessment.reading.text import ReadingError

    class Broken:
        def search(self, *args):
            raise RuntimeError

    for band, quota in policy_v5.QUOTAS.items():
        ctx = skill.load_reading_skill("generate", "en", band, "2.0.0", skill_version="2.3.0")
        plan = skill.select_allocations(ctx.blueprint)
        slots = assembly.slot_table(ctx, plan)
        assert not scope.supplement(Broken(), ctx, slots)
        d = fixtures.timed_draft(dict(slots=slots, _candidate_id="test", skill_version="2.3.0"))
        candidate = assembly.assemble(d, ctx, slots, "test").candidate
        validation.validate_candidate(candidate, ctx, plan)
        units = candidate.public.scoring_units
        assert Counter(u.difficulty for u in units) == dict(
            zip(("FOUNDATION", "CORE", "STRETCH"), quota, strict=True)
        )
        units[0].difficulty = None
        with pytest.raises(ReadingError, match="difficulty_mix"):
            validation.validate_candidate(candidate, ctx, plan)


def test_deadline_and_receipts(pilot):
    import time

    import psycopg

    from app.assessment.reading import inventory

    client, db, attempt = pilot
    # Shorten only this disposable schema's policy duration, preserving real clock guards.
    guard = db.execute(
        "SELECT pg_get_functiondef('reading_phase_guard'::regproc) AS ddl"
    ).fetchone()["ddl"]
    db.execute(guard.replace("THEN 1800", "THEN 2"))
    path, body, data = open_base(pilot)
    stock(db, "C2")
    draft = dict(
        delivery_id=body["delivery_id"], request_id=str(uuid4()), base_revision=0, changes=data
    )
    assert client.patch(path + "/1/draft", json=draft).status_code == 200
    assert (
        client.patch(path + "/1/draft", json={**draft, "request_id": str(uuid4())}).status_code
        == 409
    )
    assert client.post(path + "/1/submit", json={**body, "expected_revision": 0}).status_code == 409
    time.sleep(2.05)
    assert client.patch(path + "/1/draft", json=draft).status_code == 409
    result = client.get(f"/api/attempts/{attempt}").json()["reading"]["result"]
    assert result["level"] == "C1" and result["base"]["reason"] == "timeout"
    assert not result["base"]["perfect"]
    for sql in (
        "UPDATE reading_phases SET revision=revision+1",
        "DELETE FROM reading_phases",
        "UPDATE reading_phases SET deadline_at=now()",
        "UPDATE assessment_attempts SET state='generating'",
    ):
        with pytest.raises(psycopg.Error):
            db.execute(sql)
    assert inventory.pilot_metrics(db)["prefetch"][0]["released"] == 1


def test_prefetch_worker(pilot):
    from app.assessment.reading import prefetch

    client, db, attempt = pilot
    path, body, data = open_base(pilot)
    draft = dict(
        delivery_id=body["delivery_id"], request_id=str(uuid4()), base_revision=0, changes=data
    )
    assert client.patch(path + "/1/draft", json=draft).status_code == 200
    assert db.execute("SELECT status FROM reading_prefetch").fetchone()["status"] == "queued"
    prefetch.run_one(db)
    assert db.execute("SELECT status FROM reading_prefetch").fetchone()["status"] == "ready"
    assert (
        client.post(path + "/1/submit", json={**body, "expected_revision": 1}).json()["reading"][
            "state"
        ]
        == "challenge_choice"
    )


def test_pilot_cuts():
    from app.assessment.reading import policy_v5 as policy

    assert [policy.placement(n) for n in (7, 8, 13, 14, 20, 21, 26)] == [
        None,
        "B1",
        "B1",
        "B2",
        "B2",
        "C1",
        "C1",
    ]
    assert policy.probe_placement(3) == "A1" and policy.probe_placement(4) == "A2"
    assert policy.promote("C1", 10, 12, "manual") == "C2"
    for points, valid, reason in [
        (9, 12, "manual"),
        (11, 11, "manual"),
        (12, 12, "timeout"),
        (12, 12, "abandoned"),
    ]:
        assert policy.promote("C1", points, valid, reason) == "C1"


def test_reservation_exclusive_and_reusable(pilot, monkeypatch):
    from app.assessment.reading import prefetch

    client, db, attempt = pilot
    path, body, data = open_base(pilot)
    a = db.execute("SELECT * FROM assessment_attempts WHERE id=%s", (attempt,)).fetchone()
    assert a["reading_config"]["snapshot_version"] == 4
    assert a["reading_config"]["phase_settings"]["offer_seconds"] == 86400
    module = stock(db, "C2")
    flags = dict(
        delivery_id=body["delivery_id"],
        request_id=str(uuid4()),
        base_revision=0,
        flags=[next(iter(data))],
        changes={},
    )
    assert client.patch(path + "/1/draft", json=flags).status_code == 200
    assert not db.execute("SELECT attempt_id FROM reading_prefetch").fetchone()
    save = dict(flags, request_id=str(uuid4()), base_revision=1, changes=data)
    assert client.patch(path + "/1/draft", json=save).status_code == 200
    assert not prefetch.supply(db, a, ["C2"])
    assert client.post(f"/api/attempts/{attempt}/reading/archive", json={}).status_code == 200
    assert prefetch.supply(db, a, ["C2"])[0]["id"] == module["id"]


def test_pilot_wire_schema():
    from jsonschema import Draft202012Validator

    from app.assessment.reading import assembly, bank, scope, skill

    ctx = skill.load_reading_skill("generate", "en", "B2", "2.0.0", skill_version="2.3.0")
    slots = assembly.slot_table(ctx, skill.select_allocations(ctx.blueprint))
    raw = bank._slot_schema(
        scope.Generation230.model_json_schema(),
        slots[0]["questions"],
        review=False,
        passages=slots,
        flexible=True,
    )
    strict = bank._strict_schema(raw, keep_constraints=True)
    props = strict["properties"]["passages"]["properties"]["passage-a"]["properties"]
    validate = Draft202012Validator(props["paragraphs"])
    for words, valid in [(62, False), (63, True), (75, True), (76, False)]:
        paragraphs = [dict(ref=c, text=" ".join(["word"] * words)) for c in "abcdefgh"]
        assert validate.is_valid(paragraphs) == valid
    review = bank._slot_schema(
        scope.Review230.model_json_schema(), slots[0]["questions"][:1], review=True, flexible=True
    )
    assert len(review["properties"]["units"]["required"]) == 1
    assert "difficulty_fit" in review["required"]


@pytest.mark.parametrize("wire_shape", ["flat", "nested", "strict"])
def test_segment_wire_shapes_and_routes(monkeypatch, wire_shape):
    from jsonschema import Draft202012Validator
    from pydantic import SecretStr

    from app.assessment.reading import assembly, bank, scope, skill

    strict = wire_shape == "strict"
    version = "2.5.0" if strict else "2.3.0"
    ctx = skill.load_reading_skill("generate", "en", "C1", "2.0.0", skill_version=version)
    slots = assembly.slot_table(ctx, skill.select_allocations(ctx.blueprint))
    data = {**bank._config(ctx), "slots": slots, "_candidate_id": "segments"}
    content = bank.ConfiguredContent()
    fallback = "nvidia/nemotron-3.5-super-vl:free"
    primary = fallback if strict else "nvidia/nemotron-3.5-lightning:free"
    content.settings = content.settings.model_copy(
        update={
            "reading_generation_provider": "openrouter",
            "reading_generation_model": primary,
            "reading_generation_output_mode": "strict_json_schema" if strict else "json_object",
            "reading_generation_thinking": False,
            "openrouter_api_key": SecretStr("offline-test-key"),
        }
    )
    sample = bank.ReadingFixture().complete("generate", data)
    calls = []

    def transport(model, operation, packet, system, config, metadata, *, adapt_schema, **kwargs):
        wire = adapt_schema(model.model_json_schema())
        Draft202012Validator.check_schema(wire)
        assert not config.thinking and not config.web_search
        assert "_fallback_model" not in packet
        calls.append((config.model, config.max_completion_tokens))
        if model is scope.Passage230:
            passage_props = wire["properties"]["passages"]["properties"]["passage-a"]["properties"]
            assert "questions" not in packet["slots"][0]
            assert set(passage_props) == {"slot", "title", "paragraphs"}
            assert set(wire["properties"]) == {"passages"}
            prose = passage_props["paragraphs"]["items"]["properties"]["text"]
            if strict:
                assert set(prose) == {"type", "pattern"}
            else:
                assert "pattern" not in prose
            assert "$defs" not in wire
            response = {
                "passages": {
                    "passage-a": {
                        key: value
                        for key, value in sample["passages"][0].items()
                        if key != "groups"
                    }
                }
            }
            if wire_shape == "nested":
                response.update(operation="generate", word_count=1)
        else:
            assert model is scope.Bank230
            assert set(wire["properties"]) == (
                {"questions", "rationale", "passages"}
                if strict
                else {"questions", "rationale", "groups"}
            )
            assert "Quote only from this passage" in system
            assert "Always write reuse as a JSON boolean" in system
            assert "DraftParagraph" not in wire["$defs"]
            assert packet["frozen_passages"][0]["paragraphs"] == sample["passages"][0]["paragraphs"]
            response = {
                "questions": {q["slot"]: q for q in sample["questions"]},
                "rationale": sample["rationale"],
                "groups": {g["ref"]: g for g in sample["passages"][0]["groups"]} or [],
            }
            if strict:
                ref_slot = next(
                    q["slot"]
                    for q in sample["questions"]
                    if q["family"] == "REFERENCE_IDENTIFICATION"
                )
                expressions = wire["properties"]["questions"]["properties"][ref_slot]["properties"][
                    "expression"
                ]
                validator = Draft202012Validator(expressions)
                assert validator.is_valid({"paragraph": "b", "text": "It"})
                assert not validator.is_valid({"paragraph": "b", "text": "She"})
                a1_slot = next(q["slot"] for q in slots[0]["questions"] if q["difficulty"] == "A1")
                a1 = wire["properties"]["questions"]["properties"][a1_slot]["properties"]
                anchors = a1["evidence"]["properties"]["anchors"]["items"]
                assert anchors["properties"]["paragraph"]["enum"] == ["a", "b"]
                response["passages"] = {
                    "passage-a": {"slot": "passage-a", "groups": response.pop("groups")}
                }
            elif wire_shape == "nested":
                response["passages"] = {
                    "passage-a": {
                        "slot": "passage-a",
                        "groups": response.pop("groups"),
                        "passages": None,
                    },
                    "questions": response.pop("questions"),
                    "rationale": "Redundant nested rationale.",
                }
        return response, config.model, {}

    monkeypatch.setattr(bank.transport, "complete", transport)
    raw, _, _ = content.complete(scope.Passage230, "generate", {**data, "segment": "passage"}, "")
    frozen = scope.Passage230.model_validate(raw).model_dump()["passages"]
    repair, _, _ = content.complete(
        scope.Passage230, "generate", {
            **data, "segment": "length_repair", "previous_passages": frozen,
            "passage_word_counts": bank._passage_metrics(frozen),
        }, "",
    )
    assert scope.Passage230.model_validate(repair).model_dump()["passages"] == frozen
    raw, _, _ = content.complete(
        scope.Bank230,
        "generate",
        {**data, "segment": "questions", "frozen_passages": frozen, "_fallback_model": fallback},
        "",
    )
    bank_draft = scope.Bank230.model_validate(raw).model_dump()
    assert bank_draft["questions"] == sample["questions"]
    assert bank_draft["rationale"] == sample["rationale"]
    assert bank_draft["passages"][0]["groups"] == sample["passages"][0]["groups"]
    assert calls == [(primary, 2500), (primary, 2500), (fallback, 5000)]
    assert content.settings.reading_generation_model == calls[0][0]


@pytest.mark.parametrize("review_failure", ["schema", "evidence", "quote"])
def test_segmented_reference_repair_preserves_frozen_passage(pilot, monkeypatch, review_failure):
    from copy import deepcopy

    from app.assessment.reading import bank, skill

    _, db, _ = pilot
    monkeypatch.setenv("READING_TIMED_SKILL", "2.5.0")
    monkeypatch.setenv("READING_SEGMENTED_GENERATION", "true")
    get_settings.cache_clear()
    ctx = skill.load_reading_skill("generate", "en", "B2", "2.0.0", skill_version="2.5.0")
    fixture = bank.ReadingFixture()
    original = {}
    frozen = []
    review_calls = []
    repair_calls = []

    class Provider:
        def complete(self, schema, operation, data, system):
            if operation == "refine":
                assert data["repair_scope"] == [original["slot"]]
                assert data["previous_draft"]["passages"][0]["paragraphs"] == frozen
                assert "b: It" in data["defects"][0]["expected"]
                repair_calls.append(data["defects"][0]["code"])
                if review_failure == "quote" and len(repair_calls) == 1:
                    return {"questions": data["previous_draft"]["questions"]}, "fixture", {}
                return {"questions": [original]}, "fixture", {}
            value = fixture.complete(operation, data)
            if data.get("segment") == "questions":
                frozen.extend(data["frozen_passages"][0]["paragraphs"])
                reference = next(
                    q for q in value["questions"] if q["family"] == "REFERENCE_IDENTIFICATION"
                )
                original.update(deepcopy(reference))
                reference["expression"]["text"] = "She"
                extract = next(q for q in value["questions"] if q["family"] == "SHORT_ANSWER")
                extract["answer"].append("an answer longer than the assigned word limit")
            elif operation == "review":
                review_calls.append(data.get("defects"))
                if len(review_calls) == 1:
                    if review_failure == "schema":
                        value.pop("difficulty_fit")
                    else:
                        synthesis = next(
                            q["slot"]
                            for q in data["public"]["questions"]
                            if q["competency"] == "R09"
                        )
                        review = next(u for u in value["units"] if u["question"] == synthesis)
                        anchors = review["evidence"]["anchors"]
                        if review_failure == "quote":
                            anchors[0]["text"] = "Text absent from the source passage."
                        else:
                            review["evidence"]["anchors"] = anchors[:1]
            return value, "fixture", {}

    allocations = skill.select_allocations(ctx.blueprint)
    result = bank.generate(db, "en", "B2", Provider(), fixture=True, allocations=allocations)
    assert result.module_id, result.reasons
    assert result.reasons == ("reference_context",) * (2 if review_failure == "quote" else 1)
    assert review_calls[0] is None
    if review_failure == "schema":
        assert review_calls[1][0]["path"] == ("difficulty_fit",)
    else:
        # Malformed advisory citations fall back to the validated frozen key
        # evidence while retaining the reviewer's answer, so no retry is needed.
        assert review_calls == [None]


def test_weighted_a1_repair_packet_includes_opening_and_fixed_question_text():
    from app.assessment.reading import scope

    paragraphs = [{"ref": ref, "text": f"Paragraph {ref}"} for ref in "abcd"]
    repaired = scope.packet(
        {
            "skill_version": "2.5.0",
            "repair_scope": ["q-a-1"],
            "slots": [
                {
                    "slot": "passage-a",
                    "questions": [{"slot": "q-a-1", "difficulty": "A1", "family": "SHORT_ANSWER"}],
                    "groups": [],
                }
            ],
            "previous_draft": {
                "passages": [{"slot": "passage-a", "paragraphs": paragraphs, "groups": []}],
                "questions": [
                    {"slot": "q-a-1", "evidence": {"anchors": [{"paragraph": "d"}]}},
                    {
                        "slot": "q-a-2",
                        "prompt": "Which option best describes the scene?",
                        "options": [{"text": "Forty-three pounds"}],
                        "answer": "private-key",
                    },
                ],
            },
        }
    )
    assert repaired["previous_draft"]["passages"][0]["paragraphs"] == [
        paragraphs[0],
        paragraphs[1],
        paragraphs[3],
    ]
    assert repaired["fixed_visible_text"] == [
        "Which option best describes the scene?",
        "Forty-three pounds",
    ]


@pytest.mark.parametrize(
    ("defect_code", "competency"),
    [
        ("synthesis_span", "R07"),
        ("review_disagreement", "R07"),
        ("reference_target", "R07"),
        ("duplicate_prompt", "R07"),
        ("excerpt_not_found", "R09"),
    ],
)
def test_repair_packet_keeps_full_passage_for_cross_paragraph_defects(defect_code, competency):
    from app.assessment.reading import scope

    paragraphs = [{"ref": ref, "text": f"Paragraph {ref}"} for ref in "abcdef"]
    repaired = scope.packet(
        {
            "skill_version": "2.5.0",
            "repair_scope": ["q-a-1"],
            "defects": [{"stage": "review", "code": defect_code, "entity": "q-a-1"}],
            "slots": [
                {
                    "slot": "passage-a",
                    "questions": [
                        {
                            "slot": "q-a-1",
                            "difficulty": "B2",
                            "family": "MULTIPLE_CHOICE",
                            "competency": competency,
                        }
                    ],
                    "groups": [],
                }
            ],
            "previous_draft": {
                "passages": [{"slot": "passage-a", "paragraphs": paragraphs, "groups": []}],
                "questions": [
                    {
                        "slot": "q-a-1",
                        "evidence": {"kind": "text", "anchors": [{"paragraph": "f"}]},
                    }
                ],
            },
        }
    )
    assert repaired["previous_draft"]["passages"][0]["paragraphs"] == paragraphs


def test_reference_defect_scope_can_keep_existing_passage():
    from app.assessment.reading.assembly import repair_scope
    from app.assessment.reading.defects import Defect

    slots = [
        {
            "slot": "passage-a",
            "questions": [{"slot": "q-a-1", "family": "REFERENCE_IDENTIFICATION"}],
        }
    ]
    defects = [Defect("reference_resolution", "excerpt_not_found", "q-a-1")]
    assert repair_scope(defects, slots, keep_reference_passage=True) == {"q-a-1"}
    assert repair_scope(defects, slots) == {"passage-a", "q-a-1"}


def test_repair_packet_keeps_full_passage_for_reference_scope():
    from app.assessment.reading import scope

    paragraphs = [{"ref": ref, "text": f"Paragraph {ref}"} for ref in "abcdef"]
    repaired = scope.packet(
        {
            "skill_version": "2.5.0",
            "repair_scope": ["q-a-1"],
            "defects": [{"stage": "reference_resolution", "code": "excerpt_not_found", "entity": "q-a-1"}],
            "slots": [
                {
                    "slot": "passage-a",
                    "questions": [
                        {
                            "slot": "q-a-1",
                            "difficulty": "A2",
                            "family": "REFERENCE_IDENTIFICATION",
                            "competency": "R06",
                        }
                    ],
                    "groups": [],
                }
            ],
            "previous_draft": {
                "passages": [{"slot": "passage-a", "paragraphs": paragraphs, "groups": []}],
                "questions": [
                    {
                        "slot": "q-a-1",
                        "expression": {"paragraph": "a", "text": "It"},
                        "referent": {"paragraph": "a", "text": "Book"},
                        "evidence": {"kind": "text", "anchors": [{"paragraph": "a"}]},
                    }
                ],
            },
        }
    )
    assert repaired["previous_draft"]["passages"][0]["paragraphs"] == paragraphs


@pytest.mark.parametrize(
    "failure", [
        None, "passage", "questions", "short", "bad_repair", "always_short",
        "partial_questions", "always_partial",
    ],
)
def test_segmented_generation_and_fallback(pilot, monkeypatch, failure):
    from app.assessment.reading import bank

    _, db, _ = pilot
    fallback = "nvidia/nemotron-3.5-super-vl:free"
    monkeypatch.setenv("READING_SEGMENTED_GENERATION", "true")
    monkeypatch.setenv("READING_GENERATION_FALLBACK_MODEL", fallback)
    get_settings.cache_clear()
    fixture = bank.ReadingFixture()
    calls = []
    original = None

    class Provider:
        def complete(self, schema, operation, data, system):
            nonlocal original
            segment = data.get("segment", operation)
            calls.append((segment, data.get("_fallback_model")))
            value = fixture.complete(operation, data)
            if segment == "passage":
                original = value["passages"][0]["paragraphs"].copy()
            if segment == failure and "_fallback_model" not in data:
                # Schema failure before the other segment or the blind review can run.
                value.pop("passages" if segment == "passage" else "questions")
            elif (failure in ("short", "bad_repair") and segment == "passage") or (
                failure == "always_short" and segment in ("passage", "length_repair")
            ):
                value["passages"][0]["paragraphs"] = [
                    {**p, "text": "Short text."} for p in original
                ]
            if segment == "length_repair":
                assert data["passage_word_counts"]["passage_words"] < 100
                if failure == "bad_repair" and calls.count(("length_repair", None)) == 1:
                    value["passages"][0]["extra"] = "filtered by the schema"
            if segment == "questions":
                assert data["frozen_passages"][0]["paragraphs"] == original
                if failure == "always_partial" or (
                    failure == "partial_questions" and calls.count(("questions", None)) == 1
                ):
                    raise bank.ProviderError("truncated_json")
            return value, data.get("_fallback_model", "primary"), {}

    result = bank.generate(db, "en", "B2", Provider(), fixture=True)
    row = db.execute("SELECT provenance FROM reading_modules WHERE blueprint_id='B2'").fetchone()[
        "provenance"
    ]
    if failure == "always_short":
        assert result.module_id is None and result.reasons == ("passage_length",)
        assert calls == [(seg, None) for seg in ("passage", "length_repair", "length_repair")]
        return
    if failure == "always_partial":
        assert result.module_id is None and result.reasons == ("truncated_json",)
        assert calls == [(seg, None) for seg in ("passage", "questions", "questions")]
        assert row["passage_verdicts"][0]["outcome"] == "frozen"
        assert row["trace_usage"]["validation_failures"] == 0
        return
    assert result.module_id, result.reasons
    expected = [(seg, None) for seg in ("passage", "questions", "review")]
    if failure == "partial_questions":
        expected.insert(1, ("questions", None))
        assert row["calls"][1]["outcome"] == "truncated_json"
        assert row["calls"][1]["category"] == "execution"
    elif failure == "bad_repair":
        expected[1:1] = [("length_repair", None), ("length_repair", None)]
        assert row["last_rejection"] == "schema_validation"
        assert row["calls"][1]["schema_error_paths"]
    elif failure == "short":
        expected.insert(1, ("length_repair", None))
        assert row["last_rejection"] == "passage_length"
        assert row["calls"][0]["passage_words"] < row["calls"][1]["passage_words"]
    elif failure:
        index = 0 if failure == "passage" else 1
        expected[index : index + 1] = [(failure, None), (failure, None), (failure, fallback)]
        assert row["calls"][index]["schema_error_paths"]
    assert calls == expected
    assert row["call_counts"] == {seg: sum(s == seg for s, _ in calls) for seg, _ in calls}
    assert row["calls"][-2]["passage_words"] >= 500
    assert sum(row["calls"][-2]["paragraph_words"]) == row["calls"][-2]["passage_words"]


def test_segmented_fixture_parity():
    from app.assessment.reading import assembly, bank, scope, skill

    for band in ("B2", "C1", "C2", "A2"):
        ctx = skill.load_reading_skill("generate", "en", band, "2.0.0", skill_version="2.3.0")
        slots = assembly.slot_table(ctx, skill.select_allocations(ctx.blueprint))
        data = {**bank._config(ctx), "slots": slots, "_candidate_id": "fixture-parity"}
        one = bank.ReadingFixture().complete("generate", data)
        fixture = bank.ReadingFixture()

        def ask(schema, operation, packet):
            return schema.model_validate(fixture.complete(operation, packet))

        split = bank._author_module(ask, lambda _: True, None, data, get_settings(), "")
        assert split == scope.Generation230.model_validate(one)


def test_pair_quality_and_public_projection(pilot):
    from copy import deepcopy

    from app.assessment.reading import phases, prefetch

    client, db, attempt = pilot
    open_base(pilot)
    rows = phases.modules(db, db.execute("SELECT id FROM reading_phases").fetchone())
    left, right = rows
    assert prefetch.compatible_pair(left, right)
    for field in ("genre", "topic", "title", "paragraphs"):
        changed = deepcopy(right)
        changed["public_module"]["passages"][0][field] = left["public_module"]["passages"][0][field]
        assert not prefetch.compatible_pair(left, changed)
    changed = deepcopy(right)
    changed["public_module"]["scoring_units"][0]["prompt"] = left["public_module"]["scoring_units"][
        0
    ]["prompt"]
    assert not prefetch.compatible_pair(left, changed)
    view = phases.project(rows)
    assert all(g["passage_id"] in {p["id"] for p in view["passages"]} for g in view["groups"])
    assert len({u["id"] for u in view["scoring_units"]}) == 26


def wait_for_pair(client, attempt):
    response = client.post(f"/api/attempts/{attempt}/reading/v4/phases", json={"stage": 1})
    assert response.status_code == 202
    assert response.headers["Retry-After"] == "3"


def test_cold_worker_overlaps_bands_and_claims_each_once(pilot, database, monkeypatch):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier, Event, Lock

    import psycopg
    from psycopg.rows import dict_row

    from app.assessment.reading import bank, inventory, worker
    from app.assessment.reading.compatibility import distinct_metadata

    client, db, attempt = pilot
    wait_for_pair(client, attempt)
    stop, release, entered = Event(), Event(), Event()
    planned = {}
    lock = Lock()
    parallel = Barrier(2)

    def connect():
        return psycopg.connect(database, autocommit=True, row_factory=dict_row)

    def fake_generate(db, language, band, content, *, allocations, **kwargs):
        with lock:
            assert band not in planned
            planned[band] = (allocations[0].genre, allocations[0].topic)
        parallel.wait(timeout=10)
        entered.set()
        assert release.wait(10)
        return bank.GenerationResult("test", None, ("review_clarity",))

    monkeypatch.setattr(bank, "generate", fake_generate)
    settings = get_settings().model_copy(update={"reading_worker_poll_seconds": 0.25})

    def generate(band, snapshot, waiting_only):
        with connect() as connection:
            return inventory.generate_band(connection, "en", band, 3, snapshot, waiting_only)

    with ThreadPoolExecutor(max_workers=1) as pool:
        running = pool.submit(worker._foreground, settings, stop, connect, generate)
        try:
            assert entered.wait(10)
            assert set(planned) == {"B2", "C1"}
            assert distinct_metadata(*planned["B2"], *planned["C1"])
            result = inventory.generate_band(db, "en", "B2", 3, inventory._snapshot("en"), True)
            assert result == {"status": "busy"}
        finally:
            stop.set()
            release.set()
        running.result(timeout=10)


def test_prefetch_claim_does_not_block_foreground(pilot, database, monkeypatch, site):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event

    import psycopg
    from psycopg.rows import dict_row

    from app.assessment.reading import bank, inventory, prefetch

    client, db, _ = pilot
    path, body, data = open_base(pilot)
    assert (
        client.patch(
            path + "/1/draft",
            json=dict(
                delivery_id=body["delivery_id"],
                request_id=str(uuid4()),
                base_revision=0,
                changes=data,
            ),
        ).status_code
        == 200
    )
    db.execute("UPDATE reading_modules SET status='retired' WHERE blueprint_id='B2'")
    from conftest import signin

    _, mail = site
    signin(client, mail, email="reading-worker-second@example.org")
    attempt = start(client, make_profile(client))
    wait_for_pair(client, attempt)
    entered, release = Event(), Event()

    def fake_generate(db, language, band, content, **kwargs):
        if band == "C2":
            entered.set()
            assert release.wait(10)
        return bank.GenerationResult("test", None, ("review_clarity",))

    monkeypatch.setattr(bank, "generate", fake_generate)

    def run_prefetch():
        with psycopg.connect(database, autocommit=True, row_factory=dict_row) as connection:
            prefetch.run_one(connection)

    with ThreadPoolExecutor(max_workers=1) as pool:
        job = pool.submit(run_prefetch)
        try:
            assert entered.wait(10)
            snapshot = inventory._snapshot("en")
            assert inventory.generate_band(db, "en", "C2", 3, snapshot, False) == {"status": "busy"}
            assert inventory.generate_band(db, "en", "B2", 3, snapshot, True)["blueprint"] == "B2"
        finally:
            release.set()
        job.result(timeout=10)


def test_worker_generates_only_missing_counterpart(pilot):
    from app.assessment.reading import inventory, prefetch

    client, db, attempt = pilot
    stock(db, "C1")
    wait_for_pair(client, attempt)
    snapshot = inventory._snapshot("en")
    jobs = list(inventory.phased_pending(db, "en", ["B2", "C1"], 3, snapshot, True))
    assert [row["blueprint"] for row, _ in jobs] == ["B2"]
    assert jobs[0][1]["counterpart"]["blueprint_id"] == "C1"
    result = inventory.generate_band(db, "en", "B2", 3, snapshot, True)
    assert result["module_id"], result
    assert prefetch.pair(
        db, db.execute("SELECT * FROM assessment_attempts WHERE id=%s", (attempt,)).fetchone()
    )
    assert not list(inventory.phased_pending(db, "en", ["B2", "C1"], 3, snapshot, True))


def test_incompatible_candidate_rejected_before_review(pilot, monkeypatch):
    from app.assessment.reading import bank, compatibility

    _, db, _ = pilot
    counterpart = stock(db, "C1")
    monkeypatch.setattr(compatibility, "compatible_pair", lambda *_: False)
    result = bank.generate(db, "en", "B2", bank.ConfiguredContent(), counterpart=counterpart)
    assert result.reasons == ("incompatible_pair",)
    calls = db.execute(
        "SELECT provenance->'calls' AS calls FROM reading_modules WHERE blueprint_id='B2'"
    ).fetchone()["calls"]
    expected = (
        ["passage", "questions"] if get_settings().reading_segmented_generation else ["generate"]
    )
    assert [item["segment"] for item in calls] == expected


def test_worker_settings_and_allocation_exclusions():
    from pydantic import ValidationError

    from app.assessment.reading import supply_plan
    from app.assessment.reading.allocation import allocate
    from app.assessment.reading.compatibility import distinct_metadata

    bp = supply_plan.blueprint("en", "B2")
    first = allocate(bp, False)[0]
    for _ in range(5):
        plan = allocate(bp, True, exclude=[(first.genre, first.topic)])[0]
        assert distinct_metadata(plan.genre, plan.topic, first.genre, first.topic)
    for name in [
        "reading_generation_concurrency",
        "reading_worker_poll_seconds",
        "reading_custom_spacing_seconds",
        "reading_custom_retry_base_seconds",
    ]:
        with pytest.raises(ValidationError):
            type(get_settings())(**{name: -1})


def test_stock_is_opt_in_and_plans_compatible_pair(request, monkeypatch):
    from app.assessment.reading import inventory
    from app.assessment.reading.compatibility import distinct_metadata

    _, db = request.getfixturevalue("timed_site")
    monkeypatch.setenv("READING_TIMED_SKILL", "2.3.0")
    get_settings.cache_clear()
    snapshot = inventory._snapshot("en")
    bands = ["B2", "C1", "C2", "A2"]
    assert not list(inventory.phased_pending(db, "en", bands, 3, snapshot, True))
    jobs = {
        row["blueprint"]: constraints
        for row, constraints in inventory.phased_pending(db, "en", bands, 3, snapshot, False)
    }
    assert set(jobs) == set(bands)
    b2, c1 = (jobs[band]["allocations"][0] for band in ("B2", "C1"))
    assert distinct_metadata(b2.genre, b2.topic, c1.genre, c1.topic)
    assert inventory.pilot_metrics(db)["perfect_base_prefetch"]["perfect_bases"] == 0
