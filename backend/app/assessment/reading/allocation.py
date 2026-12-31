"""Passage metadata and deterministic selection from independently approved opportunities."""

from collections import Counter
from itertools import combinations, product
from random import SystemRandom
from string import ascii_lowercase

from .compatibility import distinct_metadata
from .contracts import EXTRACTIVE, GROUP_GAPS, MATCHING
from .skill import COMPATIBLE, Allocation, PassagePlan, family_mix
from .text import ReadingError, require, word_count

GROUPED = GROUP_GAPS | MATCHING
JUDGMENT = {"TRUE_FALSE_NOT_GIVEN", "YES_NO_NOT_GIVEN"}
MAX_SEARCH_NODES = 150_000


def passage_plan(bp, *, randomize=False, exclude=(), metadata=None) -> PassagePlan:
    (spec,) = bp.specs
    choices = [
        (genre, topic)
        for genre, topic in product(spec.genre_purposes, spec.allowed_topics)
        if (metadata is None or (genre, topic) == metadata)
    ]
    if metadata is None and exclude:
        distinct = [
            (genre, topic) for genre, topic in choices
            if all(distinct_metadata(genre, topic, g, t) for g, t in exclude)
        ]
        choices = distinct or choices
    if not choices:
        raise ReadingError("pair_allocation" if exclude or metadata else "invalid_blueprint")
    genre, topic = SystemRandom().choice(choices) if randomize else choices[0]
    return PassagePlan(genre=genre, topic=topic)


def validate_revision(bp, allocations):
    require(len(allocations) == 1, "allocation")
    (plan,) = allocations
    (spec,) = bp.specs
    size = len(plan.families)
    require(
        plan.genre in spec.genre_purposes
        and plan.topic in spec.allowed_topics
        and bp.scoring_unit_bounds.includes(size)
        and {
            len(column)
            for column in (
                plan.families,
                plan.competencies,
                plan.difficulties,
                plan.opportunity_ids,
                plan.task_ids,
            )
        }
        == {size}
        and len(set(plan.opportunity_ids)) == len(plan.opportunity_ids)
        and spec.accepts_difficulties(plan.difficulties)
        and family_mix(plan.families, bp)
        and set(plan.families) <= set(spec.allowed_families)
        and len(set(plan.competencies)) >= bp.min_distinct_competencies
        and all(
            c in COMPATIBLE[f]
            and c in spec.allowed_competencies
            and (task is not None if f in GROUPED else task is None or f in JUDGMENT)
            for f, c, task in zip(plan.families, plan.competencies, plan.task_ids, strict=True)
        ),
        "allocation",
    )
    for task, count in Counter(t for t in plan.task_ids if t is not None).items():
        positions = [pos for pos, ref in enumerate(plan.task_ids) if ref == task]
        require(positions[-1] - positions[0] + 1 == count, "allocation")
        require(
            2 <= count <= 4
            and len({f for f, t in zip(plan.families, plan.task_ids, strict=True) if t == task})
            == 1,
            "allocation",
        )


def allocation_for(metadata, choices):
    return Allocation(
        **metadata.model_dump(include={"genre", "topic"}),
        families=[family for _, family in choices],
        competencies=[item.proposal.competency for item, _ in choices],
        difficulties=[item.proposal.difficulty for item, _ in choices],
        opportunity_ids=[item.proposal.id for item, _ in choices],
        task_ids=[item.proposal.task_id for item, _ in choices],
    )


def _packages(pool, excluded):
    tasks = {}
    packages = []
    for item in pool:
        proposal = item.proposal
        if proposal.task_id:
            tasks.setdefault(proposal.task_id, []).append(item)
        elif proposal.id not in excluded:
            packages.extend(((item, family),) for family in item.families)
    for members in tasks.values():
        families = set.intersection(*(set(item.families) for item in members))
        if 2 <= len(members) <= 4 and not any(item.proposal.id in excluded for item in members):
            packages.extend(
                tuple((item, family) for item in sorted(members, key=lambda a: a.proposal.id))
                for family in sorted(families)
            )
    return packages


