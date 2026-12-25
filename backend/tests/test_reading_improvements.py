from copy import deepcopy

import psycopg
import pytest
from psycopg.rows import dict_row

from app.assessment.reading import bank
from app.assessment.reading.assembly import PassageRefs, _evidence, assemble_review
from app.assessment.reading.bank import _paragraph_schema
from app.assessment.reading.contracts import PublicModule, ReviewFinding
from app.assessment.reading.decisions import (
    FindingRef,
    ProgressTracker,
    acceptance,
    difficulty_verdict_issue,
    review_contract_issues,
)
from app.assessment.reading.defects import Defect, FailureCategory, Severity
from app.assessment.reading.diagnostics import summarize
from app.assessment.reading.draft_contracts import ReviewDraft, TextEvidence
from app.assessment.reading.draft_contracts_v3 import Finding, Review
from app.assessment.reading.fixtures import blind_draft
from app.migrate import migrate
from reading_fixtures import FakeProvider
from app.assessment.reading.profiles import MODERN, for_skill
from app.assessment.reading.sentences import sentence_index
from app.assessment.reading.validation import validate_review
from app.config import get_settings


def test_profiles_and_categories_are_explicit():
    assert for_skill("2.6.0") is MODERN
    assert for_skill("2.5.0") is not MODERN
    assert not MODERN.per_paragraph_word_limits
    defect = Defect("provider_transport", "timeout")
    assert defect.classified().category is FailureCategory.EXECUTION
    assert defect.record()["category"] == "execution"


def test_minor_warns_but_blocks_only_major_and_critical():
    minor = FindingRef("review_style", "q1", "minor")
    assert acceptance([minor])["accepted"] is True
    for severity in ("major", "critical"):
        decision = acceptance([FindingRef("review_clarity", "q1", severity)])
        assert decision["accepted"] is False


def test_unsubstantiated_difficulty_is_a_contract_failure():
    assert difficulty_verdict_issue(False, []) == "unsubstantiated_difficulty"
    assert difficulty_verdict_issue(False, [{"dimension": "style", "severity": "major"}])
    explained = [{
        "dimension": "difficulty", "severity": "major", "reason": "tests literal lookup",
        "affected": ["q1"], "scope": "question", "intended_difficulty": "C1",
        "estimated_difficulty": "A2", "reading_operation": "literal retrieval",
    }]
    assert difficulty_verdict_issue(False, explained) is None
    assert review_contract_issues([{"dimension": "difficulty", "severity": "major", "affected": ["q1"], "reason": "x"}]) == ["difficulty_actionability"]


def test_sentence_ids_resolve_to_canonical_spans():
    paragraphs = {
        "a": {"id": "pa", "text": "The garden opened in May. Twelve people helped."},
        "b": {"id": "pb", "text": "The council funded it."},
    }
    refs = PassageRefs({"id": "passage"}, paragraphs)
    refs.sentences = sentence_index({key: value["text"] for key, value in paragraphs.items()})
    evidence = _evidence(TextEvidence(sentence_ids=["a2"]), refs, "ns", "label")
    span = evidence["anchors"][0]
    assert span["text"] == "Twelve people helped."
    assert span["paragraph_id"] == "pa"
    assert paragraphs["a"]["text"][span["start"]:span["end"]] == span["text"]
    with pytest.raises(Exception):
        _evidence(TextEvidence(sentence_ids=["a9"]), refs, "ns", "label")


def test_reviewer_fallback_is_not_independent_evidence(monkeypatch):
    from test_reading_drafts import investigation_fixture
    from app.assessment.reading.assembly import assemble, slot_table

    ctx, allocations, slots, _, draft = investigation_fixture("en", "B2", 4, monkeypatch)
    result = assemble(draft, ctx, slots, "fallback")
    raw = blind_draft(draft)
    unit = next(item for item in raw["units"] if item.get("evidence", {}).get("anchors"))
    unit["evidence"] = {"kind": "text", "anchors": [{"paragraph": "a", "text": "phrase absent from the passage entirely"}]}
    draft_review = ReviewDraft.model_validate(raw)
    provenance = {}
    review = assemble_review(draft_review, result, evidence_provenance=provenance)
    assert "generator_fallback" in provenance.values()
    assert not any(
        unit_id != next(k for k, v in provenance.items() if v == "generator_fallback")
        and source == "generator_fallback"
        for unit_id, source in provenance.items()
    )
    assert acceptance([], evidence_sources=provenance)["accepted"] is False
    with pytest.raises(Exception):
        assemble_review(
            draft_review, result, strict_evidence=True, evidence_provenance={}
        )


