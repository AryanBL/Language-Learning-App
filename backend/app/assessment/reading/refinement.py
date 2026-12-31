"""Track the effect of bounded question repairs across generation and recovery."""

import json
from hashlib import sha256
from itertools import combinations

from .assembly import identifier
from .defects import Defect, DraftFailure, feedback_records
from .text import normal
from .validation import judgment_proposition, review_prompt_issues


def dependency_links(assembly, review, *, prompt_issues=None):
    """Track actual citation overlaps and relationships reported by the blind review."""
    links = []
    for left, right in combinations(review.units, 2):
        if left.evidence and right.evidence and any(
            a.paragraph_id == b.paragraph_id and a.start < b.end and b.start < a.end
            for a in left.evidence.anchors for b in right.evidence.anchors
        ):
            links.append({
                "relationship": "shared_evidence",
                "slots": [assembly.entity(left.unit_id), assembly.entity(right.unit_id)],
            })
    for finding in review.findings:
        relationship = finding.relationship
        if finding.dimension == "leakage" and relationship is None:
            relationship = "answer_leakage"
        if relationship:
            links.append({
                "relationship": relationship,
                "slots": [assembly.entity(ref) for ref in finding.affected_ids],
            })
    if prompt_issues is None:
        prompt_issues = review_prompt_issues(assembly.candidate, review)
    for issue in prompt_issues:
        if str(issue) == "review_leakage":
            link = {
                "relationship": "answer_leakage",
                "slots": [
                    assembly.entity(issue.observed["clue_unit"]), assembly.entity(issue.entity),
                ],
            }
            if link not in links:
                links.append(link)
    return links


_EVIDENCE_DEFECTS = frozenset({
    "review_evidence", "excerpt_not_found", "excerpt_ambiguous", "invalid_span",
    "duplicate_span", "conflicting_span", "missing_evidence",
})
_PROMPT_DEFECTS = frozenset({
    "review_ambiguous", "review_clarity", "duplicate_prompt", "placeholder_prompt",
})


def _edit_rule(record, question):
    code = record["code"]
    field = record["path"][2:]
    observed = record.get("observed")
    reference = question["family"] == "REFERENCE_IDENTIFICATION"
    if code == "judgment_proposition_changed":
        return "restore_judgment_proposition", [["prompt"], ["judgment"], ["justification"]]
    if code == "judgment_key_changed":
        return "correct_answer_and_evidence", [["judgment"], ["justification"]]
    if code == "judgment_opportunity_unresolved":
        return "replace_opportunity", None
    if code == "invalid_judgment_proposition":
        return "rewrite_judgment_proposition", [["prompt"]]
    if code == "opportunity_answer_changed" and record["stage"] == "answer_semantics":
        fields = [["prompt"]]
        if question.get("options") and observed["problem_field"] == "keyed_option":
            fields.append(["options", question["answer"]])
        if question.get("options") and observed["semantic_verdict"] == "ambiguous":
            fields.extend(
                ["options", option["ref"]] for option in question["options"]
                if option["ref"] != question["answer"]
            )
        return "restore_answer_in_context", fields
    if reference and code in {
        "review_reference", "review_ambiguous", "review_ambiguity", "review_unanswerable",
        "review_disagreement", "unapproved_reference",
    }:
        return "reconstruct_reference", None
    if len(field) == 2 and code in (
        "review_distractor", "review_distractors", "review_ambiguous", "review_ambiguity",
        "duplicate_distractor", "distractor_missing_from_passage",
    ):
        if (
            field[0] == "options" and (not reference or field[1] != question.get("answer"))
            and any(o["ref"] == field[1] for o in question.get("options", []))
        ):
            return "replace_distractor", [field]
    if question.get("options") and (
        code == "review_distractors" or reference and code == "review_distractor"
    ):
        fields = [
            ["options", option["ref"]] for option in question["options"]
            if option["ref"] != question["answer"]
        ]
        return "revise_distractors", fields
    if reference:
        return "reconstruct_reference", None
    if (
        code in {"opportunity_answer_changed", "review_disagreement"}
        and isinstance(observed, dict) and observed.get("approved_answer")
    ):
        return "restore_approved_choice", None
    if code in _PROMPT_DEFECTS:
        return "rewrite_prompt", [["prompt"]]
    if code in _EVIDENCE_DEFECTS or code == "invalid_reference" and "evidence" in record["path"]:
        evidence = ["judgment", "evidence"] if "judgment" in question else ["evidence"]
        return "correct_evidence", [evidence]
    if code == "review_disagreement":
        fields = (
            [["judgment"], ["justification"]] if "judgment" in question
            else [["answer"], ["evidence"]]
        )
        return "correct_answer_and_evidence", fields
    if code == "review_synthesis" or code == "synthesis_span":
        return "reconstruct_synthesis", None
    if code in {"review_leakage", "review_dependency", "cross_question_leakage"}:
        if isinstance(observed, dict) and observed.get("clue_slot") == question["slot"]:
            return "remove_answer_clue", [["prompt"], ["options"]]
        return "resolve_question_dependency", None
    if code == "review_difficulty":
        return "correct_reading_demand", None
    if code == "review_competency":
        return "regenerate_for_competency", None
    return "revise_question", None


