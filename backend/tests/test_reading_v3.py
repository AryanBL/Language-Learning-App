import time
from concurrent.futures import ThreadPoolExecutor
from uuid import uuid4

import psycopg
import pytest
from conftest import signin
from psycopg.rows import dict_row
from test_reading_v2 import assign, make_profile, start

from app.assessment.reading import bank, configuration, policy_v3, sessions
from app.assessment.reading.allocation import allocate, validate_revision
from app.assessment.reading.assembly import (
    PassageRefs,
    QuestionRefs,
    _citation_parts,
    _evidence,
    _reference_expression,
    _review_reference,
)
from app.assessment.reading.defects import DraftFailure
from app.assessment.reading.draft_contracts import DraftReference, Excerpt, TextEvidence
from app.assessment.reading.draft_contracts_v2 import Review
from app.assessment.reading.skill import load_reading_skill
from app.assessment.reading.text import ReadingError, contains_extract
from app.config import get_settings


def test_revision_must_preserve_legal_pairings_even_when_counts_match():
    bp = load_reading_skill("generate", "en", "A1", "2.0.0").blueprint
    plans = allocate(bp, False)
    validate_revision(bp, plans)
    skills = plans[0].competencies
    skills[0], skills[-1] = skills[-1], skills[0]
    with pytest.raises(ReadingError, match="allocation"):
        validate_revision(bp, plans)


def test_retry_citations_are_limited_to_the_questions_own_public_passage():
    from jsonschema import Draft202012Validator

    q = dict(slot="q-a-1", family="VOCABULARY_IN_CONTEXT", passage="passage-a")
    schema = bank._slot_schema(Review.model_json_schema(), [q], review=True)
    public = {
        "passages": [
            dict(
                slot="passage-a", paragraphs=[dict(ref="a", text="The letter cited projections.")]
            ),
            dict(slot="passage-b", paragraphs=[dict(ref="a", text="The other passage.")]),
        ],
        "questions": [q],
    }
    bank._ground_retry(
        schema,
        {
            "operation": "review",
            "public": public,
            "defects": [dict(entity=q["slot"], code="excerpt_not_found")],
        },
    )
    wire = bank._strict_schema(schema, keep_constraints=True)
    branch = wire["properties"]["units"]["properties"][q["slot"]]
    validator = Draft202012Validator({**branch, "$defs": wire["$defs"]})
    anchor = dict(paragraph="a", text="The letter cited projections.")
    unit = dict(
        family=q["family"],
        question=q["slot"],
        answer="a",
        evidence=dict(kind="text", anchors=[anchor]),
    )
    validator.validate(unit)
    for anchor["text"] in ("It cited projections.", "The other passage."):
        assert not validator.is_valid(unit)


def test_quoted_extract_is_distinct_from_an_elision_or_possessive():
    assert contains_extract("dismissed as 'creative resistance'", "creative resistance")
    assert not contains_extract("David's book", "David")
    assert not contains_extract("don't", "don")
    assert not contains_extract("students' plans", "students")


def test_extractive_repair_excludes_invented_and_exposed_answers():
    source = {
        "questions": [
            dict(slot="q-a-1", prompt="Where is the hall?"),
            dict(slot="q-a-2", prompt="When does the meeting begin?"),
        ],
        "passages": [
            dict(groups=[dict(instructions="Match", headers=[], options=[dict(text="Parking")])])
        ],
    }
    spans = bank._extract_choices(
        source, "q-a-1", ["Send an email.", "Parking near the meeting hall."], 2
    )
    assert {"an email", "hall"} <= set(spans)
    assert not {"meeting", "Parking", "Send anemail", "Send an email", "directly"} & set(spans)


def test_abbreviated_quotes_require_ordered_verbatim_evidence():
    passage = PassageRefs(
        {}, {"a": {"text": "The office opened. A visitor arrived. The office closed."}}, timed=True
    )
    quote = Excerpt(paragraph="a", text="The office opened. ... The office closed.")
    assert [part.text for part in _citation_parts(quote, passage)] == [
        "The office opened.",
        "The office closed.",
    ]
    short = Excerpt(paragraph="a", text="… A visitor arrived...")
    assert [part.text for part in _citation_parts(short, passage)] == ["A visitor arrived"]
    for text in ("The office closed… The office opened", "The office opened… A visitor left"):
        with pytest.raises(DraftFailure, match="excerpt_not_found"):
            _citation_parts(Excerpt(paragraph="a", text=text), passage)


