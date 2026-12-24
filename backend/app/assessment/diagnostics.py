"""Profile-scoped diagnostic sessions and immutable placement snapshots."""

from uuid import uuid4

from fastapi import HTTPException
from psycopg.types.json import Jsonb

from app.assessment.contracts import BANDS, LISTENING_RUBRIC, Band, Contract
from app.assessment.reading.configuration import snapshot_for_start
from app.assessment.reading.contracts import RUBRIC, ReadingResult, ReportView
from app.assessment.reading.reports import report_view
from app.assessment.repository import evidence
from app.assessment.writing import repository as writing
from app.config import get_settings
from app.footprints import traced
from app.profiles.service import owned_profile

SKILLS = ("reading", "writing", "listening")
POLICY = "weakest-demonstrated-band-1"
NOTICE = (
    "This is a provisional CEFR-aligned learning placement. Speaking has not yet been assessed."
)
LIMITATIONS = [
    NOTICE,
    "Five sampled tasks per skill provide limited coverage. Difficulty and rubrics "
    "require calibration with representative learners. No course progression is recorded.",
]


class VerdictSummary(Contract):
    item_id: str
    task_band: Band
    verdict: str
    criterion: str | None


class SkillReport(ReportView):
    attempt_id: str
    level: Band | None
    status: str
    rubric_version: str
    diverse_evidence: bool
    evidence: list[VerdictSummary]
    reading: ReadingResult | None = None


class Placement(Contract):
    policy_version: str
    language: str
    speaking: str
    status: str
    overall: Band | None
    skills: dict[str, SkillReport]
    strengths: list[str]
    weaknesses: list[str]
    priorities: list[str]
    limitations: list[str]
    fixture: bool


@traced
def placement(db, attempts, *, review_available=True) -> Placement:
    skills = {}
    fixture = False
    for attempt in attempts:
        if attempt.get("writing_v2"):
            stored = db.execute(
                "SELECT public FROM writing_v2_reports WHERE attempt_id=%s", (attempt["id"],),
            ).fetchone() if review_available else None
            result = stored["public"] if stored else None
            status = (
                ("technical_failure" if result["reason"] == "technical_failure" else
                 "conflicting_evidence" if result["reason"] in
                 ("unresolved_disagreement", "cross_task_conflict") else result["status"])
                if result else "technical_failure" if attempt.get("error_code") else "incomplete"
            )
            skills["writing"] = SkillReport(
                attempt_id=str(attempt["id"]), level=result["level"] if result else None,
                status=status, rubric_version=attempt["rubric_version"],
                diverse_evidence=status == "supported", evidence=[],
            )
            fixture |= bool(result and result["fixture"])
            continue
        if attempt["rubric_version"] == RUBRIC:
            reading = (
                ReadingResult.model_validate(attempt["reading_result"])
                if review_available and attempt.get("reading_result") else None
            )
            skills["reading"] = SkillReport(
                attempt_id=str(attempt["id"]),
                level=reading.level if reading else None,
                status=reading.status if reading else "incomplete",
                rubric_version=RUBRIC,
                diverse_evidence=bool(reading and reading.level),
                evidence=[],
                reading=reading,
                **(report_view(db, attempt["id"]) if reading else {}),
            )
            fixture |= bool(reading and reading.fixture)
            continue
        history = evidence(db, attempt["id"]) if review_available else []
        passes = [BANDS.index(item["band"]) for item in history if item["verdict"] == "meets"]
        fails = [BANDS.index(item["band"]) for item in history if item["verdict"] == "below"]
        conflict = bool(passes and fails and max(passes) >= min(fails))
        level = attempt["result_level"] if review_available else None
        status = (
            "technical_failure"
            if attempt["state"].endswith("_failed")
            else "incomplete"
            if attempt["state"] != "complete" or not review_available
            else "conflicting_evidence"
            if conflict
            else "below_a1"
            if 0 in fails
            else "insufficient_evidence"
            if level is None
            else "supported"
        )
        skills[attempt["skill"]] = SkillReport(
            attempt_id=str(attempt["id"]),
            level=level,
            status=status,
            rubric_version=attempt["rubric_version"],
            diverse_evidence=len(
                {
                    finding["criterion"]
                    for item in history
                    for finding in (item["feedback"].get("findings") or [item["feedback"]])
                    if "criterion" in finding
                }
            )
            > 1,
            evidence=[
                VerdictSummary(
                    item_id=str(row["id"]),
                    task_band=row["band"],
                    verdict=row["verdict"],
                    criterion=row["feedback"].get("criterion"),
                )
                for row in history
            ],
        )
        fixture |= bool(
            db.execute(
                """SELECT 1 FROM assessment_operations WHERE attempt_id=%s AND provider='fixture'
            AND status='ok' LIMIT 1""",
                (attempt["id"],),
            ).fetchone()
        )

    def priority(skill):
        entry = skills[skill]
        return BANDS.index(entry.level) if entry.status == "supported" else -1

    order = sorted(SKILLS, key=priority)
    covered = all(skills[skill].status == "supported" for skill in SKILLS)
    lowest = priority(order[0])
    highest = priority(order[-1])
    writing_v2 = any(a.get("writing_v2") for a in attempts)
    weaknesses = [s for s in order if priority(s) == lowest and (lowest < 0 or lowest < highest)]
    if writing_v2:
        # Operational or evidence gaps do not establish an area of weakness.
        weaknesses = [s for s in weaknesses
                      if skills[s].status in ("supported", "below_a1")]
    reading = skills["reading"].reading
    return Placement(
        language=attempts[0]["language"],
        speaking="unassessed",
        policy_version=POLICY,
        overall=BANDS[lowest] if covered else None,
        status=("provisional" if covered else "withheld"),
        skills=skills,
        priorities=order if review_available else [],
        strengths=[s for s in order if priority(s) == highest and highest >= 0],
        weaknesses=weaknesses,
        limitations=(
            [NOTICE, "Writing uses adaptive samples. Reading, writing and listening estimates "
             "require calibration with representative learners."] if writing_v2 else
            [NOTICE, "Reading uses two passages with questions across A1 to C2. "
             "Writing and listening use five tasks each. The samples and cutoffs require "
             "calibration with representative learners."] if reading and reading.weighted else
            [NOTICE, "Reading uses passage-based modules with follow-up checks when needed. "
             "Writing and listening use five tasks each. The samples and cutoffs require "
             "calibration with representative learners."]
            if skills["reading"].rubric_version == RUBRIC else LIMITATIONS
        ),
        fixture=fixture,
    )


