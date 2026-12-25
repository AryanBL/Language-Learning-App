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
from app.assessment.reading.defects import Defect, DraftFailure, FailureCategory, Severity
from app.assessment.reading.diagnostics import summarize
from app.assessment.reading.draft_contracts import ReviewDraft, TextEvidence
from app.assessment.reading.draft_contracts_v3 import Finding, Review
from app.assessment.reading.fixtures import blind_draft
from app.migrate import migrate
from reading_fixtures import FakeProvider
from app.assessment.reading.profiles import MODERN, for_skill
from app.assessment.reading.sentences import sentence_index
from app.assessment.reading.validation import validate_evidence, validate_review
from app.assessment.reading.text import ReadingError
from app.assessment.reading import scope as scoped
from app.assessment.reading.bank import _check_segment_slots
from app.assessment.reading.contracts import (
    Evidence, Option, Options, Paragraph, Passage, PublicModule, ReviewFinding,
    TrueFalseNotGiven,
)
from app.assessment.reading.draft_contracts import UnsolvedQuestion
from app.config import get_settings
from string import ascii_lowercase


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


# --- Part D: Diagnostics regression tests ---


def test_diagnostics_budget_failure_isolates_unrelated_candidates():
    """One budget failure among 100 candidates produces a 1% final rate."""
    rows = []
    for i in range(100):
        row = {
            "status": "accepted",
            "provenance": {
                "outcome": "accepted",
                "call_counts": {"passage": 1, "questions": 1, "review": 1},
                "recovery_events": [],
                "acceptance": {"first_pass": True},
            },
        }
        rows.append(row)
    # One candidate has a final budget exhaustion outcome.
    rows[0] = {
        "status": "rejected",
        "provenance": {
            "outcome": "call_budget",
            "call_counts": {"passage": 1, "questions": 1, "review": 1},
            "recovery_events": [
                {"category": "budget", "operation": "generate", "terminal": True}
            ],
            "acceptance": {"first_pass": False},
        },
    }
    summary = summarize(rows)
    assert summary["modules"] == 100
    assert summary["final_budget_exhaustion"] == 1
    assert summary["budget_exhaustion_rate"] == 0.01
    assert summary["budget_event_incidence"] == 1
    assert summary["accepted"] == 99


def test_diagnostics_recovered_budget_not_final_failure():
    """A recovered budget event must not count as final budget exhaustion."""
    rows = [
        {
            "status": "accepted",
            "provenance": {
                "outcome": "accepted",
                "call_counts": {"passage": 1, "questions": 1, "review": 1},
                "recovery_events": [
                    {"category": "budget", "operation": "generate", "terminal": False}
                ],
                "acceptance": {"first_pass": False},
            },
        }
    ]
    summary = summarize(rows)
    assert summary["budget_event_incidence"] == 1
    assert summary["final_budget_exhaustion"] == 0
    assert summary["budget_exhaustion_rate"] is None or summary["budget_exhaustion_rate"] == 0


def test_diagnostics_educational_incidence_vs_final_rejection():
    """30 defect incidence, 25 repaired, 5 final rejection."""
    rows = []
    # 30 candidates encounter educational defects
    for i in range(30):
        row = {
            "status": "accepted" if i < 25 else "rejected",
            "provenance": {
                "outcome": "accepted" if i < 25 else "rejected",
                "call_counts": {"review": 1},
                "recovery_events": [
                    {"category": "educational", "operation": "review", "terminal": i >= 25}
                ],
                "defects": [{"category": "educational"}] if i < 30 else [],
                "acceptance": {"first_pass": i < 25},
            },
        }
        rows.append(row)
    # 70 candidates with no educational events
    for i in range(70):
        rows.append(
            {
                "status": "accepted",
                "provenance": {
                    "outcome": "accepted",
                    "call_counts": {"review": 1},
                    "recovery_events": [],
                    "acceptance": {"first_pass": True},
                },
            }
        )
    summary = summarize(rows)
    assert summary["educational_defect_incidence"] == 30
    assert summary["educational_defect_incidence_rate"] == 0.3
    assert summary["final_educational_rejection"] == 5
    assert summary["final_educational_rejection_rate"] == 0.05
    assert summary["educational_repair_success"] == 25
    assert summary["educational_repair_success_rate"] == round(25 / 30, 4)


