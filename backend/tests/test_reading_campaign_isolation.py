import asyncio
import json
from contextlib import contextmanager, nullcontext
from copy import deepcopy
from threading import Barrier, Event, Lock
from types import SimpleNamespace
from uuid import UUID

import pytest
from test_reading_attempt_logging import Content, read_journal, root
from test_reading_reviewer_refinement import RecordingBank

from app.assessment.reading import bank, diagnostic, ledger, reliability
from app.assessment.reading.assembly import identifier
from app.assessment.reading.fixtures import ReadingFixture
from app.assessment.text_ai.configuration import ProviderError
from app.config import get_settings


class CampaignBank(RecordingBank):
    def execute(self, query, params=()):
        result = super().execute(query, params)
        if "INSERT INTO reading_modules" in query:
            self.rows[params[0]].update(
                id=params[0], status="candidate", provenance=deepcopy(params[-1].obj),
                candidate=None, public_module=None, blind_review=None, frozen_keys=None,
            )
        elif "SET status='accepted'" in query:
            self.rows[params[-1]].update(
                status="accepted", public_module=deepcopy(params[0].obj),
                frozen_keys=deepcopy(params[1].obj),
            )
        elif "SET status='rejected'" in query:
            self.rows[params[-1]].update(status="rejected", provenance=deepcopy(params[0].obj))
        elif "SET provenance=" in query:
            self.rows[params[-1]]["provenance"] = deepcopy(params[0].obj)
        elif "SET blind_review=" in query:
            self.rows[params[-1]]["blind_review"] = deepcopy(params[0].obj)
        elif query.startswith("SELECT * FROM reading_modules ORDER BY"):
            result.fetchall = lambda: list(self.rows.values())
        return result


