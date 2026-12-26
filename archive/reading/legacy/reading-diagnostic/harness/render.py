"""Render only the learner-visible reading module as Markdown."""

from __future__ import annotations

from string import ascii_uppercase
from typing import Any


def _label(index: int) -> str:
    return ascii_uppercase[index] if index < len(ascii_uppercase) else str(index + 1)


def _options(options: list[dict[str, Any]], indent: str = "") -> list[str]:
    lines = []
    for index, option in enumerate(options):
        lines.append(
            f"{indent}- **{_label(index)}.** {str(option.get('text') or '').strip()}"
        )
    return lines


def render_module(module: dict[str, Any], *, stage: int) -> str:
    """No private fields are accepted here; callers pass reading.module only."""
    lines = [f"# Reading diagnostic — Stage {stage}", ""]
    if module.get("target_band"):
        lines += [f"Target level: **{module['target_band']}**", ""]
    passages = module.get("passages") or []
    groups = module.get("groups") or []
    units = module.get("scoring_units") or []
    by_passage: dict[str, list[dict[str, Any]]] = {}
    for unit in units:
        by_passage.setdefault(str(unit.get("passage_id")), []).append(unit)

    rendered_passages: set[str] = set()
    for passage_index, passage in enumerate(passages):
        passage_id = str(passage.get("id"))
        rendered_passages.add(passage_id)
        title = str(passage.get("title") or f"Passage {passage_index + 1}")
        lines += [f"## Passage {passage_index + 1}: {title}", ""]
        meta = []
        if passage.get("target_band"):
            meta.append(str(passage["target_band"]))
        if passage.get("word_count"):
            meta.append(f"{passage['word_count']} words")
        if passage.get("topic"):
            meta.append(str(passage["topic"]))
        if meta:
            lines += [" · ".join(meta), ""]
        for paragraph_index, paragraph in enumerate(passage.get("paragraphs") or []):
            lines += [
                f"### {_label(paragraph_index)}",
                "",
                str(paragraph.get("text") or ""),
                "",
            ]

        passage_groups = [
            group for group in groups if str(group.get("passage_id")) == passage_id
        ]
        if passage_groups:
            lines += ["### Answer options", ""]
            for group in passage_groups:
                if group.get("instructions"):
                    lines += [f"**{str(group['instructions']).strip()}**", ""]
                if group.get("headers"):
                    lines += [
                        "| "
                        + " | ".join(str(item) for item in group["headers"])
                        + " |",
                        "",
                    ]
                if group.get("options"):
                    lines += _options(group.get("options") or [])
                    lines += [""]

        passage_units = by_passage.get(passage_id, [])
        if passage_units:
            lines += ["### Questions", ""]
            for unit_index, unit in enumerate(passage_units):
                lines += [
                    f"#### Question {unit_index + 1}",
                    "",
                    str(unit.get("prompt") or "").strip(),
                    "",
                ]
                response = unit.get("response") or {}
                options = response.get("options")
                if options:
                    lines += _options(options)
                    lines += [""]
                elif response.get("max_words"):
                    lines += [
                        f"*Write no more than {response['max_words']} words.*",
                        "",
                    ]

    # Valid modules reference known passages. Retain anything unexpected rather than drop it.
    for unit in units:
        if str(unit.get("passage_id")) not in rendered_passages:
            lines += [
                "## Additional question",
                "",
                str(unit.get("prompt") or "").strip(),
                "",
            ]
    return "\n".join(lines).rstrip() + "\n"


def combine_passages(sections: list[tuple[int, str]]) -> str:
    if not sections:
        return "# Reading diagnostic passages\n\nNo stage content was assigned.\n"
    parts = []
    for stage, markdown in sections:
        parts.append(markdown.rstrip())
    header = "# Reading diagnostic — all generated passages\n\n"
    return header + "\n\n---\n\n".join(parts) + "\n"