def children(db, diagnostic):
    return db.execute(
        """SELECT * FROM (
             SELECT id,skill,state,language,rubric_version,result_level,created_at,
                    reading_result,false AS writing_v2,NULL::text AS error_code
             FROM assessment_attempts WHERE diagnostic_id=%s
             UNION ALL
             SELECT w.id,'writing',CASE w.state
                 WHEN 'awaiting_task' THEN CASE WHEN w.error_code IS NULL
                     OR w.error_code='writing_task_requested'
                     THEN 'generating' ELSE 'generation_failed' END
                 WHEN 'draft' THEN 'awaiting_answer' WHEN 'queued' THEN 'evaluating'
                 ELSE w.state END,
                 w.language,w.config->'versions'->>'analytic_rubric',r.public->>'level',
                 w.created_at,NULL,true,w.error_code
             FROM writing_v2_attempts w LEFT JOIN writing_v2_reports r ON r.attempt_id=w.id
             WHERE w.diagnostic_id=%s
           ) steps ORDER BY array_position(ARRAY['reading','writing','listening'],skill)""",
        (diagnostic, diagnostic),
    ).fetchall()


@traced
def finalize(db, diagnostic):
    if diagnostic is None:
        return
    session = db.execute(
        "SELECT completed_at,abandoned_at FROM diagnostics WHERE id=%s FOR UPDATE", (diagnostic,)
    ).fetchone()
    if session["completed_at"] or session["abandoned_at"]:
        return
    attempts = children(db, diagnostic)
    if len(attempts) != 3 or any(item["state"] != "complete" for item in attempts):
        return
    report = placement(db, attempts)
    db.execute(
        """INSERT INTO diagnostic_reports(diagnostic_id,policy_version,report,justification)
           VALUES (%s,%s,%s,'Original three-skill outcome')""",
        (diagnostic, POLICY, Jsonb(report.model_dump())),
    )
    db.execute("UPDATE diagnostics SET completed_at=now() WHERE id=%s", (diagnostic,))


def attempt_rubric(skill):
    if skill == "reading" and (
        get_settings().reading_diagnostic_v2_enabled or get_settings().reading_diagnostic_v3_enabled
    ):
        return RUBRIC
    return LISTENING_RUBRIC if skill == "listening" else "cefr-1"


