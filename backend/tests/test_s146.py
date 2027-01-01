import shutil
from concurrent.futures import ThreadPoolExecutor
from time import monotonic, sleep
from uuid import uuid4

import psycopg
import pytest
from conftest import signin
from psycopg.rows import dict_row

from app.assessment import audio, diagnostics, provider, repository, service
from app.assessment.contracts import BANDS, Listening, validate
from app.assessment.fixtures import simulate
from app.config import get_settings
from app.learning import roadmaps
from app.migrate import FILES, migrate

ANSWERS = {
    "en": "I would like to explain the new plan and give my reasons for making this change.",
}


@pytest.fixture
def learner(site, monkeypatch, tmp_path, writing_v3_fixture):
    c, mail = site
    command = get_settings().fixture_speech_command
    if not shutil.which(command):
        pytest.skip("Install eSpeak NG or set FIXTURE_SPEECH_COMMAND")
    monkeypatch.setenv("AI_PROVIDER", "fixture")
    monkeypatch.setenv("APP_ENVIRONMENT", "test")
    monkeypatch.setenv("AUDIO_DIRECTORY", str(tmp_path))
    get_settings.cache_clear()
    signin(c, mail)
    yield c
    get_settings.cache_clear()


def request_id():
    return {"request_id": str(uuid4())}


def profile(c, language, budget, purpose):
    assert language == "en"
    resp = c.post(
        "/api/profiles",
        json={
            "learning_language": language,
            "support_language": "en",
            "preferences": {
                "purpose": purpose,
                "interests": ["technology"] if budget == 12 else ["travel"],
                "daily_minutes": budget,
                "target_skills": ["listening"],
                "correction": "selective",
            },
        },
    )
    assert resp.status_code == 201, resp.text
    return "/api/profiles/" + resp.json()["id"]


def start(c, scope):
    key = request_id()
    resp = c.post(scope + "/diagnostics", json=key)
    assert resp.status_code == 200, resp.text
    group = resp.json()
    assert c.post(scope + "/diagnostics", json=key).json()["id"] == group["id"]
    assert c.post(scope + "/diagnostics", json=request_id()).status_code == 409
    assert group["result"]["overall"] is None
    return group


def process(c, path, op, ordinal):
    res = c.post(path + "/process", json={"operation": op, "ordinal": ordinal})
    assert res.status_code == 200, res.text
    return res.json()


