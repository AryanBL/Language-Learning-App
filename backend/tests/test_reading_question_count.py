"""Offline regression coverage for preferred and reduced Reading allocations."""

import psycopg
import pytest
from psycopg.rows import dict_row
from test_reading_attempt_logging import Content, journal_events, read_journal, root
from test_reading_reviewer_refinement import RecordingBank

from app.assessment.reading import bank, preflight
from app.assessment.reading.fixtures import blind_draft
from app.assessment.text_ai.configuration import ProviderError
from app.migrate import migrate


class CompactContent(Content):
    def __init__(self, level, initial_count, scenario):
        super().__init__()
        self.scenario = scenario
        removable = {
            "B2": ("o-02", "o-03", "o-05"),
            "C1": ("o-02", "o-10", "o-03"),
        }
        self.omitted = {"o-11", *removable[level][:10 - initial_count]}
        self.supplement = []
        self.authored_slots = []
        self.reviewed_slots = []

    def complete(self, schema, operation, data, system):
        payload, model, usage = super().complete(schema, operation, data, system)
        stage = data.get("segment", operation)
        if stage == preflight.PLANNING:
            if "allocation_feedback" in data and self.scenario == "reach-ten":
                payload["opportunities"] = self.supplement
                self.supplement = []
            elif "allocation_feedback" not in data:
                self.supplement = [row for row in payload["opportunities"] if row["id"] == "o-02"]
                payload["opportunities"] = [
                    row for row in payload["opportunities"] if row["id"] not in self.omitted
                ]
        if stage == "questions":
            self.authored_slots = [row["slot"] for row in data["slots"][0]["questions"]]
            if self.scenario == "missing":
                payload["questions"].pop()
            if self.scenario == "extra":
                payload["questions"].append({**payload["questions"][0], "slot": "q-a-9"})
        if stage == "review":
            self.reviewed_slots.append([row["slot"] for row in data["public"]["questions"]])
            first = len(self.reviewed_slots) == 1
            if self.scenario == "interrupted" and first:
                raise ProviderError("configuration")
            if self.scenario == "disagreement":
                payload = blind_draft(self.fixture.draft, public=data["public"], disagreement=True)
            if self.scenario == "repair" and first:
                unit = payload["units"][0]
                slot = unit["question"]
                unit.clear()
                unit.update(question=slot, family="UNSOLVED", reason="ambiguous",
                            explanation="The phrasing admits two interpretations.")
        if stage == "refine":
            assert data["repair_scope"] == [self.authored_slots[0]]
            patch, = payload["questions"].values()
            patch["prompt"] += " Use the opening paragraph."
        return payload, model, usage


@pytest.mark.parametrize("level", ["B2", "C1"])
@pytest.mark.parametrize(("initial_count", "scenario", "expected"), [
    (10, "qualified", 10), (9, "qualified", 9), (8, "qualified", 8),
    (9, "reach-ten", 10), (7, "qualified", None),
])
def test_prefer_ten_then_fall_back_to_the_largest_legal_allocation(
    level, initial_count, scenario, expected,
):
    content, store = CompactContent(level, initial_count, scenario), RecordingBank()
    result = bank.generate(store, "en", level, content, fixture=True)
    if expected is None:
        assert result.reasons == ("no_feasible_allocation",)
        assert not result.module_id and not content.authored_slots
        return
    assert result.module_id, result.reasons
    frozen = store.rows[result.module_id]["provenance"]["review_input"]
    assert content.authored_slots == [f"q-a-{i}" for i in range(1, expected + 1)]
    assert content.reviewed_slots == [content.authored_slots]
    assert len(frozen["preparation"]["selected"]) == expected
    assert len(store.accepted[0]["scoring_units"]) == expected
    assert content.calls.count(preflight.PLANNING) == (1 if initial_count == 10 else 2)
    assert "length_repair" not in content.calls
    (journal, _), = read_journal(root())
    event = next(e["data"] for e in journal_events(journal) if e["event"] == "allocation-succeeded")
    assert (event["minimum_count"], event["selected_count"], event["preferred_count"]) == (
        8, expected, 10,
    )
    assert bool(event["fallback_reason"]) == (expected < 10)


