#!/usr/bin/env python3
"""Generate one reading module with the latest reading skill.

Connects to the Compose PostgreSQL database, creates a disposable schema,
runs ``bank.generate()`` for a selected blueprint using reading skill 2.3.0 and
writes the accepted passages and questions as readable Markdown. No frontend,
API sign-in or learner profile is required; the configured model provider is
called directly.
"""

import argparse
import os
import sys
import tempfile
import time
import uuid
from string import ascii_lowercase
from dataclasses import dataclass
from pathlib import Path

import psycopg
from psycopg import sql
from psycopg.conninfo import make_conninfo
from psycopg.rows import dict_row

DEFAULT_DB_URL = "postgresql://language:language_dev_only@127.0.0.1:6432/language"
BLUEPRINT = "C2"
LATEST_SKILL = "2.3.0"
WAIT_FOR = 60
BACKEND = Path(__file__).resolve().parents[1] / "backend"
DEFAULT_OUTPUT = BACKEND / "logs" / "diagnostics" / "c2-reading-output.md"
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))
# Keep host-run artifacts with the backend logs documented in the guide.
os.environ.setdefault("DIAGNOSTIC_LLM_LOG_DIR", str(BACKEND / "logs" / "diagnostics"))


@dataclass(frozen=True)
class GeneratedModule:
    trace_id: str
    module_id: str | None
    reasons: tuple[str, ...]
    public_module: dict | None
    skill_version: str | None


def wait_for_db(db_url, timeout=WAIT_FOR):
    deadline = time.monotonic() + timeout
    last = None
    while time.monotonic() < deadline:
        try:
            with psycopg.connect(db_url, autocommit=True, connect_timeout=3) as db:
                db.execute("SELECT 1")
            return
        except Exception as exc:
            last = exc
        time.sleep(1)
    raise SystemExit(f"Database at {db_url} did not become ready: {last}")


def enforce_latest_skill():
    """Force the latest reading skill regardless of ambient settings."""
    os.environ["READING_TIMED_SKILL"] = LATEST_SKILL
    os.environ["READING_DIAGNOSTIC_V3_ENABLED"] = "true"


def run_generation(db_url, language, blueprint=BLUEPRINT):
    """Run bank.generate() in an isolated disposable schema."""
    from app.assessment.reading import bank
    from app.assessment.reading.text import ReadingError
    from app.config import get_settings
    from app.migrate import migrate

    get_settings.cache_clear()
    settings = get_settings()
    if settings.reading_timed_skill != LATEST_SKILL or not settings.reading_diagnostic_v3_enabled:
        raise SystemExit(
            f"Expected reading skill {LATEST_SKILL} with diagnostics v3 enabled, "
            f"got {settings.reading_timed_skill!r} (v3={settings.reading_diagnostic_v3_enabled})"
        )

    schema = "reading_diag_" + uuid.uuid4().hex
    with psycopg.connect(db_url, autocommit=True) as admin:
        admin.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(schema)))
        try:
            url = make_conninfo(db_url, options="-c search_path=" + schema)
            migrate(url)
            with psycopg.connect(url, autocommit=True, row_factory=dict_row) as db:
                result = bank.generate(db, language, blueprint, bank.ConfiguredContent())
                row = None
                if result.module_id:
                    row = db.execute(
                        """SELECT public_module, skill_version, blueprint_id
                           FROM reading_modules WHERE id=%s""",
                        (result.module_id,),
                    ).fetchone()
            return GeneratedModule(
                trace_id=result.trace_id,
                module_id=result.module_id,
                reasons=tuple(result.reasons),
                public_module=row["public_module"] if row else None,
                skill_version=row["skill_version"] if row else None,
            )
        except ReadingError as exc:
            raise SystemExit(f"Reading skill could not be loaded: {exc}") from None
        finally:
            admin.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(sql.Identifier(schema)))


