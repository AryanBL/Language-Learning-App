"""Deterministic content checks. Semantic quality remains a separate review."""

import re
from collections import Counter

from app.assessment.contracts import check_language
from app.assessment.reading.contracts import (
    MATCHING,
    Candidate,
    Evidence,
    MatchingHeading,
    Passage,
    PublicModule,
    ReferenceIdentification,
    Review,
    ScoringUnit,
    SentenceCompletion,
    ShortAnswer,
    Span,
    TrueFalseNotGiven,
)
from app.assessment.reading.profiles import is_weighted
from app.assessment.reading.skill import (
    ADAPTIVE_SKILLS,
    COMPATIBLE,
    FLEXIBLE_SKILLS,
    SCOPED_SKILLS,
    Allocation,
    ReadingSkillContext,
    covers,
    family_counts,
    family_mix,
)
from app.assessment.reading.text import (
    ReadingError,
    contains_extract,
    matches,
    normal,
    normalization,
    options_for,
    require,
    validation_entity,
    word_count,
)
from app.footprints import traced

from . import policy_v6

LEAKAGE = re.compile(
    r"(?im)(?:^|[\[{])\s*[\"']?(?:answer_key|accepted_variants|reviewer_answers|"
    r"private_answers|correct_answer|generation_rationale)[\"']?\s*[:=]"
)
MODEL_DIRECTIVE = re.compile(r"(?im)^\s*(?:system|developer|assistant):\s+ignore\b")
COUNT_QUESTION = re.compile(r"\bhow many ", re.IGNORECASE)
COUNT_UNIT = r"one|two|three|four|five|six|seven|eight|nine"
COUNT_TENS = r"twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety"
COUNT_SMALL = (
    rf"(?:{COUNT_TENS})(?:[ -](?:{COUNT_UNIT}))?|zero|{COUNT_UNIT}|ten|eleven|twelve|"
    r"thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen"
)
COUNT_GROUP = rf"(?:(?:{COUNT_SMALL}) hundred(?: (?:and )?(?:{COUNT_SMALL}))?|{COUNT_SMALL})"
COUNT_PREFIX = re.compile(
    rf"^(?:{COUNT_GROUP}(?: (?:trillion|billion|million|thousand)"
    rf"(?: (?:and )?{COUNT_GROUP})?)*(?: dozen)?|"
    r"[0-9]+(?:,[0-9]{3})*(?: (?:trillion|billion|million|thousand|hundred|dozen))?)(?= |$)",
    re.IGNORECASE,
)


# Restrict automatic stripping to recognizable countable entities. Quantities
# with units, qualifiers, modifiers or compound numbers stay with the author.
_COUNT_NOUNS = (
    "researchers|participants|people|students|teachers|workers|volunteers|"
    "residents|visitors|children|adults|patients|members|teams|groups|"
    "schools|buildings|books|trees|samples|sites|species|trials|experiments"
)
_COUNT_EXTRACT = re.compile(rf"([0-9]+) ({_COUNT_NOUNS})")
_COUNT_QUALIFIER = (
    r"about|around|approximately|roughly|nearly|over|under|at least|at most|"
    r"up to|more than|less than|as many as|fewer than|between|from|to|minus|or"
)


def _grounded_count(evidence: str, phrase: str) -> bool:
    exact = re.escape(phrase)
    return bool(re.search(rf"(?<![\w.,+/−–—-]){exact}(?![\w/−–—-])", evidence)) and not (
        re.search(rf"\b(?:{_COUNT_QUALIFIER}) {exact}\b", evidence, re.IGNORECASE)
        or re.search(rf"\b{exact} (?:or (?:more|fewer|less)|and a half)\b", evidence)
    )


