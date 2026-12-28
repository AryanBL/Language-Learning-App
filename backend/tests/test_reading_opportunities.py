from collections import Counter
from copy import deepcopy
from dataclasses import replace
from uuid import UUID

import pytest

from app.assessment.reading import bank, policy_v6, preflight
from app.assessment.reading.allocation import recover_families, validate_revision
from app.assessment.reading.assembly import identifier
from app.assessment.reading.fixtures import ReadingFixture
from app.assessment.reading.sentences import FrozenPassageIndex
from app.config import get_settings


@pytest.mark.parametrize("level", ("B2", "C1"))
def test_opportunities_preserve_weighted_slot_semantics(level):
    ctx = bank.load_blueprint_contexts("en", level, "2.6.0")["generate"]
    for _ in range(10):
        allocations = bank.select_allocations(ctx.blueprint, randomize=True)
        plan, = bank.slot_table(ctx, allocations)
        requirements = preflight.slot_requirements(plan, {"R09": "Combine separated contributions"})
        assert [{key: row[key] for key in slot} for slot, row in
                zip(plan["questions"], requirements, strict=True)] == plan["questions"]
        assert Counter(row["difficulty"] for row in requirements) == policy_v6.QUOTAS[level]
        by_competency = {row["competency"]: row for row in requirements}
        for competency, (scope, phrase) in {
            "R01": ("whole_passage", "central message"),
            "R02": ("opening", "explicitly stated"),
            "R04": ("contextual", "left unstated"),
            "R06": ("target_and_antecedent", "antecedent"),
            "R07": ("whole_passage_search", "attitude"),
            "R08": ("contextual", "claim"),
            "R09": ("cross_paragraph", "separate paragraphs"),
        }.items():
            assert by_competency[competency]["evidence_scope"] == scope
            assert phrase in by_competency[competency]["requirement"]
        assert by_competency["R09"]["reading_operation"] == "Combine separated contributions"
        assert recover_families(ctx.blueprint, allocations, {0}) is None


class OpportunityFixture:
    def __init__(self, mode):
        self.mode = mode
        self.fixture = ReadingFixture()
        self.calls = []

    def complete(self, schema, operation, data, system):
        stage = data.get("segment", operation)
        self.calls.append((stage, deepcopy(data)))
        count = sum(key == stage for key, _ in self.calls)
        if stage == "length_repair":
            audit = data["passage_repair"]
            assert audit["mode"] == "opportunity"
            paragraphs = {p["ref"]: p["text"] for p in data["previous_passages"][0]["paragraphs"]}
            ref = "b" if self.mode == "reference" else "d"
            assert [p["ref"] for p in audit["paragraphs"]] == [ref]
            text = paragraphs[ref] + " In both cases the later account clarified the earlier one."
            if self.mode == "reference":
                text = paragraphs[ref].replace(
                    "It is open.", "It remains open for visitors to consult.",
                )
            if self.mode == "short":
                text = "The case changed."
            if self.mode == "duplicate":
                text = paragraphs["c"]
            return {"replacements": [{"ref": ref, "text": text}]}, "offline", {}
        value = self.fixture.complete(operation, data)
        if stage == "passage" and self.mode == "short":
            paragraph = value["passages"][0]["paragraphs"][4]
            paragraph["text"] = " ".join(paragraph["text"].split()[:-30])
        if stage == preflight.REVIEW and self.mode == "reference" and count == 1:
            value["verdicts"][0].update(verdict="ambiguous", resolved_antecedent=None)
        if stage == preflight.PLANNING and self.mode not in {"clean", "reference"}:
            if count == 1:
                competency = "R02" if self.mode == "allocation" else "R09"
                target = next(row for row in data["slot_requirements"]
                              if row["competency"] == competency)
                row = next(item for item in value["slots"] if item["slot"] == target["slot"])
                row.update(feasible=False, evidence_sentence_ids=[], rationale="Missing support.")
                if self.mode != "allocation":
                    row["repair"] = {
                        "paragraph": "d", "objective": "Add a link to the earlier case.",
                    }
            elif self.mode == "coherence":
                value["coherence_issue"] = "The revision contradicts the preceding paragraph."
            elif self.mode == "stale":
                first = next(packet for key, packet in self.calls if key == preflight.PLANNING)
                value["passage_version"] = first["passage_version"]
            elif self.mode == "stale_ids":
                first = next(packet for key, packet in self.calls if key == preflight.PLANNING)
                stale_id = next(row["id"] for row in first["sentence_index"]
                                if row["paragraph"] == "d")
                value["slots"][0]["evidence_sentence_ids"] = [stale_id]
        if stage == "review":
            assert not {"slot_feasibility", "approved_references", "private_answers"} & data.keys()
            assert all(not {"answer", "justification", "evidence"} & q.keys()
                       for q in data["public"]["questions"])
        return value, "offline", {}


