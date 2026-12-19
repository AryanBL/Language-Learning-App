"""Synthetic reading modules for development and tests."""

from random import Random
from string import ascii_lowercase
from typing import Any

from app.assessment.reading.contracts import Candidate, ReviewQuality
from app.assessment.reading.draft_contracts import GenerationDraft
from app.assessment.reading.skill import Allocation, load_reading_skill, select_allocations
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
FRENCH = (
    "Au départ, la demande est arrivée dans une enveloppe que quelqu’un avait laissée "
    "devant la porte.",
    "Plusieurs voisins espéraient partager les outils, même si les horaires "
    "compliquaient les choses.",
    "Le personnel de nuit a contesté la décision et a demandé de laisser la grille ouverte.",
    "Quand la pluie a cessé, les bénévoles ont rapporté les cartons au sous-sol du bâtiment.",
    "Les habitants ont décidé de prendre des notes et de revenir avant la fin du mois.",
    "Une directrice craignait que le changement ne rende la nouvelle entrée difficile à trouver.",
    "Le groupe a choisi de se réunir sans présidence puisque personne ne "
    "souhaitait mener le débat.",
    "Après le déjeuner, les visiteurs ont consulté les dossiers près de la fenêtre du bureau.",
    "Le responsable a annulé le rendez-vous et a remis les journaux sur leur étagère habituelle.",
    "Une personne a proposé de placer la pancarte au coin de la rue, en plein soleil.",
    "Lors de la deuxième visite, chaque enfant a reçu une carte avec une image du jardin.",
    "Un mois plus tôt, ces modifications auraient semblé impossibles aux personnes présentes.",
    "La nouvelle assistante écoutait avec patience chaque personne qui appelait "
    "pour demander un conseil.",
    "Dès que les rayons ont été vidés, les voisins ont emporté les ouvrages jusqu’au tramway.",
    "Certains réclamaient un banc au bord de l’eau pour se reposer pendant la promenade.",
    "Avant les vacances, le comité a invité les habitants à noter une remarque "
    "sur une carte postale.",
)


def _span(passage, paragraph, fragment, name):
    offset = paragraph["text"].index(fragment)
    return {
        "id": name,
        "passage_id": passage["id"],
        "paragraph_id": paragraph["id"],
        "start": offset,
        "end": offset + len(fragment),
        "text": fragment,
    }


def _unit(passage, index, family, competency, spec, language, group):
    french = language == "fr"
    paragraph = passage["paragraphs"][index]
    stem = "armoire" if french else "cupboard"
    fragment = f"{stem}-{index + 1}"
    unit_id = paragraph["id"] + "-unit"
    prompt = (
        f"Dans le paragraphe {index + 1}, quel détail est indiqué ?"
        if french
        else f"What detail is given in paragraph {index + 1}?"
    )
    extract = _span(passage, paragraph, fragment, unit_id + "-extract")
    anchors = [extract]
    normalization = None
    if family in ("SENTENCE_COMPLETION", "SHORT_ANSWER"):
        answer = [fragment]
        normalization = {"ignore_case": True, "surrounding_punctuation": ""}
        response = {"max_words": spec.extractive_max_words[family]}
        if family == "SENTENCE_COMPLETION":
            prompt += " Inscrivez ___." if french else " Write ___ to complete the note."
    elif family == "TRUE_FALSE_NOT_GIVEN":
        labels = ("Vrai", "Faux", "Non indiqué") if french else ("True", "False", "Not given")
        answer = "TRUE"
        response = {
            "options": [
                {"id": name, "text": label}
                for name, label in zip(("TRUE", "FALSE", "NOT_GIVEN"), labels, strict=True)
            ]
        }
    elif family == "REFERENCE_IDENTIFICATION":
        answer = extract["id"]
        expression = _span(
            passage, paragraph, "étiquette" if french else "label", unit_id + "-expression"
        )
        anchors.append(expression)
        response = {
            "expression": expression,
            "options": [
                {"id": answer, "text": fragment},
                {"id": "other", "text": "abri" if french else "shed"},
            ],
        }
    elif family == "MATCHING_HEADINGS":
        answer = group["options"][index]["id"]
        response = {"group_id": group["id"], "paragraph_id": paragraph["id"]}
    else:
        answer = "first"
        labels = (
            ("Fenêtre", "Porte", "Chaise", "Jardin")
            if french
            else (
                "Window",
                "Door",
                "Chair",
                "Garden",
            )
        )
        response = {
            "options": [
                {"id": name, "text": label}
                for name, label in zip(("first", "second", "third", "fourth"), labels, strict=True)
            ]
        }
    if competency == "R09":
        other = passage["paragraphs"][(index + 2) % 4]
        anchors.append(_span(passage, other, "étiquette" if french else "label", unit_id + "-far"))
    unit = {
        "id": unit_id,
        "passage_id": passage["id"],
        "target_band": passage["target_band"],
        "family": family,
        "competency": competency,
        "response": response,
        "prompt": prompt,
    }
    key = {
        "unit_id": unit_id,
        "answer": answer,
        "normalization": normalization,
        "justification": "Synthetic technical fixture.",
        "evidence": {
            "anchors": anchors,
            "searched_paragraph_ids": [],
            "support_absent": None,
            "contradiction_absent": None,
        },
    }
    return unit, key