def repair_feedback(defects, previous, slots, scope, assembly, index, *, namespace=None):
    """Use canonical rejection records to describe the affected question and field."""
    records = feedback_records(defects, previous["passages"], previous["questions"], index=index)
    planned = {q["slot"]: q for passage in slots for q in passage["questions"]}
    questions = _questions(previous, scope)
    for record in records:
        slot = record["entity"]
        if slot not in questions:
            continue
        question = questions[slot]
        observed = record["observed"]
        detail = observed if isinstance(observed, dict) else {}
        action, fields = _edit_rule(record, question)
        path = record["path"]
        if path[:2] == ["questions", slot]:
            path = path[2:]
        evidence = question.get("evidence") or question.get("judgment", {}).get("evidence")
        record.update(
            question_id=(
                assembly.questions[slot].public["id"] if assembly
                else identifier(namespace, "unit", slot)
            ),
            slot_id=slot,
            family=planned[slot]["family"],
            competency=planned[slot]["competency"],
            difficulty=planned[slot]["difficulty"],
            defective_field=path or ["question"],
            reviewer_explanation=detail.get("explanation") or detail.get("reason") or observed,
            supporting_evidence={
                "author": evidence or {
                    key: question[key] for key in ("expression", "referent", "additional_anchors")
                    if key in question
                },
                "independent": detail.get("reviewer_sentence_ids") or detail.get("anchors")
                or detail.get("evidence_identifiers") or [],
            },
            repair_action=action,
            editable_fields=fields,
            repair_scope=sorted(scope),
        )
        if path[:1] == ["options"] and len(path) == 2:
            record["option_id"] = path[1]
            record["rejected_content"] = next(
                (row["text"] for row in question.get("options", ()) if row["ref"] == path[1]),
                None,
            )
        elif path == ["prompt"]:
            record["rejected_content"] = question["prompt"]
        if "rejected_content" not in record:
            record["rejected_content"] = question
        record["immutable_fields"] += [
            "passage_version", "blueprint_version", "blueprint_hash", "competency", "difficulty",
            "unaffected_keys", "unaffected_evidence",
        ]
        if pins_answer(record):
            record["immutable_fields"] += ["approved_opportunity", "private_key"]
    return records


def pins_answer(record):
    return record.get("repair_action") in {
        "rewrite_judgment_proposition", "restore_answer_in_context",
    }


def pinned_answer_slots(records):
    return {row["slot_id"] for row in records if pins_answer(row)}


def semantic_repair_slots(records):
    return {
        row["slot_id"] for row in records if row.get("repair_action") == "restore_answer_in_context"
    }


def merge_feedback(before, after):
    return list({
        (row["stage"], row["code"], row["entity"], tuple(row["path"])): row
        for row in [*before, *after]
    }.values())


