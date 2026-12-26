from collections import Counter
from time import sleep
from uuid import uuid4

import pytest
from test_reading_phases import answers
from test_reading_v2 import make_profile, start

from app.assessment.contracts import BANDS
from app.assessment.reading import inventory, policy_v6
from app.assessment.reading.assembly import assemble, slot_table
from app.assessment.reading.fixtures import timed_draft
from app.assessment.reading.profiles import MODERN
from app.assessment.reading.skill import load_reading_skill, select_allocations
from app.assessment.reading.text import ReadingError
from app.assessment.reading.validation import validate_public


def placement(correct):
    counts = policy_v6.difficulty_counts()
    for band, n in zip(BANDS, correct, strict=True):
        counts[band].correct = n
    return policy_v6.placement(counts)


@pytest.mark.parametrize("band", BANDS[1:])
def test_weighted_cutoffs(band):
    index = BANDS.index(band)
    counts = policy_v6.difficulty_counts()
    scores = [counts[b].total if i < index else 2 if i == index else 0
              for i, b in enumerate(BANDS)]
    assert placement(scores) == (band, policy_v6.CUTS[band], 70)
    scores[0] -= 1
    assert placement(scores)[0] == BANDS[index - 1]


def test_weighted_floor_and_difficulty_evidence():
    assert placement([0, 0, 0, 0, 0, 0]) == ("A1", 0, 70)
    assert placement([4, 1, 0, 0, 0, 0]) == ("A1", 6, 70)
    assert placement([2, 3, 0, 0, 0, 0]) == ("A2", 8, 70)
    assert placement([4, 3, 3, 1, 1, 1]) == ("B1", 34, 70)
    assert placement([4, 3, 3, 3, 3, 4]) == ("C2", 70, 70)


@pytest.mark.parametrize("blueprint", policy_v6.BLUEPRINTS)
def test_weighted_allocations_keep_difficulty_quota_when_randomized(blueprint):
    ctx = load_reading_skill(
        "generate", "en", blueprint, "2.0.0", skill_version=MODERN.skill_version,
    )
    for _ in range(100):
        allocations = select_allocations(ctx.blueprint, randomize=True)
        for allocation in allocations:
            assert (
                Counter(
                    ctx.blueprint.specs[0].difficulty_bands[c] for c in allocation.competencies
                )
                == policy_v6.QUOTAS[blueprint]
            )


@pytest.mark.parametrize("blueprint", policy_v6.BLUEPRINTS)
def test_passage_requires_ten_questions_with_pinned_difficulty(blueprint):
    ctx = load_reading_skill(
        "generate", "en", blueprint, "2.0.0", skill_version=MODERN.skill_version,
    )
    allocations = select_allocations(ctx.blueprint)
    slots = slot_table(ctx, allocations)
    uid = str(uuid4())
    draft = timed_draft(dict(slots=slots, skill_version=MODERN.skill_version, _candidate_id=uid))
    public = assemble(draft, ctx, slots, uid).candidate.public
    validate_public(public, ctx, allocations)
    unit = public.scoring_units[0]
    public.scoring_units.append(unit.model_copy(update={"id": "extra"}))
    with pytest.raises(ReadingError, match="scoring_unit_count"):
        validate_public(public, ctx, allocations)
    public.scoring_units.pop()
    unit.difficulty = None
    with pytest.raises(ReadingError, match="difficulty_mix"):
        validate_public(public, ctx, allocations)


def test_duplicate_prompt_identifies_the_repeated_unit():
    ctx = load_reading_skill("generate", "en", "B2", "2.0.0", skill_version=MODERN.skill_version)
    allocations = select_allocations(ctx.blueprint)
    slots = slot_table(ctx, allocations)
    uid = str(uuid4())
    draft = timed_draft(dict(slots=slots, skill_version=MODERN.skill_version, _candidate_id=uid))
    public = assemble(draft, ctx, slots, uid).candidate.public
    first = public.scoring_units[0]
    second = next(u for u in public.scoring_units[1:] if u.passage_id == first.passage_id)
    second.prompt = first.prompt.upper() + "?!"
    with pytest.raises(ReadingError, match="duplicate_prompt") as caught:
        validate_public(public, ctx, allocations)
    assert caught.value.entity == second.id


