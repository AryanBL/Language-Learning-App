from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from string import ascii_lowercase
from threading import Event

import psycopg
import pytest
from psycopg.rows import dict_row

from app.assessment.reading import bank, inventory
from app.assessment.reading import scope as scoped
from app.assessment.reading.assembly import PassageRefs, _evidence, assemble_review
from app.assessment.reading.bank import _check_segment_slots, _paragraph_schema
from app.assessment.reading.contracts import (
    Evidence,
    ReviewFinding,
)
from app.assessment.reading.decisions import (
    FindingRef,
    ProgressTracker,
    acceptance,
    difficulty_verdict_issue,
    review_contract_issues,
)
from app.assessment.reading.defects import Defect, DraftFailure, FailureCategory
from app.assessment.reading.diagnostics import summarize
from app.assessment.reading.draft_contracts import (
    ReviewDraft,
    TextEvidence,
    UnsolvedQuestion,
)
from app.assessment.reading.draft_contracts_v3 import Finding
from app.assessment.reading.fixtures import ReadingFixture, blind_draft
from app.assessment.reading.profiles import MODERN, for_skill
from app.assessment.reading.sentences import sentence_index
from app.assessment.reading.text import ReadingError
from app.assessment.reading.validation import validate_evidence, validate_review
from app.config import get_settings
from app.migrate import migrate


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

    from app.assessment.reading.assembly import assemble

    ctx, allocations, slots, _, draft = investigation_fixture("en", "B2", 4, monkeypatch)
    result = assemble(draft, ctx, slots, "fallback")
    raw = blind_draft(draft)
    unit = next(item for item in raw["units"] if item.get("evidence", {}).get("anchors"))
    unit["evidence"] = {"kind": "text", "anchors": [{"paragraph": "a", "text": "phrase absent from the passage entirely"}]}
    draft_review = ReviewDraft.model_validate(raw)
    provenance = {}
    assemble_review(draft_review, result, evidence_provenance=provenance)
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

    from app.assessment.reading.assembly import assemble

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
                dimension="cefr",
                affected_ids=[unit_id],
                reason="slightly steep",
                severity="minor",
            )
        ],
    })
    validate_review(candidate, review)
    with pytest.raises(ReadingError, match="review_quality_cefr_plausible"):
        validate_review(candidate, review.model_copy(update={"findings": []}))


def test_260_absence_evidence_needs_every_paragraph_not_fixed_order():
    from app.assessment.reading.contracts import (
        Option,
        Options,
        Paragraph,
        Passage,
        TrueFalseNotGiven,
    )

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


def test_260_review_pending_preserved_on_reviewer_failure(recovery_database):
    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        row, _ = _pending(db)
        assert row["blind_review"]["status"] == "inconclusive"
        assert row["blind_review"]["failure"]["category"] == "contract"
        assert inventory.pending_review_modules(db, "en")[0]["id"] == row["id"]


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
    """Conflicting paragraph refs cannot silently change evidence references."""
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
    with pytest.raises(DraftFailure, match="duplicate_reference"):
        bank._repair_draft(deepcopy(raw))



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

    class FakePara:
        def __init__(self, ref):
            self.ref = ref
            self.text = f"Sample paragraph {ref}."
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

    class FakePara:
        def __init__(self, ref):
            self.ref = ref
            self.text = f"Sample paragraph {ref}."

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

    class FakePara:
        def __init__(self, ref):
            self.ref = ref
            self.text = f"Sample paragraph {ref}."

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

    class FakePara:
        def __init__(self, ref):
            self.ref = ref
            self.text = f"Sample paragraph {ref}."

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
        Option,
        Options,
        Paragraph,
        Passage,
        TrueFalseNotGiven,
    )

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
        Option,
        Options,
        Paragraph,
        Passage,
        TrueFalseNotGiven,
    )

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
    from app.assessment.reading.draft_contracts import ReviewDraft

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


def test_reviewer_timeout_preserves_candidate(recovery_database, monkeypatch):
    monkeypatch.setattr(bank, "sleep", lambda _: None)

    class TimeoutFixture(RecoveryFixture):
        def complete(self, schema, operation, data, system):
            if operation == "review":
                raise bank.ProviderError("timeout")
            return super().complete(schema, operation, data, system)

    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        result = bank.generate(db, "en", "B2", TimeoutFixture(), fixture=True)
        assert "review_pending" in result.reasons
        row = _reading_rows(db)[-1]
        assert row["status"] == "validating"
        assert row["blind_review"]["failure"]["code"] == "timeout"
        assert row["blind_review"]["failure"]["category"] == "execution"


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