def _paragraph_letter(passage, paragraph_id):
    for index, paragraph in enumerate(passage.get("paragraphs", [])):
        if paragraph.get("id") == paragraph_id:
            return chr(65 + index)
    return None


def _option_label(index):
    return ascii_lowercase[index] if index < len(ascii_lowercase) else str(index + 1)


def _option_lines(options, indent=""):
    lines = []
    for index, option in enumerate(options):
        text = str(option.get("text") or "").strip()
        if not text:
            continue
        label = text if len(text) == 1 and text.isalpha() else _option_label(index)
        lines.append(f"{indent}- **{label}.** {text}")
    return lines


def _append_group(lines, group):
    instructions = str(group.get("instructions") or "").strip()
    if instructions:
        lines.append(f"**{instructions}**")
        lines.append("")
    headers = group.get("headers") or []
    if headers:
        lines.append("**Table headings:** " + " | ".join(headers))
        lines.append("")
    options = group.get("options") or []
    if options:
        reuse = " *(options may be reused)*" if group.get("reuse_headings") else " *(use each option once)*"
        lines.append(f"**Options**{reuse}:")
        lines.extend(_option_lines(options))
        lines.append("")


def render_markdown(
    public,
    *,
    trace_id,
    module_id,
    skill_version,
):
    """Render the public reading module (passages and questions, no answers)."""
    passages = public.get("passages") or []
    units = public.get("scoring_units") or []
    groups = {group["id"]: group for group in public.get("groups") or []}
    band = public.get("target_band") or BLUEPRINT

    lines = [
        f"# {band} Reading Module",
        "",
        f"- **Language:** {public.get('language')}",
        f"- **Target band:** {band}",
        f"- **Blueprint:** {public.get('blueprint_id')} ({public.get('blueprint_version')})",
        f"- **Reading skill:** {skill_version}",
        f"- **Passages:** {len(passages)}",
        f"- **Questions:** {len(units)}",
        f"- **Module ID:** {module_id}",
        f"- **Trace ID:** {trace_id}",
        "",
    ]

    for passage in passages:
        ordinal = passage.get("ordinal", 1)
        title = passage.get("title") or f"Passage {ordinal}"
        details = []
        if passage.get("topic"):
            details.append(str(passage["topic"]))
        if passage.get("genre"):
            details.append(str(passage["genre"]).replace("_", " "))
        if passage.get("word_count"):
            details.append(f"{passage['word_count']} words")
        lines.append(f"## Passage {ordinal}: {title} · {passage['target_band']}")
        lines.append("")
        if details:
            lines.append("*" + " · ".join(details) + "*")
            lines.append("")
        for index, paragraph in enumerate(passage.get("paragraphs") or []):
            lines.append(f"**{chr(65 + index)}.** {paragraph['text']}")
            lines.append("")

    lines.append("## Questions")
    lines.append("")
    number = 1
    for passage in passages:
        ordinal = passage.get("ordinal", 1)
        title = passage.get("title") or f"Passage {ordinal}"
        passage_units = [unit for unit in units if unit.get("passage_id") == passage.get("id")]
        if not passage_units:
            continue
        lines.append(f"### Questions for Passage {ordinal}: {title}")
        lines.append("")
        shown_groups = set()
        for unit in passage_units:
            response = unit.get("response") or {}
            group_id = unit.get("task_id") or response.get("group_id")
            group = groups.get(group_id) if group_id else None
            if group and group_id not in shown_groups:
                shown_groups.add(group_id)
                _append_group(lines, group)

            prompt = str(unit.get("prompt") or "").strip()
            if unit.get("family") == "TABLE_COMPLETION" and "|" in prompt:
                prompt = " | ".join(cell.strip() for cell in prompt.split("|"))
            lines.append(f"{number}. **{unit['difficulty']}** · {prompt}")

            paragraph_id = response.get("paragraph_id")
            letter = _paragraph_letter(passage, paragraph_id) if paragraph_id else None
            if letter:
                lines.append(f"    _Paragraph: {letter}_")

            expression = response.get("expression")
            if isinstance(expression, dict) and expression.get("text"):
                lines.append(f"    _Reference expression: “{expression['text']}”_")

            max_words = response.get("max_words")
            if max_words:
                lines.append(f"    _From the passage · up to {max_words} words_")

            options = response.get("options") or []
            if unit.get("family") in ("TRUE_FALSE_NOT_GIVEN", "YES_NO_NOT_GIVEN"):
                for option in options:
                    text = str(option.get("text") or "").strip()
                    if text:
                        lines.append(f"    - {text}")
            else:
                lines.extend(_option_lines(options, "    "))
            lines.append("")
            number += 1

    if not units:
        lines.append("No questions were returned.")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def write_private(path, content):
    """Write atomically with a private file mode and newly created private parent."""
    if not path.parent.exists():
        path.parent.mkdir(mode=0o700, parents=True)
        try:
            os.chmod(path.parent, 0o700)
        except OSError:
            pass
    fd, temporary = tempfile.mkstemp(prefix=".tmp-", dir=path.parent)
    try:
        os.fchmod(fd, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(content)
        os.replace(temporary, path)
    except Exception:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--database-url",
        default=os.environ.get("PROFILE_TEST_DATABASE_URL") or DEFAULT_DB_URL,
        help="PostgreSQL database for the disposable generation schema",
    )
    parser.add_argument("--band", choices=("B2","C1","C2","A2"), default=BLUEPRINT)
    parser.add_argument("--scoped-fixture", action="store_true",
                        help="Measure an offline one-question repair instead of exporting content")
    parser.add_argument("--language", choices=("en",), default="en")
    parser.add_argument(
        "--attempts",
        type=int,
        default=1,
        metavar="N",
        help="Independent pilot runs before giving up (default 1)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Markdown output file (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args()
    if args.attempts < 1:
        parser.error("--attempts must be at least 1")

    enforce_latest_skill()
    wait_for_db(args.database_url)
    if args.scoped_fixture:
        from app.assessment.reading.pilot import pilot
        from app.config import get_settings

        os.environ["PROFILE_TEST_DATABASE_URL"] = args.database_url
        get_settings.cache_clear()
        return pilot([args.band], scoped_fixture=True)
    generated = None
    for attempt in range(1, args.attempts + 1):
        print(f"generation attempt {attempt}/{args.attempts}", flush=True)
        generated = run_generation(args.database_url, args.language, args.band)
        print(f"trace_id: {generated.trace_id}", flush=True)
        print(f"module_id: {generated.module_id}", flush=True)
        print(f"accepted: {bool(generated.module_id)}", flush=True)
        if generated.module_id and generated.public_module is not None:
            break
        print(f"reasons: {', '.join(generated.reasons) or 'unknown'}", file=sys.stderr, flush=True)
        if attempt < args.attempts:
            print("Rejected; retrying with a fresh allocation.", flush=True)
    if generated is None or not generated.module_id or generated.public_module is None:
        print(f"No accepted {args.band} module after {args.attempts} attempt(s).", file=sys.stderr)
        return 1
    if generated.skill_version != LATEST_SKILL:
        raise SystemExit(
            f"Expected accepted module with reading skill {LATEST_SKILL}, "
            f"got {generated.skill_version!r}"
        )
    if generated.public_module.get("blueprint_id") != args.band:
        raise SystemExit(
            f"Expected accepted {args.band} blueprint, got {generated.public_module.get('blueprint_id')!r}"
        )

    markdown = render_markdown(
        generated.public_module,
        trace_id=generated.trace_id,
        module_id=generated.module_id,
        skill_version=generated.skill_version,
    )
    output = args.output.expanduser().resolve()
    if args.output == DEFAULT_OUTPUT and args.band != BLUEPRINT:
        output = output.with_name(f"{args.band.lower()}-reading-output.md")
    write_private(output, markdown)
    print(f"skill_version: {generated.skill_version}")
    print(f"output: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
