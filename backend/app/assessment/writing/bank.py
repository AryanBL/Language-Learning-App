"""Generate and independently approve bank revisions, then assign reviewed content."""

from uuid import uuid4

from psycopg.errors import UniqueViolation
from psycopg.types.json import Jsonb

from app.assessment import provider
from app.assessment.writing import ai, validation
from app.assessment.writing.skill import SkillError, resolve


def record(
    db,
    identity,
    key,
    config,
    topic,
    state,
    *,
    output=None,
    review=None,
    provenance=None,
    fixture=False,
):
    public = output["public"] if output else None
    private = output["private_metadata"] if output else None
    db.execute(
        """INSERT INTO writing_v2_bank
           (revision_id,task_id,language,blueprint_key,family,topic,bundle_hash,fingerprint,
            state,public,private,review,provenance,fixture)
           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
           ON CONFLICT (revision_id) DO UPDATE SET
             state=excluded.state, review=excluded.review, provenance=excluded.provenance
           WHERE writing_v2_bank.state IN ('generated','review_pending','revision_required')""",
        (
            identity["revision_id"],
            identity["task_id"],
            identity["language"],
            key,
            identity["family_id"],
            topic,
            config["bundle_hash"],
            validation.fingerprint(public) if public else None,
            state,
            Jsonb(public) if public else None,
            Jsonb(private) if private else None,
            Jsonb(review) if review else None,
            Jsonb(provenance or {}),
            fixture,
        ),
    )


def generate(db, config, key, family, language, topic):
    skill = resolve(config)
    if any(
        ai.selected_provider(config, op) == "fixture" for op in ("generate", "review", "refine")
    ):
        raise SkillError("Use the fixture seed command for synthetic writing bank tasks")
    blueprint, _ = skill.selection(key, family)
    use = "screening" if key == "screening" else "targeted"
    context = {
        "intended_use": use,
        "topic_hint": topic,
        "purpose_choices": blueprint["purposes"],
        "contract_version": config["contracts_version"],
    }
    projects = {
        op: skill.project(op, language, key=key, family=family)
        for op in ("generate", "review", "refine")
    }
    if config.get("snapshot_version") == 2:
        if key == "A1":
            projects["review"]["instruction"] += (
                "\nAssess supporting opportunities as well as mandatory ones. At A1, W06 "
                "may be elicited via elementary links or transparent juxtaposition of "
                "related details. Include it if the actual prompt affords this opportunity."
            )
            context["design_constraints"] = (
                "Use two or three simple moves. Ask for two connected details about the "
                "same person, object or place, allowing a basic link such as 'and'. "
                "Use consistent informal singular address throughout. Keep W06 supporting."
            )
        for op in ("generate", "refine"):
            projects[op] = validation.draft_projection(
                projects[op],
                op,
                validation.task_identity(skill, config, key, family, language, "", ""),
            )
            projects[op]["draft"] = True
    for _ in range(2):
        task_id = str(uuid4())
        identity = validation.task_identity(
            skill, config, key, family, language, task_id, str(uuid4())
        )
        try:

            def check(output):
                validation.candidate(skill, output, identity, key)
                validation.match(output["private_metadata"], intended_use=use)

            result = ai.run(
                skill,
                config,
                "generate",
                projects["generate"],
                {"identity": identity, **context},
                check,
            )
        except provider.ProviderError as exc:
            record(
                db,
                identity,
                key,
                config,
                topic,
                "validation_failed",
                provenance={"creation": exc.provenance, "error": exc.code},
            )
            if exc.code not in ai.RETRYABLE:
                raise
            continue
        output = result.value
        provenance = {"creation": result.provenance}
        for revision in range(3):
            record(
                db,
                identity,
                key,
                config,
                topic,
                "review_pending",
                output=output,
                provenance=provenance,
            )
            review_id = str(uuid4())
            try:
                assessed = ai.run(
                    skill,
                    config,
                    "review",
                    projects["review"],
                    {"candidate": output["public"], "review_id": review_id, **context},
                    lambda value: validation.review(
                        skill, value, output["public"], output["private_metadata"], review_id
                    ),
                )
            except provider.ProviderError as exc:
                record(
                    db,
                    identity,
                    key,
                    config,
                    topic,
                    "validation_failed",
                    provenance={**provenance, "review": exc.provenance, "error": exc.code},
                )
                if exc.code not in ai.RETRYABLE:
                    raise
                break
            review = assessed.value
            provenance["review"] = assessed.provenance
            decision = review["decision"]
            state = "approved" if decision == "accepted" else decision
            if state == "approved":
                previous_tasks = db.execute(
                    """SELECT public FROM writing_v2_bank
                       WHERE language=%s AND NOT fixture
                       AND state IN ('approved','retired','invalidated')""",
                    (language,),
                )
                if validation.near_duplicate(
                    output["public"], (r["public"] for r in previous_tasks)
                ):
                    state = "rejected"
                    provenance["error"] = "duplicate"
            if decision == "revision_required" and revision == 2:
                state = "rejected"
                provenance["error"] = "refinement_budget"
            try:
                record(
                    db,
                    identity,
                    key,
                    config,
                    topic,
                    state,
                    output=output,
                    review=review,
                    provenance=provenance,
                )
            except UniqueViolation:
                record(
                    db,
                    identity,
                    key,
                    config,
                    topic,
                    "rejected",
                    output=output,
                    review=review,
                    provenance={**provenance, "error": "duplicate"},
                )
                break
            if state == "approved":
                return identity["revision_id"]
            if state != "revision_required":
                break
            previous = identity["revision_id"]
            identity = {**identity, "revision_id": str(uuid4())}
            try:
                refined = ai.run(
                    skill,
                    config,
                    "refine",
                    projects["refine"],
                    {"candidate": output, "review": review, "identity": identity, **context},
                    lambda value: validation.refinement(
                        skill, value, output, review, identity, key
                    ),
                )
            except provider.ProviderError as exc:
                record(
                    db,
                    identity,
                    key,
                    config,
                    topic,
                    "validation_failed",
                    provenance={"parent": previous, "creation": exc.provenance, "error": exc.code},
                )
                if exc.code not in ai.RETRYABLE:
                    raise
                break
            provenance = {
                "parent": previous,
                "creation": refined.provenance,
                "changes": refined.value["changes"],
            }
            if refined.value["status"] == "cannot_repair":
                record(db, identity, key, config, topic, "rejected", provenance=provenance)
                break
            output = refined.value["revised_task"]
    raise SkillError("No compatible candidate cleared independent review")


