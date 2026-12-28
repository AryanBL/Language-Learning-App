"""Expand compact block choices instead of enumerating all unit permutations."""

from collections import Counter
from itertools import groupby, product
from random import SystemRandom
from string import ascii_lowercase

from . import policy_v6
from .compatibility import distinct_metadata
from .contracts import EXTRACTIVE, GROUP_GAPS, MATCHING
from .skill import BLUEPRINT_VERSION, COMPATIBLE, Allocation, covers, family_counts, family_mix
from .text import ReadingError, require

NAMES = {
    "choice": "MULTIPLE_CHOICE",
    "gist": "MULTIPLE_CHOICE",
    "vocab": "VOCABULARY_IN_CONTEXT",
    "ref": "REFERENCE_IDENTIFICATION",
    "tf": "TRUE_FALSE_NOT_GIVEN",
    "yn": "YES_NO_NOT_GIVEN",
    "heads": "MATCHING_HEADINGS",
    "features": "MATCHING_FEATURES",
    "info": "MATCHING_INFORMATION",
    "endings": "MATCHING_SENTENCE_ENDINGS",
    "short": "SHORT_ANSWER",
    "sentence": "SENTENCE_COMPLETION",
    "summary": "SUMMARY_COMPLETION",
    "note": "NOTE_COMPLETION",
    "table": "TABLE_COMPLETION",
    "flow": "FLOWCHART_COMPLETION",
}


def blocks(values):
    for block in values:
        names, skills = block.split(":")
        yield [NAMES[n] for n in names.split("/")], ["R" + s for s in skills.split(",")]


def _ordered_blocks(units, pending):
    if not units:
        if not pending:
            yield []
        return
    family = units[0][0]
    for i, (families, skills) in enumerate(pending):
        size = len(skills)
        if family in families and units[:size] == [(family, skill) for skill in skills]:
            for tail in _ordered_blocks(units[size:], pending[:i] + pending[i + 1 :]):
                yield [(families, size), *tail]


def validate_revision(bp, allocations):
    """A supplied plan must be a permutation of the same legal task blocks."""
    require(bp.version == BLUEPRINT_VERSION and len(allocations) == len(bp.specs), "allocation")
    require(_valid_mix(bp, allocations), "allocation")
    for spec, plan in zip(bp.specs, allocations, strict=True):
        require(
            plan.genre in spec.genre_purposes
            and plan.topic in spec.allowed_topics
            and len(plan.families) == len(plan.competencies) == spec.scoring_units_per_passage,
            "allocation",
        )
        units = list(zip(plan.families, plan.competencies, strict=True))

        require(next(_ordered_blocks(units, list(blocks(spec.blocks))), None) is not None,
                "allocation")
    require(
        len({p.genre for p in allocations}) == len(allocations)
        and len({p.topic for p in allocations}) == len(allocations),
        "allocation",
    )


def _valid_mix(bp, allocations):
    fam = sum((a.families for a in allocations), [])
    return (
        family_mix(fam, bp)
        and max(map(fam.count, set(fam))) <= 4
        and covers(sum((a.competencies for a in allocations), []), bp.module_competency_groups)
        and all(
            family_counts(a.families, s)
            and all(c in COMPATIBLE[f] and c in s.difficulty_bands
                    for f, c in zip(a.families, a.competencies, strict=True))
            and Counter(s.difficulty_bands[c] for c in a.competencies) == policy_v6.QUOTAS[bp.id]
            for a, s in zip(allocations, bp.specs, strict=True)
        )
    )


def recover_families(bp, allocations, affected_positions):
    """Change only affected task blocks with alternatives in the existing blueprint."""
    validate_revision(bp, allocations)
    # Reading v2.6.0 allocates one passage per bank module.
    spec, = bp.specs
    original, = allocations
    units = list(zip(original.families, original.competencies, strict=True))
    if not affected_positions or not affected_positions.issubset(range(len(units))):
        return None
    for ordering in _ordered_blocks(units, list(blocks(spec.blocks))):
        offset = 0
        choices = []
        for families, size in ordering:
            assigned = original.families[offset]
            positions = range(offset, offset + size)
            choices.append([
                [family] * size for family in families
                if (family != assigned) == bool(affected_positions.intersection(positions))
                and all(original.competencies[i] in COMPATIBLE[family] for i in positions)
            ])
            offset += size
        for combination in product(*choices):
            revised = [original.model_copy(update={"families": sum(combination, [])})]
            if _valid_mix(bp, revised):
                validate_revision(bp, revised)
                return revised
    return None


def allocate(bp, randomize, *, exclude=(), metadata=None):
    require(bp.version == BLUEPRINT_VERSION and bp.id in policy_v6.BLUEPRINTS,
            "unsupported_blueprint_version")
    rng = SystemRandom()
    pools = []
    for spec in bp.specs:
        choices = []
        require(
            spec.words.includes(spec.words.target)
            and spec.paragraphs
            and 2 <= spec.paragraphs.min <= spec.paragraphs.max <= 26,
            "invalid_blueprint",
        )
        for names, skills in blocks(spec.blocks):
            choices.append(
                [
                    [(name, s) for s in skills]
                    for name in names
                    if all(s in COMPATIBLE[name] and s in spec.allowed_competencies for s in skills)
                ]
            )
        rows = [list(row) for row in product(*choices)]
        if randomize:
            rng.shuffle(rows)
            for row in rows:
                rng.shuffle(row)
        pools.append(rows)
    texts = list(product(*(list(product(s.genre_purposes, s.allowed_topics)) for s in bp.specs)))
    texts = [
        row for row in texts
        if all(
            (metadata is None or (genre, topic) == metadata)
            and all(distinct_metadata(genre, topic, g, t) for g, t in exclude)
            for genre, topic in row
        )
    ]
    if randomize:
        rng.shuffle(texts)
    pair = next(
        (p for p in texts if len(p) == 1 or (p[0][0] != p[1][0] and p[0][1] != p[1][1])), None
    )
    if not pair:
        raise ReadingError("pair_allocation" if exclude or metadata else "invalid_blueprint")
    for combo in product(*pools):
        allocations = []
        for pattern, (genre, topic) in zip(combo, pair, strict=True):
            units = sum(pattern, [])
            allocations.append(
                Allocation(
                    genre=genre,
                    topic=topic,
                    families=[f for f, c in units],
                    competencies=[c for f, c in units],
                )
            )
        if _valid_mix(bp, allocations):
            return allocations
    raise ReadingError("invalid_blueprint")


def expand_slots(slots, bp):
    for slot, spec in zip(slots, bp.specs, strict=True):
        slot.update(groups=[], paragraphs=spec.paragraphs.model_dump(), complexity=spec.complexity)
        for i, (family, items) in enumerate(groupby(slot["questions"], lambda q: q["family"])):
            units = list(items)
            grouped = family in GROUP_GAPS | MATCHING | {"TRUE_FALSE_NOT_GIVEN", "YES_NO_NOT_GIVEN"}
            if grouped:
                ref = "g-" + ascii_lowercase[i]
                slot["groups"].append(
                    dict(ref=ref, family=family, questions=[q["slot"] for q in units])
                )
            for q in units:
                if grouped:
                    q["group"] = ref
                if family in EXTRACTIVE:
                    q["max_words"] = spec.extractive_max_words[family]
    return slots
