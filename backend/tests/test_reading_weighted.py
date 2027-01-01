from collections import Counter
from pathlib import Path
from time import sleep
from uuid import uuid4

import pytest
from psycopg.types.json import Jsonb
from reading_test_support import answers, make_profile, start

from app.assessment.contracts import BANDS
from app.assessment.reading import inventory, policy_v6
from app.assessment.reading.assembly import slot_table
from app.assessment.reading.compatibility import compatible_pair
from app.assessment.reading.fixtures import assemble_fixture, fixture_allocations, timed_draft
from app.assessment.reading.profiles import MODERN
from app.assessment.reading.skill import load_reading_skill
from app.assessment.reading.text import ReadingError
from app.assessment.reading.validation import validate_public


def placement(correct, totals):
    counts = policy_v6.difficulty_counts()
    for band, n, total in zip(BANDS, correct, totals, strict=True):
        counts[band].correct = n
        counts[band].total = total
    return policy_v6.placement(counts)


@pytest.mark.parametrize("totals", [(0, 5, 4, 4, 3, 4), (0, 3, 3, 5, 4, 5)])
def test_weighted_cutoffs_follow_delivered_band_counts(totals):
    maximum = sum(n * i for i, n in enumerate(totals, 1))
    for index, band in enumerate(BANDS[1:], 1):
        cut = sum(totals[i] * (i + 1) for i in range(index)) + 2 * (index + 1)
        scores = [total if i < index else 2 if i == index else 0
                  for i, total in enumerate(totals)]
        assert placement(scores, totals) == (band, cut, maximum)
        scores[index] -= 1
        assert placement(scores, totals)[0] == BANDS[index - 1]
    assert placement([0] * len(BANDS), totals) == ("A1", 0, maximum)
    assert placement([0, 1, 0, 0, 0, 0], totals) == ("A1", 2, maximum)
    assert placement(totals, totals) == ("C2", maximum, maximum)


@pytest.mark.parametrize("blueprint", policy_v6.BLUEPRINTS)
def test_weighted_blueprints_accept_inclusive_difficulty_ranges(blueprint):
    ctx = load_reading_skill(
        "generate", "en", blueprint, "2.6.0", skill_version=MODERN.skill_version,
    )
    spec = ctx.blueprint.specs[0]
    for allocation in fixture_allocations(ctx.blueprint, randomize=True):
        assert spec.accepts_difficulties(allocation.difficulties)
    assert spec.accepts_difficulties(["A2"] * 3 + ["B1"] + ["B2"] * 2 + ["C1", "C2"] * 2)
    assert not spec.accepts_difficulties(["A1", "A2", "B1", "B2", "C1", "C2"] * 2)


@pytest.mark.parametrize("blueprint", policy_v6.BLUEPRINTS)
def test_passage_enforces_question_count_and_pinned_difficulty(blueprint):
    ctx = load_reading_skill(
        "generate", "en", blueprint, "2.6.0", skill_version=MODERN.skill_version,
    )
    allocations = fixture_allocations(ctx.blueprint)
    slots = slot_table(ctx, allocations)
    uid = str(uuid4())
    draft = timed_draft(dict(slots=slots, skill_version=MODERN.skill_version, _candidate_id=uid))
    public = assemble_fixture(draft, ctx, slots, uid).candidate.public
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
    ctx = load_reading_skill("generate", "en", "B2", "2.6.0", skill_version=MODERN.skill_version)
    allocations = fixture_allocations(ctx.blueprint)
    slots = slot_table(ctx, allocations)
    uid = str(uuid4())
    draft = timed_draft(dict(slots=slots, skill_version=MODERN.skill_version, _candidate_id=uid))
    public = assemble_fixture(draft, ctx, slots, uid).candidate.public
    first = public.scoring_units[0]
    second = next(u for u in public.scoring_units[1:] if u.passage_id == first.passage_id)
    second.prompt = first.prompt.upper() + "?!"
    with pytest.raises(ReadingError, match="duplicate_prompt") as caught:
        validate_public(public, ctx, allocations)
    assert caught.value.entity == second.id