def test_review_can_quote_a_sentence_but_must_cite_both_spans():
    paragraphs = {
        "a": {"id": "p1", "text": "The kettle boils quickly. It whistles."},
        "b": {"id": "p2", "text": "The stove is cold."},
    }
    passage = PassageRefs({"id": "passage"}, paragraphs, timed=True)
    expression = passage.span(Excerpt(paragraph="a", text="It"), "expression")
    question = QuestionRefs(passage, {"response": {"expression": expression}}, {})
    quote = passage.span(Excerpt(paragraph="b", text=paragraphs["a"]["text"]), "quote")
    assert quote["paragraph_id"] == "p1"
    evidence = {"anchors": [quote]}
    with pytest.raises(DraftFailure, match="reference_target"):
        _review_reference(evidence, question, {"id": "wrong", "text": "The stove"})
    _review_reference(evidence, question, {"id": "correct", "text": "The kettle"})
    assert evidence["anchors"] == [
        expression,
        passage.span(Excerpt(paragraph="a", text="The kettle"), "correct"),
    ]
    paragraphs["c"] = {"id": "p3", "text": paragraphs["a"]["text"]}
    with pytest.raises(DraftFailure, match="excerpt_not_found"):
        passage.span(Excerpt(paragraph="b", text=paragraphs["a"]["text"]), "ambiguous")


def test_repeated_pronoun_is_located_publicly_and_blind_review_still_needs_a_target():
    source = "The rota is on the wall. It lists tasks. It also names each person."
    passage = PassageRefs({"id": "p"}, {"b": {"id": "pb", "text": source}}, timed=True)
    draft = DraftReference.model_construct(expression=Excerpt(paragraph="b", text="It"))
    expression, prompt = _reference_expression(draft, passage, "test", "q-a-1", None, "en")
    assert "second sentence" in prompt and expression["start"] == source.index("It")
    question = QuestionRefs(passage, {"response": {"expression": expression}}, {})
    citation = TextEvidence(
        kind="text", anchors=[draft.expression, Excerpt(paragraph="b", text="The rota")]
    )
    evidence = _evidence(citation, passage, "test", "review", expression=expression)
    with pytest.raises(DraftFailure, match="reference_target"):
        _review_reference(evidence, question, {"id": "b", "text": "the wall"})
    _review_reference(evidence, question, {"id": "a", "text": "The rota"})
    assert evidence["anchors"][0] == expression
    passage.paragraphs["b"]["text"] = "It is on the wall. We like it."
    with pytest.raises(DraftFailure, match="reference_context"):
        _reference_expression(draft, passage, "test", "q-a-1", None, "en")


def test_display_capitalization_resolves_to_the_passage_span():
    passage = PassageRefs(
        {"id": "p"},
        {"a": {"id": "pa", "text": "The old woman waits near the stall. It opens early."}},
        timed=True,
    )
    span = passage.span(Excerpt(paragraph="a", text="The stall"), "answer")
    assert span["text"] == "the stall"
    expression = passage.span(Excerpt(paragraph="a", text="It"), "expression")
    question = QuestionRefs(passage, {"response": {"expression": expression}}, {})
    evidence = {"anchors": [expression, span]}
    _review_reference(evidence, question, {"id": "b", "text": "The stall"})
    assert evidence["anchors"][1]["id"] == "b"
    assert evidence["anchors"][1]["text"] == "the stall"
    # Two case-insensitive hits are still ambiguous; never guess.
    repeated = PassageRefs(
        {"id": "p"},
        {"a": {"id": "pa", "text": "the stall opens. The Stall closes."}},
        timed=True,
    )
    with pytest.raises(DraftFailure, match="excerpt_not_found"):
        repeated.span(Excerpt(paragraph="a", text="The stall"), "answer")