def normalize_count_variants(candidate: Candidate, record: list[dict]) -> Candidate:
    units = {unit.id: unit for unit in candidate.public.scoring_units}
    keys = []
    for key in candidate.private_answers:
        unit = units.get(key.unit_id)
        variants = key.answer
        rules = key.normalization
        keys.append(key)
        if (
            not isinstance(unit, ShortAnswer) or rules is None
            or not isinstance(variants, list) or not 1 <= len(variants) < 8
            or unit.response.max_words < 1
        ):
            continue
        prompt = normal(unit.prompt)
        question = COUNT_QUESTION.match(prompt)
        match = _COUNT_EXTRACT.fullmatch(variants[0])
        if not question or not match or not prompt.endswith("?"):
            continue
        count, noun = match.groups()
        subject = prompt[question.end():].split()
        if (
            len(subject) < 2 or subject[0] != noun or subject[1] in {"and", "or"}
            or re.search(
                r"\b(units?|exact format|digits?|spell|words only|include|with|per)\b", prompt,
            )
            or count in variants or any(value != variants[0] for value in variants)
            or contains_extract(normalization(unit.prompt, rules), count)
            or not any(
                _grounded_count(normalization(span.text, rules), variants[0])
                for span in key.evidence.anchors
            )
        ):
            continue
        keys[-1] = key.model_copy(update={"answer": [*variants, count]})
        record.append({
            "rule": "count_variant", "field": "private_answers.answer",
            "question": key.unit_id, "transformed": True, "validation_passed": None,
        })
    return candidate.model_copy(update={"private_answers": keys}) if keys != (
        candidate.private_answers
    ) else candidate


def distinct(values):
    values = list(values)
    return len(values) == len(set(values))


def validate_span(span: Span, passage: Passage):
    text = next((p.text for p in passage.paragraphs if p.id == span.paragraph_id), "")
    require(
        span.passage_id == passage.id
        and 0 <= span.start < span.end <= len(text)
        and text[span.start : span.end] == span.text,
        "invalid_span",
    )


def validate_evidence(
    evidence: Evidence,
    answer: str | list[str],
    unit: ScoringUnit,
    passage: Passage,
):
    if isinstance(unit, TrueFalseNotGiven) and answer == "NOT_GIVEN":
        # The reviewer or generator must search the whole passage. Paragraph
        # order is presentation guidance, not an assessment-quality property.
        searched = evidence.searched_paragraph_ids
        expected = [p.id for p in passage.paragraphs]
        require(
            len(searched) == len(expected)
            and set(searched) == set(expected)
            and bool((evidence.support_absent or "").strip())
            and bool((evidence.contradiction_absent or "").strip()),
            "not_given_scope",
        )
    else:
        require(
            bool(evidence.anchors)
            and not evidence.searched_paragraph_ids
            and evidence.support_absent is None
            and evidence.contradiction_absent is None,
            "missing_evidence",
        )
    require(distinct(span.id for span in evidence.anchors), "duplicate_span")
    for span in evidence.anchors:
        validate_span(span, passage)
    if unit.competency == "R09":
        require(len({span.paragraph_id for span in evidence.anchors}) >= 2, "synthesis_span")
    if isinstance(unit, ReferenceIdentification):
        anchors = {span.id: span for span in evidence.anchors}
        require(
            anchors.get(unit.response.expression.id) == unit.response.expression
            and answer in anchors
            and answer != unit.response.expression.id,
            "reference_span",
        )
        require(
            any(
                option.id == answer and option.text.casefold() == anchors[option.id].text.casefold()
                for option in unit.response.options
            ),
            "reference_target",
        )


def passage_length_ok(count: int, minimum: int, maximum: int, *, relaxed: bool = False) -> bool:
    if relaxed:
        # Allow ten percent around the band range while keeping a finite bound.
        minimum -= minimum // 10
        maximum += maximum // 10
    return minimum <= count <= maximum