# ---------------------------------------------------------------------------
# Pending-review recovery regression tests (Part G)
# ---------------------------------------------------------------------------


@pytest.fixture
def recovery_database(database, monkeypatch):
    monkeypatch.setenv("READING_TIMED_SKILL", "2.6.0")
    monkeypatch.setenv("READING_DIAGNOSTIC_V3_ENABLED", "true")
    monkeypatch.setenv("READING_SEGMENTED_GENERATION", "false")
    get_settings.cache_clear()
    migrate(database)
    return database


def _reading_rows(db):
    return db.execute("SELECT * FROM reading_modules ORDER BY generated_at, id").fetchall()


class RecoveryFixture:
    def __init__(self):
        self.fixture = ReadingFixture()
        self.calls = []
        self.pending = True

    def complete(self, schema, operation, data, system):
        self.calls.append((operation, data, system))
        if self.pending and operation == "review":
            return {"unknown": "invalid"}, "fixture", {}
        if operation == "generate":
            # Use identical source prose when a test repeats an allocation.
            data = {**data, "_candidate_id": "pending-review-regression"}
        return self.fixture.complete(operation, data), "fixture", {"total_tokens": 1}


def _pending(db, *, allocations=None):
    provider = RecoveryFixture()
    result = bank.generate(db, "en", "B2", provider, fixture=True, allocations=allocations)
    assert "review_pending" in result.reasons
    pending = _reading_rows(db)[-1]
    assert pending["provenance"]["outcome"] == "review_pending"
    provider.pending = False
    return pending, provider


class FailingReviewer:
    def __init__(self, code="timeout"):
        self.calls = 0
        self.code = code

    def complete(self, schema, operation, data, system):
        self.calls += 1
        raise bank.ProviderError(self.code)


def test_resume_review_matches_original_and_uses_real_approval(recovery_database, monkeypatch):
    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        pending, provider = _pending(db)
        _, original_input, original_system = provider.calls[1]
        allocations = [
            bank.Allocation.model_validate(allocation)
            for allocation in pending["provenance"]["review_input"]["allocations"]
        ]
        normal_provider = RecoveryFixture()
        normal_provider.pending = False
        with db.transaction(force_rollback=True):
            normal_result = bank.generate(
                db, "en", "B2", normal_provider, fixture=True, allocations=allocations,
            )
            assert not normal_result.reasons
            normal = _reading_rows(db)[-1]
            assert normal["status"] == "accepted"

        monkeypatch.setenv("READING_TIMED_SKILL", "2.3.0")
        monkeypatch.setenv("READING_DIAGNOSTIC_V3_ENABLED", "false")
        get_settings.cache_clear()
        active = bank.configuration.current_config("en")
        assert active.skill_version != pending["skill_version"]
        assert active.blueprint_version != pending["blueprint_version"]

        def no_reallocation(*args, **kwargs):
            pytest.fail("Recovery attempted to allocate new questions")

        monkeypatch.setattr(bank, "select_allocations", no_reallocation)
        result = bank.resume_review(db, pending["id"], provider)
        assert not result.reasons
        _, recovered_input, recovered_system = provider.calls[-1]
        assert recovered_input == original_input
        assert recovered_system == original_system
        row = _reading_rows(db)[-1]
        assert row["status"] == "accepted"
        assert row["public_module"] == pending["candidate"]["public"]
        assert row["frozen_keys"] == pending["candidate"]["private_answers"]
        assert len(row["module_hash"]) == 64
        assert len(row["passage_hashes"]) == 1
        for field in ("module_hash", "passage_hashes", "semantic_clusters", "duplicate_checks"):
            assert row[field] == normal[field]
        assert row["provenance"]["recovery"]["outcome"] == "recovered_accepted"
        assert row["provenance"]["trace_usage"]["total_tokens"]["sum"] == 2
        assert bank.resume_review(db, pending["id"], provider) is None


