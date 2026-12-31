"""Bounded replenishment for the current snapshot; never runs on a learner request."""

from dataclasses import asdict

from psycopg.types.json import Jsonb

from app.assessment.reading import bank, configuration, stages
from app.assessment.reading.claims import band_claim

from . import supply_plan
from .compatibility import find_pair


def _snapshot(language):
    return Jsonb(configuration.current_config(language).model_dump(mode="json"))


def inventory(db, language, blueprints, per_band=3, *, snapshot=None, gaps=None):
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
    if gaps is None:
        gaps = stages.waiting_blueprints(db, language, snapshot)
    for blueprint in blueprints:
        if blueprint not in snapshot.obj["blueprints"]:
            continue
        row = counts.get(blueprint, {})
        target = per_band
        yield dict(
            language=language,
            blueprint=blueprint,
            target=target,
            waiting=blueprint in gaps,
            accepted=row.get("accepted", 0),
            compatible=row.get("compatible", 0),
        )


def pending_review_modules(db, language):
    """Find validating reading modules awaiting review resume.

    Returns rows of reading_modules where status='validating' and
    provenance.outcome='review_pending'. These candidates have already
    passed generation and only need the review step to complete.
    """
    return [
        dict(row)
        for row in db.execute(
            """SELECT id, language, blueprint_id, blueprint_version, skill_version
               FROM reading_modules
               WHERE language=%s AND status='validating'
               AND (provenance->>'outcome') = 'review_pending'
               AND coalesce(
                   (provenance->'recovery'->>'next_eligible_at')::timestamptz, now()
               ) <= now()
               ORDER BY generated_at ASC""",
            (language,),
        ).fetchall()
    ]


def phased_pending(db, language, blueprints, target, snapshot, waiting_only, *,
                   pair_stock=True, stock_blueprints=None):
    demand = supply_plan.demand(db, language, snapshot)
    rows = list(inventory(db, language, blueprints, target, snapshot=snapshot, gaps=demand))
    stock = {}
    awaiting_pair = False
    if pair_stock and not waiting_only and target and set(blueprints) & set(supply_plan.BASE):
        available = supply_plan.bank_pairs(db, language, snapshot)
        if not find_pair(available):
            awaiting_pair = True
            stock = supply_plan.pair_jobs(
                language, available, f"stock-{language}", snapshot.obj["skill_version"]
            )
    for row in rows:
        band = row["blueprint"]
        if band in demand:
            yield row, demand[band]
        elif not waiting_only and (stock_blueprints is None or band in stock_blueprints) and (
            (band in stock and row["compatible"] <= target)
            or (
                row["compatible"] < target
                and (not awaiting_pair or band not in supply_plan.BASE)
            )
        ):
            yield row, stock.get(band, {})


def generate_band(db, language, band, target, snapshot, waiting_only, *, pair_stock=True):
    configuration.require_active_skill(snapshot.obj.get("skill_version", ""))
    with band_claim(db, language, band) as locked:
        if not locked:
            return {"status": "busy"}
        pending = list(phased_pending(
            db, language, [band], target, snapshot, waiting_only, pair_stock=pair_stock,
        ))
        if pending:
            row, constraints = pending[0]
            result = bank.generate(
                db, language, band, bank.ConfiguredContent(), snapshot=snapshot, **constraints
            )
            return {**row, **asdict(result)}
    return None


def replenish(db, languages, blueprints, per_band, limit, *, waiting_only=False):
    snapshots = {lang: _snapshot(lang) for lang in languages}
    pair_stock = set(supply_plan.BASE) <= set(blueprints)
    skipped = set()
    while limit > 0:
        pending = [
            row for lang, snap in snapshots.items()
            for row, _ in phased_pending(
                db, lang, blueprints, per_band, snap, waiting_only, pair_stock=pair_stock,
            )
            if (lang, row["blueprint"]) not in skipped
        ]
        if not pending:
            break
        row = min(pending, key=lambda row: (not row["waiting"], row["compatible"]))
        lang, band = row["language"], row["blueprint"]
        result = generate_band(
            db, lang, band, per_band, snapshots[lang], waiting_only, pair_stock=pair_stock,
        )
        if result is not None:
            yield result
            limit -= "module_id" in result
        if not result or not result.get("module_id") or row["waiting"]:
            skipped.add((lang, band))


def metrics(db):
    # A trace may span several candidates and routes. Keep mixed traces separate.
    return db.execute(
        """WITH traces AS (
             SELECT m.provenance->>'trace_id' AS trace_id, m.language, m.blueprint_id,
                    string_agg(DISTINCT route, ',' ORDER BY route) AS routes,
                    bool_or(m.accepted_at IS NOT NULL) accepted,
                    bool_or(m.accepted_at IS NOT NULL
                            AND coalesce((m.provenance->'acceptance'->>'first_pass')::boolean,
                                         m.provenance->>'retry_count'='0')) first_pass,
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


def pilot_metrics(db):
    return {"bank": metrics(db)}