@pytest.mark.parametrize("scenario", ["missing", "extra", "disagreement", "repair", "interrupted"])
def test_shorter_allocation_freezes_slots_through_review_and_recovery(scenario, monkeypatch):
    if scenario == "disagreement":
        monkeypatch.setenv("READING_QUESTION_REFINEMENTS", "0")
    content, store = CompactContent("B2", 8, scenario), RecordingBank()
    result = bank.generate(store, "en", "B2", content, fixture=True)
    assert len(content.authored_slots) == 8
    if scenario in {"missing", "extra"}:
        assert not result.module_id and not content.reviewed_slots
        assert result.reasons[-1] == "schema_validation"
        return
    if scenario == "disagreement":
        assert not result.module_id and result.reasons[-1] == "review_disagreement"
        return
    if scenario == "interrupted":
        assert result.reasons[-1] == "review_pending"
        module_id, = store.rows
        result = bank.resume_review(store, module_id, content)
    assert result.module_id, result.reasons
    assert content.reviewed_slots == [content.authored_slots] * 2
    assert len(store.accepted[0]["scoring_units"]) == 8
    assert content.calls.count("refine") == int(scenario == "repair")


def test_empty_revision_stops_instead_of_repeating_the_same_deficit():
    class EmptyRevision(CompactContent):
        def complete(self, schema, operation, data, system):
            payload, model, usage = super().complete(schema, operation, data, system)
            if data.get("segment") == preflight.PLANNING and "allocation_feedback" in data:
                payload["opportunities"] = []
            return payload, model, usage

    content, store = EmptyRevision("B2", 7, "qualified"), RecordingBank()
    result = bank.generate(store, "en", "B2", content, fixture=True)
    assert not result.module_id and result.reasons == ("no_feasible_allocation",)
    # A revision that proposes nothing leaves the same deficit, so the loop stops
    # after one rather than spending the next planning call on an identical ask.
    assert content.calls.count(preflight.PLANNING) == 2
    ((path, _),) = read_journal(root())
    row = next(event["data"] for event in journal_events(path)
               if event["event"] == "recovery-skipped"
               and event["data"]["operation"] == "combined-opportunity-revision")
    assert row["reason"] == "revision_added_no_opportunities"
    assert row["deficits"]["question_shortfall"] > 0


@pytest.mark.parametrize("bypass", [False, True])
def test_tight_budget_allows_authoring_with_or_without_blind_review(monkeypatch, bypass):
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "6")
    monkeypatch.setenv("READING_INDEPENDENT_REVIEW_ENABLED", str(not bypass))
    content, store = CompactContent("B2", 8, "qualified"), RecordingBank()
    result = bank.generate(store, "en", "B2", content, fixture=True)
    assert result.module_id, result.reasons
    expected_calls = ["passage", *preflight.STAGES, "questions"]
    if not bypass:
        expected_calls.append("review")
    assert content.calls == expected_calls
    stages = store.rows[result.module_id]["provenance"]["stages"]
    assert (stages.get("blind_review") == "bypassed") is bypass
    assert len(store.accepted[0]["scoring_units"]) == 8


def test_interrupted_candidate_keeps_its_blind_review_setting(database, monkeypatch):
    class Interrupted(BaseException):
        pass

    def interrupt(_assembly):
        raise Interrupted

    content = CompactContent("B2", 8, "qualified")
    migrate(database)
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        with monkeypatch.context() as settings:
            settings.setenv("READING_INDEPENDENT_REVIEW_ENABLED", "false")
            settings.setattr(bank, "_bypass_blind_review", interrupt)
            with pytest.raises(Interrupted):
                bank.generate(db, "en", "B2", content, fixture=True)

        monkeypatch.setenv("READING_INDEPENDENT_REVIEW_ENABLED", "true")
        bank.get_settings.cache_clear()
        module_id = str(db.execute("SELECT id FROM reading_modules").fetchone()["id"])
        calls_before_resume = list(content.calls)
        result = bank.resume_review(db, module_id, content)
        assert result.module_id == module_id, result.reasons
        row = db.execute("SELECT status, provenance FROM reading_modules").fetchone()

    assert row["status"] == "accepted"
    assert row["provenance"]["stages"]["blind_review"] == "bypassed"
    assert "review" not in calls_before_resume
    assert content.calls == calls_before_resume
