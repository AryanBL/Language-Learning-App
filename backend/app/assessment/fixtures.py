"""Synthetic engineering samples, available only with an explicit local/test configuration."""

from app.assessment.contracts import BANDS

TOPICS = {
    "en": ["the library", "the market", "the theatre", "the museum", "the station"],
    "fr": ["la bibliothèque", "le marché", "le théâtre", "le musée", "la gare"],
}
WRITING = {
    "en": [
        "Introduce yourself in a short message to a new neighbour.",
        "Describe a recent visit and say what you enjoyed there.",
        "Write an email about a change of plans and explain your reasons.",
        "Write to a local newspaper defending a proposal and addressing one objection.",
        "Develop a nuanced proposal for two audiences with competing priorities.",
        "Reconcile conflicting accounts in an editorial and qualify your conclusion.",
    ],
    "fr": [
        "Présentez-vous à un nouveau voisin dans un court message.",
        "Racontez une visite récente et dites ce que vous avez apprécié.",
        "Écrivez un courriel pour expliquer un changement de projet et vos raisons.",
        "Écrivez au journal local pour défendre une proposition et répondre à une objection.",
        "Proposez une solution nuancée à deux publics dont les priorités divergent.",
        "Réconciliez deux récits contradictoires dans un éditorial en nuançant votre conclusion.",
    ],
}


def simulate(op, c):
    lang, band, n = c["language"], c["band"], c["ordinal"] - 1
    base = {k: c[k] for k in ("language", "skill", "band", "rubric_version")}
    topic = TOPICS[lang][n]
    if c.get("purpose") == "practice":
        topic = c["theme"]
        if c["previous"]:
            topic += f" ({c.get('sample_variant', 1)})"
    else:
        variant = c.get("sample_variant", 0)
        if variant:
            topic += (" près du parc" if lang == "fr" else " near the park") + f" ({variant})"
    if op == "evaluate":
        fr = c["support_language"] == "fr"
        # This rule tests orchestration only. A fixture verdict is never a live AI judgment.
        verdict = "meets" if len(c["answer"].split()) >= 12 else "insufficient"
        note = (
            "Cet exemple simulé vérifie uniquement le parcours de test."
            if fr
            else "This simulated sample verifies only the test workflow."
        )
        return {
            **base,
            "support_language": c["support_language"],
            "verdict": verdict,
            "findings": [
                {
                    "criterion": k,
                    "verdict": verdict,
                    "excerpt": c["answer"].strip()[:100],
                    "explanation": note,
                }
                for k in c["criteria"]
            ],
            "strengths": [],
            "weaknesses": [],
            "limitation": note,
        }
    if c["skill"] == "writing":
        suffix = f" Situation : {topic}." if lang == "fr" else f" Setting: {topic}."
        return {**base, "prompt": WRITING[lang][BANDS.index(band)] + suffix}
    # Small synthetic examples illustrate the six bands. Live tasks come from the provider.
    passage, question, key, distractors, anchor, criterion = READING[lang][BANDS.index(band)]
    if c["skill"] == "listening":
        idx = BANDS.index(band)
        passage += " " + LISTENING_TAIL[lang][idx]
        criterion = "gist" if criterion == "main_idea" else (
            "inference" if criterion == "argument" else criterion
        )
    passage = passage.format(topic=topic)
    prompt = question.format(topic=topic)
    choices = [key, *distractors]
    offset = n % 4
    return {
        **base,
        "prompt": prompt,
        "passage": passage,
        "choices": choices[-offset:] + choices[:-offset],
        "answer_index": offset,
        "anchor": anchor,
        "criterion": criterion,
    }