def validate_public(
    public: PublicModule, ctx: ReadingSkillContext, allocations=None, *, relaxed=False
):
    bp = ctx.blueprint
    require(public.language == ctx.language, "language_mismatch")
    require((public.blueprint_id, public.blueprint_version) == (bp.id, bp.version), "blueprint")
    require(public.target_band == bp.target_band, "band_mismatch")
    require(len(public.passages) == bp.passage_count, "passage_count")
    require(len(public.scoring_units) == bp.scoring_unit_count, "scoring_unit_count")
    if ctx.skill_version == "2.3.0":
        from .policy_v5 import labels

        require(
            [u.difficulty for u in public.scoring_units]
            == labels(bp.id, [u.model_dump() for u in public.scoring_units]),
            "difficulty_mix",
        )
    entities = [
        *public.passages,
        *public.scoring_units,
        *public.groups,
        *(p for passage in public.passages for p in passage.paragraphs),
    ]
    require(distinct(row.id for row in entities), "duplicate_id")
    if len(public.passages) == 2:
        require(
            distinct(p.topic for p in public.passages)
            and distinct(p.genre for p in public.passages),
            "passage_diversity",
        )
    require(
        {unit.passage_id for unit in public.scoring_units} == {p.id for p in public.passages},
        "unknown_passage",
    )
    require(
        not LEAKAGE.search(public.model_dump_json())
        and all(not LEAKAGE.search(text) for text in _visible_strings(public)),
        "answer_leakage",
    )
    try:
        check_language(" ".join(unit.prompt for unit in public.scoring_units), public.language)
    except ValueError:
        raise ReadingError("language_mismatch") from None
    for ordinal, (passage, spec) in enumerate(zip(public.passages, bp.specs, strict=True), 1):
        if ctx.skill_version in ("2.2.0", "2.3.0"):
            require(
                {u.difficulty for u in public.scoring_units if u.passage_id == passage.id}
                == {"FOUNDATION", "CORE", "STRETCH"},
                "difficulty_mix",
            )
        with validation_entity(passage.id):
            require(
                passage.ordinal == ordinal and passage.target_band == spec.band, "band_mismatch"
            )
            require(
                word_count(passage.text) == passage.word_count
                and (
                    ctx.skill_version not in SCOPED_SKILLS
                    or passage_length_ok(
                        passage.word_count, spec.words.min, spec.words.max, relaxed=relaxed
                    )
                ),
                "passage_length",
            )
            require(
                passage.topic in spec.allowed_topics
                and spec.genre_purposes.get(passage.genre) == passage.reading_purpose,
                "genre_topic",
            )
            require(
                bool(passage.paragraphs) and all(p.text.strip() for p in passage.paragraphs),
                "empty_paragraph",
            )
            require(not MODEL_DIRECTIVE.search(passage.text), "passage_directive")
            try:
                check_language(passage.text, public.language)
            except ValueError:
                raise ReadingError("language_mismatch") from None
            units = [u for u in public.scoring_units if u.passage_id == passage.id]
            require(len(units) == spec.scoring_units_per_passage, "scoring_unit_count")
            if is_weighted(ctx.skill_version):
                require(
                    all(u.difficulty == spec.difficulty_bands.get(u.competency) for u in units)
                    and Counter(u.difficulty for u in units) == policy_v6.QUOTAS[bp.id],
                    "difficulty_mix",
                )
            if spec.paragraphs:
                require(spec.paragraphs.includes(len(passage.paragraphs)), "paragraph_count")
                require(distinct(normal(p.text) for p in passage.paragraphs), "repeated_paragraph")
                sentences = [
                    normal(s) for s in re.split(r"[.?!]\s+", passage.text) if word_count(s) > 7
                ]
                require(distinct(sentences), "repeated_sentence")
            seen_prompts = set()
            for unit in units:
                signature = normal(unit.prompt).strip(" .?!")
                if signature in seen_prompts:
                    raise ReadingError("duplicate_prompt", entity=unit.id)
                seen_prompts.add(signature)
            families = [u.family for u in units]
            competencies = [u.competency for u in units]
            require(family_counts(families, spec), "invalid_family")
            require(
                set(competencies) <= set(spec.allowed_competencies)
                and covers(competencies, bp.groups(spec.band)),
                "invalid_competency",
            )
            if allocations:
                allocation: Allocation = allocations[ordinal - 1]
                require(
                    passage.genre == allocation.genre
                    and passage.topic == allocation.topic
                    and Counter(families) == Counter(allocation.families)
                    and Counter(competencies) == Counter(allocation.competencies),
                    "allocation",
                )
            for unit in units:
                with validation_entity(unit.id):
                    require(
                        not re.fullmatch(
                            r"[\W_]*(?:placeholder|todo|tbd|lorem ipsum)[\W_\d]*",
                            unit.prompt,
                            re.I,
                        ),
                        "placeholder_prompt",
                    )
                    if allocations:
                        require(unit.competency in COMPATIBLE[unit.family], "incompatible_task")
                require(
                    unit.target_band == spec.band and bool(unit.prompt.strip()), "invalid_prompt"
                )
                if isinstance(unit, SentenceCompletion | ShortAnswer):
                    require(
                        unit.response.max_words == spec.extractive_max_words[unit.family],
                        "word_limit",
                    )
                if isinstance(unit, SentenceCompletion):
                    with validation_entity(unit.id):
                        require(
                            len(re.findall(r"_{2,}|\[blank\]", unit.prompt, flags=re.I)) == 1,
                            "completion_gap",
                        )
    require(family_mix([u.family for u in public.scoring_units], bp), "invalid_family_mix")
    require(
        covers([u.competency for u in public.scoring_units], bp.module_competency_groups),
        "invalid_competency",
    )
    passages = {p.id: p for p in public.passages}
    groups = {g.id: g for g in public.groups}
    for group in public.groups:
        with validation_entity(group.id):
            if bp.version == "2.0.0":
                members = [u for u in public.scoring_units if u.task_id == group.id]
                require(
                    2 <= len(members) <= 4
                    and bool((group.instructions or "").strip())
                    and len({u.family for u in members}) == 1
                    and all(u.passage_id == group.passage_id for u in members),
                    "group_members",
                )
                family = members[0].family
                if ctx.skill_version in FLEXIBLE_SKILLS and family in {
                    "MATCHING_HEADINGS",
                    "MATCHING_SENTENCE_ENDINGS",
                }:
                    require(not group.reuse_headings, "group_reuse")
                if family == "TABLE_COMPLETION":
                    columns = len(group.headers)
                    maximum = 4 if ctx.skill_version in FLEXIBLE_SKILLS else 2
                    require(
                        2 <= columns <= maximum
                        and all(h.strip() for h in group.headers)
                        and all(
                            len(cells) == columns
                            and all(cell.strip() for cell in cells)
                            and "___" in cells[-1]
                            for cells in (u.prompt.split("|") for u in members)
                        ),
                        "table_shape",
                    )
                else:
                    require(not group.headers, "group_headers")
                if family not in MATCHING:
                    require(not group.options, "group_options")
                    continue
                if family == "MATCHING_INFORMATION":
                    require(group.reuse_headings, "group_reuse")
                    continue
                require(len(group.options) > len(members), "missing_distractor")
                require(
                    all(
                        option.text.strip(" .").casefold()
                        not in {"spare", "distractor", "placeholder"}
                        for option in group.options
                    ),
                    "placeholder_option",
                )
                if family != "MATCHING_HEADINGS":
                    continue
            targets = [
                u
                for u in public.scoring_units
                if isinstance(u, MatchingHeading) and u.response.group_id == group.id
            ]
            require(
                group.passage_id in passages
                and 1 <= len(targets) < len(group.options)
                and distinct(u.response.paragraph_id for u in targets),
                "heading_group",
            )
    for unit in public.scoring_units:
        passage = passages[unit.passage_id]
        with validation_entity(unit.id):
            if isinstance(unit, MatchingHeading):
                matching_group = groups.get(unit.response.group_id)
                require(
                    matching_group
                    and matching_group.passage_id == unit.passage_id
                    and (
                        unit.family != "MATCHING_HEADINGS"
                        or unit.response.paragraph_id in {p.id for p in passage.paragraphs}
                    ),
                    "heading_target",
                )
            if isinstance(unit, ReferenceIdentification):
                validate_span(unit.response.expression, passage)
            options = options_for(unit, groups)
            ids = {option.id for option in options}
            require(
                len(ids) == len(options)
                and distinct(normal(o.text) for o in options)
                and all(o.text.strip() for o in options),
                "duplicate_option",
            )
            if unit.family in ("MULTIPLE_CHOICE", "VOCABULARY_IN_CONTEXT"):
                require(len(ids) == 4, "option_count")
            elif unit.family == "YES_NO_NOT_GIVEN":
                require(ids == {"YES", "NO", "NOT_GIVEN"}, "judgment_options")
            elif isinstance(unit, TrueFalseNotGiven):
                expected = {"TRUE": "true", "FALSE": "false", "NOT_GIVEN": "not given"}
                require({o.id: normal(o.text) for o in options} == expected, "tfng_options")
            elif isinstance(unit, ReferenceIdentification):
                require(len(ids) >= 2, "reference_options")