def _conflict(left, right):
    a, b = left.proposal, right.proposal
    return (
        a.id == b.id
        or (
            left.verdict.reference is not None
            and right.verdict.reference is not None
            and left.verdict.reference.target == right.verdict.reference.target
        )
        or b.id in left.conflicts
        or a.id in right.conflicts
    )

def select_opportunities(
    bp, metadata, pool, *, fixed=(), excluded=(), admissible=None, feedback=None,
    target_count=None, allow_smaller=False,
):
    """Maximize independent quality over legal task packages within a bounded search."""
    (spec,) = bp.specs
    target = spec.scoring_units_per_passage if target_count is None else target_count
    size_bounds = bp.scoring_unit_bounds
    require(size_bounds.includes(target), "allocation")
    minimum = size_bounds.min if allow_smaller else target
    units = target
    fixed = tuple(fixed)
    items = {a.proposal.id: a for a in pool}
    items.update({a.proposal.id: a for a, _ in fixed})
    conflicts = {key: {key} for key in items}
    for (left_id, left), (right_id, right) in combinations(items.items(), 2):
        if _conflict(left, right):
            conflicts[left_id].add(right_id)
            conflicts[right_id].add(left_id)

    def clashes(left, right):
        return right.proposal.id in conflicts[left.proposal.id]

    packages = [
        p for p in _packages(pool, set(excluded))
        if not any(clashes(a, b) for i, (a, _) in enumerate(p) for b, _ in p[:i])
        and not any(clashes(a, b) for a, _ in p for b, _ in fixed)
    ]
    bounds = spec.difficulty_ranges
    caps = {"MULTIPLE_CHOICE": bp.max_multiple_choice_units}
    options = [
        (package, Counter(item.proposal.difficulty for item, _ in package),
         Counter(family for _, family in package),
         {item.proposal.competency for item, _ in package},
         {item.proposal.id for item, _ in package},
         sum(item.score_for(family) for item, family in package))
        for package in packages
    ]
    options.sort(key=lambda row: (
        -row[-1] / len(row[0]), tuple(sorted(row[4])), row[0][0][1],
    ))
    best, best_rank = None, ()
    visited = 0
    preference_until = MAX_SEARCH_NODES

    def search(chosen, remaining, bands, counts, competencies, score):
        nonlocal best, best_rank, visited, preference_until
        if visited >= preference_until:
            return
        visited += 1
        left = units - len(chosen)
        extracts = sum(counts[family] for family in EXTRACTIVE)
        missing = {band: limit.min - bands[band]
                   for band, limit in bounds.items() if bands[band] < limit.min}
        if left == 0:
            if (not missing and len(competencies) >= bp.min_distinct_competencies
                    and family_mix(counts.elements(), bp)
                    and (admissible is None or admissible(chosen))):
                evidence = [
                    ref for item, _ in chosen for ref in item.verdict.evidence_sentence_ids
                ]
                paragraphs = Counter(ref.split("-", 1)[0].rstrip("0123456789")
                                     for ref in evidence)
                long_extracts = sum(
                    max(0, word_count(item.verdict.answer or "") - 6)
                    for item, family in chosen if family in EXTRACTIVE
                )
                rank = (
                    score, min(3, len(counts)),
                    -abs(counts["MULTIPLE_CHOICE"] - 3),
                    -max(1 - extracts, extracts - 3, 0),
                    -sum(abs(2 * bands[b] - r.min - r.max) for b, r in bounds.items()),
                    len(competencies), -long_extracts, len(paragraphs), len(set(evidence)),
                    -sum(n * n for n in paragraphs.values()),
                )
                if rank > best_rank:
                    if best is None:
                        # Keep a bounded window for preference optimization after hard feasibility.
                        preference_until = min(MAX_SEARCH_NODES, visited + 5_000)
                    best, best_rank = chosen, rank
            return
        if left < sum(missing.values()):
            return
        possible = [
            row for row in remaining
            if len(row[0]) <= left
            and all(band in bounds and bands[band] + n <= bounds[band].max
                    for band, n in row[1].items())
            and all(counts[family] + n <= caps.get(family, units)
                    for family, n in row[2].items())
            and extracts + sum(row[2][f] for f in EXTRACTIVE) <= bp.extractive_units.max
        ]
        if (len(set().union(*(row[4] for row in possible))) < left
                or len(competencies.union(*(row[3] for row in possible)))
                < bp.min_distinct_competencies
                or len(counts.keys() | {f for row in possible for f in row[2]})
                < bp.min_distinct_families):
            return
        by_band = {
            band: {item.proposal.id for row in possible for item, _ in row[0]
                   if item.proposal.difficulty == band} for band in missing
        }
        if any(len(by_band[band]) < n for band, n in missing.items()):
            return
        pivot = min(missing, key=lambda band: (len(by_band[band]) - missing[band], band),
                    default=None)
        for pos, (package, demand, mix, covered, ids, quality) in enumerate(possible):
            if visited >= preference_until:
                return
            if pivot and pivot not in demand:
                continue
            blocked = set().union(*(conflicts[id_] for id_ in ids))
            tail = [
                row for i, row in enumerate(possible) if i != pos and not row[4] & blocked
                and (i > pos or pivot is not None and pivot not in row[1])
            ]
            search(chosen + package, tail, bands + demand, counts + mix,
                   competencies | covered, score + quality)

    fixed_bands = Counter(item.proposal.difficulty for item, _ in fixed)
    fixed_families = Counter(family for _, family in fixed)
    if (len(fixed) <= target
            and all(band in bounds and n <= bounds[band].max for band, n in fixed_bands.items())
            and fixed_families["MULTIPLE_CHOICE"] <= bp.max_multiple_choice_units
            and sum(fixed_families[f] for f in EXTRACTIVE) <= bp.extractive_units.max
            and not any(clashes(a, b) for i, (a, _) in enumerate(fixed) for b, _ in fixed[:i])):
        fixed_competencies = {item.proposal.competency for item, _ in fixed}
        fixed_score = sum(item.score_for(family) for item, family in fixed)
        for units in range(target, max(minimum, len(fixed)) - 1, -1):
            search(fixed, options, fixed_bands, fixed_families, fixed_competencies, fixed_score)
            if best is not None or visited >= MAX_SEARCH_NODES:
                break
    if best is None:
        if feedback is not None:
            feedback.update(
                _allocation_deficits(bp, spec, packages, fixed, conflicts, pool, target),
            )
            feedback["allocation_search_exhausted"] = visited >= MAX_SEARCH_NODES
        raise ReadingError(
            "allocation_search_limit" if visited >= MAX_SEARCH_NODES else "no_feasible_allocation"
        )
    plan = allocation_for(metadata, best)
    validate_revision(bp, [plan])
    return best



