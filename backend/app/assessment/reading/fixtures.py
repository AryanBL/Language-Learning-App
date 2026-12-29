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
            if j == 0:
                words.append(f"{prefix}-alternate")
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
                label = g["family"].split("_")[-1].title()
                options = [dict(ref=r, text=f"{label} option {r}") for r in "abcd"]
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
                    options=[dict(ref=r, text=f"Detail {i + 1} choice {r}") for r in "abcd"],
                    answer="a",
                    evidence=evidence,
                )
            questions.append(item)
    return Generation.model_validate(
        dict(passages=passages, questions=questions, rationale="Offline fixture")
    )


def fixture_allocations(blueprint, *, metadata=None, randomize=False):
    """Known scoring layouts used to exercise the synthetic provider and benchmark."""
    from .allocation import passage_plan
    from .skill import Allocation

    plan = metadata or passage_plan(blueprint, randomize=randomize)
    rows = (
        ("SHORT_ANSWER", "R02", "A1", None),
        ("SHORT_ANSWER", "R02", "A1", None),
        ("VOCABULARY_IN_CONTEXT", "R03", "A2", None),
        ("REFERENCE_IDENTIFICATION", "R06", "A2", None),
        ("MULTIPLE_CHOICE", "R01", "B1", None),
        ("MATCHING_SENTENCE_ENDINGS", "R04", "B1", "endings"),
        ("MATCHING_SENTENCE_ENDINGS", "R08", "B2", "endings"),
        ("MATCHING_SENTENCE_ENDINGS", "R05", "C2", "endings"),
        ("MULTIPLE_CHOICE", "R07", "C1", None),
        ("MULTIPLE_CHOICE", "R09", "C2", None),
    ) if blueprint.id == "B2" else (
        ("SHORT_ANSWER", "R02", "A1", None),
        ("SHORT_ANSWER", "R02", "A1", None),
        ("REFERENCE_IDENTIFICATION", "R06", "A2", None),
        ("MULTIPLE_CHOICE", "R01", "B1", None),
        ("MATCHING_SENTENCE_ENDINGS", "R08", "B2", "endings"),
        ("MATCHING_SENTENCE_ENDINGS", "R05", "B2", "endings"),
        ("MATCHING_FEATURES", "R07", "C1", "features"),
        ("MATCHING_FEATURES", "R04", "C1", "features"),
        ("MULTIPLE_CHOICE", "R09", "C2", None),
        ("VOCABULARY_IN_CONTEXT", "R03", "C2", None),
    )
    families, competencies, difficulties, tasks = zip(*rows, strict=True)
    return [Allocation(
        **plan.model_dump(), families=list(families), competencies=list(competencies),
        difficulties=list(difficulties), task_ids=list(tasks),
        opportunity_ids=[f"o-{i:02}" for i in range(1, 11)],
    )]