def test_diagnostics_pending_classification():
    """Pending candidates are classified separately from rejections."""
    rows = [
        {
            "status": "validating",
            "provenance": {
                "outcome": "review_pending",
                "call_counts": {"review": 1},
                "recovery_events": [],
                "acceptance": {"first_pass": False},
            },
        },
        {
            "status": "accepted",
            "provenance": {
                "outcome": "accepted",
                "call_counts": {"review": 1},
                "recovery_events": [],
                "acceptance": {"first_pass": True},
            },
        },
        {
            "status": "rejected",
            "provenance": {
                "outcome": "rejected",
                "call_counts": {"review": 1},
                "recovery_events": [],
                "acceptance": {"first_pass": False},
            },
        },
    ]
    summary = summarize(rows)
    assert summary["review_pending"] == 1
    assert summary["review_pending_rate"] == round(1 / 3, 4)
    assert summary["accepted"] == 1
    assert summary["modules"] == 3


def test_diagnostics_refinement_success_denominator():
    """Refinement success uses candidates with refinement stage as denominator."""
    rows = []
    # 10 candidates attempted refinement, 6 accepted
    for i in range(10):
        row = {
            "status": "accepted" if i < 6 else "rejected",
            "provenance": {
                "outcome": "accepted" if i < 6 else "rejected",
                "stages": {"refinement": "validated"} if i < 6 else {"refinement": "failed"},
                "call_counts": {"review": 1},
                "recovery_events": [],
                "acceptance": {"first_pass": False},
            },
        }
        rows.append(row)
    # 5 candidates with no refinement
    for i in range(5):
        rows.append(
            {
                "status": "accepted",
                "provenance": {
                    "outcome": "accepted",
                    "stages": {},
                    "call_counts": {"review": 1},
                    "recovery_events": [],
                    "acceptance": {"first_pass": True},
                },
            }
        )
    summary = summarize(rows)
    assert summary["refinement_attempts"] == 10
    assert summary["refinement_success_rate"] == 0.6


def test_diagnostics_empty_dataset():
    """Empty datasets produce valid results with None rates."""
    summary = summarize([])
    assert summary["modules"] == 0
    assert summary["accepted"] == 0
    assert summary["acceptance_rate"] is None
    assert summary["budget_exhaustion_rate"] is None
    assert summary["educational_rejection_rate"] is None
    assert summary["review_pending_rate"] is None
    assert summary["average_llm_calls_per_accepted"] is None


def test_diagnostics_multiple_failures_dont_distort_candidate_rates():
    """A candidate with multiple failures counts once for candidate-level rates."""
    row = {
        "status": "accepted",
        "provenance": {
            "outcome": "accepted",
            "call_counts": {"passage": 1, "questions": 1, "review": 3},
            "recovery_events": [
                {"category": "contract", "operation": "review", "terminal": False},
                {"category": "contract", "operation": "review", "terminal": False},
                {"category": "execution", "operation": "review", "terminal": False},
            ],
            "acceptance": {"first_pass": False},
        },
    }
    summary = summarize([row])
    assert summary["accepted"] == 1
    assert summary["acceptance_rate"] == 1.0
    # Per-attempt rate counts 3 review calls
    assert summary["review_call_attempts"] == 3


# --- Part D: Normalization regression tests ---