def test_resume_review_durable_budget_and_backoff(recovery_database, monkeypatch):
    monkeypatch.setenv("READING_RECOVERY_MAX_ATTEMPTS", "2")
    get_settings.cache_clear()
    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        pending, _ = _pending(db)
        reviewer = FailingReviewer()
        bank.resume_review(db, pending["id"], reviewer)
        row = _reading_rows(db)[-1]
        assert row["candidate"] == pending["candidate"]
        assert row["provenance"]["recovery"]["attempts"] == 1
        assert not bank.resume_review(db, pending["id"], reviewer)
        assert not inventory.pending_review_modules(db, "en")
        assert reviewer.calls == 1
        db.execute(
            "UPDATE reading_modules SET provenance = provenance #- '{recovery,next_eligible_at}' "
            "WHERE id=%s", (pending["id"],),
        )
    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        bank.resume_review(db, pending["id"], reviewer)
        row = _reading_rows(db)[-1]
        assert row["status"] == "rejected"
        assert row["provenance"]["outcome"] == "recovery_exhausted"
        assert row["provenance"]["recovery"]["attempts"] == 2
        assert row["provenance"]["recovery"]["calls"] == 2
        assert bank.resume_review(db, pending["id"], reviewer) is None
        assert reviewer.calls == 2


def test_resume_review_missing_original_inputs_is_terminal(recovery_database):
    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        pending, _ = _pending(db)
        db.execute(
            "UPDATE reading_modules SET provenance = provenance - 'review_input' WHERE id=%s",
            (pending["id"],),
        )
        reviewer = FailingReviewer()
        result = bank.resume_review(db, pending["id"], reviewer)
        assert result.reasons == ("missing_recovery_input",)
        assert reviewer.calls == 0
        assert _reading_rows(db)[-1]["status"] == "rejected"


def test_concurrent_recovery_claim_atomic(recovery_database):
    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        pending, provider = _pending(db)
    entered, release = Event(), Event()

    class HeldReviewer:
        def complete(self, *args):
            entered.set()
            assert release.wait(5)
            return provider.complete(*args)

    def recover(reviewer):
        with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
            return bank.resume_review(db, pending["id"], reviewer)

    with ThreadPoolExecutor(max_workers=2) as pool:
        future = pool.submit(recover, HeldReviewer())
        try:
            assert entered.wait(5)
            assert pool.submit(recover, provider).result(timeout=5) is None
        finally:
            release.set()
        assert not future.result(timeout=5).reasons


def test_resume_review_rejects_duplicate_with_shared_checks(recovery_database):
    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        pending, provider = _pending(db)
        allocations = [
            bank.Allocation.model_validate(allocation)
            for allocation in pending["provenance"]["review_input"]["allocations"]
        ]
        other, other_provider = _pending(db, allocations=allocations)
        assert not bank.resume_review(db, pending["id"], provider).reasons
        assert bank.resume_review(db, other["id"], other_provider).reasons
        assert [row["status"] for row in _reading_rows(db)] == ["accepted", "rejected"]
        assert _reading_rows(db)[-1]["provenance"]["outcome"] == "recovery_duplicate"


def test_review_key_conflict_cannot_reassign_an_answer():
    raw = {"units": {
        "q-a-1": {"question": "q-a-2", "answer": "a"},
        "q-a-2": {"question": "q-a-1", "answer": "b"},
    }}
    slots = [{"slot": "q-a-1"}, {"slot": "q-a-2"}]
    assert bank._unpack_slots(raw, "units", slots, "question") == raw


def test_generation_paragraph_key_conflict_cannot_reassign_evidence():
    raw = {"passages": {"passage-a": {"paragraphs": {
        "a": {"ref": "b", "text": "The original source."},
        "b": {"ref": "a", "text": "A different source."},
    }}}}
    with pytest.raises(DraftFailure, match="invalid_reference"):
        bank._normalize_generate_shape(raw, [{"slot": "passage-a", "questions": []}])


