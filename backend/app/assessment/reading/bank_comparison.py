"""Collect and resolve contextual comparisons before the bank write lock."""

from dataclasses import dataclass
from itertools import product

from . import attempt_log, semantic_review
from .compatibility import compatible_pair, pair_identity, pair_signals, requires_pair_review
from .contracts import PublicModule
from .defects import Defect, DraftFailure, FailureCategory
from .duplicates import NEAR_THRESHOLD, content_hash, global_comparison, passage_comparisons
from .refinement import fingerprint

BATCH_SIZE = 3


@dataclass(frozen=True)
class Comparison:
    identity: str | tuple[str, str]
    left: dict
    right: dict
    signals: dict
    hashes: tuple
    independence: bool

    def request(self, ref):
        return {
            "comparison": ref, "left": self.left, "right": self.right,
            "signals": self.signals, "check_independence": self.independence,
            "check_duplication": len(self.hashes) == 1,
        }


def bank_row(candidate):
    return {
        "public_module": candidate.public.model_dump(),
        "frozen_keys": [
            {"unit_id": key.unit_id, "answer": key.answer} for key in candidate.private_answers
        ],
    }


def accepted_rows(db, language):
    return db.execute(
        """SELECT status, public_module, frozen_keys, semantic_clusters, duplicate_checks
           FROM reading_modules WHERE language=%s AND accepted_at IS NOT NULL
           ORDER BY accepted_at DESC, id""",
        (language,),
    ).fetchall()


def _hash_pair(left, right):
    return tuple(sorted((content_hash(left.text), content_hash(right.text))))


def _snapshot(current, archived):
    return fingerprint([pair_identity(current), sorted(pair_identity(row) for row in archived)])


def _context_reports(provenance, current, archived):
    source = pair_identity(current)
    reports = provenance.get("pair_reviews", {})
    return {
        identity: report for row in archived
        if (identity := pair_identity(row)) in reports
        and (report := reports[identity]).get("source") == source
    }


def _verdicts(provenance, reports):
    verdicts = {
        tuple(row["hashes"]): row["duplication"]
        for row in provenance.get("passage_semantic_verdicts", ())
    }
    disagreements = []
    contextual: dict[tuple[str, ...], set[str]] = {}
    for report in reports.values():
        if not (hashes := report.get("hashes")) or len(hashes) != 1:
            continue
        identity = tuple(hashes[0])
        contextual.setdefault(identity, set()).add(report["duplication"])
    for identity, values in contextual.items():
        verdict = (
            "duplicate" if "duplicate" in values else
            "unresolved" if "unresolved" in values else "distinct"
        )
        if len(values) > 1:
            disagreements.append({
                "hashes": list(identity), "contextual_reviews": sorted(values),
                "resolution": verdict,
            })
        prior = verdicts.get(identity)
        if prior and prior not in {verdict, "unresolved"}:
            disagreements.append({
                "hashes": list(identity), "passage_review": prior,
                "contextual_review": verdict, "resolution": "contextual_review",
            })
        verdicts[identity] = verdict
    return verdicts, disagreements


def duplicate_verdicts(provenance, candidate=None, archived=()):
    reports = (
        _context_reports(provenance, bank_row(candidate), archived) if candidate is not None
        else provenance.get("pair_reviews", {})
    )
    return _verdicts(provenance, reports)[0]