def run_group(c, group, lang, *, monkeypatch, errors=False):
    from reading_test_support import complete_weighted_reading


    for sub in group["attempts"]:
        skill = sub["skill"]
        if skill == "reading":
            result = complete_weighted_reading(c, sub["id"], monkeypatch)
            assert result.status_code == 200, result.text
            continue
        if skill == "writing":
            path = "/api/writing-v3/" + sub["id"]
            deadline = monotonic() + 15
            while c.get(path).json()["state"] != "draft" and monotonic() < deadline:
                sleep(0.1)
            assert len(c.get(path).json()["tasks"]) == 3
            original = "The route " + "adds accessible transport. " * 34
            result = c.post(path + "/submit", json={
                "originals": [original] * 3, "revision": 0, **request_id(),
            })
            assert result.status_code == 200
            deadline = monotonic() + 15
            while c.get(path).json()["state"] != "complete" and monotonic() < deadline:
                sleep(0.1)
            assert c.get(path).json()["classification"]["level"] == "C2"
            live = c.get("/api/diagnostics/" + group["id"]).json()
            assert live["result"]["overall"] is None
            assert all(not result["evidence"] for result in live["result"]["skills"].values())
            continue
        path = "/api/attempts/" + sub["id"]
        for ordinal in range(1, 6):
            value = process(c, path, "generate", ordinal)
            assert value["state"] == "awaiting_answer", value["operations"]
            item = value["current"]
            item_path = path + "/items/" + item["id"]
            body = {"answer": str((ordinal - 1) % 4)}
            if skill == "listening":
                assert (
                    item["passage"] is None and "answer_index" not in item and "anchor" not in item
                )
                assert item["plays_remaining"] == 2
                assert c.post(item_path + "/response", json=body).status_code == 409
                grant = request_id()
                media = c.post(item_path + "/audio", json=grant)
                assert media.status_code == 200, media.text[:100]
                assert audio.validate_wav(media.content) >= 2000
                assert media.headers["cache-control"] == "no-store"
                assert c.post(item_path + "/audio", json=grant).status_code == 409
                if errors and ordinal == 1:
                    failed = c.post(item_path + "/audio-error", json=grant)
                    assert failed.json()["state"] == "generation_failed"
                    assert not failed.json()["history"]
                    recovered = process(c, path, "generate", ordinal)
                    assert recovered["current"]["id"] == item["id"]
                    assert recovered["current"]["plays_remaining"] == 2
                    assert c.post(item_path + "/audio", json=request_id()).status_code == 200
                assert c.post(item_path + "/audio", json=request_id()).status_code == 200
                assert c.post(item_path + "/audio", json=request_id()).status_code == 409
                assert c.get(path).json()["current"]["plays_remaining"] == 0
            saved = c.post(item_path + "/response", json=body)
            assert saved.status_code == 200, saved.text
            assert c.post(item_path + "/response", json=body).status_code == 200
            value = saved.json()
            if skill != "listening" or ordinal < 5:
                assert value["history"][-1]["verdict"] is None
                assert value["history"][-1]["feedback"] == {}
            if skill == "listening":
                assert value["history"][-1]["passage"] is None
                assert "anchor" not in value["history"][-1]["feedback"]
                assert c.post(item_path + "/audio", json=request_id()).status_code == 404
        assert value["result_level"] == "C2"
    report = c.get("/api/diagnostics/" + group["id"]).json()
    assert report["completed_at"]
    assert report["result"]["overall"] == "C2" and report["result"]["speaking"] == "unassessed"
    assert report["result"]["fixture"] and len(report["revisions"]) == 1
    for sub in report["attempts"]:
        if sub["skill"] == "writing":
            assert sub["writing_v3"] and sub["result_level"] == "C2"
            continue
        review = c.get("/api/attempts/" + sub["id"]).json()
        assert review["result_level"] == "C2"
        assert all(item["verdict"] == "meets" for item in review["history"])
    return report


