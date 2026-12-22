"use client";

import { useId, useState } from "react";
import { usePublicCopy } from "./PublicShell";

const questions = {
  passage: "The library usually closes at six. This Friday it will stay open until eight for a reading group.",
  prompt: "When does the library close this Friday?",
  choices: ["At six.", "At eight."],
};

export default function ReadingSample() {
  const { t } = usePublicCopy();
  const [choice, setChoice] = useState<number | null>(null);
  const group = useId();
  const sample = questions;
  return <section className="reading-sample" id="sample-question" aria-labelledby="question-title">
    <div>
      <h2 id="question-title">{t("Try a reading question", "یه سؤال رو امتحان کن")}</h2>
      <p>{t("Choose an answer for instant feedback. This example doesn’t affect your assessment.", "یه جواب انتخاب کن تا همون لحظه بازخورد بگیری. این سؤال روی نتیجهٔ تعیین سطحت اثری نداره.")}</p>
    </div>
    <div className="sample-question">
      <div lang="en" dir="ltr">
        <blockquote>{sample.passage}</blockquote>
        <fieldset><legend>{sample.prompt}</legend>
          {sample.choices.map((answer, index) => <label key={answer} className="sample-choice">
            <input type="radio" name={group} checked={index === choice} onChange={() => setChoice(index)} />{answer}
          </label>)}
        </fieldset>
      </div>
      <p className="sample-feedback" role="status">{choice === null ? "" : choice === 1 ?
        t("Correct. Friday has a later closing time.", "درسته! کتابخونه جمعه دیرتر بسته می‌شه.") :
        t("That is the usual closing time. Read the second sentence and try again.", "این ساعت همیشگیه. جملهٔ دوم رو دوباره بخون و یه بار دیگه امتحان کن.")}</p>
    </div>
  </section>;
}
