"""Exact passage identity and budgeted semantic duplicate adjudication."""

import re
from dataclasses import asdict, dataclass
from hashlib import sha256
from itertools import chain, combinations, product
from typing import Protocol

from app.assessment.reading.contracts import PublicModule
from app.assessment.reading.text import ReadingError, normal
from app.footprints import traced

from . import attempt_log


class DuplicateRejection(ReadingError):
    def __init__(self, reason: str, checks: "DuplicateChecks"):
        super().__init__(reason)
        self.checks = checks
        self.semantic_status = checks.semantic_status

    def record(self):
        return {"outcome": str(self), **asdict(self.checks)}


NEAR_THRESHOLD = 0.72
SHINGLE_WORDS = 5


def content_hash(text: str):
    return sha256(normal(text).encode()).hexdigest()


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
    max_similarity: float
    comparisons: list[dict]


def passage_comparisons(module, originals):
    current = [(p, content_hash(p.text), shingles(p.text)) for p in module.passages]
    archive = [
        (p, content_hash(p.text), shingles(p.text))
        for original in originals for p in original.passages
    ]
    for (a, a_hash, a_words), (b, b_hash, b_words) in chain(
        combinations(current, 2), product(current, archive),
    ):
        yield a, b, tuple(sorted((a_hash, b_hash))), (
            1.0 if a_hash == b_hash else _overlap(a_words, b_words)
        )


@traced
def check_duplicates(
    module: PublicModule,
    originals: list[PublicModule],
    semantic: SemanticProvider | None,
    *,
    verdicts=None,
):
    hashes = [content_hash(p.text) for p in module.passages]
    module_hash = sha256(":".join(sorted(hashes)).encode()).hexdigest()
    maximum = 0.0
    comparisons = []
    statuses = set()
    for a, b, pair, score in passage_comparisons(module, originals):
        maximum = max(maximum, score)
        reviewed = (verdicts or {}).get(pair)
        if score < NEAR_THRESHOLD and reviewed != "duplicate":
            continue
        verdict = "exact" if pair[0] == pair[1] else reviewed or "unresolved"
        comparisons.append({
            "passage_ids": [a.id, b.id], "hashes": list(pair),
            "similarity": score, "verdict": verdict,
        })
        statuses.add(verdict)

    clusters: list[str] = []
    status = "not_needed"
    reason = None
    if "exact" in statuses:
        status, reason = "not_run", "exact_duplicate"
    elif "duplicate" in statuses:
        status, reason = "executed", "semantic_duplicate"
    elif semantic is not None:
        try:
            result = semantic.compare(module, originals)
        except SemanticUnavailable:
            status = "unavailable"
        else:
            status, clusters = "executed", sorted(set(result.clusters))
            if result.duplicate:
                reason = "semantic_duplicate"
            else:
                for comparison in comparisons:
                    if comparison["verdict"] == "unresolved":
                        comparison["verdict"] = "distinct"
                statuses.discard("unresolved")
    elif comparisons:
        status = "executed"
    if reason is None and "unresolved" in statuses:
        status, reason = "unresolved", "duplicate_review_unresolved"

    checks = DuplicateChecks(
        module_hash, hashes, clusters, status, len(originals), maximum, comparisons,
    )
    attempt_log.record("duplicate_check", "passage-comparisons",
                       status=reason or "passed", data=asdict(checks))
    if reason:
        raise DuplicateRejection(reason, checks)
    return checks