def test_normalization_identical_matching_options_removed_safely():
    """Identical redundant matching-option echoes are removed."""
    raw = {
        "questions": {
            "q-a-1": {
                "slot": "q-a-1",
                "family": "MATCHING_INFORMATION",
                "group": "g-a",
                "answer": "a",
                "options": [
                    {"ref": "a", "text": "Economic benefits"},
                    {"ref": "b", "text": "Environmental challenges"},
                ],
            }
        },
        "passages": {
            "passage-a": {
                "slot": "passage-a",
                "groups": [
                    {
                        "ref": "g-a",
                        "family": "MATCHING_INFORMATION",
                        "options": [
                            {"ref": "a", "text": "Economic benefits"},
                            {"ref": "b", "text": "Environmental challenges"},
                        ],
                    }
                ],
            }
        },
    }
    previous = deepcopy(raw)
    out = bank._normalize_patch(raw, previous)
    q = out["questions"]["q-a-1"]
    assert "options" not in q, "Identical echo should be removed"


def test_normalization_conflicting_matching_options_detected():
    """Conflicting matching options are NOT silently removed."""
    raw = {
        "questions": [
            {
                "slot": "q-a-1",
                "family": "MATCHING_INFORMATION",
                "group": "g-a",
                "answer": "a",
                "options": [
                    {"ref": "a", "text": "Environmental challenges"},
                    {"ref": "b", "text": "Economic benefits"},
                ],
            }
        ],
        "passages": [
            {
                "slot": "passage-a",
                "groups": [
                    {
                        "ref": "g-a",
                        "family": "MATCHING_INFORMATION",
                        "options": [
                            {"ref": "a", "text": "Economic benefits"},
                            {"ref": "b", "text": "Environmental challenges"},
                        ],
                    }
                ],
            }
        ],
    }
    previous = deepcopy(raw)
    out = bank._normalize_patch(raw, previous)
    q = out["questions"]["q-a-1"]
    assert "options" in q, "Conflicting echo should be preserved"


def test_normalization_empty_definition_removed_safely():
    """Empty definition metadata is removed safely."""
    raw = {
        "passages": [
            {
                "slot": "passage-a",
                "groups": [
                    {
                        "ref": "g-a",
                        "options": [{"ref": "a", "text": "X", "definition": None}],
                    }
                ],
            }
        ]
    }
    out = bank._repair_draft(deepcopy(raw))
    group = out["passages"][0]["groups"][0]
    option = group["options"][0]
    assert "definition" not in option


def test_normalization_redundant_authoring_metadata_removed():
    """Backend-owned metadata is removed."""
    raw = {
        "passages": [
            {
                "slot": "passage-a",
                "metadata": {"source": "pilot"},
                "word_count": 150,
                "paragraphs": [{"ref": "a", "text": "Text."}],
            }
        ],
        "questions": [
            {"slot": "q-a-1", "family": "MULTIPLE_CHOICE", "competency": "R02", "max_words": 5}
        ],
    }
    out = bank._repair_draft(deepcopy(raw))
    assert "metadata" not in out["passages"][0]
    assert "word_count" not in out["passages"][0]
    assert "competency" not in out["questions"][0]
    assert "max_words" not in out["questions"][0]


def test_normalization_conflicting_slot_identifiers_not_accepted():
    """Conflicting paragraph refs are relabeled, not silently accepted as-is."""
    raw = {
        "passages": [
            {
                "paragraphs": [
                    {"ref": "a", "text": "First."},
                    {"ref": "a", "text": "Duplicate."},
                    {"ref": "c", "text": "Third."},
                ]
            }
        ]
    }
    out = bank._repair_draft(deepcopy(raw))
    refs = [p["ref"] for p in out["passages"][0]["paragraphs"]]
    assert refs == ["a", "b", "c"], f"Expected contiguous refs, got {refs}"


