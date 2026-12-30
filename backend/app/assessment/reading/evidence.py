"""Location and diagnostics shared by evidence resolution and validation."""

import re

from app.assessment.reading.contracts import Span
from app.assessment.reading.text import ReadingError


def _matching_ranges(text, excerpt, whole_words):
    escaped = re.escape(excerpt)
    if whole_words:
        escaped = rf"(?<!\w){escaped}(?!\w)"
    return (match.span(1) for match in re.finditer(rf"(?=({escaped}))", text))


def excerpt_locations(
    text: str, excerpt: str, *, whole_words=False, start=0, end=None,
) -> list[tuple[int, int]]:
    """Find exact occurrences first and preserve source offsets for case-only matches."""
    if not excerpt.strip():
        return []
    end = len(text) if end is None else end
    whole_words = whole_words or excerpt.isalpha()
    exact = [
        (a, b) for a, b in _matching_ranges(text, excerpt, whole_words)
        if start <= a < b <= end
    ]
    if exact:
        return exact

    boundaries = {0: 0}
    parts = []
    offset = 0
    for i, character in enumerate(text, 1):
        folded = character.casefold()
        parts.append(folded)
        offset += len(folded)
        boundaries[offset] = i
    return [
        (boundaries[a], boundaries[b])
        for a, b in _matching_ranges("".join(parts), excerpt.casefold(), whole_words)
        if a in boundaries and b in boundaries and start <= boundaries[a] < boundaries[b] <= end
    ]


def resolve_excerpt(text, excerpt, *, start=0, end=None, context=None, whole_words=False):
    """Apply explicitly supplied location constraints before choosing an occurrence."""
    end = len(text) if end is None else end
    if context is not None:
        contexts = excerpt_locations(text, context, start=start, end=end)
        if len(contexts) != 1:
            return []
        start, end = contexts[0]
    return excerpt_locations(text, excerpt, whole_words=whole_words, start=start, end=end)


def spans_overlap(left: tuple[int, int], right: tuple[int, int]) -> bool:
    return left[0] < right[1] and right[0] < left[1]


def span_location(span: Span) -> tuple[str, str, int, int]:
    # Offsets are half-open character offsets in the frozen paragraph. They
    # already identify the sentence(s), including excerpts spanning a boundary.
    return span.passage_id, span.paragraph_id, span.start, span.end


def span_record(span: Span, sentences, paragraph_ref: str) -> dict:
    return {
        "id": span.id,
        "passage_id": span.passage_id,
        "paragraph_id": span.paragraph_id,
        "paragraph_ref": paragraph_ref,
        "sentence_ids": [
            sentence.id for sentence in sentences
            if sentence.paragraph == paragraph_ref
            and span.start < sentence.end and sentence.start < span.end
        ],
        "start": span.start,
        "end": span.end,
        "offset_unit": "paragraph_character",
        "text": span.text,
    }


def span_conflict(
    question_id, first, second, *, classification, rule, other_question_id=None,
) -> dict:
    return {
        "classification": classification,
        "rule": rule,
        "conflicts": [
            {"question_id": owner, "reference": reference, "span": span}
            for owner, (reference, span) in zip(
                (other_question_id or question_id, question_id), (first, second), strict=True,
            )
        ],
    }


def check_span_location(span: Span, passage_id: str, paragraph_text: str | None) -> None:
    if span.passage_id != passage_id:
        classification = "passage_id_mismatch"
    elif paragraph_text is None:
        classification = "missing_paragraph_identifier"
    elif not 0 <= span.start < span.end <= len(paragraph_text):
        classification = "offset_out_of_bounds"
    elif paragraph_text[span.start:span.end] != span.text:
        classification = "span_text_mismatch"
    else:
        return
    raise ReadingError("invalid_span", observed={
        "classification": classification,
        "expected_passage_id": passage_id,
        "passage_id": span.passage_id,
        "paragraph_id": span.paragraph_id,
        "start": span.start,
        "end": span.end,
    })