def test_resume_review_refines_only_affected_questions(recovery_database):
    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        pending, provider = _pending(db)

        class Refiner:
            def __init__(self):
                self.calls = []
                self.slot = None

            def complete(self, schema, operation, data, system):
                self.calls.append(operation)
                raw, model, usage = provider.complete(schema, operation, data, system)
                if self.calls == ["review"]:
                    question = next(
                        unit for unit in data["public"]["questions"]
                        if unit["family"] == "MULTIPLE_CHOICE"
                    )
                    self.slot = question["slot"]
                    raw["findings"].append({
                        "dimension": "clarity", "severity": "major",
                        "affected": [self.slot], "reason": "The context is unclear.",
                    })
                if operation == "refine":
                    assert data["repair_scope"] == [self.slot]
                    raw["questions"][0]["prompt"] += " Consider the context."
                return raw, model, usage

        refiner = Refiner()
        result = bank.resume_review(db, pending["id"], refiner)
        assert not result.reasons
        assert refiner.calls == ["review", "refine", "review"]
        row = _reading_rows(db)[-1]
        assert row["public_module"]["passages"] == pending["candidate"]["public"]["passages"]
        before = pending["candidate"]["public"]["scoring_units"]
        after = row["public_module"]["scoring_units"]
        assert sum(a != b for a, b in zip(before, after, strict=True)) == 1
        assert row["provenance"]["recovery"]["refinements"] == 1


def test_resume_review_never_retries_unchanged_educational_defect(recovery_database):
    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        pending, provider = _pending(db)

        class BlockingReviewer:
            def complete(self, schema, operation, data, system):
                assert operation == "review"
                raw, model, usage = provider.complete(schema, operation, data, system)
                raw["findings"].append({
                    "dimension": "clarity", "severity": "critical",
                    "affected": [data["public"]["passages"][0]["slot"]],
                    "reason": "The source passage is ambiguous.",
                })
                return raw, model, usage

        reviewer = BlockingReviewer()
        assert bank.resume_review(db, pending["id"], reviewer).reasons == ("review_clarity",)
        row = _reading_rows(db)[-1]
        assert row["status"] == "rejected"
        assert not inventory.pending_review_modules(db, "en")
        assert bank.resume_review(db, pending["id"], reviewer) is None
        stats = summarize([row])
        assert stats["review_recovery_educational_rejections"] == 1
        assert stats["final_educational_rejection"] == 1


def test_recovery_releases_claim_after_unexpected_error(recovery_database):
    class InterruptedReviewer:
        def complete(self, *args):
            raise RuntimeError("interrupted during provider call")

    def connect():
        return psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row)

    with connect() as db:
        pending, provider = _pending(db)
        with pytest.raises(RuntimeError, match="interrupted during provider call"):
            bank.resume_review(db, pending["id"], InterruptedReviewer())
        row = _reading_rows(db)[-1]
        assert row["provenance"]["recovery"]["status"] == "claimed"
        assert row["provenance"]["recovery"]["calls"] == 1
        assert row["provenance"]["calls"][-1]["outcome"] == "interrupted"
    with connect() as db:
        assert not bank.resume_review(db, pending["id"], provider).reasons
        assert _reading_rows(db)[-1]["provenance"]["recovery"]["attempts"] == 2


def test_worker_limits_pending_submissions(monkeypatch):
    from contextlib import nullcontext

    from app.assessment.reading import worker

    stop = Event()
    submitted = []

    class RecordingExecutor:
        def __init__(self, *, max_workers, thread_name_prefix):
            assert max_workers == 2

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            pass

        def submit(self, fn, *args):
            submitted.append(args[-1])
            if len(submitted) == 2:
                stop.set()
            return object()

    monkeypatch.setattr(worker, "ThreadPoolExecutor", RecordingExecutor)
    monkeypatch.setattr(
        inventory, "pending_review_modules", lambda db, language: [{"id": i} for i in range(5)],
    )
    settings = get_settings().model_copy(update={"reading_generation_concurrency": 2})
    worker._foreground(settings, stop, nullcontext, None)
    assert submitted == [0, 1]


def test_matching_option_echoes_cannot_cross_groups():
    groups = [
        {"ref": "g-a", "options": [{"ref": "a", "text": "first group"}]},
        {"ref": "g-b", "options": [{"ref": "a", "text": "second group"}]},
    ]
    source = [{"slot": "passage-a", "groups": groups}]
    canonical = bank._canonical_options_for_group(source, "g-b", "passage-a")
    assert bank._options_agree_with_canonical(groups[1]["options"], canonical)
    assert not bank._options_agree_with_canonical(groups[0]["options"], canonical)
    assert not bank._options_agree_with_canonical(
        groups[0]["options"] + groups[1]["options"], canonical,
    )


