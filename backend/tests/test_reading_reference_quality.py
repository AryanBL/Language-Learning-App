import json
from copy import deepcopy
from html import unescape
from pathlib import Path

import pytest
from test_reading_preflight import (
    approve,
    distractor,
    locate,
    opportunity,
    opportunity_verdict,
    rejection_codes,
    verdict,
)

from app.assessment.reading import bank, diagnostic, preflight
from app.assessment.reading.draft_contracts import DraftReference
from app.assessment.reading.sentences import FrozenPassageIndex

CASES = json.loads(
    (Path(__file__).parent / "fixtures" / "reading_gapgpt_c1_references.json").read_text(),
)


def highlighted_passage(index, candidate):
    target = candidate.target
    return [
        {"ref": ref, "text": preflight.highlight(text, target.start, target.end)
         if ref == target.paragraph else preflight.escape(text, quote=False)}
        for ref, text in index.paragraphs.items()
    ]


def campaign_candidate(case, index, number=0, occurrence=None):
    raw = deepcopy(case["planning"]["reference_candidates"][number])
    mention = raw["target"]
    target = locate(index, mention["paragraph"], mention["sentence_id"], mention["text"])
    if occurrence is not None:
        start = occurrence
        target.update(start=start, end=start + len(mention["text"]))
    raw["target"] = target
    raw["distractors"] = [distractor(text, target["sentence_id"]) for text in raw["distractors"]]
    return preflight.ReferenceCandidate.model_validate(raw)


def competing_symbols():
    return [
        preflight.CandidateDistractor(
            text=text,
            initial_plausibility=plausibility,
            shared_features="A singular means of giving collective memory public form.",
            elimination=elimination,
            evidence_sentence_ids=ids,
        )
        for text, plausibility, elimination, ids in (
            (
                "A brass plaque",
                "A physical marker could turn an event into a public symbol.",
                "The plaque fixes names in paragraph A. Paragraph D describes the flood mark "
                "that later residents consult when another storm comes.",
                ["a2", "d2", "d8"],
            ),
            (
                "A shared story",
                "A common account can carry a moral obligation forward.",
                "Paragraph C uses a story to explain belonging. Paragraph D's symbol "
                "is the mark residents keep on the wall for years.",
                ["c2", "d2", "d5"],
            ),
            (
                "A ceremony",
                "A commemorative practice can transform an event into a symbol.",
                "Paragraph E assigns the ceremony a silencing role. Residents' shared duty "
                "in the flood example comes from the line on the wall.",
                ["e6", "d5", "d8"],
            ),
        )
    ]


def campaign_verdict(candidate, raw):
    """Attach the recorded judgments to current option IDs and keep the original explanations."""
    by_text = {row["text"]: row for row in raw["distractors"]}
    row = verdict(candidate)
    return row.model_copy(
        update={
            "explanation": raw["explanation"],
            "resolved_antecedent": preflight.Mention.model_validate(raw["resolved_antecedent"]),
            "distractors": [
                item.model_copy(
                    update={
                        "semantically_compatible": by_text[text]["plausible"],
                        "contextually_plausible": by_text[text]["plausible"],
                        "difficulty_appropriate": by_text[text]["plausible"],
                        "ruled_out": by_text[text]["ruled_out"],
                        "explanation": by_text[text]["explanation"],
                    }
                )
                for item in row.distractors
                if (text := preflight.review_options(candidate)[item.option_id]) in by_text
            ],
        }
    )


@pytest.mark.parametrize("count", (2, 3))
def test_exact_highlight_with_repeated_unicode_and_punctuation(count):
    sentence = "In Québec 📚, ‘it’ survived because Ana kept it"
    if count == 3:
        sentence += "—it mattered"
    source = {
        "slot": "passage-a",
        "title": "Notes & records",
        "paragraphs": [
            {"ref": "a", "text": "The record arrived.  " + sentence + ".\n"},
            {"ref": "b", "text": "Before anyone asked, Ana said it was safe. <u> remains literal."},
        ],
    }
    index = FrozenPassageIndex.freeze(source)
    packet = index.packet()
    case = CASES["remember"]
    matches = preflight._occurrences(index.sentences["a2"].text, "it")
    assert len(matches) == count
    for number, match in enumerate(matches, 1):
        start = index.sentences["a2"].start + match.start()
        span = preflight.resolve_span(index, preflight.SpanSelection(
            sentence_id="a2", start=match.start(), end=match.end(),
        ))
        assert (span.start, span.end, span.text) == (start, start + 2, "it")
        candidate = campaign_candidate(case, index)
        candidate.target = preflight.ReferenceTarget(
            paragraph="a",
            sentence_id="a2",
            text="it",
            start=start,
            end=start + 2,
        )
        rendered = highlighted_passage(index, candidate)
        assert rendered[0]["text"].count("<u>it</u>") == 1
        assert rendered[0]["text"].index("<u>it</u>") == start
        assert f"occurrence {number} of “it”" in preflight.reference_prompt(index, candidate)
        assert "<u>" not in rendered[1]["text"]
        assert [unescape(row["text"].replace("<u>it</u>", "it")) for row in rendered] == [
            row["text"] for row in source["paragraphs"]
        ]
    assert index.packet() == packet
    assert index.matches(source)


