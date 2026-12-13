"""Deterministic writing fixtures. These tasks and judgments are development-only."""

from hashlib import sha256

from app.assessment.contracts import BANDS
from app.assessment.writing import ai, bank, validation

SCENARIOS = {
    "en": [
        (
            "A change of plan",
            "You planned to help at a book exchange. The time has changed.",
            "the book exchange organizer",
            "sharing the new plan with other volunteers",
        ),
        (
            "The courtyard",
            "A courtyard can be used as a quiet space or for group activities.",
            "the community group",
            "explaining a choice about the courtyard",
        ),
        (
            "A repair workshop",
            "A neighborhood group wants to hold a small repair workshop.",
            "the workshop coordinator",
            "making the workshop easy to join",
        ),
        (
            "A shared garden",
            "A group has a small shared garden and two possible meeting times.",
            "the garden group",
            "deciding how to organize the group",
        ),
    ],
    "fr": [
        (
            "Un changement d’horaire",
            "Tu aides à organiser un échange de livres. L’horaire change.",
            "la personne qui organise l’échange",
            "communiquer le nouveau programme",
        ),
        (
            "La cour",
            "Une cour peut servir d’espace calme ou accueillir des activités de groupe.",
            "le groupe du quartier",
            "expliquer un choix pour la cour",
        ),
        (
            "Un atelier de réparation",
            "Un groupe du quartier prépare un atelier de réparation.",
            "la personne qui prépare l’atelier",
            "faciliter la participation à l’atelier",
        ),
        (
            "Un jardin partagé",
            "Le groupe d’un jardin partagé hésite entre deux horaires.",
            "le groupe du jardin",
            "choisir une façon d’organiser le groupe",
        ),
    ],
}
MOVES = {
    "en": [
        ["Give two useful details.", "Say what you want the reader to know or do."],
        ["Explain what you suggest and why.", "Include practical details for the reader."],
        [
            "Explain the situation and your preferred option.",
            "Support your suggestion with a reason and an example.",
        ],
        [
            "Compare two plausible approaches and their trade-offs.",
            "Recommend one approach and explain how to address a drawback.",
        ],
        [
            "Develop a recommendation that balances the readers’ competing needs.",
            "Address a plausible objection and explain when your proposal would change.",
        ],
        [
            "Develop a recommendation that preserves important distinctions between the options.",
            "Address a nuanced objection and qualify your recommendation "
            "where the reader’s priorities differ.",
        ],
    ],
    "fr": [
        ["Donne deux détails utiles.", "Dis ce que le lecteur doit savoir ou faire."],
        ["Explique ce que tu proposes et pourquoi.", "Ajoute des détails utiles au lecteur."],
        [
            "Explique la situation et indique ta préférence.",
            "Justifie ta proposition par une raison et un exemple.",
        ],
        [
            "Compare deux approches possibles et leurs compromis.",
            "Recommande une approche et explique comment limiter un inconvénient.",
        ],
        [
            "Formule une recommandation qui concilie les besoins des lecteurs.",
            "Réponds à une objection et précise quand ta proposition devrait changer.",
        ],
        [
            "Formule une recommandation qui préserve les distinctions entre les options.",
            "Réponds à une objection nuancée et adapte ta recommandation "
            "aux priorités des lecteurs.",
        ],
    ],
}


