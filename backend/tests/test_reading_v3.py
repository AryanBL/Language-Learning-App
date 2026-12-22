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
    same_referent,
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


@pytest.mark.parametrize("code", ["excerpt_not_found", "excerpt_ambiguous"])
def test_retry_citations_are_limited_to_the_questions_own_public_passage(code):
    from jsonschema import Draft202012Validator

    q = dict(slot="q-a-1", family="VOCABULARY_IN_CONTEXT", passage="passage-a")
    schema = bank._slot_schema(Review.model_json_schema(), [q], review=True)
    public = {
        "passages": [
            dict(
                slot="passage-a", paragraphs=[
                    dict(ref="a", text="The letter cited projections."),
                    dict(ref="b", text="The second paragraph."),
                ]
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
            "defects": [dict(entity=q["slot"], code=code)],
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
    for anchor["text"] in ("It cited projections.", "The other passage.", "The second paragraph."):
        assert not validator.is_valid(unit)


def test_missing_referent_reopens_only_its_passage_and_dependants():
    from app.assessment.reading.assembly import repair_scope
    from app.assessment.reading.defects import Defect

    slots = [
        dict(slot="a", questions=[
            dict(slot="a1", family="REFERENCE_IDENTIFICATION"),
            dict(slot="a2", family="SHORT_ANSWER"),
        ]),
        dict(slot="b", questions=[dict(slot="b1", family="MULTIPLE_CHOICE")]),
    ]
    error = Defect("reference_resolution", "excerpt_not_found", entity="a1")
    assert repair_scope([error], slots) == {"a", "a1", "a2"}


def test_only_paired_gap_markers_are_repaired():
    items = [
        dict(family="SUMMARY_COMPLETION", prompt="Use \x01___\x01."),
        dict(family="SUMMARY_COMPLETION", prompt="Use \x01___."),
        dict(family="SHORT_ANSWER", prompt="Use \x01___\x01."),
        dict(family="SUMMARY_COMPLETION", prompt="Ali\x19s ___"),
    ]
    assert [q["prompt"] for q in bank._repair_draft({"questions": items})["questions"]] == [
        "Use ___.", "Use \x01___.", "Use \x01___\x01.", "Ali\x19s ___",
    ]


def test_duplicate_paragraph_ref_gets_the_next_missing_letter():
    raw = {
        "passages": [
            {
                "paragraphs": [
                    {"ref": "a"},
                    {"ref": "b"},
                    {"ref": "c"},
                    {"ref": "c"},
                    {"ref": "e"},
                    {"ref": "f"},
                ]
            },
            {"paragraphs": [{"ref": "a"}, {"ref": "d"}]},
        ]
    }
    out = bank._repair_draft(raw)
    assert [p["ref"] for p in out["passages"][0]["paragraphs"]] == list("abcdef")
    assert [p["ref"] for p in out["passages"][1]["paragraphs"]] == ["a", "d"]


def test_repair_strips_authoring_metadata_and_orders_paragraphs():
    raw = {
        "passages": [
            {
                "slot": "passage-a",
                "paragraphs": {
                    "b": {"ref": "b", "text": "Second."},
                    "a": {"ref": "a", "text": "First."},
                },
                "groups": [{"ref": "g-a", "family": "TABLE_COMPLETION"}],
            }
        ],
        "questions": [
            {"slot": "q-a-1", "family": "TABLE_COMPLETION", "competency": "R02",
             "group": "g-a", "max_words": 2},
            {"slot": "q-a-2", "family": "MATCHING_HEADINGS", "competency": "R05",
             "group": "g-a"},
        ],
    }
    out = bank._repair_draft(raw)
    assert [p["ref"] for p in out["passages"][0]["paragraphs"]] == ["a", "b"]
    assert "family" not in out["passages"][0]["groups"][0]
    assert out["questions"][0] == {"slot": "q-a-1", "family": "TABLE_COMPLETION"}
    assert out["questions"][1] == {
        "slot": "q-a-2", "family": "MATCHING_HEADINGS", "group": "g-a",
    }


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


@pytest.mark.parametrize(
    "language,target,label",
    [
        ("en", "They", "second sentence"),
    ],
)
def test_repeated_plural_pronoun_has_a_public_position(language, target, label):
    source = f"Anna and Mia. {target} … . {target} … ."
    passage = PassageRefs({"id": "p"}, {"d": {"id": "pd", "text": source}}, timed=True)
    draft = DraftReference.model_construct(expression=Excerpt(paragraph="d", text=target))
    span, prompt = _reference_expression(draft, passage, "test", "q", None, language, flexible=True)
    assert span["start"] == source.index(target)
    assert label in prompt and target in prompt and "D" in prompt


def test_echoed_lowercase_pronoun_uses_the_passage_own_casing():
    source = (
        "Sam will meet you in the hall at nine forty-five. "
        "He will show you the way. Please arrive early."
    )
    passage = PassageRefs({"id": "p"}, {"b": {"id": "pb", "text": source}}, timed=True)
    draft = DraftReference.model_construct(
        expression=Excerpt(paragraph="b", text="he"), prompt="What does “he” refer to?"
    )
    span, _ = _reference_expression(
        draft, passage, "test", "q-a-2", None, "en", flexible=True
    )
    assert span["text"] == "He"
    assert source[span["start"] : span["end"]] == "He"


def test_ambiguous_lowercase_pronoun_still_requires_revision():
    source = "Sam said he would come. Later he called."
    passage = PassageRefs({"id": "p"}, {"b": {"id": "pb", "text": source}}, timed=True)
    draft = DraftReference.model_construct(
        expression=Excerpt(paragraph="b", text="he"), prompt="Who?"
    )
    with pytest.raises(DraftFailure, match="reference_context"):
        _reference_expression(draft, passage, "test", "q", None, "en", flexible=True)


def test_matching_information_bank_is_synthesized_from_paragraphs():
    from app.assessment.reading.assembly import _build_passage
    from app.assessment.reading.draft_contracts import DraftOption, DraftParagraph
    from app.assessment.reading.draft_contracts_v2 import Group, PassageDraft

    slot = {
        "slot": "passage-a",
        "band": "B1",
        "genre": "article",
        "topic": "x",
        "purpose": "y",
        "groups": [{"ref": "g-a", "family": "MATCHING_INFORMATION", "questions": ["q-a-1"]}],
    }
    draft = PassageDraft(
        slot="passage-a",
        title="Title",
        paragraphs=[
            DraftParagraph(ref="a", text="One paragraph."),
            DraftParagraph(ref="b", text="Two paragraphs."),
        ],
        groups=[
            Group(
                ref="g-a",
                instructions="Match each statement.",
                headers=[],
                reuse=True,
                options=[
                    DraftOption(ref="x", text="Wrong"),
                    DraftOption(ref="x", text="Also wrong"),
                ],
            )
        ],
    )
    refs = _build_passage(draft, slot, 1, "test", None, shuffle=True)
    assert list(refs.headings["g-a"]) == ["a", "b"]
    assert [option["text"] for option in refs.headings["g-a"].values()] == ["A", "B"]


def test_referent_articles_must_be_whole_words_or_elisions():
    assert same_referent("An office", "office")
    assert same_referent("the apartment", "apartment")
    assert not same_referent("a board", "aboard")
    assert not same_referent("apple", "pple")


def test_malformed_group_collection_reaches_schema_validation():
    from pydantic import ValidationError

    from app.assessment.reading.draft_contracts_v2 import PassageDraft

    passage = dict(slot="passage-a", title="Opening hours", paragraphs=[], groups=5)
    repaired = bank._repair_draft({"passages": [passage]})
    with pytest.raises(ValidationError) as error:
        PassageDraft.model_validate(repaired["passages"][0])
    assert error.value.errors()[0]["loc"] == ("groups",)


def test_reference_referent_may_drop_a_leading_article():
    from app.assessment.reading.assembly import _build_question
    from app.assessment.reading.draft_contracts import DraftOption, DraftReference

    source = "A settled arrangement emerged slowly. Later the committee approved it."
    passage = PassageRefs(
        {"id": "p", "passage": "p", "target_band": "C2"},
        {"d": {"id": "pd", "text": source}},
        timed=True,
    )
    slot = {"slot": "q-a-1", "family": "REFERENCE_IDENTIFICATION", "competency": "R06"}
    draft = DraftReference(
        slot="q-a-1",
        prompt="What does “it” refer to?",
        justification="The sentence names the arrangement.",
        family="REFERENCE_IDENTIFICATION",
        options=[
            DraftOption(ref="a", text="a settled arrangement"),
            DraftOption(ref="b", text="the committee"),
        ],
        answer="a",
        expression=Excerpt(paragraph="d", text="it"),
        referent=Excerpt(paragraph="d", text="settled arrangement"),
        additional_anchors=[],
    )
    built, key = _build_question(
        draft, slot, passage, {"extractive_max_words": {}}, "test", "en", None, flexible=True
    )
    assert built.public["response"]["expression"]["text"] == "it"
    anchors = key["evidence"]["anchors"]
    assert any(anchor["text"] == "A settled arrangement" for anchor in anchors)
    unrelated = draft.model_copy(
        update={
            "answer": "b",
            "referent": Excerpt(paragraph="d", text="settled arrangement"),
        }
    )
    with pytest.raises(DraftFailure, match="reference_target"):
        _build_question(
            unrelated, slot, passage, {"extractive_max_words": {}}, "test", "en", None,
            flexible=True,
        )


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
    assert "justification" not in response.text
    if reading["max_stages"] == 3:
        assert {u["difficulty"] for u in reading["module"]["scoring_units"]} == {
            "FOUNDATION",
            "CORE",
            "STRETCH",
        }
        assert all(p["target_band"] for p in reading["module"]["passages"])
    else:
        assert "target_band" not in response.text
    assert (
        client.post(path + "/start", json=body).json()["reading"]["deadline_at"]
        == reading["deadline_at"]
    )
    return path, body, reading


@pytest.mark.parametrize(
    ("language", "version"), [("en", "2.0.0"), ("en", "2.1.0"), ("en", "2.2.0")]
)
def test_full_path(timed, monkeypatch, language, version):
    client, db = timed
    monkeypatch.setenv("READING_TIMED_SKILL", version)
    get_settings.cache_clear()
    attempt = start(client, make_profile(client, language))
    bands = ("screening", "C1", "C2") if version == "2.2.0" else ("screening", "B2", "C1", "C2")
    for stage, band in enumerate(bands, 1):
        module = stock(db, band, language)
        assert module["skill_version"] == version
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
    assert final["completed_units"] == (24 if version == "2.2.0" else 50)
    assert final["result"]["level"] == "C2"
    assert final["result"]["routing_policy"] == (
        "reading-routing-4" if version == "2.2.0" else "reading-routing-3"
    )


def test_timed_retake_resumes_after_waiting_only_replenishment(timed, monkeypatch):
    from app.assessment.reading import inventory

    client, db = timed
    monkeypatch.setenv("READING_TIMED_SKILL", "2.1.0")
    get_settings.cache_clear()

    # Simulate the provider boundary in this disposable schema. Inventory deliberately
    # excludes modules marked as fixtures, including when the overall target is met.
    def complete(self, schema, operation, data, system):
        self.metadata = {"provider": "offline-test"}
        return self.fixture.complete(operation, data), "offline-test", {}

    monkeypatch.setattr(bank.ConfiguredContent, "complete", complete)
    original = stock(db, "screening")
    profile = make_profile(client, "en")
    first = start(client, profile)
    assert assign(client, first, 1).status_code == 200
    assert client.post(f"/api/attempts/{first}/reading/archive", json={}).status_code == 200
    retake = start(client, profile)
    for _ in range(2):
        assert assign(client, retake, 1).status_code == 503
    assert db.execute(
        "SELECT id FROM reading_deliveries WHERE attempt_id=%s", (retake,)
    ).fetchone() is None

    def replenish():
        return list(inventory.replenish(db, ["en"], ["screening"], 1, 1, 1, waiting_only=True))

    job, = replenish()
    assert job["compatible"] == job["target"] == 1
    assert job["waiting"] and job["module_id"] and not replenish()
    ready = assign(client, retake, 1).json()["reading"]
    assert ready["state"] == "ready_to_start" and ready["deadline_at"] is None
    _, body, reading = begin(client, retake)
    assert body["delivery_id"] == ready["delivery_id"]
    original_ids = {p["id"] for p in original["public_module"]["passages"]}
    assert original_ids.isdisjoint(p["id"] for p in reading["module"]["passages"])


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


@pytest.mark.parametrize("version", ["2.0.0", "2.1.0", "2.2.0"])
def test_generation_matrix(timed, monkeypatch, version):
    monkeypatch.setenv("READING_TIMED_SKILL", version)
    get_settings.cache_clear()
    _, db = timed
    for lang in ("en",):
        for band in configuration.BLUEPRINT_IDS:
            module = stock(db, band, lang)
            assert module["status"] == "accepted"
            assert module["skill_version"] == version
            assert [c["operation"] for c in module["provenance"]["calls"]] == ["generate", "review"]


def test_snapshot_reads_shared_assets_once_and_reloads_for_new_attempts(monkeypatch):
    from pathlib import Path

    original = Path.read_bytes
    reads = []

    def read(path):
        data = original(path)
        if path.name == "design.yaml":
            reads.append(path)
            if len(reads) > 1:
                return data + b"\n# revised design\n"
        return data

    monkeypatch.setattr(Path, "read_bytes", read)
    first = configuration.current_config("en", skill_version="2.1.0")
    assert len(reads) == 1
    second = configuration.current_config("en", skill_version="2.1.0")
    assert len(reads) == 2
    assert first.source_manifest != second.source_manifest
    assert first.blueprint_hashes == second.blueprint_hashes


def test_flexible_wire_and_pinned_snapshot():
    from app.assessment.reading import assembly, draft_contracts_v2
    from app.assessment.reading.skill import load_blueprint_contexts

    info = {"slot": "q-a-1", "family": "MATCHING_INFORMATION", "competency": "R05", "group": "g-a"}
    info_slots = [
        {
            "slot": "passage-a",
            "band": "B1",
            "genre": "article",
            "topic": "x",
            "purpose": "y",
            "words": {"min": 100, "max": 200, "target": 150},
            "paragraphs": {"min": 3, "max": 5},
            "questions": [info],
            "groups": [{"ref": "g-a", "family": "MATCHING_INFORMATION", "questions": ["q-a-1"]}],
        }
    ]
    info_schema = bank._slot_schema(
        draft_contracts_v2.Generation.model_json_schema(),
        [info],
        review=False,
        passages=info_slots,
        flexible=True,
    )["properties"]
    group = info_schema["passages"]["properties"]["passage-a"]["properties"]["groups"][
        "properties"
    ]["g-a"]
    assert group["properties"]["options"]["minItems"] == 0
    assert group["properties"]["options"]["maxItems"] == 5
    assert info_schema["questions"]["properties"]["q-a-1"]["properties"]["answer"]["enum"] == list(
        "abcde"
    )

    old = configuration.current_config("en", skill_version="2.0.0")
    new = configuration.current_config("en", skill_version="2.1.0")
    assert old.skill_hash != new.skill_hash
    for snapshot in (old, new):
        assert (
            configuration.resolve(snapshot.model_dump(), "en", snapshot.rubric_version).config
            == snapshot
        )
    ctx = load_blueprint_contexts("en", "screening", "2.0.0", skill_version="2.1.0")
    gen = ctx["generate"]
    slots = assembly.slot_table(gen, allocate(gen.blueprint, False))
    questions = [q for p in slots for q in p["questions"]]
    families = {q["family"] for q in questions}
    system = gen.compile(families=families)
    assert "REFERENCE_IDENTIFICATION:" in system and "FLOWCHART_COMPLETION:" not in system
    assert "identical to the correct option's text" in system
    assert "FALSE/NO needs evidence incompatible" in ctx["review"].compile(families=families)
    schema = bank._slot_schema(
        draft_contracts_v2.Generation.model_json_schema(),
        questions,
        review=False,
        passages=slots,
        flexible=True,
    )
    props = schema["properties"]
    searched = schema["$defs"]["AbsenceEvidence"]["properties"]["searched"]
    assert searched["items"]["enum"] == list("abcdef")
    paragraphs = props["passages"]["properties"]["passage-a"]["properties"]["paragraphs"]
    assert "minItems" not in paragraphs and "maxItems" not in paragraphs
    assert "pattern" not in paragraphs["items"]["properties"]["text"]
    ref = next(q["slot"] for q in questions if q["family"] == "REFERENCE_IDENTIFICATION")
    expr = props["questions"]["properties"][ref]["properties"]["expression"]
    assert expr["properties"]["paragraph"]["enum"] == list("abcde")
    assert "It" in expr["properties"]["text"]["enum"]
    assert "I" not in expr["properties"]["text"]["enum"]
    unbounded = bank._slot_schema(
        draft_contracts_v2.Generation.model_json_schema(),
        questions,
        review=False,
        passages=slots,
        flexible=True,
    )["properties"]
    paragraphs = unbounded["passages"]["properties"]["passage-a"]["properties"]["paragraphs"]
    assert "minItems" not in paragraphs and "maxItems" not in paragraphs
    assert "pattern" not in paragraphs["items"]["properties"]["text"]


def test_no_partial_answer_enum_for_long_passage():
    passage = " ".join(f"item{i}" for i in range(500)) + " another lot."
    assert not bank._extract_choices({"questions": [], "passages": []}, "q", [passage], 2)


def test_option_order_is_stable_and_independent_of_correct_ref():
    from app.assessment.reading.assembly import _options
    from app.assessment.reading.draft_contracts import DraftOption

    choices = [DraftOption(ref=r, text=r.upper()) for r in "abcd"]
    positions = set()
    for i in range(60):
        before = _options(choices, str(i), "q", {}, shuffle=True)
        after = _options(choices, "repair", "q", before, shuffle=True)
        assert list(before.items()) == list(after.items())
        assert before["a"]["text"] == "A"
        positions.add(list(before).index("a"))
    assert positions == set(range(4))


def test_table_column_count_and_heading_policy():
    from app.assessment.reading import assembly, fixtures, validation

    ctx = load_reading_skill("generate", "en", "screening", "2.0.0", skill_version="2.1.0")
    plans = allocate(ctx.blueprint, False)
    plans[0].families[:2] = ["TABLE_COMPLETION"] * 2
    plans[1].families[:2] = ["MATCHING_HEADINGS"] * 2
    validate_revision(ctx.blueprint, plans)
    slots = assembly.slot_table(ctx, plans)
    draft = fixtures.timed_draft(dict(slots=slots, _candidate_id="table", language="en"))
    draft.passages[0].groups[0].headers = ["Site", "Day", "Code"]
    for q in draft.questions[:2]:
        q.prompt = q.prompt.replace("|", "| Tuesday |")
    candidate = assembly.assemble(draft, ctx, slots, "table").candidate
    validation.validate_candidate(candidate, ctx, plans)
    table, headings = candidate.public.groups[:2]
    headings.reuse_headings = True
    with pytest.raises(ReadingError, match="group_reuse"):
        validation.validate_candidate(candidate, ctx, plans)
    headings.reuse_headings = False
    table.headers.pop()
    with pytest.raises(ReadingError, match="table_shape"):
        validation.validate_candidate(candidate, ctx, plans)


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


def test_english_authoring_guidance_tracks_allocated_families():
    text = bank._english_slot_guidance([
        {"family": "MATCHING_INFORMATION", "competency": "R05"},
        {"family": "SHORT_ANSWER", "competency": "R02"},
        {"family": "NOTE_COMPLETION", "competency": "R02"},
    ])
    assert "text organization" in text
    assert text.count("separate fact") == 1
    assert "heading letter" not in text
    assert "antecedent" not in text
    assert not bank._english_slot_guidance([{"family": "MULTIPLE_CHOICE", "competency": "R01"}])


def test_blind_matching_answers_use_only_public_refs_from_their_passage():
    passages = [
        {"slot": passage, "groups": [{"ref": "g", "options": [{"ref": r} for r in refs]}]}
        for passage, refs in (("passage-a", "ab"), ("passage-b", "cba"))
    ]
    questions = [
        {"slot": "q-b-1", "family": "MATCHING_FEATURES", "passage": "passage-b", "group": "g"},
        {"slot": "q-a-1", "family": "MATCHING_HEADINGS", "passage": "passage-a", "group": "g"},
    ]
    schema = bank._slot_schema(
        Review.model_json_schema(), questions, review=True, flexible=True, public_passages=passages
    )
    fields = bank._strict_schema(schema, keep_constraints=True)["properties"]["units"]["properties"]
    for slot, refs in (("q-b-1", "cba"), ("q-a-1", "ab")):
        solved, unsolved = fields[slot]["anyOf"]
        assert solved["properties"]["answer"]["enum"] == list(refs)
        assert unsolved["properties"]["family"]["enum"] == ["UNSOLVED"]


@pytest.mark.parametrize("scores, expected", [((4, 4), "B1"), ((5, 4), "B2")])
def test_adaptive_completion_and_report(timed, monkeypatch, scores, expected):
    from app.assessment.reading import reports

    client, db = timed
    run_one = reports.run_one
    monkeypatch.setattr(reports, "run_one", lambda: False)
    monkeypatch.setenv("READING_TIMED_SKILL", "2.2.0")
    get_settings.cache_clear()
    attempt = start(client, make_profile(client, "en"))
    for stage, band in enumerate(["screening"] if expected == "B1" else ["screening", "B2"], 1):
        module = stock(db, band)
        path, body, reading = begin(client, attempt, stage)
        assert reading["passage_count"] == (2 if stage == 1 else 1)
        keys = {k["unit_id"]: k["answer"] for k in module["frozen_keys"]}
        answers = {}
        for index, passage in enumerate(reading["module"]["passages"]):
            units = [
                u for u in reading["module"]["scoring_units"] if u["passage_id"] == passage["id"]
            ]
            # Leave one of the repeated competency questions blank on B2.
            if stage == 2:
                repeated = next(u for u in units if u["family"] == "MATCHING_SENTENCE_ENDINGS")
                units.remove(repeated)
            for u in units[: scores[index] if stage == 1 else len(units)]:
                answer = keys[u["id"]]
                answers[u["id"]] = answer[0] if isinstance(answer, list) else answer
        saved = client.patch(
            path + "/draft",
            json=dict(
                delivery_id=body["delivery_id"],
                base_revision=0,
                request_id=str(uuid4()),
                changes=answers,
            ),
        )
        assert saved.status_code == 200
        final = client.post(path + "/submit", json=dict(body, expected_revision=1)).json()[
            "reading"
        ]
    assert final["result"]["level"] == expected
    assert final["stage"] == (1 if expected == "B1" else 2)
    assert final["report_status"] == "pending"
    if expected == "B2":

        def unavailable(*args):
            raise TimeoutError

        monkeypatch.setattr(reports, "generate", unavailable)
        for tries in range(1, 4):
            db.execute(
                "UPDATE reading_reports SET lease_until=now() WHERE attempt_id=%s", (attempt,)
            )
            run_one()
            row = db.execute(
                "SELECT tries,status FROM reading_reports WHERE attempt_id=%s", (attempt,)
            ).fetchone()
            assert row == {"tries": tries, "status": "failed" if tries == 3 else "pending"}
            assert not run_one()
    else:
        with ThreadPoolExecutor(max_workers=2) as pool:
            completed = list(pool.map(lambda _: run_one(), range(2)))
        assert sum(completed) == 1
    loaded = client.get("/api/attempts/" + attempt).json()["reading"]
    if expected == "B2":
        assert loaded["report_status"] == "failed"
        assert loaded["report_error"] == "feedback_unavailable"
    else:
        assert loaded["report_status"] == "ready" and loaded["report"]["next_steps"]
    assert loaded["result"] == final["result"]
    assert not run_one()


def test_custom_provider_feedback_uses_only_placement_evidence(monkeypatch):
    from app.assessment.reading import reports
    from app.config import Settings

    settings = Settings(
        _env_file=None,
        ai_default_provider="custom",
        ai_default_model="gpt-6-luna",
        custom_base_url="https://api.gapgpt.ir/v1",
        custom_api_key="test-key",
        reading_report_provider="custom",
        reading_report_model="",
        reading_report_output_mode="prompt_json",
    )
    monkeypatch.setattr(reports, "get_settings", lambda: settings)
    result = {
        "fixture": False, "level": "B1", "status": "supported", "modules": [],
        "reasons": [], "excluded": "not part of the feedback evidence",
    }
    breakdown = [{"difficulty": "CORE", "outcome": "correct", "units": 3}]

    def complete(schema, operation, context, instructions, config, metadata):
        assert operation == "report"
        assert context == {
            "level": "B1", "status": "supported", "modules": [], "reasons": [],
            "difficulty": breakdown,
        }
        assert config.endpoint == "https://api.gapgpt.ir/v1/chat/completions"
        assert config.model == "gpt-6-luna"
        assert not config.web_search
        assert "empty resources list" in instructions
        return {
            "summary": "You located key details.",
            "strengths": [],
            "next_steps": ["Compare the claims in two short passages."],
            "resources": [
                {"title": "Unverified lesson", "url": "https://example.org", "practice": "Read"}
            ],
        }, config.model, {}

    monkeypatch.setattr(reports, "complete", complete)
    feedback = reports.generate(result, breakdown)
    assert feedback.next_steps == ["Compare the claims in two short passages."]
    assert feedback.resources == []
    assert result["level"] == "B1"


def test_feedback_citations_are_required_and_preserved_in_stream():
    import json

    from app.assessment.reading.reports import validated_feedback
    from app.assessment.text_ai.transport import _chat_events

    url = "https://example.org/practice"
    value = dict(
        summary="Summary",
        strengths=[],
        next_steps=["Try this"],
        resources=[dict(title="Lesson", url=url, practice="Read")],
    )
    annotation = dict(type="url_citation", url_citation=dict(url=url))
    event = {"choices": [{"delta": {"annotations": [annotation]}}]}
    wire = b"data: " + json.dumps(event).encode() + b"\n\ndata: [DONE]\n"
    assert json.loads(_chat_events(wire, 10000))["choices"][0]["message"]["annotations"] == [
        annotation
    ]
    assert validated_feedback(value, [url]).resources[0].url == url
    with pytest.raises(ValueError):
        validated_feedback(value, [url + "-other"])
    value["resources"][0]["url"] = "javascript:alert(1)"
    with pytest.raises(ValueError):
        validated_feedback(value, ["javascript:alert(1)"])


def test_adaptive_bank_wait_resumes_without_starting_timer(timed, monkeypatch):
    client, db = timed
    monkeypatch.setenv("READING_TIMED_SKILL", "2.2.0")
    get_settings.cache_clear()
    attempt = start(client, make_profile(client))
    assert assign(client, attempt, 4).status_code == 422
    pending = assign(client, attempt, 1)
    assert pending.status_code == 202 and pending.headers["Retry-After"] == "15"
    reading = pending.json()["reading"]
    assert reading["waiting_for_content"] and reading["deadline_at"] is None
    stock(db, "screening")
    ready = assign(client, attempt, 1)
    assert ready.status_code == 200 and not ready.json()["reading"]["waiting_for_content"]
    assert ready.json()["reading"]["state"] == "ready_to_start"