def test_offsets_are_exact_and_scoped_to_the_frozen_sentence_and_paragraph():
    case = CASES["streets"]
    index = FrozenPassageIndex.freeze(case["passage"])
    target = campaign_candidate(case, index, 2).target
    assert preflight.target_location(index, target) == (target.start, target.end)
    for change in (
        {"start": -1},
        {"end": len(index.paragraphs["d"]) + 1},
        {"start": target.start - 2, "end": target.start},
        {"sentence_id": "d6"},
        {"paragraph": "e"},
        {"text": "It"},
    ):
        assert preflight.target_location(index, target.model_copy(update=change)) is None
    clipped = locate(index, "d", "d7", "pre")
    assert (
        preflight.target_location(index, preflight.ReferenceTarget.model_validate(clipped)) is None
    )


def test_remember_preserves_the_line_and_rejects_answer_in_distractor_array():
    case = CASES["remember"]
    index = FrozenPassageIndex.freeze(case["passage"])
    assert index.version == case["planning"]["passage_version"] == case["review"]["passage_version"]
    candidate = campaign_candidate(case, index)
    (raw,) = case["review"]["verdicts"]
    assert raw["resolved_antecedent"]["text"] == "The line"
    assert len(raw["distractors"]) == 4
    review = campaign_verdict(candidate, raw)
    proposal = opportunity(index, candidate)
    row = opportunity_verdict(index, proposal, candidate, review)
    response = preflight.OpportunityReviewResponse(
        passage_version=index.version, verdicts=[row], conflicts=[], passage_repairs=[],
    )
    row.options.append(row.options[0])
    _, rejected = preflight.approve_opportunities(response, index, {proposal.id: proposal})
    assert "opportunity_option_coverage" in rejection_codes(rejected)[proposal.id]
    row.options.pop()
    approved, rejected = preflight.approve_opportunities(response, index, {proposal.id: proposal})
    assert not approved
    assert review.resolved_antecedent == candidate.antecedent
    assert "incompatible_antecedent" in rejection_codes(rejected)[proposal.id]
    assert len({defect.path[-1] for defect in rejected[proposal.id]}) == 3


def test_streets_replays_location_errors_and_museum_ownership():
    case = CASES["streets"]
    index = FrozenPassageIndex.freeze(case["passage"])
    assert index.version == case["planning"]["passage_version"]
    threshold, museum, memory = (campaign_candidate(case, index, i) for i in range(3))
    assert {candidate.slot for candidate in (threshold, museum, memory)} == {"q-a-10"}
    assert preflight.reference_issue(threshold, index) == "invalid_antecedent_location"
    assert preflight.mention_location(
        index,
        threshold.antecedent.model_copy(
            update={"text": "The threshold"},
        ),
    )
    unresolved = memory.model_copy(
        update={
            "target": memory.target.model_copy(
                update={"start": 0, "end": 0},
            )
        }
    )
    assert preflight.reference_issue(unresolved, index) == "ambiguous_target_occurrence"
    sentence = index.sentences["d7"]
    first, second = [
        sentence.start + m.start() for m in preflight._occurrences(sentence.text, "it")
    ]
    assert "power preserved <u>it</u> but because families kept it" in next(
        p["text"] for p in highlighted_passage(index, memory) if p["ref"] == "d"
    )
    second_memory = campaign_candidate(case, index, 2, occurrence=second)
    assert "power preserved it but because families kept <u>it</u>" in next(
        p["text"] for p in highlighted_passage(index, second_memory) if p["ref"] == "d"
    )
    assert preflight.target_location(index, memory.target) == (first, first + 2)
    (raw,) = case["review"]["verdicts"]
    review = campaign_verdict(museum, raw)
    assert review.resolved_antecedent.text == "the little museum"
    approved, rejected = approve(index, [museum], review)
    assert not approved
    assert {row.path[-1] for row in rejected[museum.id]} == {
        id_ for id_, text in preflight.candidate_options(opportunity(index, museum), index).items()
        if text != museum.antecedent.text
    }
    assert all(
        row.grammatically_compatible and not row.semantically_compatible
        for row in review.distractors
    )
    assert "contained item" in " ".join(row.explanation for row in review.distractors)

    # A corrected location still needs independent resolution and viable alternatives.
    corrected = threshold.model_copy(
        update={
            "antecedent": threshold.antecedent.model_copy(
                update={"text": "The threshold"},
            )
        }
    )
    assert preflight.reference_issue(corrected, index) is None
    rejected = approve(index, [corrected], verdict(corrected, decision="ambiguous"))[1]
    assert "multiple_defensible_antecedents" in rejection_codes(rejected)[corrected.id]