@pytest.mark.parametrize(
    ("lang", "budget", "purpose"), [("en", 12, "career"), ("en", 24, "travel")]
)
def test_english_diagnostic_to_roadmap_to_practice(
    learner, site, lang, budget, purpose, monkeypatch, database, tmp_path
):
    c = learner
    scope = profile(c, lang, budget, purpose)
    c.patch("/api/me/settings", json={"interface_language": "fa"})
    group = start(c, scope)
    report = run_group(c, group, lang, monkeypatch=monkeypatch, errors=budget == 24)

    def assert_frozen_report():
        current = c.get("/api/diagnostics/" + group["id"]).json()
        # The feedback worker may update the reading view after placement is frozen.
        for snapshot in (current, report):
            reading = snapshot["result"]["skills"]["reading"]
            for field in ("report_status", "report", "report_error"):
                reading.pop(field, None)
        assert current == report

    collection = scope + "/roadmaps"
    assert c.get(collection).json()["versions"] == []
    with monkeypatch.context() as patch:

        def invalid(_):
            return {"support_language": "fa"}

        patch.setattr(roadmaps, "fixture_copy", invalid)
        assert c.post(collection, json={}).status_code == 503
        assert c.get(collection).json()["versions"] == []
    response = c.post(collection, json={})
    assert response.status_code == 200, response.text
    version = response.json()["versions"][0]
    plan = version["plan"]
    assert plan["priorities"][0] == "listening"
    assert plan["daily_minutes"] == sum(m["minutes"] for m in plan["milestones"]) == budget
    assert plan["purpose"] == purpose and plan["language"] == lang
    assert all(m["evidence_items"] for m in plan["milestones"])
    route = f"{collection}/{version['id']}/practice"
    activity = c.post(route, json={"skill": "listening"}).json()
    activity_path = "/api/practice/" + activity["id"]
    result = c.post(activity_path + "/process", json={})
    assert result.status_code == 200, result.text
    before = result.json()
    assert before["state"] == "awaiting_answer", before
    assert "passage" not in before["task"] and "answer_index" not in before["task"]
    heard = c.get(activity_path + "/audio")
    assert heard.status_code == 200 and audio.validate_wav(heard.content)
    if budget == 24:
        with psycopg.connect(database) as db:
            recording = db.execute(
                "SELECT recording_id FROM practice_attempts WHERE id=%s",
                (activity["id"],),
            ).fetchone()[0]
        (tmp_path / f"{recording}.wav").unlink()
        failure = c.post(activity_path + "/response", json={"answer": "0"})
        assert failure.status_code == 503
        failed = c.get(activity_path).json()
        assert failed["state"] == "generation_failed" and failed["answer"] is None
        assert c.post(activity_path + "/process", json={}).json()["state"] == "awaiting_answer"
    for _ in range(2):
        scored = c.post(activity_path + "/response", json={"answer": "0"}).json()
        assert scored["feedback"]["verdict"] == "meets" and scored["feedback"]["transcript"]
    assert c.post(route, json={"skill": "listening"}).json()["id"] == activity["id"]
    assert c.get(collection).json()["versions"][0]["completed"] == 1
    assert_frozen_report()

    if True:
        fresh = start(c, scope)
        run_group(c, fresh, lang, monkeypatch=monkeypatch)
        newer = c.post(collection, json={}).json()["versions"]
        assert newer[0]["version"] == 2 and newer[0]["accepted_at"] is None
        assert newer[1]["id"] == version["id"] and newer[1]["completed"] == 1
        accepted = c.post(f"{collection}/{newer[0]['id']}/accept", json={}).json()["versions"]
        assert accepted[0]["accepted_at"] and accepted[1]["retired_at"]
        writing_route = f"{collection}/{newer[0]['id']}/practice"
        writing = c.post(writing_route, json={"skill": "writing"}).json()
        writing_path = "/api/practice/" + writing["id"]
        assert c.post(writing_path + "/process", json={}).json()["state"] == "awaiting_answer"
        body = {"answer": ANSWERS[lang]}
        assert c.post(writing_path + "/response", json=body).json()["state"] == "evaluating"
        with monkeypatch.context() as patch:

            def timeout(*_):
                raise provider.ProviderError("timeout")

            patch.setattr(provider, "request", timeout)
            failed = c.post(writing_path + "/process", json={}).json()
            assert failed["state"] == "evaluation_failed" and failed["answer"] == body["answer"]
        retry = c.post(writing_path + "/process", json={}).json()
        assert retry["state"] == "complete" and len(retry["feedback"]["findings"]) == 7
        assert c.post(writing_path + "/response", json=body).json()["answer"] == body["answer"]
        assert_frozen_report()
    c.post("/api/auth/logout")
    assert c.get(activity_path).status_code == 401
    signin(c, site[1], "observer@example.org")
    assert c.get(activity_path).status_code == 404
    assert c.post(activity_path + "/response", json={"answer": "0"}).status_code == 404
    assert c.get(activity_path + "/audio").status_code == 404
    assert c.get(collection).status_code == 404


