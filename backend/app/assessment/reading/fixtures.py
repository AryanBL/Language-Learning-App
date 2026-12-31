"""Synthetic reading modules for development and tests."""

import re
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
            antecedent = question["referent"]["text"]
            review.update(
                answer=next(o["ref"] for o in question["options"] if o["text"] == antecedent),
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
            if isinstance(answer, list) and len(answer) > 1:
                review["equivalent_answers"] = answer[1:]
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
        if refs:
            from .sentences import sentence_index

            index = sentence_index({row["ref"]: row["text"] for row in passage["paragraphs"]})
            evidence = (
                review["judgment"]["evidence"] if "judgment" in review else review["evidence"]
            )
            anchor = next(iter(evidence["anchors"]), None) if evidence["kind"] == "text" else None
            if anchor:
                paragraph = anchor["paragraph"]
                sentences = [row for row in index.values() if row.paragraph == paragraph]
                position = next((i for i, row in enumerate(sentences)
                                 if anchor["text"] in row.text), 0)
                if public is None:
                    evidence_refs = [sentences[position].id]
                else:
                    annotated = next(p for p in public["passages"][0]["sentences"]
                                     if p["ref"] == paragraph)
                    ids = re.findall(r"\[([a-z0-9-]+)\]", annotated["text"])
                    evidence_refs = [ids[position]]
            else:
                evidence_refs = evidence.get("sentence_ids") or []
            for option in review["option_evaluations"]:
                if option["option"] != answer:
                    option["distractor_check"] = dict(
                        ruled_out=True, evidence_sentence_ids=evidence_refs,
                        plausible=True if "judgment" not in review else None,
                        difficulty_appropriate=True if "judgment" not in review else None,
                        grammatical=True if family == "REFERENCE_IDENTIFICATION" else None,
                        semantic=True if family == "REFERENCE_IDENTIFICATION" else None,
                    )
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
            check = next((row["distractor_check"] for row in review["option_evaluations"]
                          if row.get("distractor_check")), None)
            for row in review["option_evaluations"]:
                row["defensible"] = row["option"] == review["answer"]
                row["support"] = "supported" if row["defensible"] else "contradicted"
                if check:
                    row["distractor_check"] = None if row["defensible"] else check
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
                if question["family"] == "SHORT_ANSWER":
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
                    reuse=g["family"] == "MATCHING_INFORMATION",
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
                    prompt=f"The passage records {fragment(i)} as the detail for entry {i + 1}.",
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
        ("SHORT_ANSWER", "R02", "A2", None),
        ("SHORT_ANSWER", "R02", "B2", None),
        ("VOCABULARY_IN_CONTEXT", "R03", "A2", None),
        ("REFERENCE_IDENTIFICATION", "R06", "A2", None),
        ("MULTIPLE_CHOICE", "R01", "B1", None),
        ("MATCHING_SENTENCE_ENDINGS", "R04", "B1", "endings"),
        ("MATCHING_SENTENCE_ENDINGS", "R08", "B2", "endings"),
        ("MATCHING_SENTENCE_ENDINGS", "R05", "C2", "endings"),
        ("MULTIPLE_CHOICE", "R07", "C1", None),
        ("MULTIPLE_CHOICE", "R09", "C2", None),
    ) if blueprint.id == "B2" else (
        ("SHORT_ANSWER", "R02", "A2", None),
        ("SHORT_ANSWER", "R02", "B1", None),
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
        self.opportunity_answers: dict = {}
        self.templates: dict = {}

    def _plan(self, data):
        from .assembly import slot_table
        from .skill import BLUEPRINT_VERSION, PassagePlan, load_reading_skill

        plan = data["slots"][0]
        ctx = load_reading_skill(
            "generate", "en", plan["band"], data.get("blueprint_version", BLUEPRINT_VERSION)
        )
        if "blueprint_hash" in data and data["blueprint_hash"] != ctx.blueprint_hash:
            raise ProviderError("configuration", "blueprint_hash")
        metadata = PassagePlan(genre=plan["genre"], topic=plan["topic"])
        self.plan, = slot_table(ctx, fixture_allocations(ctx.blueprint, metadata=metadata))
        self.source = timed_draft({**data, "slots": [self.plan]}).model_dump()

    def _discover(self, data):
        from . import preflight
        from .contracts import EXTRACTIVE
        from .text import judgment_key

        if "allocation_feedback" in data or data.get("previously_discovered"):
            return {"passage_version": data["passage_version"], "opportunities": []}

        sentences = data["sentence_index"]
        groups = {g["ref"]: g for g in self.source["passages"][0]["groups"]}

        def locate(paragraph, text):
            sentence = next(
                row for row in sentences if row["paragraph"] == paragraph and text in row["text"]
            )
            return {"sentence_id": sentence["id"], "text": text}

        rows = []
        self.templates = {}
        self.opportunity_answers = {}
        for plan, draft in zip(self.plan["questions"], self.source["questions"], strict=True):
            family, competency = draft["family"], plan["competency"]
            proposal_id = plan["opportunity_id"]
            self.templates[proposal_id] = draft
            group = groups.get(plan.get("group"))
            options = draft.get("options", group["options"] if group else [])
            judgment = draft.get("judgment")
            answer = judgment["answer"] if judgment else draft["answer"]
            reference = None
            if family == "REFERENCE_IDENTIFICATION":
                expression = locate("b", draft["expression"]["text"])
                referent = locate("b", draft["referent"]["text"])
                ids = list(dict.fromkeys([referent["sentence_id"], expression["sentence_id"]]))
                reference = dict(
                    kind="pronoun", target=expression, antecedent=referent,
                    relationship="The pronoun continues the subject from the preceding sentence.",
                )
            else:
                evidence = judgment["evidence"] if judgment else draft["evidence"]
                ids = list(dict.fromkeys(locate(a["paragraph"], a["text"])["sentence_id"]
                                         for a in evidence["anchors"]))
            if family in EXTRACTIVE:
                answer = answer[0]
            elif options and family != "MATCHING_INFORMATION":
                answer = next(option["text"] for option in options if option["ref"] == answer)
            rows.append(dict(
                id=proposal_id, family=family, competency=competency,
                difficulty=plan["difficulty"], concept=f"Fixture concept for {proposal_id}",
                reasoning=f"Fixture reading operation for {proposal_id}",
                evidence_sentence_ids=ids, explanation="Fixture evidence is available.",
                feasibility="promising", task_id=plan.get("group"),
            ))
            self.opportunity_answers[proposal_id] = {"answer": answer, "reference": reference}
            if judgment:
                rows[-1]["judgment_proposition"] = draft["prompt"]
                relation = next(
                    relation for relation in ("supported", "contradicted", "unstated")
                    if judgment_key(family, relation) == answer
                )
                self.opportunity_answers[proposal_id].update(
                    answer=None, judgment_relation=relation,
                    searched_full_passage=relation == "unstated",
                )

        alternate_answer = self.source["passages"][0]["title"] + "-alternate"
        span = locate("a", alternate_answer)
        rows.append({
            **rows[0], "id": "o-11", "concept": "Alternate opening detail",
            "evidence_sentence_ids": [span["sentence_id"]],
        })
        self.opportunity_answers["o-11"] = {"answer": alternate_answer, "reference": None}
        self.templates["o-11"] = {
            **self.templates["o-01"], "answer": [alternate_answer],
            "evidence": {"kind": "text", "anchors": [{"paragraph": "a", "text": alternate_answer}]},
            "prompt": "Which auxiliary record is listed?",
        }
        self.opportunities = {row["id"]: preflight.Opportunity.model_validate(row) for row in rows}
        retained = {row["id"] for row in data.get("retained_proposals", ())}
        rows = [row for row in rows if row["id"] not in retained]
        rows = rows[:data.get("candidate_limit", preflight.INITIAL_OPPORTUNITIES)]
        return {"passage_version": data["passage_version"], "opportunities": rows}

    def _suitability(self, data):
        sentences = data["sentence_index"]
        rows = []
        competencies = data["assessment_contract"]["competencies"]
        for competency in data.get("target_competencies", competencies):
            definition = competencies[competency]
            distributed = competency == "R09"
            support = [sentences[0], sentences[-1]] if distributed else sentences[:1]
            rows.append({
                "competency": competency, "suitability": "strong",
                "sentence_ids": [row["id"] for row in support],
                "potential_concepts": [f"Fixture content for {competency}"],
                "justification": "Fixture passages supply the requisite material.",
                "viable_families": definition["families"],
            })
        return {"passage_version": data["passage_version"], "competencies": rows}

    def _review_opportunities(self, data):
        verdicts = []
        for row in data["opportunities"]:
            proposal = self.opportunities[row["id"]]
            verdicts.append(dict(
                id=proposal.id, **self.opportunity_answers[proposal.id],
                evidence_sentence_ids=proposal.evidence_sentence_ids,
                estimated_difficulty=proposal.difficulty, rejection_code=None,
                distractors_feasible=True,
                quality="adequate" if proposal.id == "o-11" else "strong",
                reason="Fixture opportunity evaluation.",
            ))
        return {"passage_version": data["passage_version"], "verdicts": verdicts,
                "conflicts": [], "passage_repairs": [], "passage_issue": None}

    def _compare_passages(self, rows):
        def fixture_band(row):
            module = row.get("public_module")
            if module is None:
                return None
            first = module["passages"][0]["paragraphs"][0]["text"]
            if first.startswith("The register lists site-"):
                return "B2"
            if first.startswith("The anchors hold markers site-"):
                return "C1"
            return None

        verdicts = []
        for row in rows:
            left, right = fixture_band(row["left"]), fixture_band(row["right"])
            known_pair = {left, right} == {"B2", "C1"}
            verdicts.append({
                "comparison": row["comparison"],
                "duplication": "distinct" if known_pair else "unresolved",
                "independence": (
                    ("independent" if known_pair else "unresolved")
                    if row["check_independence"] else "not_requested"
                ),
                "explanation": (
                    "The bank fixture pairs the register passage with the harbor passage."
                    if known_pair else "This comparison has no recorded fixture verdict."
                ),
            })
        return {"verdicts": verdicts}

    def complete(self, operation, data):
        from . import adjudication, preflight, semantic_review
        from .authoring import Generation
        from .contracts import MATCHING
        from .text import EXTRACTIVE_NORMALIZATION, normal, normalization

        segment = data.get("segment")
        if segment == adjudication.STAGE:
            return {"verdicts": [
                {"id": row["id"], "verdict": "ambiguous", "evidence": [],
                 "explanation": "No adjudication is recorded for this fixture rejection."}
                for row in data["rejections"]
            ]}
        if segment == semantic_review.PASSAGES:
            return self._compare_passages(data["comparisons"])
        if segment == semantic_review.ANSWERS:
            verdicts = []
            for row in data["comparisons"]:
                approved = row["approved_answer"]
                if row.get("extractive"):
                    same = all(
                        normalization(value, EXTRACTIVE_NORMALIZATION)
                        == normalization(approved, EXTRACTIVE_NORMALIZATION)
                        for value in row["keyed_answer"]
                    )
                    field = "completion"
                else:
                    same = (
                        semantic_review.choice_wording(row["keyed_option"]["text"])
                        == semantic_review.choice_wording(approved)
                    )
                    field = "keyed_option"
                verdicts.append({
                    "slot": row["slot"], "verdict": "equivalent" if same else "not_equivalent",
                    "problem_field": None if same else field,
                    "grounded": same, "question_compatible": same, "unique": same,
                    "evidence_sentence_ids": row["evidence_identifiers"],
                    "explanation": (
                        "The key matches the scripted fixture answer." if same
                        else "The key differs from the scripted fixture answer."
                    ),
                })
            return {"verdicts": verdicts}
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
        if segment == preflight.SUITABILITY:
            return self._suitability(data)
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
                    row["candidate_id"] = next(
                        reference["id"] for reference in data["approved_references"]
                        if reference["slot"] == plan["slot"]
                    )
                if row["family"] == "SENTENCE_COMPLETION":
                    row["prompt"] += " ___"
                questions.append(row)
            self.draft = Generation.model_validate({
                "passages": [{**data["frozen_passages"][0], "groups": list(groups.values())}],
                "questions": questions, "rationale": "Offline fixture",
            })
            return {"passages": [{"slot": selected["slot"], "groups": list(groups.values())}],
                    "questions": questions, "rationale": "Offline fixture"}
        raise ProviderError("configuration", "reading_stage_contract")


def assemble_fixture(draft, ctx, slots, candidate_id):
    """Bind the known fixture reference to a qualified opportunity before assembly."""
    from . import preflight
    from .assembly import assemble
    from .draft_contracts import DraftReference
    from .sentences import FrozenPassageIndex

    index = FrozenPassageIndex.freeze(draft.passages[0].model_dump())
    questions = []
    pool = []
    selected = []
    plans = {row["slot"]: row for row in slots[0]["questions"]}

    positions = {ref: i for i, ref in enumerate(index.sentences)}

    def locate(excerpt, *, after=None):
        if excerpt.sentence_id:
            return preflight.SpanSelection(
                sentence_id=excerpt.sentence_id, text=excerpt.text, context=excerpt.context,
            )
        for sentence in index.sentences.values():
            if sentence.paragraph != excerpt.paragraph or (
                after and positions[sentence.id] <= positions[after.sentence_id]
            ):
                continue
            selection = preflight.SpanSelection(sentence_id=sentence.id, text=excerpt.text)
            if preflight.resolve_span(index, selection):
                return selection
        raise AssertionError(f"Unresolved fixture excerpt: {excerpt}")

    for question in draft.questions:
        if isinstance(question, DraftReference):
            plan = plans[question.slot]
            antecedent = locate(question.referent)
            target = locate(question.expression, after=antecedent)
            proposal = preflight.Opportunity(
                id=plan["opportunity_id"], family=question.family, competency=plan["competency"],
                difficulty=plan["difficulty"], concept="Resolve the fixture pronoun.",
                reasoning="Identify the subject continued in the next sentence.",
                evidence_sentence_ids=list(dict.fromkeys([
                    antecedent.sentence_id, target.sentence_id,
                ])),
                explanation="The pronoun continues the subject.", feasibility="promising",
            )
            verdict = preflight.OpportunityVerdict(
                id=proposal.id, evidence_sentence_ids=proposal.evidence_sentence_ids,
                estimated_difficulty=proposal.difficulty, quality="strong", rejection_code=None,
                distractors_feasible=True, reason=proposal.explanation,
                reference=preflight.ReferencePlan(
                    kind="pronoun", target=target, antecedent=antecedent,
                    relationship=proposal.reasoning,
                ),
            )
            approved, rejected = preflight.approve_opportunities(
                preflight.OpportunityReviewResponse(
                    passage_version=index.version, verdicts=[verdict], conflicts=[],
                    passage_repairs=[],
                ), index, {proposal.id: proposal}, spec=ctx.blueprint.specs[0],
            )
            assert approved and not rejected, rejected
            pool.extend(approved)
            selected.append((question.slot, proposal.id, question.family))
            relation = preflight.Preparation(index, tuple(pool), tuple(selected)).references[-1]
            question = question.model_copy(update={"candidate_id": relation.id})
        questions.append(question)
    return assemble(
        draft.model_copy(update={"questions": questions}), ctx, slots, candidate_id,
        preparation=preflight.Preparation(index, tuple(pool), tuple(selected)) if pool else None,
    )