def _visible_strings(public: PublicModule):
    for passage in public.passages:
        yield passage.title or ""
        yield passage.text
    for unit in public.scoring_units:
        yield unit.prompt
        for option in getattr(unit.response, "options", []):
            yield option.text
    for group in public.groups:
        yield group.instructions or ""
        yield from group.headers
        for option in group.options:
            yield option.text


@traced
def validate_candidate(
    candidate: Candidate, ctx: ReadingSkillContext, allocations=None, *, relaxed=False
):
    require(candidate.skill_version == ctx.skill_version, "skill_version")
    if ctx.skill_version in ADAPTIVE_SKILLS:
        require(candidate.contract_version == ctx.skill_version, "contract_version")
    public = candidate.public
    validate_public(public, ctx, allocations, relaxed=relaxed)
    passages = {p.id: p for p in public.passages}
    groups = {g.id: g for g in public.groups}
    keys = {k.unit_id: k for k in candidate.private_answers}
    require(
        len(candidate.private_answers) == len(keys) == len(public.scoring_units)
        and keys.keys() == {u.id for u in public.scoring_units},
        "answer_coverage",
    )
    spans: dict[str, Span] = {
        unit.response.expression.id: unit.response.expression
        for unit in public.scoring_units
        if isinstance(unit, ReferenceIdentification)
    }
    assigned_headings: dict[str, set[str]] = {}
    bp = ctx.blueprint
    for unit in public.scoring_units:
        key = keys[unit.id]
        with validation_entity(unit.id):
            if is_weighted(ctx.skill_version) and unit.difficulty == "A1":
                opening = {p.id for p in passages[unit.passage_id].paragraphs[:2]}
                require(
                    bool(key.evidence.anchors)
                    and all(span.paragraph_id in opening for span in key.evidence.anchors),
                    "difficulty_mix",
                )
            passage = passages[unit.passage_id]
            require(bool(key.justification.strip()), "missing_justification")
            validate_evidence(key.evidence, key.answer, unit, passage)
            for span in key.evidence.anchors:
                require(spans.setdefault(span.id, span) == span, "conflicting_span")
            if isinstance(unit, SentenceCompletion | ShortAnswer):
                rules = key.normalization
                require(
                    rules is not None
                    and isinstance(key.answer, list)
                    and 1 <= len(key.answer) <= 8,
                    "extractive_key",
                )
                if rules is None or not isinstance(key.answer, list):
                    raise ReadingError("extractive_key")
                require(
                    not rules.surrounding_punctuation
                    or (
                        bp.allow_surrounding_punctuation_normalization
                        and set(rules.surrounding_punctuation) <= set('.,!?;:«»"')
                    ),
                    "normalization_rules",
                )
                require(distinct(key.answer), "duplicate_variant")
                if isinstance(unit, ShortAnswer) and COUNT_QUESTION.search(normal(unit.prompt)):
                    # A quantity question must not require copying the accompanying noun.
                    for value in key.answer:
                        count = COUNT_PREFIX.match(value)
                        if count and count.end() < len(value):
                            require(count.group() in key.answer, "count_variant")
                for value in key.answer:
                    if bp.version == "2.0.0" and (word_count(value) > 1 or len(value) >= 5):
                        other = [
                            s
                            for u in public.scoring_units
                            if u.id != unit.id
                            for s in [
                                u.prompt,
                                *(o.text for o in getattr(u.response, "options", [])),
                            ]
                        ]
                        other.extend(
                            s
                            for g in public.groups
                            for s in [
                                g.instructions or "",
                                *g.headers,
                                *(o.text for o in g.options),
                            ]
                        )
                        require(
                            not any(
                                contains_extract(normalization(s, rules), value) for s in other
                            ),
                            "cross_question_leakage",
                        )
                    require(
                        value == normalization(value, rules)
                        and 0 < word_count(value) <= unit.response.max_words,
                        "extractive_key",
                    )
                    require(
                        any(
                            contains_extract(
                                normalization(span.text, rules),
                                value,
                            )
                            for span in key.evidence.anchors
                        ),
                        "extract_not_in_passage",
                    )
                    require(
                        not contains_extract(normalization(unit.prompt, rules), value),
                        "answer_leakage",
                    )
            else:
                require(
                    isinstance(key.answer, str)
                    and key.normalization is None
                    and key.answer in {option.id for option in options_for(unit, groups)},
                    "invalid_answer_id",
                )
                if (
                    isinstance(unit, MatchingHeading)
                    and not groups[unit.response.group_id].reuse_headings
                ):
                    used = assigned_headings.setdefault(unit.response.group_id, set())
                    require(key.answer not in used, "reused_heading")
                    if isinstance(key.answer, str):
                        used.add(key.answer)