READING = {
    "en": [
        (
            "A sign outside {topic} reads: We open at nine this morning.",
            "When does {topic} open?",
            "At nine.",
            ["At noon.", "At six.", "At midnight."],
            "at nine",
            "detail",
        ),
        (
            "Sam will meet his sister near {topic}. She asks him to bring a coat because "
            "rain is expected.",
            "Why should Sam take a coat to {topic}?",
            "Rain is expected.",
            ["It is snowing.", "His coat is new.", "His sister lost her bag."],
            "rain is expected",
            "detail",
        ),
        (
            "When the bus route changed, staff at {topic} noticed fewer evening visitors. "
            "A later bus brought many of them back.",
            "What explains the change in visits to {topic}?",
            "Access depended on the bus timetable.",
            ["Tickets became expensive.", "The building closed.", "Visitors disliked the staff."],
            "A later bus brought many of them back",
            "main_idea",
        ),
        (
            "Managers at {topic} point to shorter queues as proof of success. Residents "
            "counter that some people have stopped trying to enter.",
            "What do residents imply about queues at {topic}?",
            "Short queues may hide unmet demand.",
            ["Demand has been met.", "Entrance is now free.", "Residents prefer long queues."],
            "some people have stopped trying to enter",
            "inference",
        ),
        (
            "A review of {topic} praises its consultation process, then quietly notes "
            "that the final plan predates every public meeting.",
            "What reservation does the review express about {topic}?",
            "The consultation may have had little influence.",
            [
                "Too few meetings were scheduled.",
                "The report supports an immediate closure.",
                "No plan was written.",
            ],
            "the final plan predates every public meeting",
            "argument",
        ),
        (
            "The essay calls {topic} a triumph of openness: its doors, it observes, are "
            "equally wide for everyone who can afford the journey. "
            "The qualification does much of the argumentative work.",
            "How does the essay qualify its praise of {topic}?",
            "Formal access can conceal material exclusion.",
            [
                "Door width determines demand.",
                "Every visitor receives a travel grant.",
                "The building has too few exits.",
            ],
            "everyone who can afford the journey",
            "inference",
        ),
    ],
    "fr": [
        (
            "Une affiche devant {topic} indique : nous ouvrons à neuf heures ce matin.",
            "À quelle heure ouvre ce lieu ({topic}) ?",
            "À neuf heures.",
            ["À midi.", "À six heures.", "À minuit."],
            "à neuf heures",
            "detail",
        ),
        (
            "Sam retrouve sa sœur près de ce lieu : {topic}. Elle lui demande de prendre "
            "un manteau car on annonce de la pluie.",
            "Pourquoi Sam prend-il un manteau pour aller vers {topic} ?",
            "Il risque de pleuvoir.",
            ["Il neige déjà.", "Son manteau est neuf.", "Sa sœur a perdu son sac."],
            "on annonce de la pluie",
            "detail",
        ),
        (
            "Après un changement des horaires de bus, le personnel remarque une baisse "
            "des visites du soir. Un bus tardif ramène le public vers ce lieu : {topic}.",
            "Pourquoi les visites de ce lieu ({topic}) ont-elles varié ?",
            "Les horaires de transport influencent la fréquentation.",
            ["Le tarif a doublé.", "Le bâtiment est fermé.", "Le public refuse les invitations."],
            "Un bus tardif ramène le public",
            "main_idea",
        ),
        (
            "Pour la direction, les files plus courtes devant {topic} témoignent du "
            "succès du projet. Les habitants rappellent que certains ont renoncé à entrer.",
            "Quelle réserve les habitants expriment-ils au sujet de {topic} ?",
            "Une file courte peut cacher des besoins insatisfaits.",
            [
                "Tout le monde est satisfait.",
                "Les billets sont gratuits.",
                "Les habitants aiment attendre.",
            ],
            "certains ont renoncé à entrer",
            "inference",
        ),
        (
            "Le rapport sur {topic} salue la consultation publique, puis précise avec "
            "discrétion que le projet définitif précédait toutes les réunions.",
            "Que suggère le rapport au sujet de {topic} ?",
            "La consultation a probablement peu influencé le projet.",
            [
                "Il fallait moins de réunions.",
                "Le rapport exige une fermeture.",
                "Aucun projet ne fut rédigé.",
            ],
            "le projet définitif précédait toutes les réunions",
            "argument",
        ),
        (
            "Selon cet essai, {topic} incarne une ouverture exemplaire : ses portes "
            "seraient aussi larges pour tous ceux qui peuvent payer le trajet. "
            "Toute la portée de son éloge tient à cette dernière réserve.",
            "Comment interpréter cet éloge de {topic} ?",
            "Une ouverture de principe peut masquer une exclusion matérielle.",
            [
                "La largeur des portes explique tout.",
                "Le voyage est offert à tous.",
                "Il manque des issues de secours.",
            ],
            "ceux qui peuvent payer le trajet",
            "inference",
        ),
    ],
}


# These synthetic samples exercise stream decoding and controls, not pedagogical calibration.
LISTENING_TAIL = {
    "en": [
        "Please come in and say hello.",
        "They plan to stop for lunch together after they meet.",
        "The evening schedule is especially important to residents who finish work late.",
        "The survey also found that the problem affects residents with small children. "
        "Some only have a short window after work and cannot afford to wait outside.",
        "Critics pointed out that the consultation document did not say how feedback would "
        "affect the decision. The organisers agreed to release a more detailed account.",
        "The author concedes that nobody is deliberately turned away, yet questions whose "
        "absence the management treats as inevitable. That distinction unsettles the public "
        "claim that any remaining imbalance merely reflects personal choice.",
    ],
    "fr": [
        "Vous pouvez entrer et dire bonjour.",
        "Ils iront déjeuner ensemble après leur rendez-vous.",
        "Les horaires du soir comptent surtout pour les habitants qui terminent tard leur travail.",
        "Le sondage montre que les familles avec de jeunes enfants sont particulièrement "
        "touchées. Certaines ne disposent que de quelques minutes après le travail et ne "
        "peuvent pas se permettre une longue attente.",
        "Les critiques ont rappelé que le document de consultation ne précisait pas "
        "comment les contributions pèseraient sur la décision. Les responsables se sont "
        "engagés à publier un compte rendu plus détaillé.",
        "Le récit admet que personne ne se voit refuser explicitement l'entrée, tout en "
        "interrogeant le caractère prétendument inévitable de certaines absences. Cette nuance "
        "fragilise ainsi l'affirmation selon laquelle tout écart persistant découlerait simplement "
        "de préférences individuelles.",
    ],
}