@pytest.mark.parametrize("mode", ("perfect", "timeout", "combined"))
def test_single_stage_reports_and_preserves_saved_draft(request, monkeypatch, mode):
    from app.assessment.diagnostics import finalize

    client, db = request.getfixturevalue("configured_reading_site")
    profile = make_profile(client)
    if mode == "combined":
        group = client.post(
            f"/api/profiles/{profile}/diagnostics", json={"request_id": str(uuid4())}
        ).json()
        attempt = next(a["id"] for a in group["attempts"] if a["skill"] == "reading")
    else:
        attempt = start(client, profile)
    attempt_path = f"/api/attempts/{attempt}"
    phases = f"{attempt_path}/reading/v4/phases"
    delivery = f"{phases}/1"
    assert client.post(phases, json={"stage": 2}).status_code == 409
    assert client.post(phases, json={"stage": 1}).status_code == 202
    snapshot = inventory._snapshot("en")
    modules = []
    for blueprint in policy_v6.BLUEPRINTS:
        generated = inventory.generate_band(db, "en", blueprint, 3, snapshot, True)
        assert generated["module_id"], generated
        modules.append(
            db.execute("SELECT * FROM reading_modules WHERE id=%s", (generated["module_id"],))
            .fetchone()
        )
    if mode == "timeout":
        guard = db.execute(
            "SELECT pg_get_functiondef('reading_phase_guard'::regproc) AS ddl"
        ).fetchone()["ddl"]
        db.execute(guard.replace("THEN 1800", "THEN 2"))
    ready = client.post(phases, json={"stage": 1}).json()["reading"]
    assert ready["version"] == 5 and ready["max_stages"] == 1
    assert (ready["passage_count"], ready["question_count"], ready["module"]) == (2, 20, None)
    body = dict(delivery_id=ready["delivery_id"], confirmed=True)
    view = client.post(delivery + "/start", json=body).json()["reading"]
    public = view["module"]["scoring_units"]
    assert sorted(Counter(u["passage_id"] for u in public).values()) == [10, 10]
    assert all(not {"difficulty", "target_band", "answer"} & u.keys() for u in public)
    if mode == "timeout":
        sleep(2.1)
        completed = client.post(delivery + "/expire", json={"delivery_id": body["delivery_id"]})
    else:
        draft = dict(
            delivery_id=body["delivery_id"], request_id=str(uuid4()), base_revision=0,
            changes=answers(*modules),
        )
        for _ in range(2):
            assert client.patch(delivery + "/draft", json=draft).json()["revision"] == 1
        resumed = client.get(attempt_path).json()["reading"]
        assert resumed["responses"] == draft["changes"]
        completed = client.post(delivery + "/submit", json={**body, "expected_revision": 1})
    assert completed.status_code == 200, completed.text
    view = completed.json()["reading"]
    assert view["state"] == "complete" and view["completed_units"] == 20
    assert client.post(phases, json={"stage": 2}).status_code == 409
    decision = client.post(attempt_path + "/reading/v4/decision", json={"decision": "start"})
    assert decision.status_code == 409
    assert db.execute("SELECT count(*) AS n FROM reading_phases").fetchone()["n"] == 1
    assert not db.execute("SELECT FROM reading_prefetch").fetchone()
    assert db.execute("SELECT count(*) AS n FROM reading_reports").fetchone()["n"] == 1
    result = view["result"]
    if mode == "combined":
        assert result is None
        with db.transaction():
            for other in (a for a in group["attempts"] if a["skill"] != "reading"):
                identity = (other["id"],)
                db.execute(
                    "UPDATE assessment_attempts SET state='awaiting_answer' WHERE id=%s", identity
                )
                if other["skill"] == "writing":
                    db.execute(
                        "UPDATE assessment_attempts SET state='evaluating' WHERE id=%s", identity
                    )
                db.execute(
                    """INSERT INTO assessment_items(id,attempt_id,ordinal,band,prompt)
                       SELECT gen_random_uuid(),%s,n,'B2','Fixture prompt'
                       FROM generate_series(1,5) n""",
                    identity,
                )
                db.execute(
                    """INSERT INTO assessment_responses(item_id,answer)
                       SELECT id,'fixture' FROM assessment_items WHERE attempt_id=%s""",
                    identity,
                )
                final = db.execute(
                    """INSERT INTO assessment_evaluations(id,attempt_id,item_id,verdict,feedback)
                       SELECT gen_random_uuid(),attempt_id,id,'meets','{}' FROM assessment_items
                       WHERE attempt_id=%s RETURNING id""",
                    identity,
                ).fetchone()
                db.execute(
                    """UPDATE assessment_attempts SET state='complete',result_level='B2',
                       final_evidence_id=%s WHERE id=%s""",
                    (final["id"], other["id"]),
                )
            finalize(db, group["id"])
        completed_group = client.get(f"/api/diagnostics/{group['id']}").json()
        result = completed_group["result"]["skills"]["reading"]["reading"]
        assert client.get(attempt_path).json()["reading"]["result"] == result
    assert result["result_version"] == 3
    assert result["assessment_versions"]["skill_version"] == MODERN.skill_version
    evidence = result["weighted"]
    assert evidence["max_points"] == 70
    if mode == "timeout":
        assert (result["level"], evidence["reason"], evidence["valid"], evidence["points"]) == (
            "A1", "timeout", 0, 0,
        )
    else:
        assert (result["level"], evidence["reason"], evidence["correct"], evidence["points"]) == (
            "C2", "manual", 20, 70,
        )


def test_pinned_two_phase_attempt_keeps_historical_stock(request, monkeypatch):
    from psycopg.types.json import Jsonb
    from reading_fixtures import historical_config, seed_historical

    from app.assessment.reading import configuration

    client, db = request.getfixturevalue("configured_reading_site")
    legacy = historical_config("en", skill_version="2.3.0")
    with monkeypatch.context() as patch:
        patch.setattr(configuration, "current_config", lambda _: legacy)
        attempt = start(client, make_profile(client))
    path = f"/api/attempts/{attempt}/reading/v4/phases"
    assert client.post(path, json={"stage": 1}).status_code == 202

    with pytest.raises(ReadingError, match="Unsupported reading generation skill"):
        inventory.generate_band(db, "en", "B2", 3, Jsonb(legacy.model_dump(mode="json")), True)
    for band in policy_v6.BLUEPRINTS:
        seed_historical(db, "en", band, skill_version="2.3.0", fixture=False)
    rows = list(inventory.inventory(db, "en", policy_v6.BLUEPRINTS))
    assert [(row["accepted"], row["compatible"]) for row in rows] == [(1, 0), (1, 0)]
    ready = client.post(path, json={"stage": 1}).json()["reading"]
    assert (ready["version"], ready["question_count"]) == (4, 26)
