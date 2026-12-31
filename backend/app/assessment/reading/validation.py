"""Deterministic content checks. Semantic quality remains a separate review."""

import re

from app.assessment.contracts import BANDS, check_language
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
from app.assessment.reading.evidence import (
    check_span_location,
    span_conflict,
    span_location,
    span_record,
    spans_overlap,
)
from app.assessment.reading.profiles import is_weighted
from app.assessment.reading.sentences import sentence_index
from app.assessment.reading.skill import (
    COMPATIBLE,
    Allocation,
    ReadingSkillContext,
    family_mix,
)
from app.assessment.reading.text import (
    COMPLETION_BLANK,
    ReadingError,
    contains_extract,
    matches,
    normal,
    normalization,
    options_for,
    require,
    resolve_extract,
    validation_entity,
    word_count,
)
from app.footprints import traced

LEAKAGE = re.compile(
    r"(?im)(?:^|[\[{])\s*[\"']?(?:answer_key|accepted_variants|reviewer_answers|"
    r"private_answers|correct_answer|generation_rationale)[\"']?\s*[:=]"
)
MODEL_DIRECTIVE = re.compile(r"(?im)^\s*(?:system|developer|assistant):\s+ignore\b")
COUNT_QUESTION = re.compile(r"\bhow many ", re.IGNORECASE)
JUDGMENT_QUESTION_START = re.compile(
    r"^(?:(?:do|does|did)\b|(?:is|are|was|were|has|have|had|can|could|will|would|should|must)"
    r"\s+(?:the|a|an|it|they|there|this|these|that|those)\b)",
    re.IGNORECASE,
)
TOPIC_QUESTION = re.compile(
    r"what (?:is|was) (?:the (?:author|writer) discussing|being discussed"
    r"|the (?:main )?topic (?:of (?:the )?(?:passage|text|article)))\?",
)
PROPOSED_ACTION = re.compile(
    r"(?:test|try|extend|replace|move|increase|reduce|introduce|adopt|"
    r"change|limit|require|offer|use)\b",
)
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
        match = _COUNT_EXTRACT.fullmatch(normalization(variants[0], rules))
        if not question or not match or not prompt.endswith("?"):
            continue
        count, noun = match.groups()
        subject = prompt[question.end():].split()
        if (
            len(subject) < 2 or subject[0] != noun or subject[1] in {"and", "or"}
            or re.search(r"\b(?:and|or) (?:what|when|where|why|which|who|how)\b", prompt)
            or re.search(
                r"\b(units?|exact format|digits?|spell|words only|include|with|per)\b", prompt,
            )
            or count in variants or any(value != variants[0] for value in variants)
            or contains_extract(normalization(unit.prompt, rules), count)
            or not any(
                _grounded_count(normalization(span.text, rules), normalization(variants[0], rules))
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


def approve_short_answer_variants(candidate: Candidate, review: Review, records: list[dict]):
    """Add extracts independently identified as equivalent to the approved answer."""
    units = {unit.id: unit for unit in candidate.public.scoring_units}
    reviewed = {result.unit_id: result for result in review.units}
    keys = []
    for key in candidate.private_answers:
        keys.append(key)
        unit = units[key.unit_id]
        if not isinstance(unit, ShortAnswer) or not isinstance(key.answer, list):
            continue
        result = reviewed.get(key.unit_id)
        rules = key.normalization
        if result is None or result.answer is None or result.evidence is None or rules is None:
            continue
        declared = {normalization(value, rules) for value in key.answer}
        verified = {
            normalization(value, rules): value
            for value in (result.answer, *result.equivalent_answers)
        }
        added = [text for value, text in verified.items() if value not in declared]
        if not added or not declared <= verified.keys() or len(verified) > 8:
            continue
        anchors = {span_location(span): span for span in key.evidence.anchors}
        for value in added:
            supporting = [
                span for span in result.evidence.anchors
                if resolve_extract([span.text], value) is not None
            ]
            if not supporting or not 0 < word_count(value) <= unit.response.max_words:
                break
            for span in supporting:
                anchors.setdefault(span_location(span), span)
        else:
            keys[-1] = key.model_copy(update={
                "answer": [*key.answer, *added],
                "evidence": key.evidence.model_copy(update={"anchors": list(anchors.values())}),
            })
            records.append({
                "rule": "independent_short_answer_variants", "question": key.unit_id,
                "approved": sorted(declared), "added": added,
                "normalized": [normalization(value, rules) for value in added],
            })
    return candidate.model_copy(update={"private_answers": keys}) if records else candidate


def distinct(values):
    values = list(values)
    return len(values) == len(set(values))


def judgment_proposition(prompt: str) -> bool:
    prompt = normal(prompt, ignore_case=False)
    return (
        "?" not in prompt
        and word_count(prompt) >= 2
        and JUDGMENT_QUESTION_START.match(prompt) is None
    )


def validate_span(span: Span, passage: Passage):
    text = next((p.text for p in passage.paragraphs if p.id == span.paragraph_id), None)
    check_span_location(span, passage.id, text)


def _canonical_citation(span, passage, path, index=None):
    paragraphs = {chr(ord("a") + i): p for i, p in enumerate(passage.paragraphs)}
    paragraph_ref = next(ref for ref, p in paragraphs.items() if p.id == span.paragraph_id)
    if index is None:
        index = sentence_index({paragraph_ref: paragraphs[paragraph_ref].text})
    return (
        {"path": path, "span_id": span.id},
        span_record(span, index.values(), paragraph_ref),
    )


def validate_evidence(
    evidence: Evidence,
    answer: str | list[str],
    unit: ScoringUnit,
    passage: Passage,
    *,
    index=None,
    require_synthesis_span=True,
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
    # Validate ownership and text before comparing any locations.
    for span in evidence.anchors:
        validate_span(span, passage)
    seen: dict[str, int] = {}
    for i, span in enumerate(evidence.anchors):
        j = seen.setdefault(span.id, i)
        first = evidence.anchors[j]
        if first != span:
            raise ReadingError("conflicting_span", entity=unit.id, observed=span_conflict(
                unit.id,
                _canonical_citation(first, passage, ("evidence", "anchors", j), index),
                _canonical_citation(span, passage, ("evidence", "anchors", i), index),
                classification="conflicting_span_id", rule="one_location_per_span_id",
            ))
    if unit.competency == "R09" and require_synthesis_span:
        require(len({span.paragraph_id for span in evidence.anchors}) >= 2, "synthesis_span")
    if isinstance(unit, MatchingHeading) and unit.family == "MATCHING_HEADINGS":
        require(
            any(span.paragraph_id == unit.response.paragraph_id for span in evidence.anchors),
            "paragraph_evidence_mismatch",
        )
    if isinstance(unit, ReferenceIdentification):
        if not isinstance(answer, str):
            raise ReadingError("reference_span")
        anchors = {span.id: span for span in evidence.anchors}
        expression = unit.response.expression
        if anchors.get(expression.id) != expression or answer not in anchors:
            raise ReadingError("reference_span", observed={
                "classification": "missing_reference_anchor",
                "expression_id": expression.id, "selected_option_id": answer,
                "anchor_ids": list(anchors),
            })
        target = anchors[answer]
        if answer == expression.id or target.text.casefold() == expression.text.casefold():
            code = "reference_span" if answer == expression.id else "reference_target"
            raise ReadingError(code, observed={
                "classification": "invalid_semantic_reference", "reason": "target_is_expression",
            })
        if not any(
            option.id == answer and option.text.casefold() == target.text.casefold()
            for option in unit.response.options
        ):
            raise ReadingError("reference_target", observed={
                "classification": "invalid_semantic_reference",
                "reason": "selected_option_referent_mismatch", "selected_option_id": answer,
            })
        if expression.paragraph_id == target.paragraph_id and spans_overlap(
            (expression.start, expression.end), (target.start, target.end),
        ):
            raise ReadingError("reference_target", observed={
                "classification": "invalid_semantic_reference",
                "reason": "overlapping_reference_spans",
                "expression": _canonical_citation(
                    expression, passage, ("response", "expression"), index,
                )[1],
                "referent": _canonical_citation(target, passage, ("evidence", "anchors"), index)[1],
            })
    if isinstance(unit, ShortAnswer | SentenceCompletion):
        answers = [answer] if isinstance(answer, str) else answer
        require(
            all(
                any(
                    resolve_extract([span.text], value) is not None
                    for span in evidence.anchors
                )
                for value in answers
            ),
            "extract_not_in_passage",
        )



def passage_length_ok(count: int, minimum: int, maximum: int) -> bool:
    return minimum <= count <= maximum


def validate_passage_text(title, paragraphs, language, *, check_repetition):
    prose = "\n\n".join(paragraphs)
    require(bool(paragraphs) and all(text.strip() for text in paragraphs), "empty_paragraph")
    require(not any(LEAKAGE.search(text) for text in (title or "", prose)), "answer_leakage")
    require(not MODEL_DIRECTIVE.search(prose), "passage_directive")
    try:
        check_language(prose, language)
    except ValueError:
        raise ReadingError("language_mismatch") from None
    if check_repetition:
        require(distinct(normal(text) for text in paragraphs), "repeated_paragraph")
        sentences = [
            normal(s) for s in re.split(r"[.?!]\s+", prose) if word_count(s) > 7
        ]
        require(distinct(sentences), "repeated_sentence")


def _semantic_issue(issue: ReadingError, issues: list[ReadingError] | None) -> None:
    if issues is None:
        raise issue
    issues.append(issue)


def validate_public(
    public: PublicModule, ctx: ReadingSkillContext, allocations=None, *,
    semantic_issues: list[ReadingError] | None = None,
):
    bp = ctx.blueprint
    require(public.language == ctx.language, "language_mismatch")
    require((public.blueprint_id, public.blueprint_version) == (bp.id, bp.version), "blueprint")
    require(public.target_band == bp.target_band, "band_mismatch")
    require(len(public.passages) == bp.passage_count, "passage_count")
    require(bp.scoring_unit_bounds.includes(len(public.scoring_units)), "scoring_unit_count")
    entities = [
        *public.passages,
        *public.scoring_units,
        *public.groups,
        *(p for passage in public.passages for p in passage.paragraphs),
    ]
    require(distinct(row.id for row in entities), "duplicate_id")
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
        with validation_entity(passage.id):
            require(
                passage.ordinal == ordinal and passage.target_band == spec.band, "band_mismatch"
            )
            require(
                word_count(passage.text) == passage.word_count
                and passage_length_ok(passage.word_count, spec.words.min, spec.words.max),
                "passage_length",
            )
            require(
                passage.topic in spec.allowed_topics
                and spec.genre_purposes.get(passage.genre) == passage.reading_purpose,
                "genre_topic",
            )
            validate_passage_text(
                passage.title, [p.text for p in passage.paragraphs], public.language,
                check_repetition=bool(spec.paragraphs),
            )
            units = [u for u in public.scoring_units if u.passage_id == passage.id]
            require(bp.scoring_unit_bounds.includes(len(units)), "scoring_unit_count")
            if is_weighted(ctx.skill_version):
                require(
                    spec.accepts_difficulties(u.difficulty for u in units),
                    "difficulty_mix",
                )
            if spec.paragraphs:
                require(spec.paragraphs.includes(len(passage.paragraphs)), "paragraph_count")
            seen_prompts = set()
            for unit in units:
                signature = normal(unit.prompt).strip(" .?!")
                if signature in seen_prompts:
                    raise ReadingError("duplicate_prompt", entity=unit.id)
                seen_prompts.add(signature)
            families = [u.family for u in units]
            competencies = [u.competency for u in units]
            require(set(families) <= set(spec.allowed_families), "invalid_family")
            require(
                set(competencies) <= set(spec.allowed_competencies)
                and len(set(competencies)) >= bp.min_distinct_competencies,
                "invalid_competency",
            )
            if allocations:
                allocation: Allocation = allocations[ordinal - 1]
                require(
                    passage.genre == allocation.genre
                    and passage.topic == allocation.topic
                    and [(u.family, u.competency, u.difficulty) for u in units] == list(zip(
                        allocation.families, allocation.competencies, allocation.difficulties,
                        strict=True,
                    )),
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
                            len(COMPLETION_BLANK.findall(unit.prompt)) == 1,
                            "completion_gap",
                        )
    require(family_mix([u.family for u in public.scoring_units], bp), "invalid_family_mix")
    passages = {p.id: p for p in public.passages}
    groups = {g.id: g for g in public.groups}
    for group in public.groups:
        with validation_entity(group.id):
            members = [u for u in public.scoring_units if u.task_id == group.id]
            require(
                2 <= len(members) <= 4
                and bool((group.instructions or "").strip())
                and len({u.family for u in members}) == 1
                and all(u.passage_id == group.passage_id for u in members),
                "group_members",
            )
            family = members[0].family
            if family in MATCHING - {"MATCHING_INFORMATION"}:
                require(not group.reuse_headings, "group_reuse")
            if family == "TABLE_COMPLETION":
                columns = len(group.headers)
                maximum = 4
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
            if unit.task_id is not None:
                require(unit.task_id in groups, "invalid_task_package")
            if isinstance(unit, MatchingHeading):
                matching_group = groups.get(unit.response.group_id)
                require(
                    matching_group
                    and unit.task_id == unit.response.group_id
                    and matching_group.passage_id == unit.passage_id
                    and (
                        unit.family != "MATCHING_HEADINGS"
                        or unit.response.paragraph_id in {p.id for p in passage.paragraphs}
                    ),
                    "heading_target",
                )
            if isinstance(unit, TrueFalseNotGiven) and not judgment_proposition(unit.prompt):
                issue = ReadingError(
                    "invalid_judgment_proposition", entity=unit.id,
                    observed={"prompt": unit.prompt},
                )
                if unit.prompt.rstrip().endswith("?") or word_count(unit.prompt) < 2:
                    raise issue
                _semantic_issue(issue, semantic_issues)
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
    candidate: Candidate, ctx: ReadingSkillContext, allocations=None, *,
    sentence_indexes=None, semantic_issues: list[ReadingError] | None = None,
):
    require(candidate.skill_version == ctx.skill_version, "skill_version")
    require(candidate.contract_version == ctx.skill_version, "contract_version")
    public = candidate.public
    validate_public(public, ctx, allocations, semantic_issues=semantic_issues)
    passages = {p.id: p for p in public.passages}
    groups = {g.id: g for g in public.groups}
    keys = {k.unit_id: k for k in candidate.private_answers}
    require(
        len(candidate.private_answers) == len(keys) == len(public.scoring_units)
        and keys.keys() == {u.id for u in public.scoring_units},
        "answer_coverage",
    )
    spans: dict[str, tuple[str, Span, tuple[str | int, ...]]] = {
        unit.response.expression.id: (
            unit.id, unit.response.expression, ("response", "expression"),
        )
        for unit in public.scoring_units
        if isinstance(unit, ReferenceIdentification)
    }
    assigned_headings: dict[str, set[str]] = {}
    indexes = sentence_indexes or {}
    for unit in public.scoring_units:
        key = keys[unit.id]
        with validation_entity(unit.id):
            passage = passages[unit.passage_id]
            require(bool(key.justification.strip()), "missing_justification")
            index = indexes.get(passage.id)
            validate_evidence(key.evidence, key.answer, unit, passage, index=index)
            for i, span in enumerate(key.evidence.anchors):
                path = ("evidence", "anchors", i)
                other_id, other_span, other_path = spans.setdefault(span.id, (unit.id, span, path))
                if other_span != span:
                    raise ReadingError("conflicting_span", observed=span_conflict(
                        unit.id,
                        _canonical_citation(
                            other_span, passages[other_span.passage_id], other_path,
                            indexes.get(other_span.passage_id),
                        ),
                        _canonical_citation(span, passage, path, index),
                        other_question_id=other_id, classification="conflicting_span_id",
                        rule="one_location_per_span_id",
                    ))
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
                require(rules.ignore_case and not rules.surrounding_punctuation,
                        "normalization_rules")
                normalized = [normalization(value, rules) for value in key.answer]
                require(distinct(normalized), "duplicate_variant")
                if isinstance(unit, ShortAnswer) and COUNT_QUESTION.search(normal(unit.prompt)):
                    # A quantity question must not require copying the accompanying noun.
                    for value in normalized:
                        count = COUNT_PREFIX.match(value)
                        if count and count.end() < len(value) and count.group() not in normalized:
                            _semantic_issue(ReadingError("count_variant", entity=unit.id, observed={
                                "prompt": unit.prompt, "answer_variants": key.answer,
                                "standalone_count": count.group(),
                            }), semantic_issues)
                for value in normalized:
                    if (word_count(value) > 1 or len(value) >= 5):
                        clues = [
                            other.id for other in public.scoring_units if other.id != unit.id
                            and any(
                                contains_extract(normalization(text, rules), value)
                                for text in (other.prompt, *(
                                    o.text for o in getattr(other.response, "options", [])
                                ))
                            )
                        ]
                        bank_clues = [
                            {"group": g.id, "text": text}
                            for g in public.groups
                            for text in (
                                g.instructions or "", *g.headers, *(o.text for o in g.options)
                            )
                            if contains_extract(normalization(text, rules), value)
                        ]
                        if clues or bank_clues:
                            _semantic_issue(ReadingError(
                                "cross_question_leakage", entity=unit.id, observed={
                                    "clue_units": clues, "shared_bank_clue": bool(bank_clues),
                                    "bank_clues": bank_clues, "answer_variant": value,
                                },
                            ), semantic_issues)
                    require(
                        0 < word_count(value) <= unit.response.max_words,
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


UNSOLVED_FLAGS = {
    "ambiguous": "ambiguous",
    "unanswerable": "unanswerable",
    "insufficient_evidence": "unanswerable",
    "external_knowledge": "external_knowledge",
}


def validate_review_contract(candidate: Candidate, review: Review, *, sentence_indexes=None):
    """Validate all reviewer claims mechanically before interpreting the verdict."""
    from .decisions import review_contract_issues, review_quality_issues

    require(review.contract_id == "reading-module-review", "review_contract")
    require(review.contract_version == candidate.skill_version == "2.6.0", "contract_version")
    keys = {k.unit_id: k for k in candidate.private_answers}
    passages = {p.id: p for p in candidate.public.passages}
    units = {u.id: u for u in candidate.public.scoring_units}
    groups = {group.id: group for group in candidate.public.groups}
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
            origin in {"reviewer_selected", "reviewer_resolved", "unavailable"},
            "review_unverified_evidence",
        )
        source[unit_id] = origin
    for result in review.units:
        with validation_entity(result.unit_id):
            unit = units[result.unit_id]
            passage = passages[unit.passage_id]
            require(bool(result.explanation.strip()), "review_unit_consistency")
            options = {option.id for option in options_for(unit, groups)}
            evaluated = [option.option for option in result.option_evaluations]
            require(len(evaluated) == len(options) and set(evaluated) == options,
                    "review_option_coverage")
            require(all(row.explanation.strip() for row in result.option_evaluations),
                    "review_option_coverage")
            synthesis = result.synthesis
            if synthesis is not None:
                paragraphs = [row.paragraph for row in synthesis.contributions]
                require(
                    distinct(paragraphs)
                    and set(paragraphs) <= {p.id for p in passage.paragraphs}
                    and bool(synthesis.explanation.strip())
                    and all(row.contribution.strip() for row in synthesis.contributions),
                    "review_synthesis_context",
                )
            flags = {flag for flag in UNSOLVED_FLAGS.values() if getattr(result, flag)}
            if result.unsolved_reason is not None:
                require(
                    flags == {UNSOLVED_FLAGS[result.unsolved_reason]}
                    and not result.equivalent_answers
                    and result.answer is None and result.evidence is None
                    and source.get(result.unit_id) == "unavailable",
                    "review_unit_consistency",
                )
                continue
            require(not flags, "review_unit_consistency")
            answer = result.answer
            evidence = result.evidence
            if answer is None:
                raise ReadingError("review_missing_answer")
            if evidence is None:
                raise ReadingError("review_missing_evidence")
            require(unit.competency != "R09" or synthesis is not None, "review_synthesis_context")
            if synthesis is not None:
                require(
                    set(paragraphs) <= {span.paragraph_id for span in evidence.anchors}
                    and (
                        not synthesis.requires_combination
                        or len(paragraphs) >= 2 and distinct(
                            normal(row.contribution) for row in synthesis.contributions
                        )
                    ),
                    "review_synthesis_context",
                )
            rules = keys[result.unit_id].normalization
            if rules is not None:
                if not isinstance(unit, ShortAnswer | SentenceCompletion):
                    raise ReadingError("review_invalid_answer")
                variants = [answer, *result.equivalent_answers]
                require(
                    all(0 < word_count(value) <= unit.response.max_words
                        and resolve_extract([span.text for span in evidence.anchors], value)
                        is not None for value in variants),
                    "review_extract_evidence",
                )
            else:
                require(
                    answer in options and not result.equivalent_answers, "review_invalid_answer",
                )
            validate_evidence(
                evidence, answer, unit, passage,
                index=(sentence_indexes or {}).get(unit.passage_id),
                require_synthesis_span=synthesis is None or synthesis.requires_combination,
            )
            require(
                source.get(result.unit_id) in {"reviewer_selected", "reviewer_resolved"},
                "review_unverified_evidence",
            )
    quality = review.quality.model_dump()
    records = [finding.model_dump() for finding in review.findings]
    issues = review_contract_issues(records) + review_quality_issues(quality, records)
    require(not issues, issues[0] if issues else "review_contract")
    targets = set(passages) | set(units) | {g.id for g in candidate.public.groups}
    evidence_ids = targets | {p.id for passage in passages.values() for p in passage.paragraphs}
    indexes = sentence_indexes or {
        passage.id: sentence_index({chr(97 + i): p.text for i, p in enumerate(passage.paragraphs)})
        for passage in passages.values()
    }
    evidence_ids.update(ref for index in indexes.values() for ref in index)
    for finding in review.findings:
        require(
            len(set(finding.affected_ids)) == len(finding.affected_ids)
            and set(finding.affected_ids) <= targets,
            "finding_target",
        )
        if finding.dimension == "leakage":
            require(
                len(set(finding.affected_ids) & units.keys()) >= 2,
                "finding_leakage_targets",
            )
        if finding.relationship is not None or finding.dimension == "dependency":
            require(
                len(finding.affected_ids) >= 2 and set(finding.affected_ids) <= units.keys()
                and (
                    finding.dimension == "leakage"
                    and finding.relationship in {"answer_leakage", "question_answer_dependency"}
                    or finding.dimension == "dependency"
                    and finding.relationship in {
                        "semantic_dependency", "question_answer_dependency", "shared_evidence",
                    }
                    and (
                        finding.relationship != "shared_evidence" or finding.severity == "advisory"
                    )
                ),
                "finding_dependency_targets",
            )
        if finding.dimension == "difficulty" and finding.severity != "advisory":
            intended = {
                (passages[ref].target_band if ref in passages else units[ref].difficulty)
                for ref in finding.affected_ids if ref in passages or ref in units
            }
            require(
                bool(intended) and intended == {finding.intended_difficulty}
                and finding.estimated_difficulty in BANDS
                and finding.estimated_difficulty != finding.intended_difficulty,
                "difficulty_actionability",
            )
        require(
            len(set(finding.evidence_ids)) == len(finding.evidence_ids)
            and set(finding.evidence_ids) <= evidence_ids,
            "finding_evidence",
        )


@traced
def validate_review(
    candidate: Candidate, review: Review, *, warnings: list[str] | None = None,
    sentence_indexes=None, semantic_issues: list[ReadingError] | None = None,
):
    """Require independent agreement and reject every blocking or major finding."""
    from .decisions import REJECTING_SEVERITIES

    validate_review_contract(candidate, review, sentence_indexes=sentence_indexes)
    keys = {key.unit_id: key for key in candidate.private_answers}
    for result in review.units:
        with validation_entity(result.unit_id):
            if result.unsolved_reason is not None:
                raise ReadingError("review_" + UNSOLVED_FLAGS[result.unsolved_reason])
            if result.answer is None:
                raise ReadingError("review_missing_answer")
            require(matches(keys[result.unit_id], result.answer), "review_disagreement")
    if issue := next(independent_review_issues(candidate, review, warnings=warnings), None):
        raise issue
    if warnings is not None:
        warnings.extend(
            "review_quality_" + field
            for field, passed in review.quality.model_dump().items() if not passed
        )
    for finding in review.findings:
        if finding.severity in REJECTING_SEVERITIES:
            raise ReadingError("review_" + finding.dimension)
        if warnings is not None:
            warnings.append("review_" + finding.dimension)
    for issue in review_prompt_issues(candidate, review):
        _semantic_issue(issue, semantic_issues)


def independent_review_issues(candidate, review, *, warnings=None):
    """Translate independent claims into backend verdicts without consulting confidence."""
    units = {unit.id: unit for unit in candidate.public.scoring_units}
    keys = {key.unit_id: key for key in candidate.private_answers}
    for result in review.units:
        if result.unsolved_reason is not None:
            continue
        key = keys[result.unit_id]
        if (key.normalization is not None and isinstance(key.answer, list)
                and result.answer is not None):
            declared = {normalization(value, key.normalization) for value in key.answer}
            verified = {
                normalization(value, key.normalization)
                for value in (result.answer, *result.equivalent_answers)
            }
            unverified = declared - verified
            extra = verified - declared
            # Optional gap completions may fit the passage but require a separate
            # check against the stem before they can be added to a frozen key.
            if unverified or (extra and isinstance(units[result.unit_id], ShortAnswer)):
                yield ReadingError("review_extract_variants", entity=result.unit_id, observed={
                    "unverified_variants": sorted(unverified),
                    "independently_supported_variants": sorted(extra),
                })
        for option in result.option_evaluations:
            data = option.model_dump()
            if option.option == result.answer:
                if option.support != "supported" or not option.defensible:
                    yield ReadingError("review_unanswerable", entity=result.unit_id, observed=data)
                elif option.ambiguous:
                    yield ReadingError("review_ambiguity", entity=result.unit_id, observed=data)
            elif option.defensible or option.ambiguous:
                yield ReadingError("review_distractor", entity=result.unit_id, observed=data)
            elif (check := option.distractor_check) is not None:
                if not check.ruled_out:
                    yield ReadingError("review_distractor", entity=result.unit_id, observed={
                        **data, "evidence_identifiers": check.evidence_sentence_ids,
                    })
                elif (
                    warnings is not None and "review_distractor_quality" not in warnings
                    and units[result.unit_id].family not in {
                        "TRUE_FALSE_NOT_GIVEN", "YES_NO_NOT_GIVEN",
                    }
                    and False in (
                        check.plausible, check.difficulty_appropriate,
                        check.grammatical, check.semantic,
                    )
                ):
                    warnings.append("review_distractor_quality")
        if result.synthesis is not None and not result.synthesis.requires_combination:
            yield ReadingError("review_synthesis", entity=result.unit_id, observed={
                "explanation": result.synthesis.explanation,
                "evidence_identifiers": [
                    row.paragraph for row in result.synthesis.contributions
                ],
            })
        if units[result.unit_id].family == "REFERENCE_IDENTIFICATION":
            key = keys[result.unit_id]
            if key.answer == result.answer and result.evidence is not None:
                # The author span was bound to a Phase 2 approved candidate on assembly.
                authored = next(span for span in key.evidence.anchors if span.id == key.answer)
                resolved = next(
                    span for span in result.evidence.anchors if span.id == result.answer
                )
                if span_location(authored) != span_location(resolved):
                    yield ReadingError("review_reference", entity=result.unit_id, observed={
                        "reason": "The independently cited antecedent is a different occurrence.",
                        "evidence_identifiers": [resolved.paragraph_id],
                    })


def review_prompt_issues(candidate, review):
    units = {unit.id: unit for unit in candidate.public.scoring_units}
    for result in review.units:
        unit = units[result.unit_id]
        if unit.family != "MULTIPLE_CHOICE" or result.answer is None:
            continue
        options = unit.response.options
        selected = next(option.text for option in options if option.id == result.answer)
        prompt = normal(unit.prompt)
        # A topic-only stem is underspecified when every option prescribes an action.
        if TOPIC_QUESTION.fullmatch(prompt) and all(
            PROPOSED_ACTION.match(normal(option.text)) for option in options
        ):
            yield ReadingError("review_ambiguity", entity=unit.id)
        # A bare counting question requires an answer that supplies a quantity.
        if COUNT_QUESTION.match(prompt) and prompt.endswith("?") and not (
            re.search(r"\d", selected) or re.search(
                rf"\b(?:{COUNT_SMALL}|hundred|thousand|million|billion|dozen|"
                r"none|both|half|several|a few|a couple|no|all|once|twice|thrice|double|triple)\b",
                normal(selected),
            )
        ):
            yield ReadingError("review_unanswerable", entity=unit.id)
        # Require enough of a verbatim answer to distinguish it from shared topic words.
        phrase = re.sub(r"[^\w]+", " ", normal(selected)).strip()
        if word_count(phrase) < 6:
            continue
        for other in units.values():
            if other.id == unit.id:
                continue
            # Quoted labels and alternative choices require contextual judgment.
            for statement in re.split(r"(?<=[.!])\s+", normal(other.prompt)):
                if statement.endswith((".", "!")) and _reveals_choice(statement, phrase):
                    yield ReadingError("review_leakage", entity=unit.id, observed={
                        "clue_unit": other.id, "reason": "Another stem states the answer.",
                    })
                    break


def _reveals_choice(statement, phrase):
    clue = re.sub(r"[^\w]+", " ", statement).strip()
    if clue == phrase:
        return True
    proposal = re.fullmatch(r"the (?:author|writer) (?:proposes|recommends) (.+)", clue)
    if proposal is None:
        return False
    action, _, rest = phrase.partition(" ")
    # Allow a simple change from imperative to gerund after an explicit attribution.
    verb, _, content = proposal[1].partition(" ")
    return content == rest and verb in {action, action + "ing", action.removesuffix("e") + "ing"}