def synthetic(ctx, *, seed=1, allocations=None, candidate_id="synthetic", replaces=None):
    rng = Random(seed)
    blueprint = ctx.blueprint
    allocations = allocations or select_allocations(blueprint)
    passages, units, groups, keys = [], [], [], []
    french = ctx.language == "fr"
    for i, (spec, allocation) in enumerate(zip(blueprint.specs, allocations, strict=True), 1):
        passage_id = f"passage-{i}"
        paragraphs = []
        for j in range(4):
            starter = (
                f"L’étiquette indique armoire-{j + 1}."
                if french
                else f"The label reads cupboard-{j + 1}."
            )
            sentences = [starter]
            goal = spec.words.target // 4
            while word_count(" ".join(sentences)) < goal:
                sentence = rng.choice(FRENCH if french else ENGLISH)
                if word_count(" ".join([*sentences, sentence])) > goal + 3:
                    break
                sentences.append(sentence)
            while word_count(" ".join(sentences)) < goal:
                sentences.append(
                    rng.choice(
                        ("hier", "ici", "ensemble") if french else ("finally", "later", "there")
                    )
                )
            paragraphs.append({"id": f"{passage_id}-p{j + 1}", "text": " ".join(sentences)})
        passage = {
            "id": passage_id,
            "ordinal": i,
            "target_band": spec.band,
            "genre": allocation.genre,
            "topic": allocation.topic,
            "reading_purpose": spec.genre_purposes[allocation.genre],
            "title": f"Texte de test {i}" if french else f"Test passage {i}",
            "paragraphs": paragraphs,
            "word_count": sum(word_count(p["text"]) for p in paragraphs),
        }
        passages.append(passage)
        group = {
            "id": passage_id + "-headings",
            "passage_id": passage_id,
            "reuse_headings": True,
            "options": [
                {"id": f"h{k}", "text": f"Titre {k + 1}" if french else f"Heading {k + 1}"}
                for k in range(5)
            ],
        }
        used = False
        for index, (family, competency) in enumerate(
            zip(
                allocation.families,
                allocation.competencies,
                strict=True,
            )
        ):
            unit, key = _unit(passage, index, family, competency, spec, ctx.language, group)
            units.append(unit)
            keys.append(key)
            used |= family == "MATCHING_HEADINGS"
        if used:
            groups.append(group)
    return Candidate.model_validate(
        {
            "candidate_id": candidate_id,
            "skill_version": ctx.skill_version,
            "contract_id": "reading-module-candidate",
            "contract_version": "1.0.0",
            "public": {
                "language": ctx.language,
                "target_band": blueprint.target_band,
                "passages": passages,
                "scoring_units": units,
                "groups": groups,
                "blueprint_id": ctx.blueprint_id,
                "blueprint_version": ctx.blueprint_version,
            },
            "private_answers": keys,
            "generation": {"rationale": "Synthetic test data", "replaces_candidate_id": replaces},
        }
    )


