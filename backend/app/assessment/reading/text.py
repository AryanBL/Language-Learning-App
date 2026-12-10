import re
from unicodedata import normalize

from app.assessment.reading.contracts import (
    Answered,
    HeadingGroup,
    MatchingHeading,
    Normalization,
    PrivateAnswer,
    ScoringUnit,
)

SCORING_VERSION = "reading-objective-1"


class ReadingError(ValueError):
    """Stable diagnostic reason without content or answer keys."""


def require(condition, code: str):
    if not condition:
        raise ReadingError(code)


def normal(text: str, *, ignore_case: bool = True, punctuation: str = "") -> str:
    text = " ".join(normalize("NFC", text).replace("’", "'").split())
    if punctuation:
        text = text.strip(punctuation).strip()
    return normalize("NFC", text.casefold() if ignore_case else text)


def word_count(text: str) -> int:
    return sum(any(character.isalnum() for character in token) for token in text.split())


def normalization(text: str, rules: Normalization) -> str:
    return normal(text, ignore_case=rules.ignore_case, punctuation=rules.surrounding_punctuation)


def contains_extract(haystack: str, needle: str, *, french: bool = False) -> bool:
    # Hyphens and elisions belong to the word, even when matched without case.
    # French keys can explicitly accept a noun phrase with or without the elided article.
    article = "(?:[lL]')?" if french else ""
    return bool(re.search(rf"(?<![\w'‐‑-]){article}{re.escape(needle)}(?![\w'‐‑-])", haystack))


def options_for(unit: ScoringUnit, groups: dict[str, HeadingGroup]):
    if isinstance(unit, MatchingHeading):
        return groups[unit.response.group_id].options
    return getattr(unit.response, "options", [])


def matches(key: PrivateAnswer, answer: str) -> bool:
    if isinstance(key.answer, list) and key.normalization is not None:
        return normalization(answer, key.normalization) in key.answer
    return answer == key.answer


def response_valid(unit: ScoringUnit, response: Answered, groups: dict[str, HeadingGroup]):
    if hasattr(unit.response, "max_words"):
        return 0 < word_count(response.answer) <= unit.response.max_words
    return response.answer in {option.id for option in options_for(unit, groups)}