def test_same_sentence_candidates_keep_their_own_ids_and_frozen_occurrences():
    case = CASES["streets"]
    index = FrozenPassageIndex.freeze(case["passage"])
    first = campaign_candidate(case, index, 2)
    first.distractors = [
        preflight.CandidateDistractor.model_validate(distractor(text, sentence))
        for text, sentence in [
            ("a transcript", "c6"),
            ("a dominant account", "f3"),
            ("the record", "f3"),
        ]
    ]
    second = first.model_copy(
        update={
            "id": "ref-drawers",
            "target": campaign_candidate(
                case,
                index,
                2,
                occurrence=index.paragraphs["d"].index("it in drawers"),
            ).target,
        }
    )
    references, rejected = approve(index, [first, second], verdict(first), verdict(second))
    assert not rejected
    draft = DraftReference(
        family="REFERENCE_IDENTIFICATION",
        candidate_id=second.id,
        slot=second.slot,
        prompt="What does it refer to?",
        justification="The clause resumes memory.",
        expression=second.target.model_dump(include={"paragraph", "text"}),
        referent=second.antecedent.model_dump(include={"paragraph", "text"}),
        options=[
            {"ref": ref, "text": text}
            for ref, text in zip(
                "abcd",
                [second.antecedent.text, *(d.text for d in second.distractors)],
                strict=True,
            )
        ],
        answer="a",
        additional_anchors=[],
    )
    selected = preflight.select_reference(draft, references)
    assert selected.candidate == second
    assert preflight.approved_reference_issue(selected, index, "A2") == (
        "distractor_difficulty_mismatch"
    )
    stale = FrozenPassageIndex.freeze({**case["passage"], "title": "A later version"})
    assert preflight.approved_reference_issue(selected, stale, "C1") == "passage_version_mismatch"
    proposal = opportunity(index, first)
    response = preflight.OpportunityReviewResponse(
        passage_version=index.version,
        verdicts=[opportunity_verdict(index, proposal, first, verdict(first))],
        conflicts=[], passage_repairs=[],
    )
    with pytest.raises(bank.DraftFailure, match="passage_version_mismatch"):
        preflight.approve_opportunities(response, stale, {proposal.id: proposal})


@pytest.mark.parametrize(("level", "expected"), [("A2", True), ("C1", False)])
def test_clear_elimination_is_acceptable_at_a2_when_it_would_be_too_easy_at_c1(level, expected):
    case = CASES["remember"]
    index = FrozenPassageIndex.freeze(case["passage"])
    candidate = campaign_candidate(case, index)
    candidate.distractors = competing_symbols()
    proposal = opportunity(index, candidate, level)
    row = opportunity_verdict(index, proposal, candidate, verdict(candidate))
    row.options[0].difficulty_appropriate = expected
    for option in row.options:
        if not option.defensible:
            option.difficulty_appropriate = expected
    approved, rejected = preflight.approve_opportunities(
        preflight.OpportunityReviewResponse(
            passage_version=index.version, verdicts=[row], conflicts=[], passage_repairs=[],
        ),
        index, {proposal.id: proposal},
    )
    assert bool(approved) == expected
    if not expected:
        assert {d.code for d in rejected[proposal.id]} == {"distractor_difficulty_mismatch"}


def test_diagnostic_reports_blocking_stage_and_trace_wide_counts():
    result = diagnostic.outcome(
        {
            "status": "rejected",
            "provenance": {
                "stages": {"passage_length_check": "passed", "question_feasibility": "failed"},
                "defects": [{"category": "structural", "stage": "question_feasibility"}],
                "recovery_events": [{"stage": "passage_length_check"}],
                "call_counts": {"passage": 1, "question_feasibility": 1},
                "trace_call_counts": {"passage": 2, "length_repair": 1, "question_feasibility": 2},
            },
        }
    )
    assert result["passage_valid"]
    assert result["first_failing_stage"] == "question_feasibility"
    assert result["resource_accounting"]["call_counts"] == {
        "passage": 2, "length_repair": 1, "question_feasibility": 2,
    }
