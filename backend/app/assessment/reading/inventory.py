"""Bounded replenishment for the current snapshot; never runs on a learner request."""

from dataclasses import asdict

from psycopg.types.json import Jsonb

from app.assessment.reading import bank, configuration, stages


def _snapshot(language):
    return Jsonb(configuration.current_config(language).model_dump(mode="json"))


def inventory(db, language, blueprints, screening=5, per_band=3, *, snapshot=None):
    if snapshot is None:
        snapshot = _snapshot(language)
    rows = db.execute(
        """SELECT blueprint_id, count(*) AS accepted,
                  count(*) FILTER (WHERE reading_module_compatible(m, %s)) AS compatible
           FROM reading_modules m WHERE language=%s AND status='accepted'
           AND NOT coalesce((provenance->>'fixture')::boolean,false)
           GROUP BY blueprint_id""",
        (snapshot, language),
    ).fetchall()
    counts = {row["blueprint_id"]: row for row in rows}
    gaps = stages.waiting_blueprints(db, language, snapshot)
    for blueprint in blueprints:
        row = counts.get(blueprint, {})
        target = screening if blueprint == "screening" else per_band
        yield dict(
            language=language,
            blueprint=blueprint,
            target=target,
            waiting=blueprint in gaps,
            accepted=row.get("accepted", 0),
            compatible=row.get("compatible", 0),
        )


def replenish(db, languages, blueprints, screening, per_band, limit, *, waiting_only=False):
    # Session lock covers the inventory recheck and generation without an open transaction.
    lock = db.execute(
        "SELECT pg_try_advisory_lock(14270824,hashtext(current_schema())) AS locked"
    ).fetchone()
    if not lock["locked"]:
        yield {"status": "busy"}
        return
    try:
        snapshots = {lang: _snapshot(lang) for lang in languages}
        pending = [
            item
            for lang, snapshot in snapshots.items()
            for item in inventory(db, lang, blueprints, screening, per_band, snapshot=snapshot)
            if item["waiting"] or (not waiting_only and item["compatible"] < item["target"])
        ]
        # A consistently rejected band must not monopolize every bounded worker cycle.
        attempts = db.execute(
            """SELECT language, blueprint_id, max(generated_at) AS latest
               FROM reading_modules
               WHERE NOT coalesce((provenance->>'fixture')::boolean,false)
               GROUP BY language, blueprint_id"""
        ).fetchall()
        last = {(r["language"], r["blueprint_id"]): r["latest"] for r in attempts}

        def priority(item):
            latest = last.get((item["language"], item["blueprint"]))
            return (
                not item["waiting"],
                item["compatible"],
                latest is not None,
                item["blueprint"] != "screening" if latest is None else False,
                latest,
            )

        pending.sort(key=priority)
        while pending and limit > 0:
            row = pending.pop(0)
            # The terminal harness and operator CLI can publish modules outside this
            # worker lock. Recheck after potentially slow calls for earlier bands.
            language = row["language"]
            row = next(
                inventory(
                    db,
                    language,
                    [row["blueprint"]],
                    screening,
                    per_band,
                    snapshot=snapshots[language],
                )
            )
            if not row["waiting"] and (waiting_only or row["compatible"] >= row["target"]):
                continue
            limit -= 1
            result = bank.generate(db, language, row["blueprint"], bank.ConfiguredContent())
            yield {**row, **asdict(result)}
            if result.module_id:
                if not waiting_only and row["compatible"] + 1 < row["target"]:
                    pending.append(row)
            elif result.reasons[-1] in bank.TRANSIENT_ERRORS | bank.PERMANENT_ERRORS | {
                "module_deadline",
                "circuit_open",
            }:
                break
    finally:
        # PostgreSQL releases session locks on disconnect. Keep the original error.
        if not db.closed:
            db.execute("SELECT pg_advisory_unlock(14270824,hashtext(current_schema()))")


def metrics(db):
    # A trace may span several candidates and routes. Keep mixed traces separate.
    return db.execute(
        """WITH traces AS (
             SELECT m.provenance->>'trace_id' AS trace_id, m.language, m.blueprint_id,
                    string_agg(DISTINCT route, ',' ORDER BY route) AS routes,
                    bool_or(m.accepted_at IS NOT NULL) accepted,
                    bool_or(m.accepted_at IS NOT NULL
                            AND m.provenance->>'retry_count'='0') first_pass,
                    count(*) FILTER (WHERE c->>'http_status'='429') throttled,
                    count(*) FILTER (WHERE c->>'outcome'='schema_validation') schema_errors,
                    count(*) FILTER (WHERE c->>'failure_stage' IN
                                    ('review','educational_validation')) rejected,
                    max((m.provenance->>'trace_time_to_complete_ms')::bigint) elapsed,
                    sum((c->'usage'->>'total_tokens')::bigint) tokens,
                    CASE WHEN count(*) FILTER (WHERE c->>'http_status'='200'
                              AND c->'usage'->>'cost' IS NULL)=0
                         THEN sum((c->'usage'->>'cost')::numeric) END cost
             FROM reading_modules m CROSS JOIN LATERAL jsonb_array_elements(m.provenance->'calls') c
             CROSS JOIN LATERAL (SELECT concat_ws('/',
                 CASE WHEN c->>'adapter'='kilo' THEN 'kilo' ELSE c->>'provider' END,
                 c->>'requested_model') AS route) r
             WHERE NOT coalesce((m.provenance->>'fixture')::boolean,false)
               AND m.provenance ? 'trace_id' AND m.status IN ('accepted','retired','rejected')
             GROUP BY 1,2,3)
           SELECT language,blueprint_id,routes,count(*) runs,
                  count(*) FILTER (WHERE accepted) accepted,
                  count(*) FILTER (WHERE first_pass) first_pass,
                  sum(throttled) throttled,sum(schema_errors) schema_errors,
                  sum(rejected) educational_failures,round(avg(elapsed)) avg_ms,
                  sum(tokens) tokens,
                  CASE WHEN count(cost)=count(*) THEN
                    sum(cost)/nullif(count(*) FILTER (WHERE accepted),0) END cost_per_accept
           FROM traces GROUP BY 1,2,3 ORDER BY 1,2,3"""
    ).fetchall()