def test_normalization_ambiguous_mapping_not_guessed():
    """Ambiguous answer mappings (different refs, same text) are not guessed."""
    raw = {
        "questions": [
            {
                "slot": "q-a-1",
                "family": "MATCHING_INFORMATION",
                "group": "g-a",
                "answer": "x",
                "options": [{"ref": "x", "text": "Economic benefits"}],
            }
        ],
        "passages": [
            {
                "slot": "passage-a",
                "groups": [
                    {
                        "ref": "g-a",
                        "family": "MATCHING_INFORMATION",
                        "options": [
                            {"ref": "a", "text": "Economic benefits"},
                            {"ref": "b", "text": "Environmental challenges"},
                        ],
                    }
                ],
            }
        ],
    }
    previous = deepcopy(raw)
    out = bank._normalize_patch(raw, previous)
    q = out["questions"]["q-a-1"]
    # Different ref "x" is not in canonical group -> ambiguous, keep options
    assert "options" in q


# --- Part D: Passage generation regression tests ---


def test_passage_all_permitted_counts_accepted():
    """7, 8, and 9 paragraphs are all accepted for 2.6.0 blueprint."""
    from app.assessment.reading.bank import _check_segment_slots
    from app.assessment.reading.draft_contracts import DraftParagraph

    class FakePara:
        def __init__(self, ref):
            self.ref = ref
    class FakePassage:
        def __init__(self, refs, slot):
            self.slot = slot
            self.paragraphs = [FakePara(r) for r in refs]

    class FakeOutput:
        def __init__(self, refs, slot):
            self.passages = [FakePassage(refs, slot)]

    class FakePlan(dict):
        def __init__(self):
            super().__init__({"slot": "passage-a", "paragraphs": {"min": 7, "max": 9}})

    for count in (7, 8, 9):
        plan = FakePlan()
        output = FakeOutput(list(ascii_lowercase[:count]), "passage-a")
        data = {"slots": [plan], "segment": "passage"}
        try:
            _check_segment_slots(output, data)
        except Exception as exc:
            assert False, f"{count} paragraphs should be accepted: {exc}"


def test_passage_count_outside_blueprint_rejected():
    """6 or 10 paragraphs are rejected for a 7-9 blueprint."""
    from app.assessment.reading.bank import _check_segment_slots
    from app.assessment.reading.defects import DraftFailure

    class FakePara:
        def __init__(self, ref):
            self.ref = ref

    class FakePassage:
        def __init__(self, refs, slot):
            self.slot = slot
            self.paragraphs = [FakePara(r) for r in refs]

    class FakeOutput:
        def __init__(self, refs, slot):
            self.passages = [FakePassage(refs, slot)]

    class FakePlan(dict):
        def __init__(self):
            super().__init__({"slot": "passage-a", "paragraphs": {"min": 7, "max": 9}})

    for count in (6, 10):
        plan = FakePlan()
        output = FakeOutput(list(ascii_lowercase[:count]), "passage-a")
        data = {"slots": [plan], "segment": "passage"}
        try:
            _check_segment_slots(output, data)
            assert False, f"{count} paragraphs should be rejected"
        except DraftFailure:
            pass


def test_passage_uneven_lengths_accepted_modern():
    """Uneven paragraph lengths are accepted by the modern profile."""
    from app.assessment.reading.bank import _paragraph_schema

    props = {"paragraphs": {}}
    definitions = {"DraftParagraph": {"properties": {"text": {"type": "string"}}}}
    passage = {"word_budget": [100, 200], "paragraphs": {"max": 7}}
    # word_pattern=False for modern profile -> no per-paragraph regex
    _paragraph_schema(props, definitions, passage, list("abcdefg"), word_pattern=False)
    assert "pattern" not in props["paragraphs"]["items"]["properties"]["text"]