def test_audio_missing_provider_error_concurrent_replays_and_archive(
    learner, site, tmp_path, monkeypatch
):
    c = learner
    scope = profile(c, "en", 5, "everyday")
    group = start(c, scope)
    listening = group["attempts"][2]
    path = "/api/attempts/" + listening["id"]
    with monkeypatch.context() as patch:

        def unavailable(*_):
            raise provider.ProviderError("audio_timeout")

        patch.setattr(audio, "synthesize", unavailable)
        value = process(c, path, "generate", 1)
        assert value["state"] == "generation_failed" and not value["history"]
    value = process(c, path, "generate", 1)
    item = path + "/items/" + value["current"]["id"]
    [recording] = list(tmp_path.glob("*.wav"))
    recording.unlink()
    assert c.post(item + "/audio", json=request_id()).status_code == 503
    assert c.get(path).json()["state"] == "generation_failed"
    assert process(c, path, "generate", 1)["state"] == "awaiting_answer"
    with ThreadPoolExecutor(max_workers=4) as threads:
        codes = sorted(
            threads.map(lambda _: c.post(item + "/audio", json=request_id()).status_code, range(4))
        )
    assert codes == [200, 200, 409, 409]
    archive = "/api/diagnostics/" + group["id"] + "/archive"
    assert c.post(archive, json={}).json()["abandoned_at"]
    assert c.post(item + "/response", json={"answer": "0"}).status_code == 409
    assert start(c, scope)["id"] != group["id"]
    c.post("/api/auth/logout")
    signin(c, site[1], "other@example.org")
    assert c.post(item + "/audio", json=request_id()).status_code == 404
    assert c.get("/api/diagnostics/" + group["id"]).status_code == 404


def test_archive_closes_pending_operations_and_serializes_with_group_writes(learner, database):
    profile_id = profile(learner, "en", 15, "travel")
    group = start(learner, profile_id)
    attempt = group["attempts"][2]["id"]
    owner = learner.get("/api/auth/me").json()["id"]
    with (
        psycopg.connect(database, autocommit=True, row_factory=dict_row) as writer,
        psycopg.connect(database, autocommit=True, row_factory=dict_row) as archiver,
    ):
        assert service.claim(writer, owner, attempt, "generate", 1)
        with writer.transaction():
            repository.owned(writer, owner, attempt, lock=True, writable=True)
            with pytest.raises(psycopg.errors.LockNotAvailable), archiver.transaction():
                archiver.execute("SET LOCAL lock_timeout='100ms'")
                diagnostics.abandon(archiver, owner, group["id"])
        assert diagnostics.abandon(archiver, owner, group["id"])["abandoned_at"]
    state = learner.get(f"/api/attempts/{attempt}").json()
    assert state["operations"][0]["status"] == "failed"
    assert state["operations"][0]["error_code"] == "archived"
    assert (
        learner.post(
            f"/api/attempts/{attempt}/process", json={"operation": "generate", "ordinal": 1}
        ).status_code
        == 409
    )


@pytest.mark.parametrize("band", BANDS)
def test_listening_contract_all_bands(band):
    language = "en"
    ctx = dict(
        skill="listening",
        band=band,
        language=language,
        support_language=language,
        rubric_version="cefr-1",
        ordinal=1,
        previous=[],
    )
    task = simulate("generate", ctx)
    validate(Listening.model_validate(task), ctx)
    with pytest.raises(ValueError):
        Listening.model_validate({**task, "anchor": "invented"})


@pytest.mark.parametrize(
    ("levels", "conflict", "expected"),
    [((band, band, band), False, band) for band in BANDS]
    + [
        (("B2", "B1", "A2"), False, "A2"),
        (("C1", None, "A2"), False, None),
        (("B2", "B1", "A2"), True, None),
    ],
)
def test_placement_policy(monkeypatch, levels, conflict, expected):
    def evidence(db, attempt):
        records = [
            {
                "id": uuid4(),
                "band": levels[attempt] or "A1",
                "verdict": "meets",
                "feedback": {"criterion": "detail"},
            }
            for _ in range(2)
        ]
        if conflict and attempt == 2:
            records.append({**records[0], "verdict": "below"})
        return records

    class Database:
        def execute(self, *_):
            return self

        def fetchone(self):
            return None

    monkeypatch.setattr(diagnostics, "evidence", evidence)
    attempts = [
        {
            "id": i,
            "skill": skill,
            "state": "complete",
            "language": "en",
            "result_level": levels[i],
            "rubric_version": "cefr-1",
        }
        for i, skill in enumerate(diagnostics.SKILLS)
    ]
    assert diagnostics.placement(Database(), attempts).overall == expected


