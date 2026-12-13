"""Private operator usage lookups. Queries project provenance, never learner content."""

from app.assessment.writing.ai import totals


def attempt_usage(db, attempt):
    rows = db.execute(
        """SELECT s.id AS submission_id, c.job_try, c.operation, c.call_number,
                  c.started_at, c.finished_at, c.provenance
           FROM writing_v2_ai_calls c
           JOIN writing_v2_submissions s ON s.id=c.submission_id
           WHERE s.attempt_id=%s ORDER BY c.started_at, c.operation, c.call_number""",
        (attempt,),
    ).fetchall()
    # Ratings and feedback created before the call ledger still carry aggregate usage.
    historical = db.execute(
        """SELECT r.submission_id,r.operation,r.provenance
           FROM writing_v2_ratings r
           JOIN writing_v2_submissions s ON s.id=r.submission_id
           WHERE s.attempt_id=%s AND NOT EXISTS (
               SELECT 1 FROM writing_v2_ai_calls c
               WHERE c.submission_id=r.submission_id AND c.operation=r.operation
                 AND c.provenance->>'validation_outcome'='accepted')
           UNION ALL
           SELECT NULL,'feedback',feedback_provenance FROM writing_v2_reports
           WHERE attempt_id=%s AND feedback_provenance IS NOT NULL AND NOT EXISTS (
               SELECT 1 FROM writing_v2_ai_calls c
               JOIN writing_v2_submissions s ON s.id=c.submission_id
               WHERE s.attempt_id=%s AND c.operation='feedback' AND c.finished_at IS NOT NULL)""",
        (attempt, attempt, attempt),
    ).fetchall()
    return summarize(rows + historical)


def revision_usage(db, revision):
    rows = db.execute(
        """WITH RECURSIVE history AS (
               SELECT revision_id,state,provenance,ARRAY[revision_id] AS visited
               FROM writing_v2_bank WHERE revision_id=%s
               UNION ALL
               SELECT b.revision_id,b.state,b.provenance,h.visited || b.revision_id
               FROM writing_v2_bank b JOIN history h
                 ON b.revision_id::text=h.provenance->>'parent'
               WHERE NOT b.revision_id=ANY(h.visited)
           )
           SELECT revision_id,state,provenance->'creation' AS creation,
                  provenance->'review' AS review FROM history""",
        (revision,),
    ).fetchall()
    return summarize(
        [
            {
                "revision_id": row["revision_id"],
                "state": row["state"],
                "stage": key,
                "provenance": row[key],
            }
            for row in rows
            for key in ("creation", "review")
            if row[key]
        ]
    )


def summarize(rows):
    records = [row["provenance"] for row in rows]
    measurements = [item for record in records for item in (record.get("attempts") or [record])]
    total = totals(measurements)
    return {
        "totals_observed": total,
        "measurements_per_field": {
            field: sum(entry.get("usage", {}).get(field) is not None for entry in measurements)
            for field in total
        },
        "records": rows,
    }
