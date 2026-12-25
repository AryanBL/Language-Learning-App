"""Bounded replenishment for the current snapshot; never runs on a learner request."""

from dataclasses import asdict

from psycopg.types.json import Jsonb

from app.assessment.reading import bank, configuration, stages
from app.assessment.reading.claims import band_claim

from . import policy_v6, supply_plan
from .compatibility import find_pair


def _snapshot(language):
    return Jsonb(configuration.current_config(language).model_dump(mode="json"))


def foreground_snapshots(db, language):
    current = _snapshot(language)
    yield current, False
    if current.obj["snapshot_version"] != policy_v6.SNAPSHOT:
        return
    for row in db.execute(
        """SELECT DISTINCT a.reading_config FROM assessment_attempts a
           JOIN language_profiles p ON p.id=a.profile_id
           LEFT JOIN diagnostics g ON g.id=a.diagnostic_id
           WHERE a.language=%s AND a.reading_config->>'snapshot_version'='4'
           AND a.state='generating' AND a.reading_abandoned_at IS NULL
           AND p.archived_at IS NULL AND g.abandoned_at IS NULL AND g.completed_at IS NULL""",
        (language,),
    ):
        yield Jsonb(row["reading_config"]), True


def inventory(db, language, blueprints, screening=5, per_band=3, *, snapshot=None, gaps=None):
    if snapshot is None:
        snapshot = _snapshot(language)
    rows = db.execute(
        """SELECT blueprint_id, count(*) AS accepted,
                  count(*) FILTER (WHERE reading_module_compatible(m, %s)) AS compatible
           FROM reading_modules m WHERE language=%s AND status='accepted'
           AND NOT coalesce((provenance->>'fixture')::boolean,false)
           AND NOT EXISTS(SELECT FROM reading_prefetch j WHERE j.module_id=m.id
              AND j.status IN ('ready','offered','started'))
           GROUP BY blueprint_id""",
        (snapshot, language),
    ).fetchall()
    counts = {row["blueprint_id"]: row for row in rows}
    if gaps is None:
        gaps = stages.waiting_blueprints(db, language, snapshot)
    for blueprint in blueprints:
        if (
            snapshot.obj.get("snapshot_version") in (4, policy_v6.SNAPSHOT)
            and blueprint not in snapshot.obj["blueprints"]
        ):
            continue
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


def phased_pending(db, language, blueprints, target, snapshot, waiting_only, *, pair_stock=True):
    demand = supply_plan.demand(db, language, snapshot)
    rows = list(inventory(db, language, blueprints, 0, target, snapshot=snapshot, gaps=demand))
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
        elif not waiting_only and (
            (band in stock and row["compatible"] <= target)
            or (
                row["compatible"] < target
                and (not awaiting_pair or band not in supply_plan.BASE)
            )
        ):
            yield row, stock.get(band, {})


def generate_band(db, language, band, target, snapshot, waiting_only, *, pair_stock=True):
    with band_claim(db, language, band) as locked:
        if not locked:
            return {"status": "busy"}
        if band == "C2" and db.execute(
            """SELECT 1 FROM reading_prefetch j JOIN assessment_attempts a ON a.id=j.attempt_id
               JOIN reading_phases b ON b.attempt_id=a.id AND b.stage=1
               WHERE a.language=%s AND j.status='queued' AND b.submitted_at IS NULL
               AND b.deadline_at>now() LIMIT 1""",
            (language,),
        ).fetchone() and configuration.get_settings().reading_prefetch_enabled:
            return None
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


def replenish(db, languages, blueprints, screening, per_band, limit, *, waiting_only=False):
    snapshots = {lang: _snapshot(lang) for lang in languages}
    if all(s.obj.get("snapshot_version") in (4, policy_v6.SNAPSHOT) for s in snapshots.values()):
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
        return
    yield from _legacy_replenish(
        db, languages, blueprints, screening, per_band, limit, snapshots, waiting_only
    )


