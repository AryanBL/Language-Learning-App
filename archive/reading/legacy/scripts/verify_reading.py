"""Recheck deployed timed reading stock and score blind answers without printing keys."""

import argparse
import subprocess
from pathlib import Path


def verify(language, automatic=False):
    import psycopg
    from app.assessment.reading import configuration, inventory, policy_v3
    from app.assessment.reading.contracts import PrivateAnswer, PublicModule, Review
    from app.assessment.reading.skill import load_reading_skill
    from app.assessment.reading.validation import validate_evidence, validate_public
    from app.config import get_settings
    from psycopg.rows import dict_row

    missing = []
    checked = 0
    with psycopg.connect(get_settings().dsn, row_factory=dict_row) as db:
        db.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
        snapshot = inventory._snapshot(language)
        if snapshot.obj["snapshot_version"] not in (2, 3):
            raise SystemExit("Timed reading is not active.")
        for band in configuration.BLUEPRINT_IDS:
            rows = db.execute(
                """SELECT public_module, frozen_keys, blind_review, provenance
                   FROM reading_modules m WHERE language=%s AND blueprint_id=%s
                   AND status='accepted' AND reading_module_compatible(m, %s)
                   AND NOT coalesce((provenance->>'fixture')::boolean,false)""",
                (language, band, snapshot),
            ).fetchall()
            covered = False
            ctx = load_reading_skill(
                "generate", language, band, "2.0.0", skill_version=snapshot.obj["skill_version"]
            )
            for row in rows:
                provenance = row["provenance"]
                trace = provenance["trace_id"]
                public = PublicModule.model_validate(row["public_module"])
                validate_public(public, ctx)
                review = Review.model_validate(row["blind_review"])
                stages = ("educational_validation", "review", "bank_acceptance", "duplicate_check")
                if (
                    review.findings
                    or not all(review.quality.model_dump().values())
                    or any(provenance["stages"].get(stage) != "passed" for stage in stages)
                ):
                    raise SystemExit(f"{trace}: failed review or missing acceptance checks")
                keys = {k["unit_id"]: PrivateAnswer.model_validate(k) for k in row["frozen_keys"]}
                units = {unit.id: unit for unit in public.scoring_units}
                passages = {p.id: p for p in public.passages}
                answers = {}
                for response in review.units:
                    if response.ambiguous or response.unanswerable or response.external_knowledge:
                        raise SystemExit(f"{trace}: unresolved review")
                    unit = units[response.unit_id]
                    passage = passages[unit.passage_id]
                    key = keys[unit.id]
                    validate_evidence(key.evidence, key.answer, unit, passage)
                    validate_evidence(response.evidence, response.answer, unit, passage)
                    answers[unit.id] = dict(status="answered", answer=response.answer)
                if (
                    answers.keys() != units.keys()
                    or keys.keys() != units.keys()
                    or len(review.units) != len(units)
                    or len(row["frozen_keys"]) != len(units)
                ):
                    raise SystemExit(f"{trace}: answer coverage mismatch")
                scores = policy_v3.score(public, keys, answers)
                if set(scores.values()) != {"answered_correctly"}:
                    raise SystemExit(f"{trace}: blind answers disagree with frozen scoring")
                # The accepted row can begin with a refinement of an editorial draft.
                origin = db.execute(
                    """SELECT bool_or(c->>'operation'='generate' AND c->>'http_status'='200')
                                AND NOT bool_or(c->>'provider'='editorial_revision') AS live
                       FROM reading_modules m, jsonb_array_elements(provenance->'calls') c
                       WHERE language=%s AND blueprint_id=%s AND provenance->>'trace_id'=%s""",
                    (language, band, trace),
                ).fetchone()
                live = origin["live"] and any(
                    c["operation"] == "review" and str(c.get("http_status")) == "200"
                    for c in provenance["calls"]
                )
                if automatic and not live:
                    continue
                covered = True
                print(language, band, "PASS", f"{len(scores)}/{len(units)}", trace)
                checked += 1
            if not covered:
                missing.append(band)
    print(f"{checked} verified modules; missing: {', '.join(missing) or 'none'}")
    return int(bool(missing))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("language", choices=["en"])
    parser.add_argument(
        "--automatic", action="store_true", help="Require live unassisted generation and review"
    )
    parser.add_argument("--local", action="store_true", help="Run directly in the API environment")
    args = parser.parse_args()
    if args.local:
        raise SystemExit(verify(args.language, args.automatic))
    script = Path(__file__).resolve()
    with script.open("rb") as source:
        result = subprocess.run(
            ["docker", "compose", "exec", "-T", "api", "python", "-", args.language, "--local"]
            + (["--automatic"] if args.automatic else []),
            cwd=script.parents[1],
            stdin=source,
        )
    raise SystemExit(result.returncode)
