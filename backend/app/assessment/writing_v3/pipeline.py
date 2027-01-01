"""Stage choreography for task sets, individual submissions and reporting."""

import re

from psycopg.types.json import Jsonb

from app.assessment.writing_v3 import contracts as c
from app.assessment.writing_v3 import policy, store
from app.assessment.writing_v3.executor import Failed, restrict_patch, split_path
from app.db import get_pool

CEFR_LABEL = re.compile(r"\b(?:A1|A2|B1|B2|C1|C2)\b", flags=re.IGNORECASE)
GENERATE = (
    "Generate exactly three distinct English tasks in positions 1, 2 and 3. Task 1 is an "
    "accessible A1–A2 public notice, request or basic message. Task 2 elicits connected "
    "explanations, comparisons or recommendations up to B2. Task 3 elicits sustained analytical "
    "writing, qualification and nuanced argument through C2. Give each a scenario, audience, "
    "purpose, genre and clear instructions. Use impersonal public, institutional or fictional "
    "contexts. Give all information needed. Require no specialist knowledge, disclosure, "
    "cultural assumptions or particular grammar. Avoid overlap in communicative purpose."
)
ADMIT = (
    "Review the complete three-task set for accessible English, distinct purposes, clear "
    "audiences and instructions, impersonal topics without private disclosure, sufficient "
    "context without specialist knowledge, and increasing linguistic and rhetorical demand. "
    "For rejection provide affected JSON pointer paths to individual task fields, e.g. "
    "/tasks/0/instructions or /tasks/1. If progression is the problem, identify which "
    "task needs repair and why. For acceptance return an empty affected_paths list."
)
LANGUAGE = (
    "Identify the language outcome semantically before counting. Do not use a fixed language "
    "percentage. For mixed writing locate exact English and non-English spans; distinguish "
    "language passages from names and incidental borrowed words. For predominantly English "
    "writing identify any non-English spans to exclude from English evidence. For predominantly "
    "non-English writing cite non-English examples. Use source offsets where needed. Never "
    "translate or add words."
)
SUFFICIENCY = (
    "Judge meaningful English writing sufficiency, independent of proficiency and relevance. "
    "Consider the communicative contribution of repetition, information and development. "
    "Ordinary repeated topic words, rhetorical emphasis, restatement, beginner errors and "
    "simple syntax can be genuine writing. Do not use a fixed repetition percentage. "
    "Reject only when too little genuine communicative writing remains. Cite exact repeated "
    "excerpts if mechanical padding led to rejection. Isolated vocabulary without written "
    "communication can also be insufficient; explain the actual reason."
)
RELEVANCE = (
    "Determine whether the eligible English addresses the task's subject or purpose. "
    "Partially fulfilled responses can be relevant. Wholly off-topic responses are ineligible. "
    "Give the basis of the decision and cite eligible writing where applicable."
)
LINGUISTIC = (
    "Assess six dimensions independently on the eligible original English. Apply the same "
    "rubric to all three tasks. Preserve above-ceiling linguistic evidence. Assess task "
    "fulfillment separately. Judge whether foundational written communication is demonstrated. "
    "Record serious orthographic readability impairment only with exact evidence and a "
    "description of the impact on interpretation. Do not return an overall level.\n" + policy.RUBRIC
)
FEEDBACK = (
    "Explain the supplied backend result in English. Respect all task outcomes, task ceilings, "
    "unobserved dimensions, and eligibility. Use exact eligible English examples, with task "
    "positions. Separate actual errors from optional improvements. Preserve the authoritative "
    "level and task outcomes. The interface displays CEFR labels separately, so omit them from "
    "your own narrative. Give focused practice priorities. Keep quotations in structured "
    "examples, with no learner quotations elsewhere. Use plain text."
)
REPORT_REVIEW = (
    "Check that the narrative feedback accurately reflects the supplied backend classification, "
    "task outcomes, and eligible original English. Flag contradictions, unsupported judgments, "
    "misleading corrections or quotations outside structured examples. Return affected JSON "
    "pointer paths into the feedback on rejection, an empty list on acceptance."
)


