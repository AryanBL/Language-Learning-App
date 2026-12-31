import re
from contextlib import contextmanager
from typing import Literal
from unicodedata import normalize

from app.assessment.reading.contracts import (
    Answered,
    HeadingGroup,
    MatchingHeading,
    Normalization,
    PrivateAnswer,
    ScoringUnit,
)

COMPLETION_BLANK = re.compile(r"_{2,}|\[blank\]", re.IGNORECASE)
JudgmentRelation = Literal["supported", "contradicted", "unstated"]


class ReadingError(ValueError):
    """Stable diagnostic reason without content or answer keys."""

    def __init__(self, code: str, *, entity: str | None = None, observed: dict | None = None):
        super().__init__(code)
        self.entity = entity
        self.observed = observed


@contextmanager
def validation_entity(identifier: str):
    try:
        yield
    except ReadingError as exc:
        if exc.entity is None:
            exc.entity = identifier
        raise


def require(condition, code: str):
    if not condition:
        raise ReadingError(code)


def normal(text: str, *, ignore_case: bool = True, punctuation: str = "") -> str:
    text = " ".join(normalize("NFC", text).replace("’", "'").split())
    if punctuation:
        text = text.strip(punctuation).strip()
    return normalize("NFC", text.casefold() if ignore_case else text)


def judgment_label(answer: str) -> str:
    label = answer.strip().upper()
    return "NOT_GIVEN" if re.fullmatch(r"NOT(?:\s+|\s*_\s*)GIVEN", label) else label


def judgment_key(family: str, relation: JudgmentRelation) -> str:
    if relation == "unstated":
        return "NOT_GIVEN"
    supported, contradicted = (
        ("TRUE", "FALSE") if family == "TRUE_FALSE_NOT_GIVEN" else ("YES", "NO")
    )
    return supported if relation == "supported" else contradicted


def judgment_wording(proposition: str) -> str:
    quotes = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"'})
    return normal(proposition.translate(quotes), ignore_case=False).removesuffix(".").rstrip()


def word_count(text: str) -> int:
    return sum(any(character.isalnum() for character in token) for token in text.split())


_EQUIVALENT_PUNCTUATION = str.maketrans({
    "‘": "'", "’": "'", "ʼ": "'", "“": '"', "”": '"',
    "＇": "'", "＂": '"', "«": '"', "»": '"',
    "‐": "-", "‑": "-", "–": "-", "—": "-", "…": "...",
})


def normalization(text: str, rules: Normalization) -> str:
    return normal(
        text.translate(_EQUIVALENT_PUNCTUATION), ignore_case=rules.ignore_case,
        punctuation=rules.surrounding_punctuation,
    )


EXTRACTIVE_NORMALIZATION = Normalization(ignore_case=True, surrounding_punctuation="")


def contains_extract(haystack: str, needle: str) -> bool:
    # Hyphens and apostrophes belong to words. Paired quotation marks can wrap a span.
    if not needle:
        return False
    if re.search(rf"(?<![\w'‐‑-])'{re.escape(needle)}'(?![\w'‐‑-])", haystack):
        return True
    return bool(re.search(rf"(?<![\w'‐‑-]){re.escape(needle)}(?![\w'‐‑-])", haystack))


def resolve_extract(sources, value):
    """Return original passage wording for a normalized, contiguous whole-word match."""
    needle = normalization(value, EXTRACTIVE_NORMALIZATION)
    if not needle:
        return None
    for source in sources:
        # Keep a mapping through normalization so the result comes from the original prose.
        parts = []
        locations = []
        for match in re.finditer(r"\s+|[^\s][\u0300-\u036f]*", source):
            token = " " if match[0].isspace() else normalization(match[0], EXTRACTIVE_NORMALIZATION)
            parts.append(token)
            locations.extend([match.span()] * len(token))
        haystack = "".join(parts)
        match = re.search(
            rf"(?<![\w'-]){re.escape(needle)}(?![\w'-])|"
            rf"(?<![\w'-])'({re.escape(needle)})'(?![\w'-])", haystack,
        )
        if match:
            start, end = match.span(1) if match[1] is not None else match.span()
            if ((not start or locations[start - 1] != locations[start])
                    and (end == len(locations) or locations[end - 1] != locations[end])):
                return source[locations[start][0]:locations[end - 1][1]]
    return None


def options_for(unit: ScoringUnit, groups: dict[str, HeadingGroup]):
    if isinstance(unit, MatchingHeading):
        return groups[unit.response.group_id].options
    return getattr(unit.response, "options", [])


def typed_forms(answer: str, rules: Normalization) -> set[str]:
    value = normalization(answer, rules)
    forms = {value}
    if len(value) >= 3 and value[0] == value[-1] and value[0] in {"'", '"'}:
        # Learners may quote a source extract. Keep punctuation inside the quoted text.
        forms.add(value[1:-1].strip())
    return forms


def matches(key: PrivateAnswer, answer: str) -> bool:
    if isinstance(key.answer, list) and key.normalization is not None:
        return bool(typed_forms(answer, key.normalization) & {
            normalization(value, key.normalization) for value in key.answer
        })
    return answer == key.answer


def response_valid(unit: ScoringUnit, response: Answered, groups: dict[str, HeadingGroup]):
    if hasattr(unit.response, "max_words"):
        return 0 < word_count(response.answer) <= unit.response.max_words
    return response.answer in {option.id for option in options_for(unit, groups)}
