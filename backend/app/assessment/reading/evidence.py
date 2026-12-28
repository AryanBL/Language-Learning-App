"""Location and diagnostics shared by evidence resolution and validation."""

from app.assessment.reading.contracts import Span
from app.assessment.reading.text import ReadingError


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