def _task_shape(value):
    if [task.position for task in value.tasks] != [1, 2, 3]:
        raise policy.Defect("task_order", "/tasks", "Use each position once in the order 1, 2, 3.")


def _review_scope(value):
    if value.accepted == bool(value.affected_paths):
        raise policy.Defect("review_paths", "/affected_paths",
                            "Supply affected paths only when rejecting the artifact.")
    if any(not path.startswith("/") for path in value.affected_paths):
        raise policy.Defect("review_paths", "/affected_paths", "Use JSON pointer paths.")


def _artifact(executor, stage, schema, context, prompt, validation, review_prompt):
    artifact = executor.run(stage, schema, context, prompt, validate=validation)
    while True:
        original = artifact.model_dump()
        review_context = {**context, "artifact": original}
        if stage == "tasks":
            admission = executor.run(
                stage, c.Review, review_context, review_prompt, validate=_review_scope,
            )
        else:
            admission = None
        review = admission
        if executor.review_enabled:
            independent = executor.run(
                stage, c.Review, review_context, review_prompt,
                validate=_review_scope, role="review",
            )
            if admission is not None and (
                admission.accepted != independent.accepted
                or set(admission.affected_paths) != set(independent.affected_paths)
            ):
                review = executor.run(
                    stage, c.Review, {
                        **review_context, "primary_admission": admission.model_dump(),
                        "independent_review": independent.model_dump(),
                    },
                    review_prompt + " Resolve the documented disagreement using the original set.",
                    validate=_review_scope, category="adjudication",
                )
            else:
                review = independent
        else:
            executor.skip_review(stage)
        if review is None or review.accepted:
            return artifact
        targets = [split_path(path) for path in review.affected_paths]

        def validate_repair(value):
            validation(value)
            restrict_patch(original, value.model_dump(), targets)

        artifact = executor.run(
            stage, schema, {**review_context, "scope": review.model_dump()},
            prompt + " Repair only the indicated fields. Preserve everything outside that scope.",
            validate=validate_repair, category="semantic_repair",
        )


def prepare(executor):
    spec = {
        "settings": [
            {"position": position, "ceiling": ceiling, "minimum": minimum, "range": suggested}
            for position, (ceiling, minimum, suggested) in enumerate(
                zip(policy.CEILINGS, policy.MINIMUMS, policy.RANGES, strict=True), 1
            )
        ],
    }
    value = _artifact(executor, "tasks", c.TaskSet, spec, GENERATE, _task_shape, ADMIT)
    return {
        "tasks": [
            {
                **task.model_dump(), **limits,
                "id": str(executor.id) + f"-{task.position}",
            }
            for task, limits in zip(value.tasks, spec["settings"], strict=True)
        ]
    }


def _second_opinion(executor, stage, schema, context, prompt, validate, decision):
    primary = executor.run(stage, schema, context, prompt, validate=validate)
    if not executor.review_enabled:
        executor.skip_review(stage)
        return primary
    independent = executor.run(
        stage, schema, context, prompt, validate=validate, role="review",
    )
    if decision(primary) == decision(independent):
        executor.event(stage, "independent_review", {"status": "AGREED"})
        return primary
    executor.event(stage, "independent_review", {"status": "MATERIAL_DISAGREEMENT"})
    return executor.run(
        stage, schema, {
            **context, "primary_judgment": primary.model_dump(),
            "independent_judgment": independent.model_dump(),
        }, prompt + " Resolve the judgments using the complete original input. Decide on evidence.",
        validate=validate, category="adjudication",
    )


