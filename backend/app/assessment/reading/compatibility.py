"""Cross-module independence checks used by allocation, acceptance and delivery."""

import json
import re
from hashlib import sha256
from itertools import product

from . import attempt_log
from .contracts import Normalization
from .duplicates import NEAR_THRESHOLD, content_hash, similarity
from .text import contains_extract, normal, normalization

LEAKAGE_NORMALIZATION = Normalization(ignore_case=True, surrounding_punctuation="")


def distinct_metadata(left_genre, left_topic, right_genre, right_topic):
    """Prefer a different brief for new prose when planning against existing stock."""
    return (left_genre, normal(left_topic)) != (right_genre, normal(right_topic))


def find_pair(rows):
    by_band = {band: [r for r in rows if r["blueprint_id"] == band] for band in ("B2", "C1")}
    return next(
        ((b, c) for b, c in product(by_band["B2"], by_band["C1"]) if compatible_pair(b, c)),
        None,
    )


def pair_identity(row):
    return sha256(json.dumps({
        "module": row["public_module"],
        "answers": {key["unit_id"]: key["answer"] for key in row["frozen_keys"]},
    }, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def _features(row):
    module = row["public_module"]
    passages = [" ".join(p["text"] for p in row["paragraphs"]) for row in module["passages"]]
    prompts = {normal(unit["prompt"]).strip("?. ") for unit in module["scoring_units"]}
    options = [
        option["text"]
        for response in [*module["groups"], *(u["response"] for u in module["scoring_units"])]
        for option in response.get("options", ())
    ]
    extracts = [
        normalization(value, LEAKAGE_NORMALIZATION)
        for key in row["frozen_keys"] if isinstance(key["answer"], list)
        for value in key["answer"]
    ]
    vocabulary = set(re.findall(r"[\w-]{5,}", normal(" ".join(passages))))
    headings = [
        text for group in module["groups"]
        for text in [group.get("instructions") or "", *group.get("headers", ())]
    ]
    titles = [p["title"] or "" for p in module["passages"]]
    visible = [
        normalization(text, LEAKAGE_NORMALIZATION)
        for text in [*passages, *titles, *prompts, *options, *headings]
    ]
    return passages, prompts, vocabulary, extracts, visible


def pair_signals(left, right):
    a, q, v, x, t = _features(left)
    b, r, w, y, u = _features(right)
    exact = bool(set(map(content_hash, a)) & set(map(content_hash, b)))
    near = max((similarity(one, two) for one, two in product(a, b)), default=0.0)
    # Search individual visible fields so a boundary between options cannot fabricate a clue.
    clues = sorted({value for extracts, fields in ((x, u), (y, t)) for value in extracts
                    if any(contains_extract(field, value) for field in fields)})
    left_passage = left["public_module"]["passages"][0]
    right_passage = right["public_module"]["passages"][0]
    related_prompts = []
    for left_prompt, right_prompt in product(q - r, r - q):
        left_words = set(re.findall(r"\b\w{4,}\b", left_prompt))
        right_words = set(re.findall(r"\b\w{4,}\b", right_prompt))
        common = left_words & right_words
        if len(common) >= 4 and len(common) >= 0.65 * len(left_words | right_words):
            related_prompts.append([left_prompt, right_prompt])
    return {
        "exact_passage": exact, "related_prompts": sorted(related_prompts),
        "passage_similarity": near, "shared_prompts": sorted(q & r),
        "extractive_overlap": clues, "vocabulary_overlap": len(v & w) / max(1, len(v | w)),
        "same_title": bool(left_passage["title"] and
                           normal(left_passage["title"]) == normal(right_passage["title"] or "")),
        "shared_clusters": sorted(set(left.get("semantic_clusters") or ())
                                  & set(right.get("semantic_clusters") or ())),
    }


def requires_pair_review(signals):
    return bool(
        signals["passage_similarity"] >= NEAR_THRESHOLD or signals["shared_prompts"]
        or signals["extractive_overlap"] or signals["same_title"] or signals["related_prompts"]
        or signals["vocabulary_overlap"] >= 0.65 or signals["shared_clusters"]
    )


def pair_review_reports(left, right):
    left_id, right_id = pair_identity(left), pair_identity(right)
    return [
        report for row, source, target in ((left, left_id, right_id), (right, right_id, left_id))
        if (report := (row.get("duplicate_checks") or {}).get("pair_reviews", {}).get(target))
        and report.get("source") == source
    ]


def compatible_pair(left, right):
    signals = pair_signals(left, right)
    if signals["exact_passage"]:
        return False
    reports = pair_review_reports(left, right)
    if reports:
        verdicts = {(report["independence"], report["duplication"]) for report in reports}
        if len(verdicts) > 1:
            attempt_log.record("compatibility", "pair-review-disagreement", data={
                "pair": [pair_identity(left), pair_identity(right)],
                "verdicts": sorted(verdicts), "resolution": "pair_ineligible",
            })
        return verdicts == {("independent", "distinct")}
    return not requires_pair_review(signals)
