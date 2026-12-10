"""Synthetic V2 modules for contract and application tests only."""

import json
from random import Random

from app.assessment.reading import bank
from app.assessment.reading.contracts import Candidate, ReviewQuality
from app.assessment.reading.skill import ROOT, Allocation, load_reading_skill, select_allocations
from app.assessment.reading.text import word_count

VERSION = "1.0.0"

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


def authored(example):
    public = json.loads((ROOT / "examples/valid" / f"{example}-public.json").read_text())
    payload = json.loads((ROOT / "examples/valid" / f"{example}-private.json").read_text())
    payload.pop("generation_metadata")
    for key in payload["private_answers"]:
        key["evidence"] = {
            "searched_paragraph_ids": [],
            "support_absent": None,
            "contradiction_absent": None,
            **key["evidence"],
        }
        key.setdefault("normalization", None)
        if key["normalization"]:
            key["normalization"]["surrounding_punctuation"] = ""
    return Candidate.model_validate(
        {
            **payload,
            "public": public,
            "generation": {"rationale": "Authored skill example", "replaces_candidate_id": None},
        }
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


def correct_responses(candidate):
    return {
        entry["unit_id"]: {"status": "answered", "answer": entry["answer"]}
        for entry in blind_result(candidate)["units"]
    }


class FakeProvider:
    def __init__(self, *, seed=1, defects=()):
        self.seed = seed
        self.defects = list(defects)
        self.calls = []
        self.generated = {}

    def complete(self, schema, operation, data, system):
        defect = self.defects.pop(0) if self.defects else None
        self.calls.append((operation, data, system))
        if defect == "malformed":
            return {"unknown": "invalid"}, "fixture-generation", {}
        if operation == "review":
            assert "private_answers" not in str(data)
            assert "previous_content" not in data and "rejected_candidate" not in data
            candidate = next(
                c for c in self.generated.values() if c.public.model_dump() == data["public"]
            )
            value = blind_result(candidate)
            if defect == "disagreement":
                value["units"][0]["answer"] = "wrong"
            return value, "fixture-blind-review", {"total_tokens": 1}
        ctx = load_reading_skill(operation, data["language"], data["blueprint_id"], VERSION)
        previous = data.get("rejected_candidate")
        candidate = synthetic(
            ctx,
            seed=self.seed + len(self.generated),
            allocations=[Allocation.model_validate(row) for row in data["allocations"]],
            candidate_id=data["candidate_id"],
            replaces=previous["candidate_id"] if previous else None,
        )
        if previous:
            # Alternate passages and units need fresh IDs.
            candidate = type(candidate).model_validate_json(
                candidate.model_dump_json().replace("passage-", "replacement-")
            )
        self.generated[candidate.candidate_id] = candidate
        return candidate.model_dump(), "fixture-generation", {"total_tokens": 2}


def stock(db, language, blueprint, seed=1, *, semantic=None):
    provider = FakeProvider(seed=seed)
    result = bank.generate(db, language, blueprint, provider, semantic=semantic, fixture=True)
    assert result.module_id, result.reasons
    return result.module_id, provider.generated[result.module_id]