def _changed_fields(before, after):
    for key in sorted(before.keys() | after.keys()):
        if before.get(key) == after.get(key):
            continue
        if key == "options":
            left, right = before.get(key, []), after.get(key, [])
            if [option["ref"] for option in left] == [option["ref"] for option in right]:
                yield from (
                    ("options", old["ref"]) for old, new in zip(left, right, strict=True)
                    if old != new
                )
                continue
        if key == "judgment":
            yield from (
                ("judgment", field) for field in sorted(before[key].keys() | after[key].keys())
                if before[key].get(field) != after[key].get(field)
            )
            continue
        yield (key,)


def _allowed_paths(records):
    rules = [row.get("editable_fields") for row in records]
    if not rules or None in rules:
        return None
    return [("justification",), *(tuple(path) for rule in rules for path in rule)]


def _apply_changed_path(target, source, path):
    if len(path) == 1:
        key = path[0]
        if key in source:
            target[key] = source[key]
        else:
            target.pop(key, None)
        return
    if path[0] == "options" and len(path) == 2:
        ref = path[1]
        source_option = next(
            (option for option in source.get("options", ()) if option.get("ref") == ref), None,
        )
        if source_option is None:
            return
        options = list(target.get("options", ()))
        for index, option in enumerate(options):
            if option.get("ref") == ref:
                options[index] = source_option
                break
        else:
            options.append(source_option)
        target["options"] = options
        return
    if path[0] == "judgment" and len(path) == 2:
        field = path[1]
        judgment = dict(target.get("judgment") or {})
        if field in (source.get("judgment") or {}):
            judgment[field] = source["judgment"][field]
        else:
            judgment.pop(field, None)
        target["judgment"] = judgment
        return
    # Any deeper path is applied conservatively at its top-level field.
    key = path[0]
    if key in source:
        target[key] = source[key]


def project_edit_scope(before, after, scope, defects, records=None):
    """Keep only in-scope field changes and preserve protected answer data."""
    old, new = _questions(before, scope), _questions(after, scope)
    projected = {question["slot"]: question for question in after.get("questions", ())}
    ignored_changes = []
    for slot in sorted(scope):
        if slot not in old or slot not in new:
            continue
        records_for_slot = [
            row for row in defects
            if row.get("slot_id") == slot and row["code"] not in {
                "refinement_scope", "refinement_unchanged",
            }
        ]
        allowed = _allowed_paths(records_for_slot)
        candidate = new[slot]
        if allowed is None:
            result = dict(candidate)
        else:
            result = dict(old[slot])
            for path in _changed_fields(old[slot], candidate):
                if any(path[:len(prefix)] == prefix for prefix in allowed):
                    _apply_changed_path(result, candidate, path)
                else:
                    ignored_changes.append({"slot": slot, "field": list(path)})
        if any(pins_answer(row) for row in records_for_slot):
            old_question, new_question = old[slot], result
            for protected in (("answer",), ("normalization",), ("judgment", "answer")):
                old_value = old_question
                for part in protected:
                    old_value = old_value.get(part) if isinstance(old_value, dict) else None
                if protected == ("judgment", "answer"):
                    if isinstance(old_question.get("judgment"), dict):
                        if new_question.get("judgment", {}).get("answer") != old_value:
                            ignored_changes.append({"slot": slot, "field": list(protected)})
                            judgment = dict(new_question.get("judgment") or {})
                            judgment["answer"] = old_value
                            new_question["judgment"] = judgment
                elif new_question.get(protected[0]) != old_value:
                    ignored_changes.append({"slot": slot, "field": list(protected)})
                    if protected[0] in old_question:
                        new_question[protected[0]] = old_value
                    else:
                        new_question.pop(protected[0], None)
        projected[slot] = result
    if records is not None and ignored_changes:
        records.append({"code": "refinement_ignored_fields",
                        "changes": ignored_changes})
    return {**after, "questions": [
        projected.get(question.get("slot"), question) for question in after.get("questions", ())
    ]}


