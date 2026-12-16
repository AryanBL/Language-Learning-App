"use client";

import Link from "next/link";
import { ArrowDown, ArrowRight } from "lucide-react";
import { usePublicCopy } from "@/components/PublicShell";
import ReadingSample from "@/components/ReadingSample";
import SampleReport from "@/components/SampleReport";

export default function Home() {
  const { t, locale } = usePublicCopy();
  const steps = [
    [t("Find your level", "سطحت رو پیدا کن"), t("Read a passage, write a response and listen to a recording. Get a separate estimate for each skill.", "یه متن بخون، چند خط بنویس و به یه فایل صوتی گوش بده تا سطح تقریبی هر مهارت رو ببینی.")],
    [t("Plan your week", "برنامه‌ات رو بچین"), t("Build a study plan around your results, your goals and the time you have each day.", "با توجه به نتیجه‌ات، هدفت و وقتی که هر روز داری، برنامه‌ات رو بچین.")],
    [t("Practice with feedback", "تمرین کن و بازخورد بگیر"), t("Take on one activity at a time. Come back to your answers and feedback whenever you like.", "هر بار یه تمرین انجام بده. هر وقت خواستی می‌تونی جواب‌ها و بازخوردها رو مرور کنی.")],
  ];
  return <div className="site-frame landing">
    <section className="hero">
      <div className="hero-copy">
        <h1>{t("What should you practice next?", "امروز چی تمرین کنیم؟")}</h1>
        <p>{t("Find your level in English or French. Get a CEFR estimate for reading, writing and listening, then build a daily plan around the skills you need most.", "ببین توی خوندن، نوشتن و شنیدن به انگلیسی یا فرانسوی در چه سطحی هستی. بعد با توجه به سطح تقریبی‌ات در CEFR، برای هر روزت برنامه بچین.")}</p>
        <div className="actions">
          <Link className="button" href="/register">{t("Start your assessment", "شروع تعیین سطح")} <ArrowRight size={17} className="direction-arrow" /></Link>
          <a className="text-action" href="#sample-question">{t("Try a question", "یه سؤال امتحان کن")} <ArrowDown size={16}/></a>
        </div>
      </div>
      <SampleReport />
    </section>
    <ReadingSample />
    <section className="home-steps" id="how-it-works" aria-labelledby="how-title">
      <h2 id="how-title">{t("From placement to practice", "از تعیین سطح تا تمرین")}</h2>
      <ol className="process-list">{steps.map(([title, copy], i) => <li key={i}>
        <span className="step-number" aria-hidden="true">{new Intl.NumberFormat(locale,{minimumIntegerDigits:2}).format(i+1)}</span>
        <h3>{title}</h3><p>{copy}</p>
      </li>)}</ol>
    </section>
  </div>;
}