def test_reference_must_not_match_inside_another_word():
    passage = PassageRefs(
        {"id": "passage"}, {"a": {"id": "p1", "text": "It held a catalogue."}}, timed=True
    )
    expression = passage.span(Excerpt(paragraph="a", text="It"), "expression")
    question = QuestionRefs(passage, {"response": {"expression": expression}}, {})
    quote = passage.span(Excerpt(paragraph="a", text="It held a catalogue."), "quote")
    with pytest.raises(DraftFailure, match="reference_target"):
        _review_reference({"anchors": [quote]}, question, {"id": "wrong", "text": "cat"})


@pytest.fixture
def timed(site, database, monkeypatch):
    client, mail = site
    monkeypatch.setenv("APP_ENVIRONMENT", "test")
    monkeypatch.setenv("AI_DEFAULT_PROVIDER", "fixture")
    monkeypatch.setenv("READING_DIAGNOSTIC_V3_ENABLED", "true")
    get_settings.cache_clear()
    signin(client, mail)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        yield client, db


def stock(db, band, language="en"):
    result = bank.generate(db, language, band, bank.ConfiguredContent())
    assert result.module_id, result.reasons
    return db.execute("SELECT * FROM reading_modules WHERE id=%s", (result.module_id,)).fetchone()


def begin(client, attempt, stage=1):
    response = assign(client, attempt, stage)
    assert response.status_code == 200, response.text
    ready = response.json()["reading"]
    assert ready["state"] == "ready_to_start" and ready["module"] is None
    assert ready["deadline_at"] is None
    path = f"/api/attempts/{attempt}/reading/stages/{stage}"
    body = dict(delivery_id=ready["delivery_id"], confirmed=True)
    response = client.post(path + "/start", json=body)
    assert response.status_code == 200, response.text
    reading = response.json()["reading"]
    assert reading["state"] == "in_progress"
    assert "target_band" not in response.text and "justification" not in response.text
    assert (
        client.post(path + "/start", json=body).json()["reading"]["deadline_at"]
        == reading["deadline_at"]
    )
    return path, body, reading


@pytest.mark.parametrize("language", ["en", "fr"])
def test_full_path(timed, language):
    client, db = timed
    attempt = start(client, make_profile(client, language))
    for stage, band in enumerate(("screening", "B2", "C1", "C2"), 1):
        module = stock(db, band, language)
        path, body, reading = begin(client, attempt, stage)
        answers = {
            k["unit_id"]: k["answer"][0] if isinstance(k["answer"], list) else k["answer"]
            for k in module["frozen_keys"]
        }
        assert len(answers) == reading["question_count"]
        draft = dict(
            delivery_id=body["delivery_id"],
            base_revision=0,
            request_id=str(uuid4()),
            changes=answers,
        )
        for _ in range(2):
            saved = client.patch(path + "/draft", json=draft)
            assert saved.status_code == 200, saved.text
            assert saved.json()["revision"] == 1
        assert client.get("/api/attempts/" + attempt).json()["reading"]["responses"] == answers
        assert (
            client.patch(path + "/draft", json=dict(draft, request_id=str(uuid4()))).status_code
            == 409
        )
        assert (
            client.post(path + "/submit", json=dict(body, expected_revision=0)).status_code == 409
        )
        for _ in range(2):
            result = client.post(path + "/submit", json=dict(body, expected_revision=1))
            assert result.status_code == 200, result.text
        assert client.patch(path + "/draft", json=draft).status_code == 409
    final = result.json()["reading"]
    assert final["completed_units"] == 50
    assert final["result"]["level"] == "C2"
    assert final["result"]["routing_policy"] == "reading-routing-3"