def run_module(db, level, mode, monkeypatch):
    monkeypatch.setenv("READING_SIMILARITY_ENABLED", "false")
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "7")
    if mode == "budget":
        monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "5")
    get_settings.cache_clear()
    content = OpportunityFixture(mode)
    result = bank.generate(
        db, "en", level, content, fixture=True, candidate_id_factory=lambda: UUID(int=175),
    )
    return result, content.calls


@pytest.mark.parametrize("level", ("B2", "C1"))
@pytest.mark.parametrize("mode", ("clean", "repair"))
def test_offline_lifecycle_approves_only_after_full_feasibility(
    configured_reading_site, monkeypatch, level, mode,
):
    _, db = configured_reading_site
    result, calls = run_module(db, level, mode, monkeypatch)
    assert result.module_id, result.reasons
    expected = ["passage", preflight.PLANNING]
    if mode == "repair":
        expected += ["length_repair", preflight.PLANNING]
    assert [stage for stage, _ in calls] == [*expected, preflight.REVIEW, "questions", "review"]
    generation = calls[0][1]
    first = calls[1][1]
    assert generation["passage_plan"]["level"] == level
    assert generation["passage_plan"]["target_words"] == 675
    assert generation["passage_plan"]["required_opportunities"] == first["slot_requirements"]
    assert "entry in required_opportunities" in bank._segment_prompt("passage", generation)
    approved = db.execute(
        "SELECT status, public_module, provenance FROM reading_modules WHERE id=%s",
        (result.module_id,),
    ).fetchone()
    assert approved["status"] == "accepted"
    stored = approved["provenance"]["review_input"]
    question_packet = calls[-2][1]
    final_passage = question_packet["frozen_passages"][0]
    restored = FrozenPassageIndex.restore(final_passage, stored["preparation"])
    assert restored.version == question_packet["passage_version"]
    public_passage, = approved["public_module"]["passages"]
    assert public_passage["id"] == identifier(result.module_id, "passage", restored.slot)
    assert [row["id"] for row in public_passage["paragraphs"]] == [
        identifier(result.module_id, "para", restored.slot, ref) for ref in restored.paragraphs
    ]
    assert 600 <= public_passage["word_count"] <= 750
    assert len(approved["public_module"]["scoring_units"]) == 10
    assert approved["provenance"]["stages"]["bank_acceptance"] == "passed"
    if mode == "repair":
        original = FrozenPassageIndex.restore(first["frozen_passages"][0], first)
        assert original.slot == restored.slot and original.title == restored.title
        assert list(original.paragraphs) == list(restored.paragraphs)
        assert restored.version != original.version
        for key in original.paragraphs.keys() - {"d"}:
            assert original.paragraphs[key] == restored.paragraphs[key]
        for key, row in original.sentences.items():
            if row.paragraph == "d":
                assert key not in restored.sentences
            else:
                assert restored.sentences[key] == row
        assert all(ref in restored.sentences for record in stored["preparation"]["feasibility"]
                   for ref in record["evidence_sentence_ids"])
        with pytest.raises(ValueError, match="passage_version_mismatch"):
            FrozenPassageIndex.restore(final_passage, first)


