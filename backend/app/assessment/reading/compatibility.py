"""Deterministic checks shared by allocation, review and delivery."""

import re
from itertools import product

from .text import contains_extract, normal


def distinct_metadata(left_genre, left_topic, right_genre, right_topic):
    def topic_words(topic):
        return set(re.findall(r"[a-z]{5,}", normal(topic))) - {"public", "daily"}

    return (
        left_genre != right_genre
        and normal(left_topic) != normal(right_topic)
        and not topic_words(left_topic) & topic_words(right_topic)
    )


def find_pair(rows):
    by_band = {band: [r for r in rows if r["blueprint_id"] == band] for band in ("B2", "C1")}
    return next(
        ((b, c) for b, c in product(by_band["B2"], by_band["C1"]) if compatible_pair(b, c)),
        None,
    )


def compatible_pair(left, right):
    def features(row):
        module = row["public_module"]
        p = module["passages"][0].copy()
        p["text"] = " ".join(x["text"] for x in p["paragraphs"])
        prompts = {normal(u["prompt"]).strip("?. ") for u in module["scoring_units"]}
        options = [
            o["text"]
            for r in [*module["groups"], *(u["response"] for u in module["scoring_units"])]
            for o in r.get("options", [])
        ]
        vocabulary = set(re.findall(r"[\w-]{5,}", normal(p["text"])))
        extracts = [
            v for k in row["frozen_keys"] if isinstance(k["answer"], list) for v in k["answer"]
        ]
        return p, prompts, vocabulary, extracts, normal(" ".join([p["text"], *prompts, *options]))

    a, q, v, x, t = features(left)
    b, r, w, y, u = features(right)

    return (
        distinct_metadata(a["genre"], a["topic"], b["genre"], b["topic"])
        and (not a["title"] or normal(a["title"]) != normal(b["title"] or ""))
        and not q & r
        and not set(left["semantic_clusters"]) & set(right["semantic_clusters"])
        and len(v & w) < 0.65 * max(1, len(v | w))
        and not any(contains_extract(u, k) for k in x)
        and not any(contains_extract(t, k) for k in y)
    )