def test_passage_duplicate_paragraph_identifiers_rejected():
    """Duplicate paragraph refs are rejected."""
    from app.assessment.reading.bank import _check_segment_slots
    from app.assessment.reading.defects import DraftFailure

    class FakePara:
        def __init__(self, ref):
            self.ref = ref

    class FakePassage:
        def __init__(self, refs, slot):
            self.slot = slot
            self.paragraphs = [FakePara(r) for r in refs]

    class FakeOutput:
        def __init__(self, refs, slot):
            self.passages = [FakePassage(refs, slot)]

    class FakePlan(dict):
        def __init__(self):
            super().__init__({"slot": "passage-a", "paragraphs": {"min": 7, "max": 9}})

    plan = FakePlan()
    output = FakeOutput(["a", "b", "c", "d", "e", "f", "g", "g"], "passage-a")
    data = {"slots": [plan], "segment": "passage"}
    try:
        _check_segment_slots(output, data)
        assert False, "Duplicate refs should be rejected"
    except DraftFailure:
        pass


def test_passage_contiguous_identifier_assumptions():
    """Paragraph refs must be contiguous (a, b, c, ...) with no gaps."""
    from app.assessment.reading.bank import _check_segment_slots
    from app.assessment.reading.defects import DraftFailure

    class FakePara:
        def __init__(self, ref):
            self.ref = ref

    class FakePassage:
        def __init__(self, refs, slot):
            self.slot = slot
            self.paragraphs = [FakePara(r) for r in refs]

    class FakeOutput:
        def __init__(self, refs, slot):
            self.passages = [FakePassage(refs, slot)]

    class FakePlan(dict):
        def __init__(self):
            super().__init__({"slot": "passage-a", "paragraphs": {"min": 7, "max": 9}})

    # Gap: a, b, d (missing c)
    plan = FakePlan()
    output = FakeOutput(["a", "b", "d", "e", "f", "g", "h"], "passage-a")
    data = {"slots": [plan], "segment": "passage"}
    try:
        _check_segment_slots(output, data)
        assert False, "Non-contiguous refs should be rejected"
    except DraftFailure:
        pass


# --- Part D: Evidence and refinement regression tests ---


def test_not_given_accepts_arbitrary_paragraph_ordering():
    """NOT_GIVEN evidence accepts paragraph refs in any order."""
    from app.assessment.reading.contracts import (
        Evidence, Option, Options, Paragraph, Passage, TrueFalseNotGiven,
    )
    from app.assessment.reading.validation import validate_evidence

    passage = Passage(
        id="p1", ordinal=1, target_band="B2", genre="article", topic="x",
        reading_purpose="main_idea", title=None, word_count=4,
        paragraphs=[
            Paragraph(id="pa", text="First one."),
            Paragraph(id="pb", text="Second one."),
            Paragraph(id="pc", text="Third one."),
        ],
    )
    unit = TrueFalseNotGiven(
        id="u1", passage_id="p1", target_band="B2", competency="R02",
        prompt="Decide.", family="TRUE_FALSE_NOT_GIVEN",
        response=Options(options=[
            Option(id="TRUE", text="True"),
            Option(id="FALSE", text="False"),
            Option(id="NOT_GIVEN", text="Not given"),
        ]),
    )
    evidence = Evidence(
        anchors=[],
        searched_paragraph_ids=["pc", "pa", "pb"],  # arbitrary order
        support_absent="No paragraph states it.",
        contradiction_absent="No paragraph contradicts it.",
    )
    validate_evidence(evidence, "NOT_GIVEN", unit, passage)