def test_upgrade_from_005_preserves_existing_diagnostic_evidence(database, tmp_path):
    prefix = tmp_path / "old"
    prefix.mkdir()
    for path in sorted(FILES.glob("*.sql"))[:5]:
        shutil.copyfile(path, prefix / path.name)
    migrate(database, prefix)
    account, profile_id, attempt, item, evaluation = [uuid4() for _ in range(5)]
    with psycopg.connect(database, row_factory=dict_row) as db:
        db.execute(
            "INSERT INTO accounts(id,email,password_hash,role) VALUES (%s,%s,%s,'learner')",
            (account, "archive@example.org", "synthetic-hash"),
        )
        db.execute(
            """INSERT INTO language_profiles(id,owner_id,learning_language,support_language)
               VALUES (%s,%s,'en','en')""",
            (profile_id, account),
        )
        db.execute(
            """INSERT INTO assessment_attempts(id,profile_id,request_id,skill,language,
               support_language,rubric_version,state) VALUES (%s,%s,%s,'writing','en','en',
               'cefr-1','generating')""",
            (attempt, profile_id, uuid4()),
        )
        db.execute(
            """INSERT INTO assessment_items(id,attempt_id,ordinal,band,prompt)
               VALUES (%s,%s,1,'B1','Test')""",
            (item, attempt),
        )
        db.execute("INSERT INTO assessment_responses(item_id,answer) VALUES (%s,'test')", (item,))
        db.execute(
            """INSERT INTO assessment_evaluations(id,attempt_id,item_id,verdict,feedback)
               VALUES (%s,%s,%s,'insufficient','{}')""",
            (evaluation, attempt, item),
        )
    migrate(database)
    migrate(database)
    with psycopg.connect(database, row_factory=dict_row) as db:
        assert (
            db.execute(
                "SELECT answer FROM assessment_responses WHERE item_id=%s",
                (item,),
            ).fetchone()["answer"]
            == "test"
        )
        assert db.execute(
            "SELECT profile_id,diagnostic_id FROM assessment_attempts WHERE id=%s",
            (attempt,),
        ).fetchone() == {"profile_id": profile_id, "diagnostic_id": None}
        assert [
            row["name"] for row in db.execute("SELECT name FROM schema_migrations ORDER BY name")
        ] == [f.name for f in sorted(FILES.glob("*.sql"))]


def test_listening_independent_review_hides_key(monkeypatch):
    context = dict(
        skill="listening",
        band="A2",
        language="en",
        support_language="en",
        rubric_version="cefr-listening-2",
        ordinal=1,
        previous=[],
        descriptor="Follow short predictable announcements",
    )
    task = simulate("generate", context)
    answers = iter([task["answer_index"], 3])

    def completion(schema, op, ctx, model, *_):
        if op == "generate":
            return task, model, {"total_tokens": 40}
        assert op == "review_listening_task" and schema.__name__ == "ListeningReview"
        assert "answer_index" not in ctx and "anchor" not in ctx
        return {"valid": True, "answer_index": next(answers), "anchor": task["anchor"]}, model, {}

    monkeypatch.setattr(provider, "identity", lambda: ("openai", "fake-test-model"))
    monkeypatch.setattr(provider, "completion", completion)
    _, _, usage = provider.request("generate", context)
    assert usage["listening_review"]["prompt_version"] == provider.LISTENING_REVIEW_VERSION
    with pytest.raises(provider.ProviderError, match="listening_review_failed"):
        provider.request("generate", context)
