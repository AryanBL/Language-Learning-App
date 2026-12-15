"use client";

import { useId, useState } from "react";
import { usePublicCopy } from "./PublicShell";
import type { Language } from "@/lib/profiles";

const questions = {
  en: {
    passage: "The library usually closes at six. This Friday it will stay open until eight for a reading group.",
    prompt: "When does the library close this Friday?",
    choices: ["At six.", "At eight."],
  },
  fr: {
    passage: "La bibliothèque ferme habituellement à dix-huit heures. Ce vendredi, elle restera ouverte jusqu’à vingt heures pour une soirée de lecture.",
    prompt: "À quelle heure la bibliothèque fermera-t-elle ce vendredi ?",
    choices: ["À dix-huit heures.", "À vingt heures."],
  },
};

export default function ReadingSample() {
  const { t } = usePublicCopy();
  const [language, setLanguage] = useState<Language>("fr");
  const [choice, setChoice] = useState<number | null>(null);
  const group = useId();
  const sample = questions[language];
  return <section className="reading-sample" id="sample-question" aria-labelledby="question-title">
    <div>
      <h2 id="question-title">{t("Try a sample reading question", "یک نمونه سؤال خواندن را امتحان کنید")}</h2>
      <p>{t("Choose an answer to see the feedback. This example doesn’t affect your assessment.", "برای دیدن بازخورد، یک پاسخ را انتخاب کنید. این نمونه در ارزیابی شما تأثیری ندارد.")}</p>
    </div>
    <div className="sample-question">
      <label>{t("Exercise language", "زبان تمرین")}
        <select value={language} onChange={event => {
          setLanguage(event.target.value as Language);
          setChoice(null);
        }}>
          <option value="fr" lang="fr" dir="ltr">Français</option><option value="en" lang="en" dir="ltr">English</option>
        </select>
      </label>
      <div lang={language} dir="ltr">
        <blockquote>{sample.passage}</blockquote>
        <fieldset><legend>{sample.prompt}</legend>
          {sample.choices.map((answer, index) => <label key={answer} className="sample-choice">
            <input type="radio" name={group} checked={index === choice} onChange={() => setChoice(index)} />{answer}
          </label>)}
        </fieldset>
      </div>
      <p className="sample-feedback" role="status">{choice === null ? "" : choice === 1 ?
        t("Correct. Friday has a later closing time.", "درست است. کتابخانه جمعه دیرتر بسته می‌شود.") :
        t("That is the usual closing time. Read the second sentence and try again.", "این ساعتِ معمولِ تعطیلی است. جملهٔ دوم را بخوانید و دوباره تلاش کنید.")}</p>
    </div>
  </section>;
}