def blind_result(candidate):
    return {
        "contract_id": "reading-module-review",
        "contract_version": "1.0.0",
        "findings": [],
        "quality": dict.fromkeys(ReviewQuality.model_fields, True),
        "units": [
            {
                "unit_id": key.unit_id,
                "answer": key.answer if isinstance(key.answer, str) else key.answer[0],
                "evidence": key.evidence.model_dump(),
                "ambiguous": False,
                "unanswerable": False,
                "external_knowledge": False,
            }
            for key in candidate.private_answers
        ],
    }


def draft_from_candidate(candidate: Candidate, slots: list[dict]) -> GenerationDraft:
    """Project authored and synthetic fixtures onto the production draft interface."""
    passages, questions = [], []
    keys = {key.unit_id: key for key in candidate.private_answers}
    for passage, slot in zip(candidate.public.passages, slots, strict=True):
        paragraph_refs = dict(zip((p.id for p in passage.paragraphs), ascii_lowercase))
        groups = [g for g in candidate.public.groups if g.passage_id == passage.id]
        group_refs = dict(zip((g.id for g in groups), ascii_lowercase))
        heading_refs = {g.id: dict(zip((o.id for o in g.options), ascii_lowercase)) for g in groups}

        def quoted(span):
            return {"paragraph": paragraph_refs[span.paragraph_id], "text": span.text}

        passages.append(
            {
                "slot": slot["slot"],
                "title": passage.title,
                "paragraphs": [
                    {"ref": paragraph_refs[p.id], "text": p.text} for p in passage.paragraphs
                ],
                "heading_groups": [
                    {
                        "ref": group_refs[g.id],
                        "reuse": g.reuse_headings,
                        "headings": [
                            {"ref": heading_refs[g.id][o.id], "text": o.text} for o in g.options
                        ],
                    }
                    for g in groups
                ],
            }
        )
        units = [u for u in candidate.public.scoring_units if u.passage_id == passage.id]
        for unit, definition in zip(units, slot["questions"], strict=True):
            raw = unit.response.model_dump()
            key = keys[unit.id]
            anchors = key.evidence.anchors
            evidence: dict[str, Any] = {
                "kind": "text",
                "anchors": [quoted(span) for span in anchors],
            }
            payload = {
                "slot": definition["slot"],
                "family": unit.family,
                "prompt": unit.prompt,
                "justification": key.justification,
            }
            if unit.family == "TRUE_FALSE_NOT_GIVEN":
                if key.answer == "NOT_GIVEN":
                    evidence = {
                        "kind": "not_given",
                        "nearby": [quoted(span) for span in anchors],
                        "searched": [
                            paragraph_refs[r] for r in key.evidence.searched_paragraph_ids
                        ],
                        "support_absent": key.evidence.support_absent,
                        "contradiction_absent": key.evidence.contradiction_absent,
                    }
                payload["judgment"] = {"answer": key.answer, "evidence": evidence}
            elif unit.family in {"SENTENCE_COMPLETION", "SHORT_ANSWER"}:
                assert key.normalization is not None
                payload.update(
                    answer=key.answer,
                    evidence=evidence,
                    normalization=key.normalization.model_dump(),
                )
            elif unit.family == "MATCHING_HEADINGS":
                assert isinstance(key.answer, str)
                group_id = raw["group_id"]
                payload.update(
                    group=group_refs[group_id],
                    paragraph=paragraph_refs[raw["paragraph_id"]],
                    answer=heading_refs[group_id][key.answer],
                    evidence=evidence,
                )
            else:
                assert isinstance(key.answer, str)
                options = dict(zip((o["id"] for o in raw["options"]), ascii_lowercase))
                payload.update(
                    answer=options[key.answer],
                    options=[{"ref": options[o["id"]], "text": o["text"]} for o in raw["options"]],
                )
                if unit.family == "REFERENCE_IDENTIFICATION":
                    by_id = {anchor.id: anchor for anchor in anchors}
                    expression = by_id[raw["expression"]["id"]]
                    referent = by_id[key.answer]
                    payload.update(
                        expression=quoted(expression),
                        referent=quoted(referent),
                        additional_anchors=[
                            quoted(a) for a in anchors if a.id not in {expression.id, referent.id}
                        ],
                    )
                else:
                    payload["evidence"] = evidence
            questions.append(payload)
    return GenerationDraft.model_validate(
        {
            "passages": passages,
            "questions": questions,
            "rationale": candidate.generation.rationale,
        }
    )


