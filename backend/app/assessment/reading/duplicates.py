"""Exact and local text overlap checks with an optional semantic provider."""

import re
from dataclasses import dataclass
from hashlib import sha256
from itertools import chain, combinations, product
from typing import Protocol

from app.assessment.reading.contracts import PublicModule
from app.assessment.reading.text import ReadingError, normal
from app.footprints import traced


class DuplicateRejection(ReadingError):
    def __init__(self, reason: str, semantic_status: str):
        super().__init__(reason)
        self.semantic_status = semantic_status


NEAR_THRESHOLD = 0.72
SHINGLE_WORDS = 5


def content_hash(text: str):
    words = re.findall(r"[^\W_]+(?:['‐‑-][^\W_]+)*", normal(text))
    return sha256(" ".join(words).encode()).hexdigest()


def shingles(text: str):
    words = re.findall(r"[^\W_]+(?:['‐‑-][^\W_]+)*", normal(text))
    return {tuple(words[i : i + SHINGLE_WORDS]) for i in range(len(words) - SHINGLE_WORDS + 1)}


def similarity(a: str, b: str):
    return _overlap(shingles(a), shingles(b))


def _overlap(one, two):
    return len(one & two) / len(one | two) if one or two else 0.0


@dataclass(frozen=True)
class SemanticResult:
    clusters: tuple[str, ...]
    duplicate: bool


class SemanticUnavailable(Exception):
    pass


class SemanticProvider(Protocol):
    def compare(self, module: PublicModule, originals: list[PublicModule]) -> SemanticResult: ...


@dataclass(frozen=True)
class DuplicateChecks:
    module_hash: str
    passage_hashes: list[str]
    clusters: list[str]
    semantic_status: str
    compared_modules: int


@traced
def check_duplicates(
    module: PublicModule,
    originals: list[PublicModule],
    semantic: SemanticProvider | None,
):
    current = [p.text for p in module.passages]
    archive = [p.text for original in originals for p in original.passages]
    hashes = [content_hash(text) for text in current]
    if len(set(hashes)) != len(hashes) or set(hashes).intersection(map(content_hash, archive)):
        raise DuplicateRejection("exact_duplicate", "not_run")
    samples = [shingles(text) for text in current]
    for a, b in chain(combinations(samples, 2), product(samples, map(shingles, archive))):
        if _overlap(a, b) >= NEAR_THRESHOLD:
            raise DuplicateRejection("near_duplicate", "not_run")
    statuses = "unavailable"
    clusters: list[str] = []
    if semantic is not None:
        try:
            result = semantic.compare(module, originals)
        except SemanticUnavailable:
            statuses = "unavailable"
        else:
            if result.duplicate:
                raise DuplicateRejection("semantic_duplicate", "executed")
            statuses, clusters = "executed", sorted(set(result.clusters))
    module_hash = sha256(":".join(sorted(hashes)).encode()).hexdigest()
    return DuplicateChecks(module_hash, hashes, clusters, statuses, len(originals))