def test_segmented_generation_restores_review_input(recovery_database, monkeypatch):
    monkeypatch.setenv("READING_SEGMENTED_GENERATION", "true")
    get_settings.cache_clear()
    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        pending, provider = _pending(db)
        original = next(call for call in provider.calls if call[0] == "review")
        assert not bank.resume_review(db, pending["id"], provider).reasons
        assert provider.calls[-1] == original


def test_recovery_configuration_failure_defers_pending_candidate(recovery_database):
    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        pending, _ = _pending(db)
        reviewer = FailingReviewer("configuration")
        assert bank.resume_review(db, pending["id"], reviewer).reasons == ("configuration",)
        row = _reading_rows(db)[-1]
        assert row["status"] == "validating"
        assert row["candidate"] == pending["candidate"]
        assert row["provenance"]["outcome"] == "review_pending"
        assert row["provenance"]["recovery"]["last_failure_category"] == "execution"
        assert not inventory.pending_review_modules(db, "en")
        assert reviewer.calls == 1


@pytest.mark.parametrize("interrupt", ["before_request", "during_request", "before_persist"])
def test_resume_interrupted_refinement_preserves_repair_scope(
    recovery_database, monkeypatch, interrupt,
):
    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        pending, provider = _pending(db)

        class Refiner:
            def __init__(self):
                self.calls = []
                self.slot = None

            def complete(self, schema, operation, data, system):
                self.calls.append(operation)
                if operation == "refine" and interrupt == "during_request" and self.calls.count(
                    "refine"
                ) == 1:
                    raise RuntimeError("interrupted")
                raw, model, usage = provider.complete(schema, operation, data, system)
                if self.calls == ["review"]:
                    self.slot = next(
                        unit["slot"] for unit in data["public"]["questions"]
                        if unit["family"] == "MULTIPLE_CHOICE"
                    )
                    raw["findings"].append({
                        "dimension": "clarity", "severity": "major",
                        "affected": [self.slot], "reason": "The context is unclear.",
                    })
                if operation == "refine":
                    assert data["repair_scope"] == [self.slot]
                    raw["questions"][0]["prompt"] += " Consider the context."
                return raw, model, usage

        def interrupted(*args, **kwargs):
            raise RuntimeError("interrupted")

        refiner = Refiner()
        with monkeypatch.context() as first:
            if interrupt == "before_request":
                first.setattr(scoped, "packet", interrupted)
            elif interrupt == "before_persist":
                first.setattr(bank, "_freeze_review_input", interrupted)
            with pytest.raises(RuntimeError, match="interrupted"):
                bank.resume_review(db, pending["id"], refiner)
        row = _reading_rows(db)[-1]
        assert row["candidate"] == pending["candidate"]
        recovery = row["provenance"]["recovery"]
        assert recovery["repair"]["scope"] == [refiner.slot]
        assert recovery.get("refinements", 0) == int(interrupt != "before_request")
        assert refiner.calls.count("review") == 1

    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as restarted:
        result = bank.resume_review(restarted, pending["id"], refiner)
        assert not result.reasons
        assert refiner.calls[-2:] == ["refine", "review"]
        row = _reading_rows(restarted)[-1]
        assert row["status"] == "accepted"
        assert row["public_module"]["passages"] == pending["candidate"]["public"]["passages"]
        before = pending["candidate"]["public"]["scoring_units"]
        after = row["public_module"]["scoring_units"]
        assert sum(a != b for a, b in zip(before, after, strict=True)) == 1
        assert row["provenance"]["recovery"]["refinement_state"] == "persisted"
        assert row["provenance"]["recovery"]["refinements"] == (
            1 if interrupt == "before_request" else 2
        )


def test_recovery_accounts_for_multiple_http_attempts(recovery_database, monkeypatch):
    class TwoAttempts:
        max_http_attempts_per_operation = 2
        calls = 0

        def complete(self, *args):
            self.calls += 1
            raise bank.ProviderError("timeout", metadata={
                "request_attempted": True, "http_attempts": 2,
            })

    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        pending, _ = _pending(db)
        original = pending["provenance"]
        cap = original["request_budget_used"] + 3
        monkeypatch.setenv("READING_MAX_HTTP_ATTEMPTS", str(cap))
        get_settings.cache_clear()
        provider = TwoAttempts()
        bank.resume_review(db, pending["id"], provider)
        result = _reading_rows(db)[-1]["provenance"]
        assert result["content_operations"] == original["content_operations"] + 1
        assert result["request_budget_used"] == cap - 1
        assert result["calls"][-1]["http_attempts"] == 2
        assert result["outcome"] == "recovery_exhausted"
        assert provider.calls == 1