def _allocation_deficits(bp, spec, packages, fixed, conflicts, pool, units):
    """Describe a jointly selectable partial allocation under the actual upper limits."""
    caps = dict.fromkeys(spec.allowed_families, units)
    caps["MULTIPLE_CHOICE"] = bp.max_multiple_choice_units
    minimum = Counter({band: r.min for band, r in spec.difficulty_ranges.items()})
    maximum = {band: r.max for band, r in spec.difficulty_ranges.items()}
    min_extracts, max_extracts = bp.extractive_units.min, bp.extractive_units.max
    # Rule out impossible packages before the bounded partial search.
    options = [
        (package, Counter(item.proposal.difficulty for item, _ in package),
         Counter(family for _, family in package))
        for package in packages
    ]
    best = fixed
    best_rank = ()
    visited = 0

    def search(start, chosen, bands, families, competencies, blocked):
        nonlocal best, best_rank, visited
        visited += 1
        extracts = sum(families[f] for f in EXTRACTIVE)
        gaps = (sum((minimum - bands).values()),
                max(0, bp.min_distinct_competencies - len(competencies)),
                max(0, bp.min_distinct_families - len(families)),
                max(0, min_extracts - extracts))
        rank = (len(chosen), -sum(gaps), *(-gap for gap in gaps))
        if rank > best_rank:
            best, best_rank = chosen, rank
        if len(chosen) == units or len(chosen) + sum(
            len(package) for package, _, _ in options[start:]
        ) < len(best):
            return
        for position in range(start, len(options)):
            if visited >= 25_000:
                return
            package, demand, mix = options[position]
            ids = {item.proposal.id for item, _ in package}
            if len(chosen) + len(package) > units or ids & blocked or any(
                n + bands[band] > maximum.get(band, 0)
                for band, n in demand.items()
            ) or any(n + families[f] > caps[f] for f, n in mix.items()):
                continue
            if extracts + sum(mix[f] for f in EXTRACTIVE) > max_extracts:
                continue
            search(position + 1, chosen + package, bands + demand, families + mix,
                   competencies | {item.proposal.competency for item, _ in package},
                   blocked | set().union(*(conflicts[id_] for id_ in ids)))

    search(0, fixed, Counter(item.proposal.difficulty for item, _ in fixed),
           Counter(family for _, family in fixed),
           {item.proposal.competency for item, _ in fixed}, set())
    bands = Counter(item.proposal.difficulty for item, _ in best)
    families = Counter(family for _, family in best)
    competencies = {item.proposal.competency for item, _ in best}
    selected = {item.proposal.id for item, _ in best}
    packaged = {item.proposal.id for package in packages for item, _ in package}
    extracts = sum(families[f] for f in EXTRACTIVE)
    blocked_packages = []
    for package, demand, mix in options:
        ids = {item.proposal.id for item, _ in package}
        if ids <= selected:
            continue
        clashes = sorted(set().union(*(conflicts[id_] for id_ in ids)) & selected)
        quota_caps = sorted(b for b, n in demand.items()
                            if bands[b] + n > maximum.get(b, 0))
        family_caps = sorted(f for f, n in mix.items() if families[f] + n > caps[f])
        additional_extracts = sum(mix[f] for f in EXTRACTIVE)
        if clashes or quota_caps or family_caps or additional_extracts + extracts > max_extracts:
            blocked_packages.append({
                "ids": sorted(ids),
                "family": package[0][1],
                "conflicts_with_selection": clashes,
                "difficulty_caps": quota_caps,
                "family_caps": family_caps,
                "extractive_cap": additional_extracts + extracts > max_extracts,
            })
    return {
        "selectable_opportunities": [
            {"id": item.proposal.id, "family": family} for item, family in best
        ],
        "question_shortfall": units - len(best),
        "difficulty_counts": dict(bands),
        "difficulty_shortfall": dict(minimum - bands),
        "bands_with_capacity": [band for band in maximum if bands[band] < maximum[band]],
        "difficulty_ranges": {b: r.model_dump() for b, r in spec.difficulty_ranges.items()},
        "competencies_available": sorted({a.proposal.competency for a in pool}),
        "competencies_covered": sorted(competencies),
        "uncovered_competencies": sorted(set(spec.allowed_competencies) - competencies),
        "distinct_competency_shortfall": max(0, bp.min_distinct_competencies - len(competencies)),
        "family_counts": dict(families),
        "minimum_family_shortfall": max(0, bp.min_distinct_families - len(families)),
        "unrepresented_families": sorted(f for f in spec.allowed_families if not families[f]),
        "families_at_cap": sorted(f for f in families if families[f] >= caps[f]),
        "extractive_shortfall": max(0, min_extracts - extracts),
        "extractive_limits": {"min": min_extracts, "max": max_extracts},
        "approved_outside_selection": sorted({a.proposal.id for a in pool} - selected),
        "blocked_packages": blocked_packages,
        "unselectable_task_members": [
            {"id": a.proposal.id, "task_id": a.proposal.task_id}
            for a in pool if a.proposal.task_id and a.proposal.id not in packaged
        ],
        "conflicts": [
            [left, right] for left in sorted(conflicts) for right in sorted(conflicts[left])
            if left < right
        ],
        "partial_search_exhausted": visited >= 25_000,
    }


def expand_slots(slots, bp):
    for slot, spec in zip(slots, bp.specs, strict=True):
        groups = {}
        slot.update(groups=[], paragraphs=spec.paragraphs.model_dump(), complexity=spec.complexity)
        for question in slot["questions"]:
            family = question["family"]
            if task := question.pop("task", None):
                if task not in groups:
                    groups[task] = dict(
                        ref="g-" + ascii_lowercase[len(groups)],
                        family=family,
                        questions=[],
                    )
                group = groups[task]
                question["group"] = group["ref"]
                group["questions"].append(question["slot"])
            if family in EXTRACTIVE:
                question["max_words"] = spec.extractive_max_words[family]
        slot["groups"] = list(groups.values())
    return slots