def seed(db, skill, config):
    validation.require(
        all(
            ai.selected_provider(config, op) == "fixture" for op in ("generate", "review", "refine")
        ),
        "Fixtures require the fixture provider",
    )
    count = 0
    for language, scenarios in SCENARIOS.items():
        for key, blueprint in skill.blueprints.items():
            modes = {}
            for family in blueprint["task_families"]:
                try:
                    _, entry = skill.selection(key, family)
                except ValueError:
                    continue
                modes.setdefault(entry["mode"], family)
            for mode, family in modes.items():
                for variant, scenario in enumerate(scenarios):
                    title, story, audience, purpose = scenario
                    task_id = f"fixture-{language}-{key.lower()}-{mode}-{variant}"
                    identity = validation.task_identity(
                        skill, config, key, family, language, task_id, task_id + "-r1"
                    )
                    if db.execute(
                        "SELECT 1 FROM writing_v2_bank WHERE revision_id=%s",
                        (identity["revision_id"],),
                    ).fetchone():
                        continue
                    ideas = MOVES[language][BANDS.index(blueprint["target_level"])]
                    command = (
                        {
                            "en": "Write a message for",
                            "fr": "Écris un message pour",
                        }
                        if mode == "interaction"
                        else {
                            "en": "Write a short piece for",
                            "fr": "Écris un court texte pour",
                        }
                    )[language]
                    instructions = [f"{command} {audience}.", *ideas]
                    if key == "screening":
                        instructions += [
                            "Optional: suggest a different plan."
                            if language == "en"
                            else "Facultatif : propose un autre projet."
                        ]
                    fictional = (
                        "You can invent details."
                        if language == "en"
                        else "Tu peux inventer les détails."
                    )
                    goals = dict.fromkeys(blueprint["mandatory_competencies"], "mandatory")
                    if key == "A1" and "W06" in skill.families[family]["competencies"]:
                        goals["W06"] = "supporting"
                    words = blueprint["response"]["recommended_words"]
                    common = {
                        **{k: identity[k] for k in ("task_id", "revision_id", "language")},
                        "schema_version": config["contracts_version"],
                    }
                    public = {
                        **common,
                        "title": title,
                        "scenario": f"{story} {fictional}",
                        "audience": audience,
                        "purpose": purpose,
                        "instructions": instructions,
                        "materials": [],
                        "response_length_guidance": {
                            "min_words": words["min"],
                            "max_words": words["max"],
                        },
                    }
                    private = {
                        **identity,
                        **common,
                        "intended_use": "screening" if key == "screening" else "targeted",
                        "requirements": [
                            {
                                "id": f"move-{i}",
                                "action": action,
                                "kind": "optional"
                                if key == "screening" and i == len(instructions)
                                else "required",
                            }
                            for i, action in enumerate(instructions, 1)
                        ],
                        "opportunities": [
                            {
                                "competency_id": cid,
                                "priority": priority,
                                "requirement_ids": ["move-2", "move-3"],
                                "expected_evidence": "Original relevant practical details.",
                            }
                            for cid, priority in goals.items()
                        ],
                        "expected_response": "An original text for the stated audience.",
                        "difficulty_justification": "Synthetic workflow test content.",
                        "risk_notes": [],
                    }
                    output = {
                        "schema_version": common["schema_version"],
                        "public": public,
                        "private_metadata": private,
                    }
                    checks = skill.schemas[skill.operation_schemas["review"]]["properties"][
                        "checks"
                    ]
                    review = {
                        "schema_version": common["schema_version"],
                        "task_id": task_id,
                        "revision_id": identity["revision_id"],
                        "review_id": task_id + "-review",
                        "decision": "accepted",
                        "checks": dict.fromkeys(checks["properties"], "pass"),
                        "observed_level": blueprint["target_level"],
                        "observed_competencies": list(goals),
                        "findings": [],
                    }
                    validation.candidate(skill, output, identity, key)
                    validation.review(skill, review, public, private, review["review_id"])
                    # Screening and level tasks must remain distinguishable in the global bank.
                    fingerprint = validation.fingerprint(public)
                    if db.execute(
                        """SELECT 1 FROM writing_v2_bank
                                     WHERE language=%s AND fingerprint=%s""",
                        (language, fingerprint),
                    ).fetchone():
                        continue
                    bank.record(
                        db,
                        identity,
                        key,
                        config,
                        f"fixture-topic-{variant}",
                        "approved",
                        output=output,
                        review=review,
                        fixture=True,
                        provenance={"source": "synthetic-fixture"},
                    )
                    count += 1
    return count


def rate(skill, ids, private, text, skipped, *, fixture=False):
    empty = not (text or "").strip()
    if not (fixture or empty or skipped):
        raise ValueError("Offline rating requires a blank sample or fixture configuration")
    usable = fixture and not skipped and len((text or "").split()) >= 8
    first = (text or "").strip().splitlines()[0][:110].strip() if usable else ""
    spans = [{"id": "s1", "quote": first, "occurrence": 1}] if first else []
    anchors = {"span_ids": ["s1"] if first else [], "requirement_ids": []}
    dimensions = []
    competencies = []
    details = (
        "The sample includes relevant details."
        if private["language"] == "en"
        else "Le texte contient des détails pertinents."
    )
    opportunities = {row["competency_id"] for row in private["opportunities"]}
    for cid in sorted(opportunities):
        competencies.append(
            {
                "schema_version": ids["schema_version"],
                "competency_id": cid,
                "status": "demonstrated" if usable else "insufficient",
                "sufficiency": "sufficient" if usable else "none",
                "demonstrated_level": private["target_level"] if usable else None,
                "performance": "adequate" if usable else "insufficient",
                "strengths": [{"feature": details, "anchors": anchors}] if usable else [],
                "weaknesses": [],
                "limitation_codes": [],
                "justification": details if usable else "No usable sample.",
            }
        )
    for name in skill.dimensions:
        strengths = [c for c in sorted(opportunities) if skill.competencies[c]["dimension"] == name]
        observed = bool(strengths and usable)
        dimensions.append(
            {
                "dimension_id": name,
                "demonstrated_level": private["target_level"] if observed else None,
                "sufficiency": "sufficient" if observed else "none",
                "performance": "adequate" if observed else "insufficient",
                "uncertainty": "low" if observed else "high",
                "strength_competencies": strengths if observed else [],
                "weakness_competencies": [],
                "anchors": anchors if observed else {"span_ids": [], "requirement_ids": []},
                "limitations": [],
                "justification": details if observed else "No usable sample.",
            }
        )
    return {
        **ids,
        "response_status": "skipped"
        if skipped
        else "empty"
        if empty
        else "usable"
        if usable
        else "partial",
        "sample_performance": "adequate" if usable else "insufficient",
        "sample_level": private["target_level"] if usable else None,
        "sample_sufficiency": "sufficient" if usable else "none",
        "uncertainty": "low" if usable else "high",
        "flags": [] if usable or empty else ["short_sample"],
        "limitations": [],
        "spans": spans,
        "dimensions": dimensions,
        "competencies": competencies,
    }


def evidence_id(submission, operation, competency, span):
    return "q-" + sha256(f"{submission}:{operation}:{competency}:{span}".encode()).hexdigest()[:32]