@pytest.mark.parametrize("storage", ["memory", "postgres"])
@pytest.mark.parametrize("b2", ["approved", "timeout", "cancelled"])
def test_campaign_isolates_both_full_lifecycles(storage, b2, request, monkeypatch, tmp_path):
    dsn = request.getfixturevalue("database") if storage == "postgres" else "test-dsn"
    for role in ("GENERATION", "REVIEW", "REFINEMENT"):
        monkeypatch.setenv(f"READING_{role}_PROVIDER", "openai")
        monkeypatch.setenv(f"READING_{role}_MODEL", "gpt-4.1-mini")
    secret = "campaign-offline-secret"
    monkeypatch.setenv("OPENAI_API_KEY", secret)
    monkeypatch.setenv("READING_CUSTOM_RETRY_BASE_SECONDS", "0")
    monkeypatch.setenv("READING_PROVIDER_FAILURE_THRESHOLD", "10")
    monkeypatch.setenv("READING_GENERATION_CONCURRENCY", "2")
    get_settings.cache_clear()

    cancel = Event()
    wire_cancelled = Event()
    concurrent_sessions = Barrier(2, timeout=10)
    active_requests = Lock()
    fixture_by_level = {level: ReadingFixture() for level in ("B2", "C1")}
    b2_passage_calls = 0

    if storage == "memory":
        provider_lock = Lock()

        class ProviderConnection:
            closed = False

            def execute(self, query, params):
                if "pg_try_advisory_lock" in query:
                    return SimpleNamespace(
                        fetchone=lambda: {"locked": provider_lock.acquire(blocking=False)},
                    )
                assert "pg_advisory_unlock" in query
                provider_lock.release()
                return None

        monkeypatch.setattr(diagnostic, "disposable_schema", lambda _: nullcontext("provider-dsn"))
        monkeypatch.setattr(diagnostic.psycopg, "connect", lambda *_a, **_kw: nullcontext(
            ProviderConnection(),
        ))
        monkeypatch.setattr(reliability, "acquire", lambda *_a, **_kw: None)
        monkeypatch.setattr(reliability, "report", lambda *_a, **_kw: None)
        def open_bank(_):
            return nullcontext(CampaignBank())
    else:
        open_bank = diagnostic.disposable_bank

    @contextmanager
    def isolated_bank(url):
        with open_bank(url) as db:
            concurrent_sessions.wait()
            yield db

    monkeypatch.setattr(diagnostic, "disposable_bank", isolated_bank)

    async def exchange(config, body, metadata, max_bytes, deadline):
        nonlocal b2_passage_calls
        assert active_requests.acquire(blocking=False), "The shared model lane admitted two calls"
        try:
            packet = json.loads(body["messages"][-1]["content"])
            operation = packet.pop("operation")
            segment = packet.get("segment", operation)
            level = packet["blueprint_id"]
            fixture = fixture_by_level[level]
            metadata.update(request_attempted=True, http_attempts=1)
            if level == "B2" and segment == "passage":
                b2_passage_calls += 1
                if b2 == "cancelled":
                    cancel.set()
                    try:
                        await asyncio.Future()
                    finally:
                        wire_cancelled.set()
                if b2 == "timeout" or b2_passage_calls == 1:
                    raise ProviderError("timeout", metadata={"detail": secret})
            if segment == "passage":
                ctx = bank.load_blueprint_contexts("en", level, "2.6.0")["generate"]
                packet["slots"] = bank.slot_table(ctx, [
                    bank.PassagePlan.model_validate({
                        "genre": next(iter(ctx.blueprint.specs[0].genre_purposes)),
                        "topic": ctx.blueprint.specs[0].allowed_topics[0],
                    }),
                ])
            if segment == "questions":
                packet["frozen_passages"] = [
                    {k: v for k, v in fixture.source["passages"][0].items() if k != "groups"}
                ]
            value = fixture.complete(operation, packet | {"_candidate_id": level})
            response = {
                "id": secret,
                "model": config.model,
                "choices": [{"finish_reason": "stop", "message": {"content": json.dumps(value)}}],
            }
            return 200, json.dumps(response).encode()
        finally:
            active_requests.release()

    monkeypatch.setattr(diagnostic.transport, "_exchange", exchange)
    artifacts = tmp_path / "campaign"
    report = diagnostic.run_campaign(dsn, artifacts, cancel_events={"B2": cancel})
    results = report["sessions"]
    assert concurrent_sessions.n_waiting == 0
    assert report["status"] == ("approved" if b2 == "approved" else "partial_success"), report
    assert report["approved_sessions"] == (2 if b2 == "approved" else 1)
    assert results["C1"]["bank_approval_completed"]
    assert results["B2"]["outcome"] == {
        "approved": "completed_isolated_approval",
        "timeout": "provider_failure",
        "cancelled": "cancelled",
    }[b2]
    assert wire_cancelled.is_set() == (b2 == "cancelled")
    assert results["B2"]["operation_ledger"]["retry_counters"]["transport_retries"] == (
        {"cancelled": 0, "approved": 1, "timeout": 2}[b2]
    )
    assert results["C1"]["operation_ledger"]["retry_counters"]["transport_retries"] == 0

    ids, versions = set(), set()
    for level, result in results.items():
        trace = json.loads((artifacts / result["trace"]).read_text())
        assert trace["blueprint"] == level
        ids.add(UUID(trace["session_id"]))
        ids.update(UUID(candidate_id) for candidate_id in trace["candidate_ids"])
        candidate, = trace["candidates"]
        assert result["blueprint_id"] == level
        assert result["blueprint_version"] == trace["snapshot"]["blueprint_version"] == "2.6.0"
        assert (
            result["blueprint_hash"] == trace["snapshot"]["blueprint_hashes"][level]
            == candidate["blueprint_hash"] == candidate["provenance"]["blueprint_hash"]
            == result["attempts"][0]["blueprint_hash"]
        )
        assert result["blueprint_hash"] in (artifacts / "README.md").read_text()
        assert candidate["provenance"]["session_id"] == trace["session_id"]
        ids.add(UUID(candidate["provenance"]["attempt_log_id"]))
        if result["bank_approval_completed"]:
            public = candidate["public_module"]
            passage, = public["passages"]
            assert passage["title"] == fixture_by_level[level].source["passages"][0]["title"]
            assert len(candidate["frozen_keys"]) == len(public["scoring_units"]) == 10
            assert len(candidate["blind_review"]["units"]) == 10
            assert passage["id"] == identifier(candidate["id"], "passage", "passage-a")
            ids.add(passage["id"])
            plan = candidate["provenance"]["opportunity_plan"]
            assert len(plan["selected"]) == 10
            versions.add(plan["passage_version"])
            assert candidate["provenance"]["stages"]["educational_validation"] == "passed"
        else:
            assert candidate["status"] == "rejected"
            assert candidate["blind_review"] is None
            assert candidate["public_module"] is None
            assert all(exchange["error"] == b2 for exchange in trace["exchanges"])
        assert secret not in (artifacts / result["trace"]).read_text()
        assert result["started"]["timestamp_local"] <= result["completed"]["timestamp_local"]
    assert len(versions) == report["approved_sessions"]
    assert len(ids) == 6 + report["approved_sessions"]
    journals = read_journal(root())
    assert {meta["session_id"] for _, meta in journals} == {
        result["session_id"] for result in results.values()
    }
    assert all(secret not in (path / "README.md").read_text() for path, _ in journals)
    assert json.loads((artifacts / "campaign.json").read_text()) == report
    assert secret not in (artifacts / "README.md").read_text()