def comparison_plan(candidate, counterpart, archived, provenance, *, global_review):
    current = bank_row(candidate)
    current["semantic_clusters"] = global_review.get("clusters", [])
    originals = [PublicModule.model_validate(row["public_module"]) for row in archived]
    if any(pair[0] == pair[1] for _, _, pair, _ in passage_comparisons(
        candidate.public, originals,
    )):
        return [], set(), [], {}, []

    others = {pair_identity(row): row for row in ([counterpart] if counterpart else []) + archived}
    reports = _context_reports(provenance, current, others.values())
    # Pending jobs have to be recomputed against the same immutable identities at approval.
    prior_required = set(provenance.get("pending_pair_comparisons", ())) | reports.keys()
    required_counterpart = pair_identity(counterpart) if counterpart else None
    pairs = []
    covered = set()
    required = set()
    pending = []
    for identity, other in others.items():
        if identity != required_counterpart and (
            other.get("status", "accepted") != "accepted"
            or other["public_module"]["blueprint_id"] == candidate.public.blueprint_id
            or other["public_module"]["blueprint_version"] != candidate.public.blueprint_version
        ):
            continue
        signals = pair_signals(current, other)
        if signals["exact_passage"] or not (
            identity == required_counterpart or identity in prior_required
            or requires_pair_review(signals)
        ):
            continue
        module = PublicModule.model_validate(other["public_module"])
        hashes = tuple(sorted({
            _hash_pair(a, b) for a, b in product(candidate.public.passages, module.passages)
        }))
        required.update(hashes)
        if len(hashes) == 1:
            covered.update(hashes)
        report = reports.get(identity)
        if (
            report and report.get("hashes") == [list(pair) for pair in hashes]
            and report["independence"] != "unresolved"
            and (len(hashes) != 1 or report["duplication"] != "unresolved")
        ):
            continue
        pending.append(identity)
        pairs.append(Comparison(
            identity, bank_row(candidate),
            {key: other[key] for key in ("public_module", "frozen_keys")},
            signals, hashes, True,
        ))

    verdicts, disagreements = _verdicts(provenance, reports)
    duplicates = {}
    comparison_originals = originals
    if counterpart and all(pair_identity(row) != required_counterpart for row in archived):
        comparison_originals = [
            *originals, PublicModule.model_validate(counterpart["public_module"]),
        ]
    for a, b, identity, score in passage_comparisons(candidate.public, comparison_originals):
        if score >= NEAR_THRESHOLD or global_review.get("duplicate"):
            required.add(identity)
        if (
            identity in required and identity not in covered
            and verdicts.get(identity, "unresolved") == "unresolved"
        ):
            duplicates[identity] = Comparison(
                identity, a.model_dump(), b.model_dump(), {"similarity": score},
                (identity,), False,
            )
    # Review the requested delivery counterpart before other contextual jobs.
    pairs.sort(key=lambda pair: pair.identity != required_counterpart)
    return [*duplicates.values(), *pairs], required, pending, verdicts, disagreements


def approval_comparisons(candidate, counterpart, archived, provenance, semantic):
    global_review = provenance.get("global_semantic_review", {})
    if semantic is not None and global_review.get("fingerprint") != _snapshot(
        bank_row(candidate), archived,
    ):
        global_review = {"status": "stale"}
    _, required, pending, verdicts, disagreements = comparison_plan(
        candidate, counterpart, archived, provenance, global_review=global_review,
    )
    return {
        "global_review": global_review, "required": required, "pending_pairs": pending,
        "verdicts": verdicts, "disagreements": disagreements,
    }


