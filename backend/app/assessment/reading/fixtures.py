"""Synthetic reading modules for development and tests."""

from random import Random
from string import ascii_lowercase
from typing import Any

from app.assessment.reading.contracts import ReviewQuality
from app.assessment.reading.profiles import is_weighted
from app.assessment.reading.text import word_count
from app.assessment.text_ai.configuration import ProviderError

ENGLISH = (
    "At first, the application arrived in a sealed envelope that someone left by the main door.",
    "Several neighbours hoped to share the equipment, although the old timetable made that hard.",
    "The night staff disagreed with the decision and asked the director to leave the gate open.",
    "When the rain stopped, the younger volunteers carried every box back inside.",
    "People agreed to keep detailed records and come back before the end of the month.",
    "One director worried that changing the entrance would make the building harder to find.",
    "The group met without a formal chair, since nobody had offered to lead the discussion.",
    "After lunch, visitors could examine the notes next to the window near the staircase.",
    "The manager cancelled the appointment and put the newspapers back on their original shelf.",
    "Someone suggested putting the sign on the corner, where the afternoon sun would reach it.",
    "During the second visit, each child received a card with a picture of the garden.",
    "A month earlier, these changes would have seemed impossible to everyone in the room.",
    "The new assistant was patient with callers and always let them explain what had happened.",
    "Once the shelves were empty, people brought the books down to the tram stop together.",
    "Older visitors wanted a bench beside the water so they could rest during the walk.",
    "Before the holidays, the committee asked residents to write one observation on a postcard.",
)

C1_PROSE = (
    "A sheltered marina often disguises the force of a swell moving beneath its pontoons.",
    "Buoys remain useful after sunset because reflective panels catch a flashlight beam.",
    "At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull.",
    "A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water.",
    "The sandbank shifts south after storms, closing a channel that once reached the estuary.",
    "During a neap tide, a shallow inlet may stay calm while the narrows become turbulent.",
    "When the harbor mouth silts up, commercial crews follow a route marked by paired beacons.",
    "Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk.",
)


def blind_draft(draft, *, public=None, disagreement=False):
    source = draft.model_dump()
    passage = source["passages"][0]
    groups = {group["ref"]: group["options"] for group in passage["groups"]}
    synthesis = {
        row["slot"] for row in public["questions"] if row["competency"] == "R09"
    } if public is not None else {"q-a-10"}  # The manually authored B2 benchmark.
    reviews = []
    for question in source["questions"]:
        family = question["family"]
        review = {"family": family, "question": question["slot"],
                  "explanation": "Synthetic fixture evidence supports this response."}
        if family in ("TRUE_FALSE_NOT_GIVEN", "YES_NO_NOT_GIVEN"):
            review["judgment"] = question["judgment"]
        elif family == "REFERENCE_IDENTIFICATION":
            review.update(
                answer=question["answer"],
                evidence={
                    "kind": "text",
                    "anchors": [
                        question["expression"],
                        question["referent"],
                        *question["additional_anchors"],
                    ],
                },
            )
        else:
            answer = question["answer"]
            review.update(
                answer=answer[0] if isinstance(answer, list) else answer,
                evidence=question["evidence"],
            )
        answer = review["judgment"]["answer"] if "judgment" in review else review["answer"]
        options = question.get("options", groups.get(question.get("group"), []))
        refs = [row["ref"] for row in options]
        if family in ("TRUE_FALSE_NOT_GIVEN", "YES_NO_NOT_GIVEN"):
            refs = ["TRUE", "FALSE"] if family == "TRUE_FALSE_NOT_GIVEN" else ["YES", "NO"]
            refs.append("NOT_GIVEN")
        review["option_evaluations"] = [
            {
                "option": ref,
                "support": "supported" if ref == answer else "contradicted",
                "defensible": ref == answer,
                "partially_correct": False,
                "ambiguous": False,
                "explanation": f"Synthetic fixture verdict for option {ref}.",
            }
            for ref in refs
        ]
        if question["slot"] in synthesis:
            paragraphs = dict.fromkeys(
                anchor["paragraph"] for anchor in review["evidence"]["anchors"]
            )
            review["synthesis"] = {
                "requires_combination": True,
                "contributions": [
                    {"paragraph": ref, "contribution": f"Synthetic contribution from {ref}."}
                    for ref in paragraphs
                ],
                "explanation": "Synthetic fixture combines the specified contributions.",
            }
        reviews.append(review)
    if disagreement:
        choice = next(
            (q for q in draft.model_dump()["questions"] if q["family"] == "MULTIPLE_CHOICE"), None
        )
        if choice:
            review = next(r for r in reviews if r["question"] == choice["slot"])
            review["answer"] = next(
                o["ref"] for o in choice["options"] if o["ref"] != review["answer"]
            )
            for row in review["option_evaluations"]:
                row["defensible"] = row["option"] == review["answer"]
                row["support"] = "supported" if row["defensible"] else "contradicted"
        else:
            reviews[0] = {
                "family": "UNSOLVED",
                "question": reviews[0]["question"],
                "reason": "ambiguous",
                "explanation": "Synthetic disagreement case.",
            }
    return {
        "units": reviews,
        "quality": dict.fromkeys(ReviewQuality.model_fields, True),
        "findings": [],
    }


