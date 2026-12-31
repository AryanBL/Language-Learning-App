"""Pick Phase 1 work against eligible stock, using a common plan on a cold bank."""

from itertools import product
from random import Random

from . import prefetch, stages
from .allocation import passage_plan
from .compatibility import distinct_metadata, find_pair
from .profiles import MODERN
from .skill import load_reading_skill
from .text import ReadingError

BASE = ("B2", "C1")


def demand(db, language, snapshot):
    jobs = {}
    for attempt in stages.waiting_attempts(db, language, snapshot):
        bands = prefetch.bands(attempt)
        rows = prefetch.supply(db, attempt, bands)
        if len(bands) == 1:
            if not rows:
                jobs.setdefault(bands[0], {})
            continue
        if find_pair(rows):
            continue
        choices = pair_jobs(language, rows, str(attempt["id"]), snapshot.obj["skill_version"])
        for band, constraints in choices.items():
            jobs.setdefault(band, constraints)
    return jobs


def bank_pairs(db, language, snapshot):
    return db.execute(
        """SELECT blueprint_id,public_module,frozen_keys,semantic_clusters,duplicate_checks
           FROM reading_modules m WHERE language=%s AND status='accepted'
           AND blueprint_id IN ('B2','C1') AND reading_module_compatible(m,%s)
           AND NOT coalesce((provenance->>'fixture')::boolean,false)
           ORDER BY accepted_at,id""",
        (language, snapshot),
    ).fetchall()


def blueprint(language, band, skill_version=MODERN.skill_version):
    return load_reading_skill(
        "generate", language, band, "2.6.0", skill_version=skill_version
    ).blueprint


def pair_jobs(language, rows, seed, skill_version=MODERN.skill_version):
    if rows:
        # Keep one viable passage. Try other stock if its metadata rules out all plans.
        for counterpart in rows:
            band = "C1" if counterpart["blueprint_id"] == "B2" else "B2"
            passage = counterpart["public_module"]["passages"][0]
            excluded = [(passage["genre"], passage["topic"])]
            try:
                metadata = passage_plan(
                    blueprint(language, band, skill_version), randomize=True, exclude=excluded
                )
            except ReadingError as exc:
                if str(exc) != "pair_allocation":
                    raise
                continue
            return {band: dict(passage_metadata=metadata, counterpart=counterpart)}
    # Both processes see the same passage metadata even if they poll independently.
    blueprints = {band: blueprint(language, band, skill_version) for band in BASE}
    specs = [blueprints[band].specs[0] for band in BASE]
    options = list(product(*(product(s.genre_purposes, s.allowed_topics) for s in specs)))
    if not options:
        raise ReadingError("pair_allocation")
    preferred = [(b, c) for b, c in options if distinct_metadata(*b, *c)]
    metadata = Random(seed).choice(preferred or options)
    return {
        band: dict(passage_metadata=passage_plan(blueprints[band], metadata=text))
        for band, text in zip(BASE, metadata, strict=True)
    }
