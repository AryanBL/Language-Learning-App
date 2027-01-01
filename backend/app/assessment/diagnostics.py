"""Profile-scoped diagnostic sessions and immutable placement snapshots."""

from uuid import uuid4

from fastapi import HTTPException
from psycopg.types.json import Jsonb

from app.assessment.contracts import BANDS, LISTENING_RUBRIC, Band, Contract
from app.assessment.reading.configuration import snapshot_for_start
from app.assessment.reading.contracts import RUBRIC, ReadingResult, ReportView
from app.assessment.reading.reports import report_view
from app.assessment.repository import evidence
from app.assessment.writing_v3 import store as writing
from app.footprints import traced
from app.profiles.service import owned_profile

SKILLS = ("reading", "writing", "listening")
POLICY = "weakest-demonstrated-band-1"
NOTICE = (
    "This is a provisional CEFR-aligned learning placement. Speaking has not yet been assessed."
)
LIMITATIONS = [
    NOTICE,
    "Writing uses three tasks. The samples and cutoffs require calibration "
    "with representative learners.",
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


def _reading_evidence(db, attempt_id):
    rows = db.execute(
        """SELECT item.id AS item_id,unit->>'difficulty' AS task_band,
                  unit->>'competency' AS criterion,
                  CASE phase.scores->>item.id WHEN 'answered_correctly' THEN 'meets'
                       ELSE 'below' END AS verdict
           FROM reading_phases phase
           CROSS JOIN LATERAL (VALUES (1,phase.first_module),(2,phase.second_module))
             AS assigned(position,module_id)
           JOIN reading_modules m ON m.id=assigned.module_id
           CROSS JOIN LATERAL jsonb_array_elements(m.public_module->'scoring_units')
             WITH ORDINALITY AS question(unit,ordinal)
           CROSS JOIN LATERAL (SELECT assigned.position || '_' || (unit->>'id') AS id) item
           WHERE phase.attempt_id=%s AND phase.scores->>item.id IN
             ('answered_correctly','answered_incorrectly')
           ORDER BY assigned.position,question.ordinal""",
        (attempt_id,),
    ).fetchall()
    return [VerdictSummary.model_validate(row) for row in rows]


@traced
def placement(db, attempts, *, review_available=True) -> Placement:
    skills = {}
    fixture = False
    for attempt in attempts:
        if attempt.get("writing_v3"):
            result = attempt.get("writing_result") if review_available else None
            status = (
                ("supported" if result["status"] == "CONFIRMED" else "insufficient_evidence")
                if result and attempt["state"] == "complete"
                else "technical_failure" if attempt["state"] == "failed" else "incomplete"
            )
            samples = db.execute(
                """SELECT session_id,outcome->>'level' AS level FROM writing_v3_jobs
                   WHERE attempt_id=%s AND slot BETWEEN 1 AND 3 AND outcome->>'level' IS NOT NULL
                   ORDER BY slot""", (attempt["id"],),
            ).fetchall() if result else []
            skills["writing"] = SkillReport(
                attempt_id=str(attempt["id"]), level=result["level"] if result else None,
                status=status, rubric_version=attempt["rubric_version"],
                diverse_evidence=status == "supported", evidence=[
                    VerdictSummary(
                        item_id=str(sample["session_id"]), task_band=sample["level"],
                        verdict="meets", criterion=None,
                    ) for sample in samples
                ],
            )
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
                diverse_evidence=bool(reading and reading.status == "supported"),
                evidence=_reading_evidence(db, attempt["id"]) if reading else [],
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

    if "reading" not in skills:
        skills["reading"] = SkillReport(
            attempt_id="", level=None, status="incomplete", rubric_version=RUBRIC,
            diverse_evidence=False, evidence=[],
        )

    def priority(skill):
        entry = skills[skill]
        return BANDS.index(entry.level) if entry.status == "supported" else -1

    order = sorted(SKILLS, key=priority)
    covered = all(skills[skill].status == "supported" for skill in SKILLS)
    lowest = priority(order[0])
    highest = priority(order[-1])
    weaknesses = [s for s in order if priority(s) == lowest and (lowest < 0 or lowest < highest)]
    weaknesses = [s for s in weaknesses
                  if s != "reading" or skills[s].status == "supported"]
    weaknesses = [s for s in weaknesses if skills[s].status in ("supported", "below_a1")]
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
        limitations=LIMITATIONS,
        fixture=fixture,
    )


def children(db, diagnostic):
    return db.execute(
        """SELECT * FROM (
             SELECT id,skill,state,language,rubric_version,result_level,created_at,
                    reading_result,false AS writing_v3,NULL::jsonb AS writing_result
             FROM assessment_attempts WHERE diagnostic_id=%s AND skill IN ('reading','listening')
             UNION ALL
             SELECT w.id,'writing',w.state,'en',w.policy->>'version',w.classification->>'level',
                    w.created_at,NULL,true,w.classification
             FROM writing_v3_attempts w WHERE w.diagnostic_id=%s
           ) steps ORDER BY array_position(ARRAY['reading','writing','listening'],skill)""",
        (diagnostic, diagnostic),
    ).fetchall()


