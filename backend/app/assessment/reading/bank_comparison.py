"""Collect and resolve contextual comparisons before the bank write lock."""

from dataclasses import dataclass

from . import attempt_log, semantic_review
from .compatibility import compatible_pair, pair_identity, pair_signals, requires_pair_review
from .contracts import PublicModule
from .defects import Defect, DraftFailure, FailureCategory
from .duplicates import NEAR_THRESHOLD, content_hash, passage_comparisons

BATCH_SIZE = 3


@dataclass(frozen=True)
class Comparison:
    identity: str | tuple[str, str]
    left: dict
    right: dict
    signals: dict
    independence: bool

    def request(self, ref):
        return {
            "comparison": ref, "left": self.left, "right": self.right,
            "signals": self.signals, "check_independence": self.independence,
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


def duplicate_verdicts(provenance, candidate=None, archived=()):
    verdicts = {
        tuple(row["hashes"]): row["duplication"]
        for row in provenance.get("passage_semantic_verdicts", ())
        if row["duplication"] != "unresolved"
    }
    reports = provenance.get("pair_reviews", {})
    if not reports or candidate is None or len(candidate.public.passages) != 1:
        return verdicts
    source = pair_identity(bank_row(candidate))
    left = content_hash(candidate.public.passages[0].text)
    for row in archived:
        right = PublicModule.model_validate(row["public_module"])
        report = reports.get(pair_identity(row), {})
        if (
            len(right.passages) == 1 and report.get("source") == source
            and report.get("duplication") == "duplicate"
        ):
            identity = tuple(sorted((left, content_hash(right.passages[0].text))))
            verdicts[identity] = "duplicate"
    return verdicts


def review_bank(db, candidate, counterpart, provenance, ask, room):
    current = bank_row(candidate)
    current_identity = pair_identity(current)
    archived = accepted_rows(db, candidate.public.language)
    originals = [PublicModule.model_validate(row["public_module"]) for row in archived]
    duplicate_reports = provenance.setdefault("passage_semantic_verdicts", [])
    pair_reports = provenance.setdefault("pair_reviews", {})
    known = duplicate_verdicts(provenance)
    duplicates = {}
    for a, b, identity, score in passage_comparisons(candidate.public, originals):
        if identity[0] == identity[1]:
            return  # The locked bank check will reject an exact duplicate.
        if score >= NEAR_THRESHOLD and identity not in known:
            attempt_log.record(semantic_review.PASSAGES, "lexical-overlap-warning", data={
                "passage_ids": [a.id, b.id], "similarity": score, "threshold": NEAR_THRESHOLD,
            })
            duplicates[identity] = Comparison(
                identity, a.model_dump(), b.model_dump(), {"similarity": score}, False,
            )
    required = pair_identity(counterpart) if counterpart else None
    pairs = {}
    for other in ([counterpart] if counterpart else []) + archived:
        if (
            other.get("status", "accepted") != "accepted"
            or other["public_module"]["blueprint_id"] == candidate.public.blueprint_id
            or other["public_module"]["blueprint_version"] != candidate.public.blueprint_version
        ):
            continue
        identity = pair_identity(other)
        if identity in pairs or (
            identity in pair_reports and pair_reports[identity]["source"] == current_identity
            and pair_reports[identity]["independence"] != "unresolved"
            and pair_reports[identity]["duplication"] != "unresolved"
        ):
            continue
        signals = pair_signals(current, other)
        if signals["exact_passage"]:
            continue
        if identity == required or requires_pair_review(signals):
            pairs[identity] = Comparison(
                identity, current,
                {key: other[key] for key in ("public_module", "frozen_keys")},
                signals, True,
            )

    # Passage admission is mandatory. The requested delivery counterpart comes next.
    comparisons = [*duplicates.values(), *pairs.values()]
    provenance["pending_pair_comparisons"] = list(pairs)
    for start in range(0, len(comparisons), BATCH_SIZE):
        batch = comparisons[start:start + BATCH_SIZE]
        by_ref = {f"p-{i}": row for i, row in enumerate(batch, 1)}
        failure = None
        try:
            if not room(1):
                raise DraftFailure(Defect("budget", "call_budget"))
            response = ask(semantic_review.PassageReview, {
                "segment": semantic_review.PASSAGES,
                "comparisons": [row.request(ref) for ref, row in by_ref.items()],
            })
            verdicts = {row.comparison: row for row in response.verdicts}
            if (
                len(verdicts) != len(response.verdicts) or verdicts.keys() != by_ref.keys()
                or any(
                    not row.explanation.strip()
                    or (row.independence == "not_requested") == by_ref[ref].independence
                    for ref, row in verdicts.items()
                )
            ):
                raise DraftFailure(Defect(
                    semantic_review.PASSAGES, "semantic_review_contract",
                    category=FailureCategory.CONTRACT,
                ))
        except DraftFailure as exc:
            failure = str(exc)
            verdicts = {}
        for ref, comparison in by_ref.items():
            verdict = verdicts.get(ref)
            report = {
                "duplication": verdict.duplication if verdict else "unresolved",
                "independence": verdict.independence if verdict else "unresolved",
                "explanation": verdict.explanation if verdict else failure,
                "signals": comparison.signals,
            }
            if isinstance(comparison.identity, str):
                pair_reports[comparison.identity] = {**report, "source": current_identity}
                if "unresolved" not in (report["independence"], report["duplication"]):
                    provenance["pending_pair_comparisons"].remove(comparison.identity)
            else:
                duplicate_reports.append({**report, "hashes": list(comparison.identity)})
            attempt_log.record(
                semantic_review.PASSAGES, "semantic-passage-verdict",
                data={**report, "comparison": comparison.identity},
            )
        if failure:
            # Leave every undispatched candidate visible as unresolved in the locked check.
            break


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
