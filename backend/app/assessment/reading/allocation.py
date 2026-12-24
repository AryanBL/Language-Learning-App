"""Expand compact block choices instead of enumerating all unit permutations."""

from itertools import groupby, product
from random import SystemRandom
from string import ascii_lowercase

from .compatibility import distinct_metadata
from .contracts import EXTRACTIVE, GROUP_GAPS, MATCHING
from .skill import COMPATIBLE, Allocation, Blueprint, covers, family_counts, family_mix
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


def timed_blueprint(base, design):
    specs = []
    for source, row in zip(
        [s for s in base["passage_specs"] for _ in range(s["count"])], design, strict=True
    ):
        families = {name: 4 for choices, _ in blocks(row["blocks"]) for name in choices}
        limit = source["extractive_max_words"]["SHORT_ANSWER"]
        count = sum(len(skills) for _, skills in blocks(row["blocks"]))
        specs.append(
            dict(
                source,
                count=1,
                scoring_units_per_passage=count,
                blocks=row["blocks"],
                difficulty_quota=row.get("difficulty_quota", []),
                difficulty_bands=row.get("difficulty_bands", {}),
                words=dict(zip(("min", "target", "max"), row["words"], strict=True)),
                paragraphs=dict(zip(("min", "max"), row["paragraphs"], strict=True)),
                family_max_units_per_passage=families,
                extractive_units_per_passage={"min": 0, "max": 3},
                extractive_max_words={f: limit for f in families if f in EXTRACTIVE},
            )
        )
    total = sum(s["scoring_units_per_passage"] for s in specs)
    minimum = 1 if len(specs) == 1 else 2 if base["id"] == "screening" else 3
    bp = Blueprint.model_validate(
        dict(
            base,
            version="2.0.0",
            passage_specs=specs,
            scoring_unit_count=total,
            min_distinct_families=3 if len(specs) == 1 else 4 if total == 10 else 5,
            selected_units={"min": total - 5, "max": total - minimum},
            extractive_units={"min": minimum, "max": 5},
        )
    )
    allocate(bp, False)
    return bp


def validate_revision(bp, allocations):
    """A supplied plan must be a permutation of the same legal task blocks."""
    require(bp.version == "2.0.0" and len(allocations) == len(bp.specs), "allocation")
    require(_valid_mix(bp, allocations), "allocation")
    for spec, plan in zip(bp.specs, allocations, strict=True):
        require(
            plan.genre in spec.genre_purposes
            and plan.topic in spec.allowed_topics
            and len(plan.families) == len(plan.competencies) == spec.scoring_units_per_passage,
            "allocation",
        )
        units = list(zip(plan.families, plan.competencies, strict=True))

        def matches_blocks(remaining, pending):
            if not remaining:
                return not pending
            for i, (families, skills) in enumerate(pending):
                if remaining[0][0] not in families:
                    continue
                block = [(remaining[0][0], skill) for skill in skills]
                if remaining[: len(block)] == block and matches_blocks(
                    remaining[len(block) :], pending[:i] + pending[i + 1 :]
                ):
                    return True
            return False

        require(matches_blocks(units, list(blocks(spec.blocks))), "allocation")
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
            family_counts(a.families, s) and covers(a.competencies, bp.groups(s.band))
            for a, s in zip(allocations, bp.specs, strict=True)
        )
    )


def allocate(bp, randomize, *, exclude=(), metadata=None):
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