def test_campaign_with_no_approved_sessions_reports_failure(monkeypatch, tmp_path):
    controls = {level: Event() for level in ("B2", "C1")}
    for event in controls.values():
        event.set()
    monkeypatch.setattr(diagnostic, "disposable_schema", lambda _: nullcontext("provider-dsn"))
    report = diagnostic.run_campaign("test-dsn", tmp_path / "campaign", cancel_events=controls)
    assert report["status"] == "failed"
    assert report["approved_sessions"] == 0
    assert not report["bank_approval_completed"]
    assert {result["outcome"] for result in report["sessions"].values()} == {"cancelled"}
    assert len({result["session_id"] for result in report["sessions"].values()}) == 2


def test_shared_route_wait_respects_the_waiting_sessions_deadline(monkeypatch):
    remaining = iter([8, 9.95, 10])
    monkeypatch.setattr(reliability, "monotonic", lambda: next(remaining))
    monkeypatch.setattr(reliability, "route_identity", lambda _: "shared-model")
    db = SimpleNamespace(
        execute=lambda *_: SimpleNamespace(fetchone=lambda: {"locked": False}),
    )
    waits = []
    with pytest.raises(ProviderError, match="module_deadline"):
        with reliability.route_claim(db, None, deadline=10, wait=waits.append):
            pytest.fail("A busy route must never admit a request")
    assert waits == pytest.approx([0.1, 0.05])


def test_length_repairs_do_not_consume_candidate_attempts(monkeypatch):
    monkeypatch.setenv("READING_CANDIDATE_ATTEMPTS", "2")
    monkeypatch.setenv("READING_LENGTH_REPAIRS", "2")
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "12")
    store = CampaignBank()

    def underlength(segment, value):
        rows = (
            value["passages"][0]["paragraphs"] if segment == "passage" else value["replacements"]
        )
        for row in rows:
            row["text"] = "Very short."
        return value

    content = Content(underlength)
    result = bank.generate(store, "en", "B2", content, fixture=True)
    assert result.module_id is None and not store.accepted
    assert content.calls == ["passage", "length_repair", "length_repair"] * 2
    accounting = ledger.campaign(list(store.rows.values()))["retry_counters"]
    assert accounting["candidate_attempts"] == 2
    assert accounting["candidate_retries"] == 1
    assert accounting["passage_length_repairs"] == 4
    assert accounting["transport_retries"] == 0
    assert len({row["provenance"]["attempt_log_id"] for row in store.rows.values()}) == 2
    for row in store.rows.values():
        assert row["status"] == "rejected"
        assert row["provenance"]["stages"]["passage_length_check"] == "failed"


def test_candidate_retry_starts_a_fresh_session_and_budget(monkeypatch):
    monkeypatch.setenv("READING_CANDIDATE_ATTEMPTS", "2")
    monkeypatch.setenv("READING_LENGTH_REPAIRS", "2")
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "6")
    store = CampaignBank()
    passages = 0

    def underlength_first(segment, value):
        nonlocal passages
        if segment == "passage":
            passages += 1
        if passages == 1 and segment in {"passage", "length_repair"}:
            rows = (
                value["passages"][0]["paragraphs"]
                if segment == "passage" else value["replacements"]
            )
            for row in rows:
                row["text"] = "Very short."
        return value

    result = bank.generate(
        store, "en", "B2", Content(underlength_first), fixture=True,
    )
    assert result.module_id, result.reasons
    rows = sorted(store.rows.values(), key=lambda row: row["provenance"]["retry_count"])
    assert len(rows) == 2
    first, second = (row["provenance"] for row in rows)
    assert first["session_id"] != second["session_id"]
    assert 0 < first["content_operations"] == first["request_budget_used"] < 6
    assert second["content_operations"] == second["request_budget_used"] == 6
    assert second["budgets"]["operations"] == 6
    journals = {
        metadata["session_id"]: metadata for _, metadata in read_journal(root())
    }
    assert set(journals) == {first["session_id"], second["session_id"]}
    assert (
        journals[second["session_id"]]["parent_attempt_id"]
        == journals[first["session_id"]]["attempt_id"]
    )