@traced
def finalize(db, diagnostic):
    if diagnostic is None:
        return
    session = db.execute(
        "SELECT completed_at,abandoned_at FROM diagnostics WHERE id=%s AND writing_v3 FOR UPDATE",
        (diagnostic,),
    ).fetchone()
    if not session or session["completed_at"] or session["abandoned_at"]:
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
    if skill == "reading":
        return RUBRIC
    return LISTENING_RUBRIC


def _create_attempt(db, profile, diagnostic, skill, language, support_language):
    rubric = attempt_rubric(skill)
    db.execute(
        """INSERT INTO assessment_attempts
           (id,profile_id,request_id,skill,language,support_language,rubric_version,state,
            diagnostic_id,reading_config)
           VALUES (%s,%s,%s,%s,%s,%s,%s,'generating',%s,%s)
           ON CONFLICT (diagnostic_id,skill) DO NOTHING""",
        (uuid4(), profile, uuid4(), skill, language, support_language, rubric, diagnostic,
         snapshot_for_start(rubric, language)),
    )


@traced
def start(db, owner, profile, request_id):
    with db.transaction():
        db.execute(
            "SELECT id FROM language_profiles WHERE id=%s AND owner_id=%s FOR UPDATE",
            (profile, owner),
        )
        p = owned_profile(db, owner, profile)
        old = db.execute(
            "SELECT id FROM diagnostics WHERE profile_id=%s AND request_id=%s AND writing_v3",
            (profile, request_id),
        ).fetchone()
        if old:
            return old["id"]
        if db.execute(
            """SELECT 1 FROM diagnostics WHERE profile_id=%s AND writing_v3
               AND completed_at IS NULL AND abandoned_at IS NULL""",
            (profile,),
        ).fetchone():
            raise HTTPException(409, "Resume the open diagnostic")
        diagnostic = uuid4()
        db.execute(
            "INSERT INTO diagnostics(id,profile_id,request_id,writing_v3) VALUES (%s,%s,%s,true)",
            (diagnostic, profile, request_id),
        )
        writing.create(db, profile, uuid4(), diagnostic)
        for skill in ("reading", "listening"):
            _create_attempt(db, profile, diagnostic, skill, p.learning_language, p.support_language)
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
           ) r ON true WHERE d.profile_id=%s AND d.writing_v3 ORDER BY d.created_at DESC,d.id""",
        (profile,),
    ).fetchall()


@traced
def detail(db, owner, diagnostic):
    with db.transaction():
        session = db.execute(
            """SELECT d.id,d.created_at,d.completed_at,d.abandoned_at,d.profile_id,
               p.learning_language,p.support_language FROM diagnostics d JOIN
               language_profiles p ON p.id=d.profile_id WHERE d.id=%s
               AND d.writing_v3 AND p.owner_id=%s AND p.archived_at IS NULL FOR SHARE OF d""",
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
        if (
            reports and session["completed_at"]
            and current["skills"].get("reading", {}).get("attempt_id")
        ):
            # Refresh asynchronous feedback without rewriting a frozen revision.
            reading = current["skills"]["reading"]
            current["skills"] = {**current["skills"], "reading": {
                **reading, **report_view(db, reading["attempt_id"])
            }}
        return {
            **{key: session[key] for key in ("id", "created_at", "completed_at", "abandoned_at")},
            "attempts": attempts, "result": current, "revisions": reports,
        }


@traced
def abandon(db, owner, diagnostic):
    with db.transaction():
        # Match the order used by the Writing V3 finalizer.
        attempt = db.execute(
            """SELECT w.id FROM writing_v3_attempts w JOIN language_profiles p ON w.profile_id=p.id
               WHERE w.diagnostic_id=%s AND p.owner_id=%s FOR UPDATE OF w""",
            (diagnostic, owner),
        ).fetchone()
        updated = db.execute(
            """UPDATE diagnostics d SET abandoned_at=COALESCE(d.abandoned_at,now())
               FROM language_profiles p WHERE d.id=%s AND d.profile_id=p.id
               AND p.owner_id=%s AND p.archived_at IS NULL
               AND d.completed_at IS NULL AND d.writing_v3
               RETURNING d.id""",
            (diagnostic, owner),
        ).fetchone()
        if not updated:
            raise HTTPException(404, "Open diagnostic not found")
        if attempt:
            writing.archive_attempt(db, attempt["id"])
        db.execute(
            """UPDATE assessment_operations op
               SET status='failed',finished_at=now(),error_code='archived'
               FROM assessment_attempts a WHERE op.attempt_id=a.id
               AND a.diagnostic_id=%s AND op.status='running'""",
            (diagnostic,),
        )
    return detail(db, owner, diagnostic)