class ReadingFixture:
    """Synthetic responses for offline tests and development fixture mode."""

    def __init__(self) -> None:
        self.draft: Any = None
        self.source: Any = None
        self.plan: Any = None
        self.opportunities: dict = {}
        self.templates: dict = {}

    def _plan(self, data):
        from .assembly import slot_table
        from .skill import PassagePlan, load_reading_skill

        plan = data["slots"][0]
        ctx = load_reading_skill("generate", "en", plan["band"], "2.6.0")
        metadata = PassagePlan(genre=plan["genre"], topic=plan["topic"])
        self.plan, = slot_table(ctx, fixture_allocations(ctx.blueprint, metadata=metadata))
        self.source = timed_draft({**data, "slots": [self.plan]}).model_dump()

    def _discover(self, data):
        from . import preflight
        from .contracts import EXTRACTIVE

        sentences = data["sentence_index"]
        groups = {g["ref"]: g for g in self.source["passages"][0]["groups"]}

        def locate(paragraph, text):
            sentence = next(
                s for s in sentences if s["paragraph"] == paragraph and text in s["text"]
            )
            start = sentence["text"].index(text)
            return {"sentence_id": sentence["id"], "start": start, "end": start + len(text)}

        rows = []
        self.templates = {}
        for plan, draft in zip(self.plan["questions"], self.source["questions"], strict=True):
            family, competency = draft["family"], plan["competency"]
            proposal_id = plan["opportunity_id"]
            self.templates[proposal_id] = draft
            group = groups.get(plan.get("group"))
            options = draft.get("options", group["options"] if group else [])
            answer = draft["answer"]
            ids, support, distinctive = [], None, None
            if family == "REFERENCE_IDENTIFICATION":
                expression = locate("b", draft["expression"]["text"])
                referent = locate("b", draft["referent"]["text"])
                ids = [expression["sentence_id"], referent["sentence_id"]]
                distinctive = dict(kind="pronoun", target=expression, antecedent=referent)
            else:
                ids = list(dict.fromkeys(locate(a["paragraph"], a["text"])["sentence_id"]
                                         for a in draft["evidence"]["anchors"]))
            if family in EXTRACTIVE:
                answer = answer[0]
                support = locate(draft["evidence"]["anchors"][0]["paragraph"], answer)
            evidence_ids = list(ids)
            distractors = []
            for option in options:
                if option["ref"] == draft["answer"]:
                    answer = option["text"]
                    continue
                span = locate("b", option["text"]) if distinctive else None
                if span:
                    ids.append(span["sentence_id"])
                distractors.append(dict(
                    text=None if span else option["text"], span=span,
                    strategy="incorrect_reference" if span else "nearby_detail",
                    plausible_misreading="A competing detail in the fixture.",
                    elimination="The cited sentence identifies the correct detail.",
                    evidence_sentence_ids=[span["sentence_id"]] if span else ids[:1],
                ))
            ids = list(dict.fromkeys(ids))
            rows.append(dict(
                id=proposal_id, families=[family], competency=competency,
                difficulty=plan["difficulty"],
                concept_key=f"concept-{proposal_id}", concept=f"Fixture concept for {proposal_id}",
                reasoning=f"Fixture reading operation for {proposal_id}", probe=draft["prompt"],
                evidence_sentence_ids=evidence_ids, context_sentence_ids=ids,
                context="complete" if competency in {"R01", "R07", "R09"} else "local",
                answer=answer, answer_span=support, distractors=distractors, reference=distinctive,
                task_id=plan.get("group"), feasibility="Fixture evidence is available.",
                ambiguity="Fixture answer is unique.",
            ))
        from copy import deepcopy
        alternative = deepcopy(rows[0])
        alternate_answer = self.source["passages"][0]["title"] + "-alternate"
        # An alternative in the opening text is independent of the two scored details.
        span = locate("a", alternate_answer)
        alternative.update(
            id="o-11", concept_key="alternate-extract", concept="Alternate opening detail",
            probe="Which auxiliary record is listed?", answer=alternate_answer, answer_span=span,
            families=["SHORT_ANSWER", "SENTENCE_COMPLETION"],
            evidence_sentence_ids=[span["sentence_id"]], context_sentence_ids=[span["sentence_id"]],
        )
        self.templates["o-11"] = {
            **self.templates["o-01"], "answer": [alternate_answer],
            "evidence": {"kind": "text", "anchors": [{"paragraph": "a", "text": alternate_answer}]},
            "prompt": alternative["probe"],
        }
        rows.append(alternative)
        self.opportunities = {row["id"]: preflight.Opportunity.model_validate(row) for row in rows}
        return {"passage_version": data["passage_version"], "opportunities": rows}

    def _review_opportunities(self, data):
        verdicts = []
        for row in data["opportunities"]:
            proposal = self.opportunities[row["id"]]
            answer = next((o["id"] for o in row["options"] if o["text"] == proposal.answer),
                          proposal.answer)
            verdicts.append(dict(
                id=proposal.id, eligible_families=proposal.families, answer=answer,
                evidence_sentence_ids=proposal.evidence_sentence_ids, alternatives=[],
                supported=True,
                reasoning_necessary=True, competency_met=True,
                estimated_difficulty=proposal.difficulty,
                quality="adequate" if proposal.id == "o-11" else "strong",
                options=[dict(
                    option_id=o["id"], plausible=True, ruled_out=o["id"] != answer,
                    defensible=o["id"] == answer, difficulty_appropriate=True,
                    grammatical=True, semantic=True, reason="Fixture option evaluation.",
                    evidence_sentence_ids=proposal.evidence_sentence_ids,
                ) for o in row["options"]],
                explanation="Fixture opportunity evaluation.",
            ))
        return {"passage_version": data["passage_version"], "verdicts": verdicts,
                "conflicts": [], "passage_repairs": [], "passage_issue": None}

    def complete(self, operation, data):
        from . import preflight
        from .authoring import Generation
        from .contracts import MATCHING
        from .text import normal

        segment = data.get("segment")
        if operation == "review":
            if self.draft is None:
                raise ProviderError("configuration", "fixture")
            return blind_draft(self.draft, public=data["public"])
        if operation == "refine":
            previous = data["previous_draft"]
            result = {}
            planned = {q["slot"]: q for q in data.get("question_blueprints", ())}
            for question in previous["questions"]:
                ref = question["slot"]
                if ref not in data["repair_scope"]:
                    continue
                selected = planned.get(ref)
                if selected:
                    correct = selected["correct_answer"]
                    authored = question.get("answer")
                    if isinstance(authored, list) and normal(authored[0]) != normal(correct):
                        question = {
                            **self.templates[selected["opportunity_id"]], "slot": ref,
                            "family": selected["family"],
                        }
                        if selected["family"] == "SENTENCE_COMPLETION":
                            question["prompt"] += " ___"
                result[ref] = question
            return {"questions": result}
        if segment == preflight.PLANNING:
            return self._discover(data)
        if segment == preflight.REVIEW:
            return self._review_opportunities(data)
        if segment == "passage":
            self._plan(data)
            return {"passages": [
                {key: value for key, value in passage.items() if key != "groups"}
                for passage in self.source["passages"]
            ]}
        if segment == "length_repair":
            refs = {row["ref"] for row in data["passage_repair"]["paragraphs"]}
            return {"replacements": [
                para for para in self.source["passages"][0]["paragraphs"] if para["ref"] in refs
            ]}
        if segment == "questions":
            selected, = data["slots"]
            source_groups = {g["ref"]: g for g in self.source["passages"][0]["groups"]}
            groups = {}
            questions = []
            for plan in selected["questions"]:
                template = self.templates[plan["opportunity_id"]]
                row = {**template, "slot": plan["slot"], "family": plan["family"]}
                if row["family"] in MATCHING:
                    groups[plan["group"]] = {**source_groups[row["group"]], "ref": plan["group"]}
                    row["group"] = plan["group"]
                if row["family"] == "REFERENCE_IDENTIFICATION":
                    row["candidate_id"] = plan["opportunity_id"]
                if row["family"] == "SENTENCE_COMPLETION":
                    row["prompt"] += " ___"
                questions.append(row)
            self.draft = Generation.model_validate({
                "passages": [{**data["frozen_passages"][0], "groups": list(groups.values())}],
                "questions": questions, "rationale": "Offline fixture",
            })
            return {"passages": [{"slot": selected["slot"], "groups": list(groups.values())}],
                    "questions": questions, "rationale": "Offline fixture"}
        self.draft = timed_draft(data)
        return self.draft.model_dump()