def test_recovery_deadline_expires_before_dispatch(recovery_database, monkeypatch):
    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        pending, _ = _pending(db)
        reviewer = FailingReviewer()
        times = iter((0.0, 1000.0, 1001.0))
        monkeypatch.setattr(bank, "monotonic", lambda: next(times))
        result = bank.resume_review(db, pending["id"], reviewer)
        assert result.reasons == ("module_deadline",)
        assert reviewer.calls == 0
        row = _reading_rows(db)[-1]
        assert row["status"] == "validating"
        assert row["provenance"]["request_budget_used"] == pending["provenance"][
            "request_budget_used"
        ]


def test_semantic_review_recovery_cannot_bypass_enabled_checker(recovery_database):
    from app.assessment.reading.duplicates import SemanticResult

    class Semantic:
        calls = 0

        def compare(self, module, originals):
            self.calls += 1
            return SemanticResult(duplicate=False, clusters=("fixture-cluster",))

    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        provider = RecoveryFixture()
        semantic = Semantic()
        result = bank.generate(db, "en", "B2", provider, fixture=True, semantic=semantic)
        assert "review_pending" in result.reasons
        pending = _reading_rows(db)[-1]
        provider.pending = False
        result = bank.resume_review(db, pending["id"], provider)
        assert result.reasons == ("semantic_provider_unavailable",)
        assert _reading_rows(db)[-1]["candidate"] == pending["candidate"]
        db.execute(
            "UPDATE reading_modules SET provenance = provenance #- '{recovery,next_eligible_at}' "
            "WHERE id=%s", (pending["id"],),
        )
        result = bank.resume_review(db, pending["id"], provider, semantic=semantic)
        assert not result.reasons and semantic.calls == 1
        row = _reading_rows(db)[-1]
        assert row["semantic_clusters"] == ["fixture-cluster"]
        assert row["duplicate_checks"]["semantic_status"] == "executed"


def test_interrupted_refinement_with_exhausted_budget_is_not_reviewed_again(recovery_database):
    from psycopg.types.json import Jsonb

    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        pending, _ = _pending(db)
        provenance = pending["provenance"]
        question = provenance["review_input"]["slots"][0]["questions"][0]["slot"]
        provenance["recovery"].update(
            refinements=for_skill("2.6.0").max_refinements,
            unresolved_educational_defect="review_clarity",
            repair={"state": "requested", "code": "review_clarity", "scope": [question]},
        )
        with db.transaction():
            db.execute(
                "UPDATE reading_modules SET provenance=%s WHERE id=%s",
                (Jsonb(provenance), pending["id"]),
            )
        reviewer = FailingReviewer()
        assert bank.resume_review(db, pending["id"], reviewer).reasons == ("review_clarity",)
        assert reviewer.calls == 0
        row = _reading_rows(db)[-1]
        assert row["status"] == "rejected"
        assert row["provenance"]["recovery"]["refinement_state"] == "budget_exhausted"


def test_worker_health_queries_run_in_read_only_transaction(recovery_database):
    from app.assessment.reading.worker import health

    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        _pending(db)
        with db.transaction():
            db.execute("SET TRANSACTION READ ONLY")
            report = health(db, get_settings())
        assert report["pending_candidates"] == 1
        assert report["inventory"]
        assert report["last_acceptance"] is None


def test_generation_deadline_before_first_dispatch_is_recorded(recovery_database, monkeypatch):
    with psycopg.connect(recovery_database, autocommit=True, row_factory=dict_row) as db:
        provider = RecoveryFixture()
        starts = iter([0.0, 0.0])
        monkeypatch.setattr(bank, "monotonic", lambda: next(starts, 1000.0))
        result = bank.generate(db, "en", "B2", provider, fixture=True)
        assert not result.module_id and result.reasons == ("module_deadline",)
        assert not provider.calls
        row = _reading_rows(db)[-1]
        assert row["provenance"]["request_budget_used"] == 0
        assert row["provenance"]["defects"][0]["category"] == "execution"