def evaluate(executor, original):
    position = executor.slot
    task = executor.attempt["tasks"][position - 1]
    result = {"position": position, "level": None, "english_words": 0}
    if not original.strip():
        return {**result, "status": "EMPTY"}
    context = {"task": task, "original": original}

    def validate_language(value):
        policy.language_ranges(original, value)

    def language_decision(value):
        return value.status, policy.language_ranges(original, value)

    language = _second_opinion(
        executor, "language", c.Language, context, LANGUAGE, validate_language, language_decision,
    )
    result["language"] = language.status
    spans = policy.language_ranges(original, language)
    if language.status == "PREDOMINANTLY_NON_ENGLISH":
        return {**result, "status": "NON_ENGLISH", "reason": language.rationale}
    count = sum(policy.word_count(original[left:right]) for left, right in spans)
    executor.event("word_count", "validated", {
        "tokenizer": policy.TOKENIZER, "english_words": count, "minimum": task["minimum"],
    })
    result["english_words"] = count
    if count < task["minimum"]:
        return {**result, "status": "BELOW_MINIMUM"}
    context["eligible_english"] = spans

    def validate_sufficiency(value):
        policy.verify_spans(original, value.padding, "/padding", spans)

    sufficient = _second_opinion(
        executor, "sufficiency", c.Sufficiency, context, SUFFICIENCY, validate_sufficiency,
        lambda value: value.status,
    )
    if sufficient.status == "INSUFFICIENT_CONTENT":
        return {**result, "status": sufficient.status, "reason": sufficient.rationale}

    def validate_relevance(value):
        policy.verify_spans(original, value.evidence, "/evidence", spans)

    relevance = _second_opinion(
        executor, "relevance", c.Relevance, context, RELEVANCE, validate_relevance,
        lambda value: value.relevant,
    )
    if not relevance.relevant:
        return {**result, "status": "OFF_TOPIC", "reason": relevance.rationale}

    def rating_decision(value):
        return (
            policy.task_level(position, value), value.basic_communication,
            value.readability.serious_impairment,
        )

    rating = _second_opinion(
        executor, "linguistic", c.Rating, context, LINGUISTIC,
        lambda value: policy.rating_evidence(original, spans, value), rating_decision,
    )
    return {
        **result, "status": "VALID", "level": policy.task_level(position, rating),
        "profile": rating.model_dump(), "english_spans": spans,
    }


def finalize(executor, originals):
    with get_pool().connection() as db, db.transaction():
        row = store.lock_job(db, executor.job)
        tasks = db.execute(
            """SELECT state,outcome FROM writing_v3_jobs WHERE attempt_id=%s
               AND slot BETWEEN 1 AND 3 ORDER BY slot""", (executor.id,)
        ).fetchall()
        if len(tasks) != 3 or any(job["state"] != "done" for job in tasks):
            raise Failed("evaluation_barrier_incomplete")
        outcomes = [job["outcome"] for job in tasks]
        result = row["classification"] or policy.classify(outcomes)
        if row["classification"] is None:
            db.execute(
                "UPDATE writing_v3_attempts SET classification=%s WHERE id=%s",
                (Jsonb(result), executor.id),
            )
            store.event(db, executor.id, 4, "classification", "assigned", result)
    if result["status"] == "INSUFFICIENT":
        return None

    def validate_feedback(value):
        fields = [("/summary", value.summary)]
        for field in ("strengths", "weaknesses", "priorities"):
            fields.extend((f"/{field}/{index}", item)
                          for index, item in enumerate(getattr(value, field)))
        for index, example in enumerate(value.examples):
            slot = example.task_position - 1
            policy.verify_spans(
                originals[slot], [example.evidence],
                f"/examples/{index}/evidence",
                outcomes[slot].get("english_spans", []),
            )
            fields.append((f"/examples/{index}/explanation", example.explanation))
        for field, text in fields:
            if CEFR_LABEL.search(text):
                raise policy.Defect(
                    "report_cefr_label", field, "Leave CEFR labels to the backend result.",
                )

    feedback = _artifact(
        executor, "report", c.Feedback,
        {"classification": result, "tasks": executor.attempt["tasks"], "outcomes": outcomes,
         "originals": originals},
        FEEDBACK, validate_feedback, REPORT_REVIEW,
    )
    return feedback.model_dump()