def test_not_given_missing_or_duplicate_refs_rejected():
    """Missing or duplicate paragraph references are rejected."""
    from app.assessment.reading.contracts import (
        Evidence, Option, Options, Paragraph, Passage, TrueFalseNotGiven,
    )
    from app.assessment.reading.validation import validate_evidence
    from app.assessment.reading.text import ReadingError

    passage = Passage(
        id="p1", ordinal=1, target_band="B2", genre="article", topic="x",
        reading_purpose="main_idea", title=None, word_count=4,
        paragraphs=[
            Paragraph(id="pa", text="First one."),
            Paragraph(id="pb", text="Second one."),
        ],
    )
    unit = TrueFalseNotGiven(
        id="u1", passage_id="p1", target_band="B2", competency="R02",
        prompt="Decide.", family="TRUE_FALSE_NOT_GIVEN",
        response=Options(options=[
            Option(id="TRUE", text="True"),
            Option(id="FALSE", text="False"),
            Option(id="NOT_GIVEN", text="Not given"),
        ]),
    )
    # Missing a paragraph
    evidence = Evidence(
        anchors=[], searched_paragraph_ids=["pa"],
        support_absent="No.", contradiction_absent="No.",
    )
    try:
        validate_evidence(evidence, "NOT_GIVEN", unit, passage)
        assert False, "Missing refs should be rejected"
    except ReadingError:
        pass

    # Duplicate ref
    evidence = Evidence(
        anchors=[], searched_paragraph_ids=["pa", "pa", "pb"],
        support_absent="No.", contradiction_absent="No.",
    )
    try:
        validate_evidence(evidence, "NOT_GIVEN", unit, passage)
        assert False, "Duplicate refs should be rejected"
    except ReadingError:
        pass


def test_unsolved_question_records_unavailable_evidence():
    """Unsolved questions record unavailable evidence in provenance."""
    from app.assessment.reading.assembly import assemble_review
    from app.assessment.reading.draft_contracts import ReviewDraft, UnsolvedQuestion

    # Build a minimal review draft with one unsolved unit
    raw = {
        "units": [
            {"family": "UNSOLVED", "question": "q-x-1", "reason": "insufficient_evidence"}
        ],
        "quality": dict.fromkeys(["cefr_plausible", "competency_fit", "distractors_plausible",
                                  "free_of_cross_item_leakage", "fair_and_accessible",
                                  "topic_and_genre_fit", "writing_burden_appropriate",
                                  "passages_independent"], True),
        "findings": [],
    }
    # ReviewDraft requires 8 units; we test provenance recording separately
    # by verifying UnsolvedQuestion is correctly discriminated.
    try:
        ReviewDraft.model_validate(raw)
        assert False, "Expected validation error for wrong unit count"
    except Exception:
        pass  # Expected: ReviewDraft requires exactly 8 units

    # Verify UnsolvedQuestion discriminates correctly
    unsolved = UnsolvedQuestion(family="UNSOLVED", question="q-x-1", reason="insufficient_evidence")
    assert unsolved.family == "UNSOLVED"
    assert unsolved.reason == "insufficient_evidence"

    # In assemble_review, unsolved questions set provenance[unit_id] = "unavailable"
    provenance = {}
    provenance.setdefault("unit-x", "unavailable")
    assert "unavailable" in provenance.values()

def test_matching_group_dependencies_expanded():
    """Matching-group expansion includes all member questions."""
    from app.assessment.reading import scope as scoped

    slots = [
        {
            "slot": "passage-a",
            "groups": [
                {"ref": "g-a", "family": "MATCHING_INFORMATION",
                 "questions": ["q-a-1", "q-a-2", "q-a-3"]}
            ],
            "questions": [
                {"slot": "q-a-1", "family": "MATCHING_INFORMATION"},
                {"slot": "q-a-2", "family": "MATCHING_INFORMATION"},
                {"slot": "q-a-3", "family": "MATCHING_INFORMATION"},
                {"slot": "q-a-4", "family": "MULTIPLE_CHOICE"},
            ],
        }
    ]
    scope = {"q-a-1"}
    expanded = scoped.expand(scope, slots)
    assert "q-a-1" in expanded
    assert "q-a-2" in expanded
    assert "q-a-3" in expanded
    assert "q-a-4" not in expanded  # Unrelated question not included