def review_bank(db, candidate, counterpart, provenance, ask, room, *, semantic=None,
                checkpoint=lambda: None):
    current = bank_row(candidate)
    current_identity = pair_identity(current)
    archived = accepted_rows(db, candidate.public.language)
    originals = [PublicModule.model_validate(row["public_module"]) for row in archived]
    if any(pair[0] == pair[1] for _, _, pair, _ in passage_comparisons(
        candidate.public, originals,
    )):
        return  # The locked bank check will reject an exact duplicate.
    global_review = provenance.get("global_semantic_review", {})
    if semantic is not None:
        snapshot = _snapshot(current, archived)
        if global_review.get("fingerprint") != snapshot or global_review["status"] != "executed":
            global_review = {
                **global_comparison(candidate.public, originals, semantic), "fingerprint": snapshot,
            }
            provenance["global_semantic_review"] = global_review
            attempt_log.record(
                semantic_review.PASSAGES, "global-semantic-result", data=global_review,
            )
            checkpoint()

    comparisons, _, pending, _, disagreements = comparison_plan(
        candidate, counterpart, archived, provenance, global_review=global_review,
    )
    provenance["pending_pair_comparisons"] = pending
    duplicate_reports = provenance.setdefault("passage_semantic_verdicts", [])
    pair_reports = provenance.setdefault("pair_reviews", {})
    for comparison in comparisons:
        score = comparison.signals.get(
            "similarity", comparison.signals.get("passage_similarity", 0),
        )
        if score >= NEAR_THRESHOLD:
            attempt_log.record(semantic_review.PASSAGES, "lexical-overlap-warning", data={
                "hashes": comparison.hashes, "similarity": score, "threshold": NEAR_THRESHOLD,
            })
    for start in range(0, len(comparisons), BATCH_SIZE):
        batch = comparisons[start:start + BATCH_SIZE]
        by_ref = {f"p-{i}": row for i, row in enumerate(batch, 1)}
        failure = None
        verdicts = {}
        try:
            if not room(1):
                raise DraftFailure(Defect("budget", "call_budget"))
            response = ask(semantic_review.PassageReview, {
                "segment": semantic_review.PASSAGES,
                "comparisons": [row.request(ref) for ref, row in by_ref.items()],
            })
        except DraftFailure as exc:
            failure = str(exc)
        else:
            verdicts, invalid = semantic_review.batch_verdicts(
                response, semantic_review.PassageVerdict, "comparison", by_ref,
                lambda ref, row: (
                    row.explanation.strip()
                    and (row.independence != "not_requested") == by_ref[ref].independence
                ),
            )
            if invalid:
                failure = "semantic_review_contract"

        for ref, comparison in by_ref.items():
            verdict = verdicts.get(ref)
            report = {
                "duplication": (
                    verdict.duplication if verdict and len(comparison.hashes) == 1 else "unresolved"
                ),
                "independence": verdict.independence if verdict else "unresolved",
                "explanation": verdict.explanation if verdict else failure,
                "signals": comparison.signals,
            }
            if comparison.independence:
                hashes = [list(pair) for pair in comparison.hashes]
                previous = pair_reports.get(comparison.identity, {})
                if previous.get("source") == current_identity and previous.get("hashes") == hashes:
                    blocking_values = (("duplication", "duplicate"), ("independence", "dependent"))
                    for field, blocking in blocking_values:
                        stored = previous[field]
                        if stored != "unresolved" and report[field] != stored:
                            resolved = blocking if report[field] == blocking else stored
                            if report[field] != "unresolved":
                                attempt_log.record(
                                    semantic_review.PASSAGES, "semantic-pair-disagreement",
                                    data={"comparison": comparison.identity, "field": field,
                                          "stored": stored, "received": report[field],
                                          "resolution": resolved},
                                )
                            report[field] = resolved
                pair_reports[comparison.identity] = {
                    **report, "source": current_identity, "hashes": hashes,
                }
                if report["independence"] != "unresolved" and (
                    len(comparison.hashes) != 1 or report["duplication"] != "unresolved"
                ):
                    pending.remove(comparison.identity)
            else:
                duplicate_reports.append({**report, "hashes": list(comparison.identity)})
            attempt_log.record(
                semantic_review.PASSAGES, "semantic-passage-verdict",
                data={**report, "comparison": comparison.identity},
            )
        checkpoint()
        if failure and failure != "semantic_review_contract":
            break

    # Multi-passage contextual reviews verify module independence. Duplication is derived
    # only from individual passage comparisons.
    verdicts, current_disagreements = _verdicts(
        provenance, _context_reports(provenance, current, archived + (
            [counterpart] if counterpart else []
        )),
    )
    for report in pair_reports.values():
        hashes = report.get("hashes", ())
        if report["source"] == current_identity and len(hashes) > 1:
            values = {verdicts.get(tuple(pair), "unresolved") for pair in hashes}
            report["duplication"] = (
                "duplicate" if "duplicate" in values else
                "unresolved" if "unresolved" in values else "distinct"
            )
    for disagreement in [*disagreements, *current_disagreements]:
        attempt_log.record(semantic_review.PASSAGES, "semantic-duplicate-disagreement",
                           data=disagreement)
    checkpoint()


def check_counterpart(candidate, counterpart, provenance):
    if not counterpart:
        return
    row = bank_row(candidate)
    row["duplicate_checks"] = {"pair_reviews": provenance.get("pair_reviews", {})}
    signals = pair_signals(row, counterpart)
    verdict = row["duplicate_checks"]["pair_reviews"].get(pair_identity(counterpart), {})
    if verdict.get("source") != pair_identity(row):
        verdict = {}
    if signals["exact_passage"] or not compatible_pair(row, counterpart) or not verdict:
        unresolved = not signals["exact_passage"] and (
            not verdict or "unresolved" in (verdict["independence"], verdict["duplication"])
        )
        raise DraftFailure(Defect(
            "compatibility", "pair_review_unresolved" if unresolved else "incompatible_pair",
            "module", observed={"signals": signals, "verdict": verdict},
            category=FailureCategory.EXECUTION if unresolved else FailureCategory.EDUCATIONAL,
        ))
