"""Versioned, deterministic sentence references for frozen passages.

Models cite these identifiers instead of reproducing long quotations. The index
is built once from the canonical paragraph text and travels with the frozen
passage, so a later tokenizer change cannot change an existing citation.
"""

import re
from dataclasses import dataclass

SENTENCE_INDEX_VERSION = "sentence-index-1"
_ABBREVIATIONS = frozenset({
    "mr", "mrs", "ms", "dr", "prof", "sr", "jr", "st", "vs", "etc",
    "e.g", "i.e", "u.s", "u.k", "no", "fig", "approx",
})


@dataclass(frozen=True)
class Sentence:
    id: str
    paragraph: str
    start: int
    end: int
    text: str


def _ends_sentence(text: str, end: int) -> bool:
    punctuation = end
    while punctuation > 0 and text[punctuation - 1] in "\"')]":
        punctuation -= 1
    if punctuation == 0 or text[punctuation - 1] not in ".!?":
        return False
    if text[punctuation - 1] != ".":
        return True
    match = re.search(r"([A-Za-z.]+)$", text[: punctuation - 1])
    if match is None:
        return True
    word = match.group(1).casefold().rstrip(".")
    return word not in _ABBREVIATIONS and len(word) > 1


def split_sentences(text: str) -> list[tuple[int, int, str]]:
    spans: list[tuple[int, int, str]] = []
    start = 0
    for match in re.finditer(r"[.!?]+[\"')\]]*\s+", text):
        end = match.start() + len(match.group().rstrip())
        if _ends_sentence(text, end):
            value = text[start:end].strip()
            if value:
                leading = len(text[start:end]) - len(text[start:end].lstrip())
                spans.append((start + leading, end, value))
            start = match.end()
    tail = text[start:]
    value = tail.strip()
    if value:
        leading = len(tail) - len(tail.lstrip())
        spans.append((start + leading, len(text), value))
    return spans


def sentence_index(paragraphs: dict[str, str]) -> dict[str, Sentence]:
    result: dict[str, Sentence] = {}
    for paragraph_ref, text in paragraphs.items():
        for number, (start, end, value) in enumerate(split_sentences(text), 1):
            result[f"{paragraph_ref}{number}"] = Sentence(
                id=f"{paragraph_ref}{number}",
                paragraph=paragraph_ref,
                start=start,
                end=end,
                text=value,
            )
    return result


def annotated_passage(
    paragraphs: dict[str, str], *, index: dict[str, Sentence] | None = None,
) -> list[dict]:
    if index is None:
        index = sentence_index(paragraphs)
    grouped: dict[str, list[str]] = {ref: [] for ref in paragraphs}
    for sentence in index.values():
        grouped[sentence.paragraph].append(f"[{sentence.id}] {sentence.text}")
    return [
        {"ref": ref, "text": " ".join(grouped[ref])}
        for ref in paragraphs
    ]