@traced
def validate_review(candidate: Candidate, review: Review, *, warnings: list[str] | None = None):
    if candidate.skill_version == "2.6.0":
        return _validate_review_severity(candidate, review, warnings=warnings)
    if candidate.skill_version in ADAPTIVE_SKILLS:
        require(review.contract_version == candidate.skill_version, "contract_version")
    keys = {k.unit_id: k for k in candidate.private_answers}
    public = candidate.public
    passages = {p.id: p for p in public.passages}
    units = {u.id: u for u in public.scoring_units}
    require(
        len(review.units) == len(keys) and {r.unit_id for r in review.units} == keys.keys(),
        "review_coverage",
    )
    for result in review.units:
        with validation_entity(result.unit_id):
            require(not result.ambiguous, "review_ambiguous")
            require(not result.unanswerable, "review_unanswerable")
            require(not result.external_knowledge, "review_external_knowledge")
            unit = units[result.unit_id]
            if result.answer is None or result.evidence is None:
                if warnings is not None:
                    if result.answer is not None:
                        require(matches(keys[result.unit_id], result.answer), "review_disagreement")
                    warnings.append("review_missing_evidence")
                    continue
                raise ReadingError("review_missing_evidence")
            require(matches(keys[result.unit_id], result.answer), "review_disagreement")
            validate_evidence(result.evidence, result.answer, unit, passages[unit.passage_id])
            rules = keys[result.unit_id].normalization
            if rules is not None:
                require(
                    any(
                        contains_extract(
                            normalization(span.text, rules),
                            normalization(result.answer, rules),
                        )
                        for span in result.evidence.anchors
                    ),
                    "review_extract_evidence",
                )
    for finding in review.findings:
        code = "review_" + finding.dimension
        if warnings is None or finding.dimension not in {
            "cefr",
            "competency",
            "difficulty",
            "distractors",
            "topic",
        }:
            raise ReadingError(code)
        warnings.append(code)
    quality = review.quality.model_dump()
    if warnings is not None:
        for field in (
            "cefr_plausible",
            "competency_fit",
            "topic_and_genre_fit",
            "distractors_plausible",
        ):
            if not quality.pop(field):
                warnings.append("review_quality_" + field)
    require(all(quality.values()), "review_quality")