def test_severity_review_accepts_minor_and_rejects_major(monkeypatch):
    from test_reading_drafts import investigation_fixture
    from app.assessment.reading.assembly import assemble, slot_table

    ctx, _, slots, _, draft = investigation_fixture("en", "B2", 4, monkeypatch)
    result = assemble(draft, ctx, slots, "severity")
    candidate = result.candidate.model_copy(update={"skill_version": "2.6.0"})
    base = assemble_review(ReviewDraft.model_validate(blind_draft(draft)), result)
    provenance = [{"unit_id": unit.unit_id, "source": "reviewer_selected"} for unit in base.units]
    unit_id = base.units[0].unit_id
    review = base.model_copy(update={
        "contract_version": "2.6.0",
        "evidence_provenance": provenance,
        "findings": [ReviewFinding(
            dimension="clarity", affected_ids=[unit_id], reason="slightly awkward", severity="minor"
        )],
    })
    warnings = []
    validate_review(candidate, review, warnings=warnings)
    assert warnings == ["review_clarity"]
    review = review.model_copy(update={"findings": [review.findings[0].model_copy(update={"severity": "major"})]})
    with pytest.raises(Exception):
        validate_review(candidate, review, warnings=[])


def test_wrong_answer_never_passes_even_with_warnings(monkeypatch):
    from test_reading_drafts import investigation_fixture
    from app.assessment.reading.assembly import assemble
    from app.assessment.reading.validation import validate_evidence

    ctx, _, slots, _, draft = investigation_fixture("en", "B2", 4, monkeypatch)
    result = assemble(draft, ctx, slots, "wrong")
    candidate = result.candidate.model_copy(update={"skill_version": "2.6.0"})
    review = assemble_review(ReviewDraft.model_validate(blind_draft(draft)), result)
    unit = next(u for u in review.units if isinstance(u.answer, str) and u.answer)
    wrong = "definitely-wrong-answer"
    review = review.model_copy(update={
        "contract_version": "2.6.0",
        "evidence_provenance": [{"unit_id": u.unit_id, "source": "reviewer_selected"} for u in review.units],
        "units": [
            u.model_copy(update={"answer": wrong}) if u.unit_id == unit.unit_id else u
            for u in review.units
        ],
    })
    with pytest.raises(Exception, match="review_disagreement"):
        validate_review(candidate, review, warnings=[])


def test_progress_detection_stops_repeating_same_repair():
    tracker = ProgressTracker(repeat_before_regenerate=2)
    signature = ("educational", "review_clarity", "q1")
    assert not tracker.observe(signature)
    assert not tracker.observe(signature)
    assert tracker.observe(signature)


def test_diagnostics_distinguish_first_pass_and_recovery():
    base = {
        "status": "accepted",
        "provenance": {
            "acceptance": {"first_pass": True}, "call_counts": {"passage": 1, "questions": 1, "review": 1},
            "trace_time_to_complete_ms": 100, "recovery_events": [],
        },
    }
    repaired = deepcopy(base)
    repaired["provenance"]["acceptance"]["first_pass"] = False
    repaired["provenance"]["recovery_events"] = [{
        "category": "contract", "operation": "review", "recovery": "normalize_or_retry_contract"
    }]
    repaired["provenance"]["call_counts"]["review"] = 2
    summary = summarize([base, repaired])
    assert summary["first_pass_accepted"] == 1
    assert summary["review_contract_failure_rate"] == 0.5
    assert summary["average_llm_calls_per_accepted"] == 3.5


def test_260_modern_profile_all_flags():
    profile = for_skill("2.6.0")
    assert profile is MODERN
    assert not profile.per_paragraph_word_limits
    assert profile.require_sentence_ids
    assert profile.severity_findings
    assert profile.independent_evidence
    assert profile.preserve_candidate_on_review_failure
    assert profile.difficulty_requires_finding
    assert profile.max_review_attempts == 3
    assert profile.max_refinements == 3
    assert profile.repeat_before_regenerate == 2
    assert for_skill("2.5.0") is not MODERN