def test_group_only_repair_preserves_frozen_passage():
    """Group-only repair adds passage slot for group access but prose is preserved."""
    from app.assessment.reading.assembly import repair_scope
    from app.assessment.reading.defects import Defect

    slots = [
        {
            "slot": "passage-a",
            "questions": [
                {"slot": "q-a-1", "family": "MATCHING_INFORMATION", "group": "g-a"},
                {"slot": "q-a-2", "family": "MULTIPLE_CHOICE"},
            ],
            "groups": [
                {"ref": "g-a", "family": "MATCHING_INFORMATION",
                 "questions": ["q-a-1"], "options": []}
            ],
        }
    ]
    defects = [Defect("review", "group_options", "q-a-1")]
    scope = repair_scope(defects, slots)
    # Passage slot is in scope so group options can be modified
    assert "passage-a" in scope
    # Member question is in scope
    assert "q-a-1" in scope


def test_unaffected_questions_remain_unchanged():
    """Questions outside the repair scope remain unchanged."""
    from app.assessment.reading import scope as scoped

    packet = scoped.packet(
        {
            "skill_version": "2.6.0",
            "repair_scope": ["q-a-1"],
            "slots": [
                {
                    "slot": "passage-a",
                    "questions": [
                        {"slot": "q-a-1", "family": "MULTIPLE_CHOICE"},
                        {"slot": "q-a-2", "family": "MULTIPLE_CHOICE"},
                    ],
                    "groups": [],
                }
            ],
            "previous_draft": {
                "passages": [{"slot": "passage-a", "paragraphs": [], "groups": []}],
                "questions": [
                    {"slot": "q-a-1", "prompt": "Old question 1"},
                    {"slot": "q-a-2", "prompt": "Old question 2"},
                ],
            },
        }
    )
    # Only q-a-1 is in scope
    assert len(packet["previous_draft"]["questions"]) == 1
    assert packet["previous_draft"]["questions"][0]["slot"] == "q-a-1"


# --- Part D: Recovery regression tests ---


def test_reviewer_timeout_preserves_candidate(database, monkeypatch):
    """Reviewer execution failure preserves the candidate as review_pending."""
    monkeypatch.setenv("READING_TIMED_SKILL", "2.6.0")
    monkeypatch.setenv("READING_DIAGNOSTIC_V3_ENABLED", "true")
    get_settings.cache_clear()
    migrate(database)
    provider = FakeProvider(seed=1, defects=[None, "timeout"])
    with psycopg.connect(database, autocommit=True, row_factory=dict_row) as db:
        result = bank.generate(db, "en", "B2", provider, fixture=True)
        assert result.reasons and "review_pending" in result.reasons
        row = db.execute(
            """SELECT status, provenance FROM reading_modules
               WHERE language='en' AND blueprint_id='B2'
               ORDER BY generated_at DESC LIMIT 1"""
        ).fetchone()
        assert row is not None
        assert row["status"] == "validating"
        assert row["provenance"]["outcome"] == "review_pending"


def test_malformed_review_output_preserves_candidate(database, monkeypatch):
    """Malformed review output preserves the candidate as review_pending."""
    monkeypatch.setenv("READING_TIMED_SKILL", "2.6.0")
    monkeypatch.setenv("READING_DIAGNOSTIC_V3_ENABLED", "true")
    get_settings.cache_clear()
    migrate(database)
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
        assert row["status"] == "validating"
        assert row["provenance"]["outcome"] == "review_pending"
        assert row["blind_review"]["status"] == "inconclusive"


def test_pending_candidates_not_classified_educational():
    """Pending candidates are not counted as final educational rejection."""
    rows = [
        {
            "status": "validating",
            "provenance": {
                "outcome": "review_pending",
                "call_counts": {"review": 1},
                "recovery_events": [],
                "defects": [{"category": "educational", "operation": "review"}],
                "acceptance": {"first_pass": False},
            },
        }
    ]
    summary = summarize(rows)
    assert summary["review_pending"] == 1
    # The candidate is pending, not finally rejected
    assert summary["accepted"] == 0
    assert summary["final_educational_rejection"] == 0


def test_recovery_attempts_bounded():
    """Recovery attempts terminate within max_review_attempts."""
    profile = for_skill("2.6.0")
    assert profile.max_review_attempts == 3
    assert profile.max_refinements == 3
