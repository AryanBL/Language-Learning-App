"""Exact passage identity and budgeted semantic duplicate adjudication."""

import re
from dataclasses import asdict, dataclass, field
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
    global_review: dict = field(default_factory=dict)
    disagreements: list[dict] = field(default_factory=list)
    pending_pair_comparisons: list[str] = field(default_factory=list)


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


def global_comparison(module, originals, semantic):
    if semantic is None:
        return {}
    try:
        result = semantic.compare(module, originals)
    except SemanticUnavailable:
        return {"status": "unavailable"}
    return {
        "status": "executed", "duplicate": result.duplicate,
        "clusters": sorted(set(result.clusters)),
    }


@traced
def check_duplicates(
    module: PublicModule,
    originals: list[PublicModule],
    semantic: SemanticProvider | None,
    *,
    verdicts=None,
    required=(),
    pending_pairs=(),
    global_review=None,
    disagreements=(),
):
    hashes = [content_hash(p.text) for p in module.passages]
    module_hash = sha256(":".join(sorted(hashes)).encode()).hexdigest()
    pairs = list(passage_comparisons(module, originals))
    exact = any(hashes[0] == hashes[1] for _, _, hashes, _ in pairs)
    if global_review is None:
        global_review = {} if exact else global_comparison(module, originals, semantic)
    global_flag = global_review.get("duplicate")
    required = set(required)
    comparisons = []
    statuses = set()
    for a, b, pair, score in pairs:
        reviewed = (verdicts or {}).get(pair)
        if score < NEAR_THRESHOLD and pair not in required and not reviewed and not global_flag:
            continue
        verdict = "exact" if pair[0] == pair[1] else reviewed or "unresolved"
        comparisons.append({
            "passage_ids": [a.id, b.id], "hashes": list(pair),
            "similarity": score, "verdict": verdict,
        })
        statuses.add(verdict)

    disagreements = list(disagreements)
    if global_flag is False and "duplicate" in statuses:
        disagreements.append({
            "global": "distinct", "pair": "duplicate", "resolution": "pair_verdict",
            "pairs": [row["hashes"] for row in comparisons if row["verdict"] == "duplicate"],
        })
    if global_flag is True and statuses <= {"distinct"}:
        disagreements.append({
            "global": "duplicate", "pair": "distinct", "resolution": "pair_verdicts",
            "pairs": [row["hashes"] for row in comparisons],
        })

    status = global_review.get("status", "executed" if comparisons else "not_needed")
    reason = None
    if exact:
        status, reason = "not_run", "exact_duplicate"
    elif "duplicate" in statuses:
        status, reason = "executed", "semantic_duplicate"
    elif "unresolved" in statuses or pending_pairs or status in {"unavailable", "stale"}:
        status, reason = "unresolved", "duplicate_review_unresolved"

    checks = DuplicateChecks(
        module_hash, hashes, global_review.get("clusters", []), status, len(originals),
        max((score for _, _, _, score in pairs), default=0.0), comparisons,
        global_review, disagreements, list(pending_pairs),
    )
    attempt_log.record("duplicate_check", "passage-comparisons",
                       status=reason or "passed", data=asdict(checks))
    if reason:
        raise DuplicateRejection(reason, checks)
    return checks