@pytest.mark.parametrize(("mode", "reason"), [
    ("short", "passage_length"), ("duplicate", "repeated_paragraph"),
    ("coherence", "passage_coherence"), ("stale", "passage_version_mismatch"),
    ("stale_ids", "infeasible_question_slot"),
    ("budget", "infeasible_question_slot"),
])
def test_failed_recovery_never_reaches_question_generation(
    configured_reading_site, monkeypatch, mode, reason,
):
    _, db = configured_reading_site
    result, calls = run_module(db, "B2", mode, monkeypatch)
    assert not result.module_id and result.reasons == (reason,)
    stages = [stage for stage, _ in calls]
    assert "questions" not in stages and "review" not in stages
    assert ("length_repair" not in stages) == (mode == "budget")


def test_ambiguous_reference_is_rechecked_after_scoped_revision(
    configured_reading_site, monkeypatch,
):
    _, db = configured_reading_site
    monkeypatch.setenv("READING_SIMILARITY_ENABLED", "false")
    monkeypatch.setenv("READING_MAX_CALLS_PER_MODULE", "8")
    get_settings.cache_clear()
    provider = OpportunityFixture("reference")
    result = bank.generate(db, "en", "B2", provider, fixture=True)
    assert result.module_id, result.reasons
    assert [stage for stage, _ in provider.calls] == [
        "passage", preflight.PLANNING, preflight.REVIEW, "length_repair", preflight.PLANNING,
        preflight.REVIEW, "questions", "review",
    ]
    reviews = [data for stage, data in provider.calls if stage == preflight.REVIEW]
    assert reviews[0]["passage_version"] != reviews[1]["passage_version"]
    assert reviews[0]["reference_candidates"][0]["target"]["sentence_id"] == "b2"
    assert reviews[1]["reference_candidates"][0]["target"]["sentence_id"].startswith("b2-")


def test_allocation_recovery_uses_allowed_family_for_entire_block(
    configured_reading_site, monkeypatch,
):
    # The shipped blueprints pin each family. Give this test blueprint one legal alternative.
    _, db = configured_reading_site
    load = bank.load_blueprint_contexts

    def load_with_alternative(*args, **kwargs):
        contexts = load(*args, **kwargs)
        ctx = contexts["generate"]
        bp = ctx.blueprint
        spec, = bp.passage_specs
        spec.blocks[0] = "short/sentence:02,02"
        spec.family_max_units_per_passage["SENTENCE_COMPLETION"] = 4
        spec.extractive_max_words["SENTENCE_COMPLETION"] = 4
        contexts["generate"] = replace(ctx, _blueprint_json=bp.model_dump_json())
        return contexts

    monkeypatch.setattr(bank, "load_blueprint_contexts", load_with_alternative)
    ctx = load_with_alternative("en", "B2", "2.6.0")["generate"]
    original = bank.select_allocations(ctx.blueprint)
    revised = recover_families(ctx.blueprint, original, {0})
    assert revised is not None
    validate_revision(ctx.blueprint, revised)
    assert revised[0].families[:2] == ["SENTENCE_COMPLETION"] * 2
    assert revised[0].families[2:] == original[0].families[2:]
    assert revised[0].competencies == original[0].competencies
    assert (revised[0].topic, revised[0].genre) == (original[0].topic, original[0].genre)
    monkeypatch.setattr(bank, "select_allocations", lambda *_args, **_kw: original)
    result, calls = run_module(db, "B2", "allocation", monkeypatch)
    assert result.module_id, result.reasons
    assert [stage for stage, _ in calls] == [
        "passage", preflight.PLANNING, preflight.PLANNING, preflight.REVIEW, "questions", "review",
    ]
    before, after = calls[1][1], calls[2][1]
    assert before["passage_version"] == after["passage_version"]
    assert before["sentence_index"] == after["sentence_index"]
    row = db.execute("SELECT provenance FROM reading_modules WHERE id=%s", (result.module_id,))
    provenance = row.fetchone()["provenance"]
    changes = provenance["allocation_recovery"]
    assert len(changes) == 2
    assert all(change["original"]["family"] == "SHORT_ANSWER" for change in changes)
    assert all(change["replacement"]["family"] == "SENTENCE_COMPLETION" for change in changes)
    assert provenance["review_input"]["allocations"] == [row.model_dump() for row in revised]