def blind_draft(draft, *, disagreement=False):
    reviews = []
    for question in draft.model_dump()["questions"]:
        family = question["family"]
        review = {"family": family, "question": question["slot"]}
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
        else:
            reviews[0] = {
                "family": "UNSOLVED",
                "question": reviews[0]["question"],
                "reason": "ambiguous",
            }
    return {
        "units": reviews,
        "quality": dict.fromkeys(ReviewQuality.model_fields, True),
        "findings": [],
    }


def timed_draft(data):
    """Local schema exercise only. Unique records keep technical fixtures distinct."""
    from .contracts import EXTRACTIVE, MATCHING
    from .draft_contracts_v2 import Generation

    fr = data["language"] == "fr"
    rng = Random(data["_candidate_id"])
    passages = []
    questions = []
    for slot in data["slots"]:
        count = slot["paragraphs"]["max"]
        refs = ascii_lowercase[:count]
        prefix = f"site-{rng.randrange(10**8)}"

        def fragment(i):
            return f"{prefix}-{i}"

        paragraphs = []
        for j, ref in enumerate(refs):
            words = [f"{fragment(i)}" for i in range(len(slot["questions"])) if i % count == j]
            start = "Le registre indique " if fr else "The register lists "
            if j == 1:
                start = (
                    "Le registre est ouvert. Il indique "
                    if fr
                    else "The register is open. It lists "
                )
            text = start + ", ".join(words or [fragment(j)]) + "."
            target = round(slot["words"]["target"] / count)
            sentences = FRENCH if fr else ENGLISH
            if j == 1:
                pronoun = "il" if fr else "it"
                sentences = tuple(
                    s for s in sentences if pronoun not in s.lower().rstrip(".").split()
                )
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
                    instructions="Complétez la tâche." if fr else "Complete the task.",
                    headers=["Site", "Code"] if g["family"] == "TABLE_COMPLETION" else [],
                )
            )
        passages.append(dict(slot=slot["slot"], title=prefix, paragraphs=paragraphs, groups=groups))
        for i, q in enumerate(slot["questions"]):
            family = q["family"]
            ref = refs[i % count]
            anchor = dict(paragraph=ref, text=fragment(i))
            anchors = [anchor]
            if q["competency"] == "R09":
                other = paragraphs[(i + 2) % count]
                anchors.append(dict(paragraph=other["ref"], text=other["text"].split(".")[0]))
            evidence = dict(kind="text", anchors=anchors)
            prompt = (
                f"Quel est le détail du texte numéro {i + 1} ?"
                if fr
                else f"What detail is given in the text at number {i + 1}?"
            )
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
                    expression=dict(paragraph="b", text="Il" if fr else "It"),
                    referent=anchor,
                    additional_anchors=[],
                    answer="a",
                    options=[dict(ref="a", text=fragment(i)), dict(ref="b", text="B")],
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
            return blind_draft(self.draft)
        if data.get("draft_version") == "2.0.0":
            if operation == "refine":
                return data["previous_draft"]
            self.draft = timed_draft(data)
            return self.draft.model_dump()
        if operation == "refine":
            self.draft = GenerationDraft.model_validate(data["previous_draft"])
            return self.draft.model_dump()
        ctx = load_reading_skill(
            operation,
            data["language"],
            data["blueprint_id"],
            data["blueprint_version"],
        )
        candidate_id = data["_candidate_id"]
        allocations = [
            Allocation(
                genre=p["genre"],
                topic=p["topic"],
                families=[q["family"] for q in p["questions"]],
                competencies=[q["competency"] for q in p["questions"]],
            )
            for p in data["slots"]
        ]
        self.draft = draft_from_candidate(
            synthetic(
                ctx,
                seed=int(candidate_id.replace("-", ""), 16),
                allocations=allocations,
                candidate_id=candidate_id,
            ),
            data["slots"],
        )
        return self.draft.model_dump()
