"""Writing V3 tokenization, traceability and deterministic CEFR rules."""

import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from app.assessment.contracts import BANDS, Band
from app.assessment.writing_v3.contracts import Rating, Span

VERSION = "writing-v3-offline-2"
TOKENIZER = "english-word-spans-1"
RUBRIC = Path(__file__).with_name("rubric.md").read_text(encoding="utf-8")
MINIMUMS = (50, 240, 500)
RANGES = ((50, 100), (240, 420), (500, 800))
CEILINGS: tuple[Band, ...] = ("A2", "B2", "C2")
CORE = ("grammar", "vocabulary", "coherence", "style_register")
STAGE_CAP = 8
ATTEMPT_CAP = 80
RECOVERY_CAP = 2


@dataclass
class Defect(Exception):
    code: str
    path: str
    expectation: str


def word_count(text: str) -> int:
    """Count Unicode letter/number runs, internal apostrophes/hyphens and decimals."""
    count = 0
    offset = 0
    while offset < len(text):
        if not text[offset].isalnum():
            offset += 1
            continue
        count += 1
        decimal = False
        offset += 1
        while offset < len(text):
            char = text[offset]
            if char.isalnum() or unicodedata.category(char).startswith("M"):
                offset += 1
                continue
            if offset + 1 == len(text):
                break
            before, after = text[offset - 1], text[offset + 1]
            if char in "'’\u002d\u2010\u2011" and after.isalnum():
                offset += 1
                continue
            if char == "." and before.isdecimal() and after.isdecimal() and not decimal:
                decimal = True
                offset += 1
                continue
            break
    return count


def span_range(original: str, span: Span, path: str) -> tuple[int, int]:
    start = span.start
    if start is None:
        start = original.find(span.quote)
        if start >= 0 and original.find(span.quote, start + 1) >= 0:
            raise Defect("ambiguous_quote", path, "Provide the zero-based start for this quote.")
    if start < 0 or not original.startswith(span.quote, start):
        raise Defect("quote_mismatch", path, "Quote the exact original at its stated start.")
    span.start = start
    return start, start + len(span.quote)


def verify_spans(
    original: str, spans: list[Span], path: str,
    allowed: list[tuple[int, int]] | None = None,
) -> list[tuple[int, int]]:
    located = []
    for index, span in enumerate(spans):
        field = f"{path}/{index}"
        start, end = span_range(original, span, field)
        if allowed is not None and not any(a <= start and end <= b for a, b in allowed):
            raise Defect("ineligible_quote", field, "Use evidence from eligible English spans.")
        located.append((start, end))
    return located


def language_ranges(original: str, language) -> list[tuple[int, int]]:
    english = sorted(verify_spans(original, language.english, "/english"))
    other = sorted(verify_spans(original, language.other_language, "/other_language"))
    classified = sorted(english + other)
    if any(left[1] > right[0] for left, right in zip(classified, classified[1:])):
        raise Defect("overlapping_language_spans", "/english", "Use non-overlapping spans.")
    if language.status == "PREDOMINANTLY_NON_ENGLISH":
        if not other:
            raise Defect("missing_language_evidence", "/other_language", "Cite non-English text.")
        return []
    if language.status == "MIXED_LANGUAGE":
        if not english or not other:
            raise Defect("missing_language_evidence", "/", "Cite both languages in the response.")
        return english
    start = 0
    regions = []
    for left, right in other:
        regions.append((start, left))
        start = right
    regions.append((start, len(original)))
    return [(left, right) for left, right in regions if left < right]


def rating_evidence(original: str, spans: list[tuple[int, int]], rating: Rating) -> None:
    for name in rating.dimensions.__class__.model_fields:
        value = getattr(rating.dimensions, name)
        field = f"/dimensions/{name}/evidence"
        if value.level != "NOT_OBSERVED" and not value.evidence:
            raise Defect(
                "missing_evidence", f"/dimensions/{name}", "Cite evidence for this dimension.",
            )
        try:
            verify_spans(original, value.evidence, field, spans)
        except Defect as exc:
            raise Defect(exc.code, f"/dimensions/{name}", (
                f"{exc.path}: {exc.expectation} Reassess the dependent dimension judgment."
            )) from exc
    if rating.readability.serious_impairment and not rating.readability.evidence:
        raise Defect(
            "missing_evidence", "/readability/evidence", "Cite the readability impairment.",
        )
    verify_spans(original, rating.readability.evidence, "/readability/evidence", spans)


def task_level(position: int, rating: Rating) -> Band | None:
    levels = [getattr(rating.dimensions, name).level for name in CORE]
    observed = [BANDS.index(level) for level in levels if level != "NOT_OBSERVED"]
    if len(observed) < 3:
        return None
    flexibility = rating.dimensions.flexibility.level
    for target in reversed(BANDS[:BANDS.index(CEILINGS[position - 1]) + 1]):
        rank = BANDS.index(target)
        if min(observed) < rank - 1 or sum(level >= rank for level in observed) < 3:
            continue
        if target == "A1" and not rating.basic_communication:
            continue
        if rank >= BANDS.index("C1") and (
            flexibility == "NOT_OBSERVED" or BANDS.index(flexibility) < rank
        ):
            continue
        return target
    return None


def classify(outcomes: list[dict[str, Any]]) -> dict[str, Any]:
    """Select one qualifying task profile and apply the attempt eligibility ceiling."""
    if len(outcomes) != 3:
        raise ValueError("Classification requires three settled tasks")
    valid = [index for index, task in enumerate(outcomes, 1) if task["status"] == "VALID"]
    ceiling = "C2" if len(valid) == 3 else "B2" if any(i > 1 for i in valid) else "A2"
    scores = {
        index: BANDS.index(score)
        for index in valid if (score := outcomes[index - 1]["level"]) is not None
    }
    limit = BANDS.index(ceiling)
    eligible = {index: min(score, limit) for index, score in scores.items()}
    if not eligible:
        return {"status": "INSUFFICIENT", "level": None, "source_task": None, "ceiling": ceiling}
    # Prefer direct evidence at the selected level when the eligibility ceiling ties two tasks.
    source = max(eligible, key=lambda index: (eligible[index], scores[index] <= limit, -index))
    return {
        "status": "CONFIRMED", "level": BANDS[eligible[source]],
        "source_task": source, "ceiling": ceiling,
    }