def timed_draft(data):
    """Local schema exercise only. Unique records keep technical fixtures distinct."""
    from .authoring import Generation
    from .contracts import EXTRACTIVE, MATCHING

    rng = Random(data["_candidate_id"])
    passages = []
    questions = []
    for slot in data["slots"]:
        advanced = slot["band"] == "C1"
        antecedent = "The anchors" if advanced else "The register"
        expression = "They" if advanced else "It"
        distractors = (
            ["The ropes", "the sails", "the oars"] if advanced else
            ["The cabinet", "the ledger", "the noticeboard"]
        )
        count = slot["paragraphs"]["max"]
        refs = ascii_lowercase[:count]
        prefix = f"site-{rng.randrange(10**8)}"
        positions = [i % count for i in range(len(slot["questions"]))]
        if is_weighted(data.get("skill_version")):
            for i, question in enumerate(slot["questions"]):
                if question["difficulty"] == "A1":
                    positions[i] = 0
                elif question["family"] == "REFERENCE_IDENTIFICATION":
                    positions[i] = 1

        def fragment(i):
            return f"{prefix}-{i:02d}"

        paragraphs = []
        for j, ref in enumerate(refs):
            words = [fragment(i) for i, position in enumerate(positions) if position == j]
            verb = "hold markers" if advanced else "lists"
            text = f"{antecedent} {verb} " + ", ".join(words or [fragment(j)]) + "."
            if j == 1:
                text += (
                    " They are sunk. The ropes and the sails are dry, and the oars are ready."
                    if advanced else
                    " It is open. The cabinet and the ledger are locked, and "
                    "the noticeboard is covered."
                )
            target = round(slot["words"]["target"] / count)
            sentences = C1_PROSE if advanced else ENGLISH
            if j == 1 and not advanced:
                sentences = tuple(s for s in sentences if "it" not in s.lower().rstrip(".").split())
            while word_count(text) + 18 <= target:
                num = rng.randrange(10000000)
                sentence = rng.choice(sentences)
                text += f" {num}: {sentence}"
            remaining = target - word_count(text)
            if remaining > 0:
                text += " " + " ".join(str(rng.randrange(10000000)) for _ in range(remaining))
            paragraphs.append(dict(ref=ref, text=text))
        groups = []
        for g in slot["groups"]:
            options = []
            if g["family"] == "MATCHING_INFORMATION":
                options = [dict(ref=r, text=r.upper()) for r in refs]
            elif g["family"] in MATCHING:
                options = [dict(ref=r, text=f"Option {r}") for r in "abcd"]
            groups.append(
                dict(
                    ref=g["ref"],
                    options=options,
                    reuse=g["family"] not in {"MATCHING_HEADINGS", "MATCHING_SENTENCE_ENDINGS"},
                    instructions="Complete the task.",
                    headers=["Site", "Code"] if g["family"] == "TABLE_COMPLETION" else [],
                )
            )
        passages.append(dict(slot=slot["slot"], title=prefix, paragraphs=paragraphs, groups=groups))
        for i, q in enumerate(slot["questions"]):
            family = q["family"]
            ref = refs[positions[i]]
            anchor = dict(paragraph=ref, text=fragment(i))
            anchors = [anchor]
            if q["competency"] in {"R01", "R09"}:
                other = paragraphs[(i + 2) % count]
                anchors.append(dict(paragraph=other["ref"], text=other["text"].split(".")[0]))
            evidence = dict(kind="text", anchors=anchors)
            prompt = f"What detail is given in the text at number {i + 1}?"
            prompt = f"What {prefix} detail appears at number {i + 1}?"
            item: dict[str, Any] = dict(
                slot=q["slot"], family=family, prompt=prompt, justification="Fixture"
            )
            if family in ("YES_NO_NOT_GIVEN", "TRUE_FALSE_NOT_GIVEN"):
                item.update(
                    judgment=dict(
                        answer="YES" if family.startswith("YES") else "TRUE", evidence=evidence
                    )
                )
            elif family == "REFERENCE_IDENTIFICATION":
                item.update(
                    candidate_id="ref-register",
                    expression=dict(paragraph="b", text=expression),
                    referent=dict(paragraph="b", text=antecedent),
                    additional_anchors=[],
                    answer="a",
                    options=[dict(ref=key, text=text) for key, text in
                             zip("abcd", [antecedent, *distractors], strict=True)],
                )
            elif family in EXTRACTIVE:
                if family != "SHORT_ANSWER":
                    item["prompt"] += (" | " if family == "TABLE_COMPLETION" else " ") + "___"
                item.update(
                    answer=[fragment(i)],
                    normalization=dict(ignore_case=True, surrounding_punctuation=""),
                    evidence=evidence,
                )
            elif family in MATCHING:
                item.update(
                    group=q["group"],
                    answer=ref if family == "MATCHING_INFORMATION" else "abcd"[i % 4],
                    evidence=evidence,
                )
                if family == "MATCHING_HEADINGS":
                    item.update(paragraph=ref)
            else:
                item.update(
                    options=[dict(ref=r, text=f"Option {r}") for r in "abcd"],
                    answer="a",
                    evidence=evidence,
                )
            questions.append(item)
    return Generation.model_validate(
        dict(passages=passages, questions=questions, rationale="Offline fixture")
    )