def test_260_paragraph_schema_enforces_counts_not_per_paragraph_regex():
    props = {"paragraphs": {}}
    definitions = {"DraftParagraph": {"properties": {"text": {"type": "string"}}}}
    passage = {"word_budget": [100, 200], "paragraphs": {"max": 3}}
    _paragraph_schema(props, definitions, passage, list("abc"), word_pattern=False)
    assert props["paragraphs"]["minItems"] == 3
    assert props["paragraphs"]["maxItems"] == 3
    assert "pattern" not in props["paragraphs"]["items"]["properties"]["text"]
    # word_pattern=True restores the legacy per-paragraph word regex
    props2 = {"paragraphs": {}}
    _paragraph_schema(props2, definitions, passage, list("abc"), word_pattern=True)
    assert "pattern" in props2["paragraphs"]["items"]["properties"]["text"]


def test_260_legacy_difficulty_fit_needs_structured_finding():
    # A bare difficulty_fit=false with no finding is a contract issue, not an
    # educational rejection.
    assert difficulty_verdict_issue(False, []) == "unsubstantiated_difficulty"
    # A legacy finding lacking severity is accepted when it carries reason +
    # affected targets and no explicit minor severity.
    assert difficulty_verdict_issue(
        False, [{"dimension": "difficulty", "reason": "x", "affected": ["q1"]}]
    ) is None
    # An explicit minor severity is advisory, not accepted as a blocker.
    assert difficulty_verdict_issue(
        False, [{"dimension": "difficulty", "severity": "minor", "reason": "x", "affected": ["q1"]}]
    ) == "unsubstantiated_difficulty"
    full = {
        "dimension": "difficulty", "severity": "major", "reason": "x", "affected": ["q1"],
        "scope": "question", "intended_difficulty": "C1", "estimated_difficulty": "A2",
        "reading_operation": "literal retrieval",
    }
    assert difficulty_verdict_issue(False, [full]) is None
    # A non-difficulty finding cannot satisfy a difficulty veto.
    assert difficulty_verdict_issue(
        False, [{"dimension": "clarity", "severity": "major", "reason": "x", "affected": ["q1"]}]
    ) == "unsubstantiated_difficulty"


def test_260_validate_review_blocks_unverified_evidence(monkeypatch):
    from test_reading_drafts import investigation_fixture
    from app.assessment.reading.assembly import assemble, assemble_review

    ctx, _, slots, _, draft = investigation_fixture("en", "B2", 1, monkeypatch)
    result = assemble(draft, ctx, slots, "generate-260")
    candidate = result.candidate.model_copy(update={"skill_version": "2.6.0"})
    base = assemble_review(ReviewDraft.model_validate(blind_draft(draft)), result)
    prov = [{"unit_id": u.unit_id, "source": "generator_fallback"} for u in base.units]
    review = base.model_copy(update={"contract_version": "2.6.0", "evidence_provenance": prov})
    with pytest.raises(Exception, match="review_unverified_evidence"):
        validate_review(candidate, review, warnings=[])


def test_260_minor_difficulty_finding_needs_no_blocking_metadata():
    minor = Finding(
        dimension="difficulty",
        severity="minor",
        affected=["q1"],
        reason="slightly steeper than the intended level",
    )
    assert minor.scope is None
    assert review_contract_issues([minor.model_dump()]) == []
    with pytest.raises(Exception):
        Finding(
            dimension="difficulty",
            severity="major",
            affected=["q1"],
            reason="too hard for the intended level",
        )
    assert review_contract_issues(
        [{
            "dimension": "difficulty",
            "severity": "major",
            "affected": ["q1"],
            "reason": "too hard",
        }]
    ) == ["difficulty_actionability"]