def enforce_edit_scope(before, after, scope, defects):
    """Compare actual changes to the repair plan; answer pins remain blocking."""
    old, new = _questions(before, scope), _questions(after, scope)
    for slot in sorted(scope):
        records = [
            row for row in defects
            if row.get("slot_id") == slot and row["code"] not in {
                "refinement_scope", "refinement_unchanged",
            }
        ]
        if not any(pins_answer(row) for row in records):
            continue
        for path in _changed_fields(old[slot], new[slot]):
            if path in {("answer",), ("normalization",), ("judgment", "answer")}:
                raise DraftFailure(Defect(
                    "refinement", "refinement_scope", slot, path=("questions", slot, *path),
                    expected="Preserve the frozen private answer and normalization.",
                ))


def fingerprint(value):
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def _questions(draft, scope):
    return {q["slot"]: q for q in draft["questions"] if q["slot"] in scope} if draft else {}


def _content(question):
    content = {key: value for key, value in question.items() if key != "justification"}
    # Exact answer and citation changes, including casing, can correct a defect.
    prompt = question["prompt"]
    content["prompt"] = normal(prompt, punctuation=".!?")
    if "judgment" in question and not judgment_proposition(prompt):
        content["prompt"] = normal(prompt)
    return content


def changed_questions(before, after, scope):
    old, new = _questions(before, scope), _questions(after, scope)
    return sorted(
        slot for slot in old if slot in new and _content(old[slot]) != _content(new[slot])
    )


def attempt_version(before, after, scope, output_hash):
    return {
        "scope": sorted(scope),
        "before": _questions(before, scope),
        "after": _questions(after, scope),
        "output_fingerprint": output_hash,
        "changed_questions": changed_questions(before, after, scope),
    }


def _defect_key(record):
    # Paths and wording may change when the same educational defect is restated.
    code = {
        "review_ambiguity": "review_ambiguous",
        "review_answerability": "review_unanswerable",
    }.get(record["code"], record["code"])
    field = record.get("path", [])[2:]
    option = field[1] if (
        code != "opportunity_answer_changed" and len(field) == 2 and field[0] == "options"
    ) else None
    return record["stage"], code, record.get("entity"), option


def record_rejection(history, version, previous_defects, current_defects, *, stall_limit):
    """Stop when the same question defect survives two consecutive repair attempts."""
    prior = {_defect_key(row): row for row in previous_defects}
    current = {_defect_key(row): row for row in current_defects}
    if not version.get("installed", True) or not version["after"] or all(
        row["code"] == "refinement_unchanged" for row in current_defects
    ):
        # An unusable response leaves the original defects in the trusted draft.
        current = prior | current
    persisted = prior.keys() & current.keys()
    severity = {"blocking": 2, "major": 1, "advisory": 0}
    improved = {
        key[2] for key in prior.keys() - current.keys()
        if not any(k[2] == key[2] for k in current.keys() - prior.keys())
    } | {
        key[2] for key in persisted
        if severity.get(current[key].get("severity"), 2)
        < severity.get(prior[key].get("severity"), 2)
    }
    # Resolution of a different defect on the same slot counts as progress.
    # Wording changes alone cannot clear an independently confirmed defect.
    previous_stalls = {
        tuple(row["defect"]): row["count"] for row in (history[-1]["stalls"] if history else ())
    }
    stalls = [
        {"defect": list(key), "count": previous_stalls.get(key, 0) + 1}
        for key in prior if key in persisted and key[2] in version["scope"]
        and key[2] not in improved
    ]
    output_hash = version["output_fingerprint"]
    entry = {
        **version,
        "defects": current_defects,
        "persisted_defects": [current[key] for key in prior if key in persisted],
        "new_defects": [current[key] for key in current if key not in prior],
        "identical_output": bool(output_hash) and any(
            row["output_fingerprint"] == output_hash for row in history
        ),
        "immutable_change": any(row["code"] == "refinement_scope" for row in current_defects),
        "stalls": stalls,
        "unresolved": [
            current[tuple(row["defect"])] for row in stalls if row["count"] >= stall_limit
        ],
    }
    history.append(entry)
    return entry["unresolved"]