def test_timeout_and_concurrent_save(timed, monkeypatch, database):
    client, db = timed
    monkeypatch.setitem(policy_v3.DURATIONS, "screening", 2)
    module = stock(db, "screening")
    attempt = start(client, make_profile(client))
    path, body, reading = begin(client, attempt)
    key = module["frozen_keys"][0]
    answer = key["answer"]
    draft = dict(
        delivery_id=body["delivery_id"],
        base_revision=0,
        changes={key["unit_id"]: answer[0] if isinstance(answer, list) else answer},
    )

    def save(_):
        return client.patch(path + "/draft", json=dict(draft, request_id=str(uuid4()))).status_code

    with ThreadPoolExecutor(2) as pool:
        assert sorted(pool.map(save, range(2))) == [200, 409]
    time.sleep(2.1)

    def expire(_):
        with psycopg.connect(database, autocommit=True, row_factory=dict_row) as conn:
            sessions.expire_due(conn)

    with ThreadPoolExecutor(2) as pool:
        list(pool.map(expire, range(2)))
    assert save(1) == 409
    row = db.execute(
        "SELECT * FROM reading_deliveries WHERE id=%s", (body["delivery_id"],)
    ).fetchone()
    assert row["submitted_at"] == row["deadline_at"]
    assert row["evidence"]["outcomes"] == {"answered_correctly": 1, "timeout_unanswered": 9}
    assert row["next_blueprint"] == "A2"
    assert db.execute("SELECT count(*) FROM reading_submissions").fetchone()["count"] == 1
    for sql in (
        "UPDATE reading_drafts SET revision=revision+1",
        "DELETE FROM reading_submissions",
        "UPDATE reading_deliveries SET deadline_at=deadline_at+interval '1 minute'",
    ):
        with pytest.raises(psycopg.Error):
            db.execute(sql)


def test_generation_matrix(timed):
    _, db = timed
    for lang in ("fr", "en"):
        for band in configuration.BLUEPRINT_IDS:
            module = stock(db, band, lang)
            assert module["status"] == "accepted"
            assert [c["operation"] for c in module["provenance"]["calls"]] == ["generate", "review"]


def test_evaluation_retry_uses_the_locked_submission(timed, monkeypatch):
    client, db = timed
    stock(db, "screening")
    attempt = start(client, make_profile(client))
    path, body, _ = begin(client, attempt)

    def unavailable(*args):
        raise RuntimeError("Simulated evaluation outage")

    with monkeypatch.context() as outage:
        outage.setattr(sessions.stages, "submit", unavailable)
        result = client.post(path + "/submit", json=dict(body, expected_revision=0))
        locked = result.json()["reading"]
        assert locked["state"] == "evaluating" and locked["module"] is None
        assert (
            client.patch(
                path + "/draft",
                json=dict(
                    delivery_id=body["delivery_id"],
                    request_id=str(uuid4()),
                    base_revision=0,
                    changes={},
                ),
            ).status_code
            == 409
        )
        frozen = db.execute("SELECT * FROM reading_submissions").fetchone()
        assert frozen["reason"] == "manual"

    resumed = client.get("/api/attempts/" + attempt).json()["reading"]
    assert resumed["state"] == "ready_to_assign" and resumed["stage"] == 2
    assert db.execute("SELECT * FROM reading_submissions").fetchall() == [frozen]


def test_closed_browser_worker_and_combined_report(timed, monkeypatch):
    client, db = timed
    profile = make_profile(client)
    db.execute("INSERT INTO reading_accommodations VALUES (%s,50)", (profile,))
    monkeypatch.setitem(policy_v3.DURATIONS, "screening", 2)
    stock(db, "screening")
    group = client.post(
        f"/api/profiles/{profile}/diagnostics", json={"request_id": str(uuid4())}
    ).json()
    attempt = next(a["id"] for a in group["attempts"] if a["skill"] == "reading")
    _, body, reading = begin(client, attempt)
    assert reading["duration_seconds"] == 3
    # No HTTP request or explicit sweep until the background worker has routed the stage.
    time.sleep(5.5)
    row = db.execute(
        "SELECT evidence FROM reading_deliveries WHERE id=%s", (body["delivery_id"],)
    ).fetchone()
    assert row["evidence"]["outcomes"] == {"timeout_unanswered": 10}
    for stage in range(2, 5):
        stock(db, "A2")
        path, body, _ = begin(client, attempt, stage)
        result = client.post(path + "/submit", json=dict(body, expected_revision=0)).json()
    assert result["state"] == "complete" and result["reading"]["result"] is None
    report = db.execute(
        "SELECT reading_result FROM assessment_attempts WHERE id=%s", (attempt,)
    ).fetchone()["reading_result"]
    assert report["status"] == "inconclusive"
    assert "timeout_insufficient" in report["reasons"]
