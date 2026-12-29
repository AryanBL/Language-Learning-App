"""Versioned, deterministic sentence references for frozen passages.

Models cite these identifiers instead of reproducing long quotations. The index
is built once from the canonical paragraph text and travels with the frozen
passage, so a later tokenizer change cannot change an existing citation.
"""

import json
import re
from collections.abc import Mapping
from dataclasses import asdict, dataclass, replace
from hashlib import sha256
from types import MappingProxyType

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


@dataclass(frozen=True)
class FrozenPassageIndex:
    slot: str
    title: str
    paragraphs: Mapping[str, str]
    sentences: Mapping[str, Sentence]
    version: str

    @classmethod
    def freeze(cls, passage: dict):
        paragraphs = {p["ref"]: p["text"] for p in passage["paragraphs"]}
        return cls._from_sentences(passage, sentence_index(paragraphs))

    @classmethod
    def _from_sentences(cls, passage: dict, sentences: dict[str, Sentence]):
        paragraphs = {p["ref"]: p["text"] for p in passage["paragraphs"]}
        version = sha256(json.dumps([
            SENTENCE_INDEX_VERSION, passage["slot"], passage["title"], list(paragraphs.items()),
            [asdict(sentence) for sentence in sentences.values()],
        ], ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()
        return cls(
            passage["slot"], passage["title"], MappingProxyType(paragraphs),
            MappingProxyType(sentences), version,
        )

    def matches(self, passage: dict) -> bool:
        return (
            self.slot == passage["slot"]
            and self.title == passage["title"]
            and list(self.paragraphs.items()) == [
                (p["ref"], p["text"]) for p in passage["paragraphs"]
            ]
        )

    def revise(self, passage: dict):
        """Retain untouched coordinates and retire sentence IDs in rewritten paragraphs."""
        if self.matches(passage):
            return self
        paragraphs = {p["ref"]: p["text"] for p in passage["paragraphs"]}
        if (
            passage["slot"] != self.slot or passage["title"] != self.title
            or list(paragraphs) != list(self.paragraphs)
        ):
            raise ValueError("passage_version_mismatch")
        sentences: dict[str, Sentence] = {}
        for ref, text in paragraphs.items():
            if text == self.paragraphs[ref]:
                sentences.update((key, row) for key, row in self.sentences.items()
                                 if row.paragraph == ref)
                continue
            revision = sha256(f"{self.version}:{text}".encode()).hexdigest()[:12]
            for sentence in sentence_index({ref: text}).values():
                key = f"{sentence.id}-{revision}"
                sentences[key] = replace(sentence, id=key)
        return self._from_sentences(passage, sentences)

    def packet(self) -> dict:
        return {
            "passage_version": self.version,
            "sentence_index_version": SENTENCE_INDEX_VERSION,
            "sentence_index": [asdict(sentence) for sentence in self.sentences.values()],
        }

    @classmethod
    def restore(cls, passage: dict, packet: dict):
        rows = [Sentence(**row) for row in packet["sentence_index"]]
        index = cls._from_sentences(passage, {row.id: row for row in rows})
        if (
            packet["sentence_index_version"] != SENTENCE_INDEX_VERSION
            or packet["passage_version"] != index.version
            or len(rows) != len(index.sentences)
        ):
            raise ValueError("passage_version_mismatch")
        for row in rows:
            source = index.paragraphs[row.paragraph]
            if not (0 <= row.start < row.end <= len(source)
                    and source[row.start:row.end] == row.text):
                raise ValueError("passage_version_mismatch")
        return index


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
        spans.append((start + leading, len(text.rstrip()), value))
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
    paragraphs: dict[str, str], *, index: Mapping[str, Sentence] | None = None,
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