def assign(db, attempt, skill, ordinal):
    route = attempt["route"]
    rows = db.execute(
        """SELECT b.* FROM writing_v2_bank b
           WHERE b.language=%s AND b.blueprint_key=%s AND b.bundle_hash=%s
             AND b.state='approved' AND b.fixture=%s AND NOT EXISTS (
               SELECT 1 FROM writing_v2_assignments x
               WHERE x.profile_id=%s AND x.language=b.language
               AND (x.task_id=b.task_id OR x.fingerprint=b.fingerprint))
           ORDER BY b.created_at,b.revision_id FOR SHARE OF b""",
        (
            attempt["language"],
            route["key"],
            attempt["config"]["bundle_hash"],
            ai.selected_provider(attempt["config"], "generate") == "fixture",
            attempt["profile_id"],
        ),
    ).fetchall()
    history = db.execute(
        """SELECT family,topic,public,blueprint_key FROM writing_v2_assignments
           WHERE attempt_id=%s ORDER BY ordinal""",
        (attempt["id"],),
    ).fetchall()

    level_tasks = [r for r in history if r["blueprint_key"] != "screening"]

    def rank(row):
        opportunities = {e["competency_id"] for e in row["private"]["opportunities"]}
        return (
            bool(route.get("mode") and skill.families[row["family"]]["mode"] != route["mode"]),
            -len(opportunities & set(route.get("missing", []))),
            bool(
                level_tasks
                and row["public"]["materials"]
                and all(r["public"]["materials"] for r in level_tasks)
            ),
            any(r["family"] == row["family"] for r in history),
            any(r["topic"] == row["topic"] for r in history),
        )

    for row in sorted(rows, key=rank):
        if route.get("mode") and skill.families[row["family"]]["mode"] != route["mode"]:
            continue
        if (
            route.get("missing")
            and route.get("reason") == "coverage"
            and not (
                set(route["missing"])
                & {e["competency_id"] for e in row["private"]["opportunities"]}
            )
        ):
            continue
        identity = validation.task_identity(
            skill,
            attempt["config"],
            route["key"],
            row["family"],
            attempt["language"],
            row["task_id"],
            row["revision_id"],
        )
        output = {
            "schema_version": attempt["config"]["contracts_version"],
            "public": row["public"],
            "private_metadata": row["private"],
        }
        try:
            validation.candidate(skill, output, identity, route["key"])
            validation.review(
                skill, row["review"], row["public"], row["private"], row["review"]["review_id"]
            )
            validation.match(row["review"], decision="accepted")
        except SkillError:
            # A revision approved under older checks must not block later valid stock.
            continue
        db.execute(
            """INSERT INTO writing_v2_assignments
               (id,attempt_id,profile_id,language,ordinal,revision_id,task_id,blueprint_key,family,
                topic,fingerprint,public,private,review)
               VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
            (
                uuid4(),
                attempt["id"],
                attempt["profile_id"],
                attempt["language"],
                ordinal,
                row["revision_id"],
                row["task_id"],
                row["blueprint_key"],
                row["family"],
                row["topic"],
                row["fingerprint"],
                Jsonb(row["public"]),
                Jsonb(row["private"]),
                Jsonb(row["review"]),
            ),
        )
        return True
    return False