@pytest.mark.parametrize("mode", ("perfect", "timeout", "combined", "flexible", "mixed"))
def test_single_stage_reports_and_preserves_saved_draft(request, monkeypatch, mode):
    from app.assessment import diagnostics, service
    from app.assessment.diagnostics import finalize
    from app.assessment.reading import configuration, fixtures

    def legacy_snapshot(rubric, language):
        if rubric == configuration.RUBRIC:
            return inventory._snapshot(language)
        return None

    monkeypatch.setattr(diagnostics, "snapshot_for_start", legacy_snapshot)
    monkeypatch.setattr(service, "snapshot_for_start", legacy_snapshot)

    if mode == "flexible":
        def flexible_plan(blueprint, **kwargs):
            plan, = fixture_allocations(blueprint, **kwargs)
            if blueprint.id == "B2":
                plan.difficulties[0] = "B1"
            return [plan]

        monkeypatch.setattr(fixtures, "fixture_allocations", flexible_plan)

    sizes = [8, 9] if mode == "mixed" else [10, 10]
    total = sum(sizes)
    if mode == "mixed":
        discover = fixtures.ReadingFixture._discover

        def compact_discovery(self, data):
            payload = discover(self, data)
            omitted = {"o-02", "o-11"}
            if self.plan["band"] == "B2":
                omitted.add("o-03")
            return {**payload, "opportunities": [
                row for row in payload["opportunities"] if row["id"] not in omitted
            ]}

        monkeypatch.setattr(fixtures.ReadingFixture, "_discover", compact_discovery)

    client, db = request.getfixturevalue("configured_reading_site")
    profile = make_profile(client)
    if mode == "combined":
        request.getfixturevalue("writing_v3_fixture")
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
    assert compatible_pair(*modules)
    if mode == "mixed":
        old_count = db.execute(
            """SELECT reading_module_compatible(
                    m, %s::jsonb #- '{blueprints,B2,definition,min_scoring_unit_count}'
               ) AS compatible
               FROM reading_modules m WHERE id=%s""",
            (snapshot, modules[0]["id"]),
        ).fetchone()
        assert not old_count["compatible"]
        missing_key = db.execute(
            """SELECT reading_module_compatible(
                    jsonb_populate_record(m, jsonb_build_object('frozen_keys', m.frozen_keys - 0)),
                    %s
               ) AS compatible
               FROM reading_modules m WHERE id=%s""",
            (snapshot, modules[0]["id"]),
        ).fetchone()
        assert not missing_key["compatible"]
    if mode == "timeout":
        guard = db.execute(
            "SELECT pg_get_functiondef('reading_phase_guard'::regproc) AS ddl"
        ).fetchone()["ddl"]
        db.execute(guard.replace("ELSE 1800 END", "ELSE 2 END"))
    ready = client.post(phases, json={"stage": 1}).json()["reading"]
    assert ready["version"] == 5 and ready["max_stages"] == 1
    assert (ready["passage_count"], ready["question_count"], ready["module"]) == (2, total, None)
    assert ready["max_units"] == total
    assert ready["duration_seconds"] == (2 if mode == "timeout" else 1800)
    body = dict(delivery_id=ready["delivery_id"], confirmed=True)
    view = client.post(delivery + "/start", json=body).json()["reading"]
    public = view["module"]["scoring_units"]
    assert sorted(Counter(u["passage_id"] for u in public).values()) == sizes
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
    assert view["state"] == "complete" and view["completed_units"] == view["max_units"] == total
    assert client.post(phases, json={"stage": 2}).status_code == 409
    decision = client.post(attempt_path + "/reading/v4/decision", json={"decision": "start"})
    assert decision.status_code == 404
    assert db.execute("SELECT count(*) AS n FROM reading_phases").fetchone()["n"] == 1
    assert db.execute("SELECT count(*) AS n FROM reading_reports").fetchone()["n"] == 1
    result = view["result"]
    if mode == "combined":
        assert result is None
        with db.transaction():
            for other in (a for a in group["attempts"] if a["skill"] != "reading"):
                if other["skill"] == "writing":
                    db.execute(
                        """UPDATE writing_v3_attempts SET state='complete',
                           classification='{"status":"CONFIRMED","level":"B2"}' WHERE id=%s""",
                        (other["id"],),
                    )
                    continue
                identity = (other["id"],)
                db.execute(
                    "UPDATE assessment_attempts SET state='awaiting_answer' WHERE id=%s", identity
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
    expected_max = {"flexible": 78, "mixed": 68}.get(mode, 77)
    assert evidence["max_points"] == expected_max
    if mode == "flexible":
        assert evidence["difficulty"]["A2"]["total"] == 4
        assert evidence["difficulty"]["B1"]["total"] == 5
    assert evidence["difficulty"]["A1"] == {"correct": 0, "total": 0, "weight": 1}
    if mode == "timeout":
        assert result["status"] == "inconclusive"
        assert result["reasons"] == ["insufficient_assessment_evidence"]
        assert all(not module["competencies_assessed"] and
                   len(module["competencies_unassessed"]) == 9 for module in result["modules"])
        assert (result["level"], evidence["reason"], evidence["valid"], evidence["points"]) == (
            "A1", "timeout", 0, 0,
        )
    else:
        assert (result["level"], evidence["reason"], evidence["correct"], evidence["points"]) == (
            "C2", "manual", total, expected_max,
        )
    if mode == "combined":
        older = []
        for module in result["modules"]:
            row = {key: value for key, value in module.items()
                   if key not in {"competencies_assessed", "competencies_unassessed"}}
            older.append(row | {"competency_groups_supported": [["R04"]],
                                "competency_groups_not_supported": []})
        with db.transaction():
            db.execute("ALTER TABLE reading_phases DISABLE TRIGGER reading_phase")
            db.execute("ALTER TABLE assessment_attempts DISABLE TRIGGER attempt_transition")
            db.execute(
                "ALTER TABLE assessment_attempts DISABLE TRIGGER reading_configuration_guard",
            )
            db.execute("ALTER TABLE diagnostic_reports DISABLE TRIGGER immutable_diagnostic_report")
            db.execute(
                "UPDATE reading_phases SET evidence=jsonb_set(evidence,'{modules}',%s) "
                "WHERE attempt_id=%s", (Jsonb(older), attempt),
            )
            db.execute(
                "UPDATE assessment_attempts SET "
                "reading_config=jsonb_set(reading_config,'{snapshot_version}','5'::jsonb), "
                "reading_result=jsonb_set(reading_result,'{modules}',%s) WHERE id=%s",
                (Jsonb(older), attempt),
            )
            db.execute(
                "UPDATE diagnostic_reports "
                "SET report=jsonb_set(report,'{skills,reading,reading,modules}',%s) "
                "WHERE diagnostic_id=%s", (Jsonb(older), group["id"]),
            )
            migration = Path(__file__).parents[1] / "migrations/023_reading_flexible_coverage.sql"
            db.execute(migration.read_text())
        updated = client.get(f"/api/diagnostics/{group['id']}").json()
        assert updated["result"]["skills"]["reading"]["reading"] == result
        assert client.get(attempt_path).json()["reading"]["result"] == result


def test_stale_individual_attempt_can_be_archived_to_start_with_current_blueprints(
    configured_reading_site,
):
    client, db = configured_reading_site
    profile = make_profile(client)
    attempt = start(client, profile)
    with db.transaction():
        db.execute("ALTER TABLE assessment_attempts DISABLE TRIGGER reading_configuration_guard")
        db.execute("""
            UPDATE assessment_attempts SET reading_config=jsonb_set(
                reading_config,'{snapshot_version}','5'::jsonb
            ) WHERE id=%s
        """, (attempt,))
        db.execute("ALTER TABLE assessment_attempts ENABLE TRIGGER reading_configuration_guard")
    path = f"/api/attempts/{attempt}"
    assert client.get(path).status_code == 409
    archived = client.post(path + "/reading/archive", json={})
    assert archived.status_code == 200 and archived.json()["reading"]["state"] == "archived"
    assert start(client, profile) != attempt

@pytest.mark.parametrize("bypass", [False, True])
def test_new_attempt_runs_to_completion_with_only_c1_stock(
    configured_reading_site, monkeypatch, bypass,
):
    from app.config import get_settings

    monkeypatch.setenv("READING_INDEPENDENT_REVIEW_ENABLED", str(not bypass))
    get_settings.cache_clear()
    client, db = configured_reading_site
    attempt = start(client, make_profile(client))
    attempt_path = f"/api/attempts/{attempt}"
    phases = f"{attempt_path}/reading/v4/phases"
    delivery = f"{phases}/1"
    before = client.get(attempt_path).json()["reading"]
    assert (before["passage_count"], before["max_units"]) == (1, 10)
    assert client.post(phases, json={"stage": 1}).status_code == 202

    snapshot = inventory._snapshot("en")
    assert inventory.generate_band(db, "en", "B2", 3, snapshot, True) is None
    generated = inventory.generate_band(db, "en", "C1", 3, snapshot, True)
    assert generated["module_id"], generated
    module = db.execute(
        "SELECT * FROM reading_modules WHERE id=%s", (generated["module_id"],)
    ).fetchone()
    assert (module["provenance"]["stages"].get("blind_review") == "bypassed") is bypass
    calls = module["provenance"]["calls"]
    assert any(call["segment"] == "review" for call in calls) is not bypass

    ready = client.post(phases, json={"stage": 1}).json()["reading"]
    assert (ready["passage_count"], ready["duration_seconds"]) == (1, 900)
    body = dict(delivery_id=ready["delivery_id"], confirmed=True)
    view = client.post(delivery + "/start", json=body).json()["reading"]
    assert len(view["module"]["passages"]) == 1
    assert all("answer" not in unit for unit in view["module"]["scoring_units"])
    draft = dict(delivery_id=ready["delivery_id"], request_id=str(uuid4()),
                 base_revision=0, changes=answers(module))
    assert client.patch(delivery + "/draft", json=draft).json()["revision"] == 1
    completed = client.post(delivery + "/submit", json={**body, "expected_revision": 1})
    assert completed.status_code == 200, completed.text
    result = completed.json()["reading"]["result"]
    assert [module["band"] for module in result["modules"]] == ["C1"]
    assert result["level"] == "C2"
    assert result["weighted"]["points"] == result["weighted"]["max_points"]