def test_260_review_repair_accepts_finding_aliases_and_severity_case():
    raw = {
        "units": [],
        "findings": [{
            "dimension": "clarity",
            "severity": " Minor ",
            "affected_ids": ["q-a-1"],
            "evidence_ids": ["e1"],
            "reason": "slightly awkward",
            "extra": "ignored",
        }],
    }
    repaired = bank._repair_draft(raw, {"questions": []})
    finding = repaired["findings"][0]
    assert finding["affected"] == ["q-a-1"]
    assert finding["evidence"] == ["e1"]
    assert finding["severity"] == "minor"
    assert Finding.model_validate(finding).severity == "minor"


def test_260_advisory_quality_and_minor_findings_never_block(monkeypatch):
    from test_reading_drafts import investigation_fixture
    from app.assessment.reading.assembly import assemble, assemble_review

    ctx, _, slots, _, draft = investigation_fixture("en", "B2", 1, monkeypatch)
    result = assemble(draft, ctx, slots, "advisory")
    candidate = result.candidate.model_copy(update={"skill_version": "2.6.0"})
    base = assemble_review(ReviewDraft.model_validate(blind_draft(draft)), result)
    provenance = [
        {"unit_id": unit.unit_id, "source": "reviewer_selected"} for unit in base.units
    ]
    unit_id = base.units[0].unit_id
    review = base.model_copy(update={
        "contract_version": "2.6.0",
        "evidence_provenance": provenance,
        "quality": base.quality.model_copy(update={"cefr_plausible": False}),
        "findings": [
            ReviewFinding(
                dimension="difficulty",
                affected_ids=[unit_id],
                reason="slightly steep",
                severity="minor",
            )
        ],
    })
    # Direct validation without a warning collector still treats minority as
    # advisory; only blocking findings and core validity gates reject.
    validate_review(candidate, review)


def test_260_absence_evidence_needs_every_paragraph_not_fixed_order():
    from app.assessment.reading.contracts import (
        Evidence,
        Option,
        Options,
        Paragraph,
        Passage,
        TrueFalseNotGiven,
    )
    from app.assessment.reading.validation import validate_evidence

    passage = Passage(
        id="p1",
        ordinal=1,
        target_band="B2",
        genre="article",
        topic="Gardens",
        reading_purpose="main_idea",
        title=None,
        word_count=4,
        paragraphs=[
            Paragraph(id="pa", text="First one."),
            Paragraph(id="pb", text="Second one."),
        ],
    )
    unit = TrueFalseNotGiven(
        id="u1",
        passage_id="p1",
        target_band="B2",
        competency="R02",
        prompt="Decide whether the claim is given.",
        family="TRUE_FALSE_NOT_GIVEN",
        response=Options(
            options=[
                Option(id="TRUE", text="True"),
                Option(id="FALSE", text="False"),
                Option(id="NOT_GIVEN", text="Not given"),
            ]
        ),
    )
    evidence = Evidence(
        anchors=[],
        searched_paragraph_ids=["pb", "pa"],
        support_absent="No paragraph states it.",
        contradiction_absent="No paragraph contradicts it.",
    )
    validate_evidence(evidence, "NOT_GIVEN", unit, passage)


def test_260_review_pending_preserved_on_reviewer_failure(database, monkeypatch):
    monkeypatch.setenv("READING_TIMED_SKILL", "2.6.0")
    monkeypatch.setenv("READING_DIAGNOSTIC_V3_ENABLED", "true")
    get_settings.cache_clear()
    migrate(database)
    # Generation succeeds; the first review response fails schema validation,
    # so the modern profile preserves the candidate as review_pending.
    provider = FakeProvider(seed=1, defects=[None, "malformed"])
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        result = bank.generate(db, "en", "B2", provider, fixture=True)
        assert result.reasons and "review_pending" in result.reasons
        row = db.execute(
            """SELECT status, provenance, blind_review FROM reading_modules
               WHERE language='en' AND blueprint_id='B2'
               ORDER BY generated_at DESC LIMIT 1"""
        ).fetchone()
        assert row is not None
        # The 008 trigger permits validating -> validating/rejected/accepted only,
        # so a preserved review failure stays validating with the outcome recorded.
        assert row["status"] == "validating"
        assert row["provenance"]["outcome"] == "review_pending"
        assert row["blind_review"] is not None
        assert row["blind_review"]["status"] == "inconclusive"
        assert "failure" in row["blind_review"]