@traced
def start(db, owner, profile, request_id):
    with db.transaction():
        db.execute(
            "SELECT id FROM language_profiles WHERE id=%s AND owner_id=%s FOR UPDATE",
            (profile, owner),
        )
        p = owned_profile(db, owner, profile)
        old = db.execute(
            "SELECT id FROM diagnostics WHERE profile_id=%s AND request_id=%s",
            (profile, request_id),
        ).fetchone()
        if old:
            return old["id"]
        if db.execute(
            """SELECT 1 FROM diagnostics WHERE profile_id=%s
               AND completed_at IS NULL AND abandoned_at IS NULL""",
            (profile,),
        ).fetchone():
            raise HTTPException(409, "Resume the open diagnostic")
        diagnostic = uuid4()
        db.execute(
            "INSERT INTO diagnostics(id,profile_id,request_id) VALUES (%s,%s,%s)",
            (diagnostic, profile, request_id),
        )
        for skill in SKILLS:
            if skill == "writing" and writing.enabled():
                writing.create(db, profile, uuid4(), p.learning_language, p.support_language,
                               diagnostic)
                continue
            rubric = attempt_rubric(skill)
            db.execute(
                """INSERT INTO assessment_attempts
                   (id,profile_id,request_id,skill,language,support_language,rubric_version,state,
                    diagnostic_id,reading_config)
                   VALUES (%s,%s,%s,%s,%s,%s,%s,'generating',%s,%s)""",
                (
                    uuid4(),
                    profile,
                    uuid4(),
                    skill,
                    p.learning_language,
                    p.support_language,
                    rubric,
                    diagnostic,
                    snapshot_for_start(rubric, p.learning_language),
                ),
            )
        return diagnostic


@traced
def list_sessions(db, owner, profile):
    owned_profile(db, owner, profile)
    return db.execute(
        """SELECT d.id,d.created_at,d.completed_at,d.abandoned_at,r.report->>'overall' AS overall,
                  r.report->>'status' AS result_status
           FROM diagnostics d LEFT JOIN LATERAL (
                SELECT report FROM diagnostic_reports WHERE diagnostic_id=d.id
                ORDER BY revision DESC LIMIT 1
           ) r ON true WHERE d.profile_id=%s ORDER BY d.created_at DESC,d.id""",
        (profile,),
    ).fetchall()


@traced
def detail(db, owner, diagnostic):
    with db.transaction():
        session = db.execute(
            """SELECT d.id,d.created_at,d.completed_at,d.abandoned_at FROM diagnostics d JOIN
               language_profiles p ON p.id=d.profile_id WHERE d.id=%s
               AND p.owner_id=%s AND p.archived_at IS NULL FOR SHARE OF d""",
            (diagnostic, owner),
        ).fetchone()
        if not session:
            raise HTTPException(404, "Diagnostic not found")
        attempts = children(db, diagnostic)
        reports = db.execute(
            """SELECT revision,policy_version,report,justification,created_at
               FROM diagnostic_reports WHERE diagnostic_id=%s ORDER BY revision DESC""",
            (diagnostic,),
        ).fetchall()
        review_available = bool(session["completed_at"] or session["abandoned_at"])
        for attempt in attempts:
            if not review_available or (attempt["rubric_version"] == RUBRIC
                                        and not session["completed_at"]):
                attempt["result_level"] = None
                if attempt["rubric_version"] == RUBRIC:
                    attempt["reading_result"] = None
        current = (
            dict(reports[0]["report"])
            if reports
            else placement(db, attempts, review_available=review_available).model_dump()
        )
        if reports and session["completed_at"] and "reading" in current["skills"]:
            # Refresh asynchronous feedback without rewriting a frozen revision.
            reading = current["skills"]["reading"]
            current["skills"] = {**current["skills"], "reading": {
                **reading, **report_view(db, reading["attempt_id"])
            }}
        return {**session, "attempts": attempts, "result": current, "revisions": reports}


@traced
def abandon(db, owner, diagnostic):
    with db.transaction():
        updated = db.execute(
            """UPDATE diagnostics d SET abandoned_at=COALESCE(d.abandoned_at,now())
               FROM language_profiles p WHERE d.id=%s AND d.profile_id=p.id
               AND p.owner_id=%s AND p.archived_at IS NULL AND d.completed_at IS NULL
               RETURNING d.id""",
            (diagnostic, owner),
        ).fetchone()
        if not updated:
            raise HTTPException(404, "Open diagnostic not found")
        db.execute(
            """UPDATE assessment_operations op
               SET status='failed',finished_at=now(),error_code='archived'
               FROM assessment_attempts a WHERE op.attempt_id=a.id
               AND a.diagnostic_id=%s AND op.status='running'""",
            (diagnostic,),
        )
    return detail(db, owner, diagnostic)