def _validate_review_severity(candidate: Candidate, review: Review, *, warnings: list[str] | None):
    """Acceptance for the severity contract. Minor findings are advisory."""
    from .decisions import difficulty_verdict_issue, review_contract_issues, review_quality_issues

    require(review.contract_version == candidate.skill_version, "contract_version")
    keys = {k.unit_id: k for k in candidate.private_answers}
    passages = {p.id: p for p in candidate.public.passages}
    units = {u.id: u for u in candidate.public.scoring_units}
    require(
        len(review.units) == len(keys) and {r.unit_id for r in review.units} == keys.keys(),
        "review_coverage",
    )
    source: dict[str, str] = {}
    for item in review.evidence_provenance:
        if isinstance(item, dict):
            unit_id, origin = item["unit_id"], item["source"]
        else:
            unit_id, origin = item.unit_id, item.source
        require(unit_id in keys, "review_provenance_unit")
        require(unit_id not in source, "review_provenance_duplicate")
        require(
            origin in {"reviewer_selected", "reviewer_resolved"},
            "review_unverified_evidence",
        )
        source[unit_id] = origin
    for result in review.units:
        with validation_entity(result.unit_id):
            require(not result.ambiguous, "review_ambiguous")
            require(not result.unanswerable, "review_unanswerable")
            require(not result.external_knowledge, "review_external_knowledge")
            unit = units[result.unit_id]
            if result.answer is None:
                raise ReadingError("review_missing_answer")
            if result.evidence is None:
                raise ReadingError("review_missing_evidence")
            require(matches(keys[result.unit_id], result.answer), "review_disagreement")
            validate_evidence(result.evidence, result.answer, unit, passages[unit.passage_id])
            rules = keys[result.unit_id].normalization
            if rules is not None:
                require(
                    any(
                        contains_extract(
                            normalization(span.text, rules), normalization(result.answer, rules)
                        )
                        for span in result.evidence.anchors
                    ),
                    "review_extract_evidence",
                )
            require(
                result.unit_id in source,
                "review_unverified_evidence",
            )
    quality = review.quality.model_dump()
    records = [finding.model_dump() for finding in review.findings]
    issues = review_contract_issues(records) + review_quality_issues(quality, records)
    require(not issues, issues[0] if issues else "review_contract")
    if warnings is not None:
        warnings.extend(
            "review_quality_" + field for field, passed in quality.items() if not passed
        )
    entities = {
        *(p.id for p in candidate.public.passages),
        *(u.id for u in candidate.public.scoring_units),
        *(g.id for g in candidate.public.groups),
        *(p.id for passage in candidate.public.passages for p in passage.paragraphs),
    }
    for finding in review.findings:
        require(finding.severity is not None, "review_contract")
        require(
            bool(finding.affected_ids)
            and all(unit_id in entities for unit_id in finding.affected_ids),
            "finding_target",
        )
        require(
            len(set(finding.evidence_ids)) == len(finding.evidence_ids),
            "finding_evidence",
        )
        if finding.dimension == "difficulty" and finding.severity != "minor":
            # A blocking difficulty verdict must carry the structured metadata
            # already checked above. Treating it as a contract issue keeps the
            # reviewer recoverable instead of misclassifying a contradiction as
            # an educational rejection.
            require(
                difficulty_verdict_issue(False, [finding.model_dump()]) is None,
                "difficulty_actionability",
            )
        if finding.severity == "minor":
            if warnings is not None:
                warnings.append("review_" + finding.dimension)
            continue
        raise ReadingError("review_" + finding.dimension)