class ReadingFixture:
    """Pair a deterministic synthetic draft with its synthetic test review."""

    def __init__(self) -> None:
        self.draft: Any = None

    def complete(self, operation, data):
        if operation == "review":
            if self.draft is None:
                raise ProviderError("configuration", "fixture")
            review = blind_draft(self.draft, public=data["public"])
            return review
        if operation == "refine":
            return {"questions": {
                question["slot"]: question for question in data["previous_draft"]["questions"]
                if question["slot"] in data["repair_scope"]
            }}
        from . import preflight

        if data.get("segment") == preflight.PLANNING:
            if data.get("reference_repairs"):
                return {"passage_version": data["passage_version"], "repairs": []}
            draft = timed_draft(data)
            sentences = data["sentence_index"]
            rows, candidates = [], []
            items = draft.model_dump()["questions"]
            for slot, item in zip(data["slot_requirements"], items, strict=True):
                if item["family"] == "REFERENCE_IDENTIFICATION":
                    ids = [s["id"] for s in sentences if s["paragraph"] == "b"][:3]
                    sentence = next(s for s in sentences if s["id"] == ids[1])
                    text = item["expression"]["text"]
                    start = sentence["start"] + max(0, sentence["text"].find(text))
                    candidates.append({
                        "id": item["candidate_id"], "slot": item["slot"],
                        "reference_type": "pronoun",
                        "target": {
                            **item["expression"], "sentence_id": ids[1],
                            "start": start, "end": start + len(text),
                        },
                        "antecedent": {**item["referent"], "sentence_id": ids[0]},
                        "context_sentence_ids": ids,
                        "grammatical_explanation": "The pronoun resumes the preceding subject.",
                        "distractors": [{
                            "text": o["text"],
                            "initial_plausibility": "A competing object in the same scene.",
                            "shared_features": "Agreement and a role in the same scene.",
                            "elimination": "The last sentence gives this object a different state.",
                            "evidence_sentence_ids": ids[2:],
                        } for o in item["options"] if o["ref"] != item["answer"]],
                    })
                else:
                    evidence = item.get("judgment", item)["evidence"]
                    ids = [
                        next(sentence["id"] for sentence in sentences
                             if sentence["paragraph"] == anchor["paragraph"]
                             and anchor["text"] in sentence["text"])
                        for anchor in evidence["anchors"]
                    ]
                rows.append({
                    "slot": slot["slot"], "feasible": True, "evidence_sentence_ids": ids,
                    "rationale": "Synthetic fixture has evidence for the assigned operation.",
                })
            return {
                "passage_version": data["passage_version"], "slots": rows,
                "reference_candidates": candidates, "coherence_issue": None,
            }
        if data.get("segment") == preflight.REVIEW:
            antecedent = "The anchors" if data["slots"][0]["band"] == "C1" else "The register"
            sentence_id = next(s["id"] for s in data["sentence_index"] if s["paragraph"] == "b")
            return {
                "passage_version": data["passage_version"],
                "verdicts": [{
                    "id": item["id"], "verdict": "unique",
                    "resolved_antecedent": {
                        "paragraph": "b", "sentence_id": sentence_id, "text": antecedent,
                    },
                    "explanation": "The pronoun resumes the preceding subject.",
                    "distractors": [{
                        "option_id": option["option_id"], "grammatically_compatible": True,
                        "semantically_compatible": True, "contextually_plausible": True,
                        "ruled_out": True, "difficulty_appropriate": True,
                        "explanation": "The next sentence gives this object a different state.",
                        "evidence_sentence_ids": [sentence_id, item["target"]["sentence_id"]],
                    } for option in item["options"] if option["text"] != antecedent][:3],
                } for item in data["reference_candidates"]],
            }
        self.draft = timed_draft(data)
        value = self.draft.model_dump()
        segment = data.get("segment")
        if segment == "length_repair" and "passage_repair" in data:
            refs = {row["ref"] for row in data["passage_repair"]["paragraphs"]}
            return {"replacements": [
                para for para in value["passages"][0]["paragraphs"] if para["ref"] in refs
            ]}
        if segment in ("passage", "length_repair"):
            return {
                "passages": [
                    {key: passage[key] for key in ("slot", "title", "paragraphs")}
                    for passage in value["passages"]
                ]
            }
        if segment == "questions":
            from .authoring import Generation

            value["passages"] = [
                {**passage, "groups": authored["groups"]}
                for passage, authored in zip(
                    data["frozen_passages"], value["passages"], strict=True
                )
            ]
            self.draft = Generation.model_validate(value)
            value["passages"] = [
                {key: passage[key] for key in ("slot", "groups")}
                for passage in value["passages"]
            ]
        return value
