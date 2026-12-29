"""Passage metadata and deterministic selection from independently approved opportunities."""

from collections import Counter
from itertools import combinations, product
from random import SystemRandom
from string import ascii_lowercase

from .compatibility import distinct_metadata
from .contracts import EXTRACTIVE, GROUP_GAPS, MATCHING
from .skill import COMPATIBLE, Allocation, PassagePlan, family_counts, family_mix
from .text import ReadingError, normal, require

GROUPED = GROUP_GAPS | MATCHING | {"TRUE_FALSE_NOT_GIVEN", "YES_NO_NOT_GIVEN"}
MAX_SEARCH_NODES = 150_000


def passage_plan(bp, *, randomize=False, exclude=(), metadata=None) -> PassagePlan:
    (spec,) = bp.specs
    choices = [
        (genre, topic)
        for genre, topic in product(spec.genre_purposes, spec.allowed_topics)
        if (metadata is None or (genre, topic) == metadata)
        and all(distinct_metadata(genre, topic, g, t) for g, t in exclude)
    ]
    if not choices:
        raise ReadingError("pair_allocation" if exclude or metadata else "invalid_blueprint")
    genre, topic = SystemRandom().choice(choices) if randomize else choices[0]
    return PassagePlan(genre=genre, topic=topic)


def validate_revision(bp, allocations):
    require(len(allocations) == 1, "allocation")
    (plan,) = allocations
    (spec,) = bp.specs
    require(
        plan.genre in spec.genre_purposes
        and plan.topic in spec.allowed_topics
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
        == {spec.scoring_units_per_passage}
        and len(set(plan.opportunity_ids)) == len(plan.opportunity_ids)
        and Counter(plan.difficulties) == spec.difficulty_quota
        and family_mix(plan.families, bp)
        and family_counts(plan.families, spec)
        and len(set(plan.competencies)) >= bp.min_distinct_competencies
        and all(
            c in COMPATIBLE[f]
            and c in spec.allowed_competencies
            and (f in GROUPED) == (task is not None)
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
    answer = left.verdict.answer
    return (
        a.id == b.id
        or (
            left.verdict.reference is not None
            and right.verdict.reference is not None
            and left.verdict.reference.target == right.verdict.reference.target
        )
        or normal(a.concept) == normal(b.concept)
        or (
            normal(answer) == normal(right.verdict.answer)
            and answer not in {"TRUE", "FALSE", "YES", "NO", "NOT_GIVEN"}
            and a.family != "MATCHING_INFORMATION"
            and b.family != "MATCHING_INFORMATION"
        )
        or b.id in left.conflicts
        or a.id in right.conflicts
    )


def select_opportunities(
    bp, metadata, pool, *, fixed=(), excluded=(), admissible=None, feedback=None,
):
    """Maximize independent quality over legal task packages within a bounded search."""
    (spec,) = bp.specs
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
    need = spec.difficulty_quota
    extract_max = min(bp.extractive_units.max, spec.extractive_units_per_passage.max,
                      spec.scoring_units_per_passage - bp.selected_units.min)

    def ranking(package):
        return (
            -sum(item.score_for(family) for item, family in package),
            tuple((item.proposal.id, family) for item, family in package),
        )

    packages.sort(key=ranking)
    best = None
    best_score = -1
    visited = 0

    def search(chosen, remaining, bands, counts, competencies, score):
        nonlocal best, best_score, visited
        visited += 1
        if visited > MAX_SEARCH_NODES:
            return
        if len(chosen) == spec.scoring_units_per_passage:
            if (
                score > best_score
                and len(competencies) >= bp.min_distinct_competencies
                and family_mix(counts.elements(), bp)
                and family_counts(counts.elements(), spec)
                and (admissible is None or admissible(chosen))
            ):
                best, best_score = chosen, score
            return
        missing = {band: count - bands[band] for band, count in need.items() if bands[band] < count}
        if not missing:
            return
        candidates = {band: [] for band in missing}
        possible = set(competencies)
        for package in remaining:
            demand = Counter(item.proposal.difficulty for item, _ in package)
            family = package[0][1]
            cap = spec.family_max_units_per_passage[family]
            if family == "MULTIPLE_CHOICE":
                cap = min(cap, bp.max_multiple_choice_units)
            if (family in EXTRACTIVE
                    and sum(counts[f] for f in EXTRACTIVE) + len(package) > extract_max):
                continue
            if counts[family] + len(package) > cap or any(
                n > missing.get(band, 0) for band, n in demand.items()
            ):
                continue
            possible.update(item.proposal.competency for item, _ in package)
            for band in demand:
                candidates[band].append(package)
        if (len(possible) < bp.min_distinct_competencies
                or any(not choices for choices in candidates.values())):
            return
        if (
            score
            + sum(
                count
                * max(
                    item.score_for(family)
                    for p in candidates[band]
                    for item, family in p
                    if item.proposal.difficulty == band
                )
                for band, count in missing.items()
            )
            <= best_score
        ):
            return
        pivot = min(missing, key=lambda band: (len(candidates[band]), band))
        eligible = candidates[pivot]
        for i, package in enumerate(eligible):
            if visited >= MAX_SEARCH_NODES:
                return
            # A solution containing more than one package for the pivot is reached once.
            skipped = set(map(id, eligible[:i]))
            tail = [
                p
                for p in remaining
                if p is not package
                and id(p) not in skipped
                and not any(clashes(a, b) for a, _ in p for b, _ in package)
            ]
            search(
                chosen + package,
                tail,
                bands + Counter(item.proposal.difficulty for item, _ in package),
                counts + Counter(family for _, family in package),
                competencies | {item.proposal.competency for item, _ in package},
                score + sum(item.score_for(family) for item, family in package),
            )

    search(
        fixed,
        packages,
        Counter(item.proposal.difficulty for item, _ in fixed),
        Counter(family for _, family in fixed),
        {item.proposal.competency for item, _ in fixed},
        sum(item.score_for(family) for item, family in fixed),
    )
    if best is None:
        if feedback is not None:
            feedback.update(_allocation_deficits(bp, spec, packages, fixed, conflicts, pool))
            feedback["allocation_search_exhausted"] = visited >= MAX_SEARCH_NODES
        raise ReadingError(
            "allocation_search_limit" if visited >= MAX_SEARCH_NODES else "no_feasible_allocation"
        )
    plan = allocation_for(metadata, best)
    validate_revision(bp, [plan])
    return best



def _allocation_deficits(bp, spec, packages, fixed, conflicts, pool):
    """Describe a jointly selectable partial allocation under the actual upper quotas."""
    caps = dict(spec.family_max_units_per_passage)
    caps["MULTIPLE_CHOICE"] = min(caps.get("MULTIPLE_CHOICE", 0), bp.max_multiple_choice_units)
    units = spec.scoring_units_per_passage
    min_extracts = max(bp.extractive_units.min, spec.extractive_units_per_passage.min,
                       units - bp.selected_units.max)
    max_extracts = min(bp.extractive_units.max, spec.extractive_units_per_passage.max,
                       units - bp.selected_units.min)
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
        gaps = (max(0, bp.min_distinct_competencies - len(competencies)),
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
            if ids & blocked or any(
                n + bands[band] > spec.difficulty_quota.get(band, 0)
                for band, n in demand.items()
            ) or any(n + families[f] > caps[f] for f, n in mix.items()):
                continue
            if (extracts + sum(mix[f] for f in EXTRACTIVE) > max_extracts
                    or sum(families.values()) - extracts + sum(
                        n for f, n in mix.items() if f not in EXTRACTIVE
                    ) > bp.selected_units.max):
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
                            if bands[b] + n > spec.difficulty_quota.get(b, 0))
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
        "difficulty_shortfall": dict(Counter(spec.difficulty_quota) - bands),
        "competencies_covered": sorted(competencies),
        "distinct_competency_shortfall": max(0, bp.min_distinct_competencies - len(competencies)),
        "family_counts": dict(families),
        "minimum_family_shortfall": max(0, bp.min_distinct_families - len(families)),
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