def _legacy_replenish(
    db, languages, blueprints, screening, per_band, limit, snapshots, waiting_only
):
    # Session lock covers the inventory recheck and generation without an open transaction.
    lock = db.execute(
        "SELECT pg_try_advisory_lock(14270824,hashtext(current_schema())) AS locked"
    ).fetchone()
    if not lock["locked"]:
        yield {"status": "busy"}
        return
    try:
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
    """Aggregates only. Excludes technical fixtures from learning measurements."""
    return {
        "operations": db.execute("""SELECT skill_version,blueprint_id,c->>'operation' operation,
            (c->>'scoped')::boolean scoped,
            c->>'requested_model' model,c->>'outcome' outcome,c->>'validation_failure' defect,
            count(*) calls,avg((c->>'latency_ms')::int) ms,
            percentile_cont(0.5) WITHIN GROUP (ORDER BY (c->>'latency_ms')::int) p50_ms,
            percentile_cont(0.95) WITHIN GROUP (ORDER BY (c->>'latency_ms')::int) p95_ms,
            sum((c->'usage'->>'completion_tokens')::int) completion_tokens,
            sum((c->'usage'->>'prompt_tokens')::int) prompt_tokens,
            avg((c->>'full_chars')::int) full_chars,avg((c->>'packet_chars')::int) packet_chars,
            avg((c->>'solve_count')::int) solved,count(*) FILTER(WHERE c ? 'fallback') fallbacks,
            count(*) FILTER(WHERE (c->>'transport_retry')::int>0) retries,
            count(*) FILTER(WHERE m.status='accepted') accepted,
            count(*) FILTER(WHERE m.status='rejected') rejected
            FROM reading_modules m,jsonb_array_elements(m.provenance->'calls') c
            WHERE skill_version='2.3.0' AND m.provenance->>'fixture'='false'
            GROUP BY 1,2,3,4,5,6,7""").fetchall(),
        "phases": db.execute("""SELECT purpose,count(*) deliveries,count(submitted_at) completed,
            avg((submitted_at IS NOT NULL)::int) completion_rate,
            avg((evidence->>'perfect')::boolean::int) perfect_rate,
            count(*) FILTER(WHERE evidence->>'placement'='C2') promotions
            FROM reading_phases b JOIN reading_modules m ON m.id=b.first_module
            WHERE m.skill_version='2.3.0' AND m.provenance->>'fixture'='false'
            GROUP BY purpose""").fetchall(),
        "prefetch": db.execute("""SELECT status,count(*) jobs,count(reserved_at)
            ready,count(offer_until) offers,
            count(released_at) released,avg(reserved_at-queued_at) ready_wait,
            avg(coalesce(released_at,decided_at,now())-reserved_at) reserved
            FROM reading_prefetch GROUP BY status""").fetchall(),
        "perfect_base_prefetch": db.execute("""SELECT count(*) perfect_bases,
            count(*) FILTER(WHERE j.offer_until IS NOT NULL) offers,
            count(*) FILTER(WHERE j.status='late') late,
            count(*) FILTER(WHERE j.status='failed') failed,
            count(*) FILTER(WHERE j.attempt_id IS NULL) no_job
            FROM reading_phases b JOIN reading_modules m ON m.id=b.first_module
            LEFT JOIN reading_prefetch j ON j.attempt_id=b.attempt_id
            WHERE b.purpose='base' AND b.evidence->>'perfect'='true'
            AND NOT coalesce((m.provenance->>'fixture')::boolean,false)""").fetchone(),
        "correctness": db.execute("""SELECT band.key band,d.key difficulty,
            sum((d.value->>'correct')::int) correct,sum((d.value->>'total')::int) total
            FROM reading_phases b JOIN reading_modules m ON m.id=b.first_module,
                 jsonb_each(b.evidence->'difficulty') band,jsonb_each(band.value) d
            WHERE m.skill_version='2.3.0' AND b.evidence->>'fixture'='false'
            GROUP BY 1,2""").fetchall(),
    }
