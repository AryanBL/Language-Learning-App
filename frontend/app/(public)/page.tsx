"use client";

import Link from "next/link";
import { ArrowDown, ArrowRight } from "lucide-react";
import { usePublicCopy } from "@/components/PublicShell";
import ReadingSample from "@/components/ReadingSample";
import SampleReport from "@/components/SampleReport";

export default function Home() {
  const { t, locale } = usePublicCopy();
  const steps = [
    [t("Assess your skills", "مهارت‌هایتان را بسنجید"), t("Read, write and listen in your target language. Each task gives your placement more evidence.", "به زبان هدف بخوانید، بنویسید و گوش کنید. هر پاسخ شواهد بیشتری برای تعیین سطح فراهم می‌کند.")],
    [t("Build your roadmap", "مسیر یادگیری‌تان را بسازید"), t("Turn your results, goals and available study time into a personal sequence of milestones.", "بر اساس نتیجه، هدف و زمان مطالعه، برنامه‌ای با گام‌های مشخص بسازید.")],
    [t("Practice with feedback", "با بازخورد تمرین کنید"), t("Work on one activity at a time and revisit your saved answers and feedback.", "هر بار روی یک فعالیت تمرکز کنید و بعد پاسخ‌ها و بازخوردهای ذخیره‌شده را مرور کنید.")],
  ];
  return <div className="site-frame landing">
    <section className="hero">
      <div className="hero-copy">
        <p className="eyebrow"><span aria-hidden="true" />{t("English & French assessment", "تعیین سطح انگلیسی و فرانسوی")}</p>
        <h1>{t("Find your level.", "سطحت را بشناس.")}<br/>
          <em>{t("Know what to ", "قدم بعدی را ")}<br/><span>{t("practice next.", "پیدا کن.")}</span></em>
        </h1>
        <p>{t("Assess your reading, writing and listening. Get a provisional CEFR placement and a study plan shaped by your results.", "خواندن، نوشتن و شنیدن را بسنجید. برآورد اولیهٔ سطح CEFR و برنامهٔ مطالعهٔ متناسب با نتیجهٔ خود را دریافت کنید.")}</p>
        <div className="actions">
          <Link className="button" href="/register">{t("Start your assessment", "شروع تعیین سطح")} <ArrowRight size={17} className="direction-arrow" /></Link>
          <a className="text-action" href="#how-it-works">{t("How it works", "روش یادگیری")} <ArrowDown size={16}/></a>
        </div>
      </div>
      <SampleReport />
    </section>
    <section className="home-steps" id="how-it-works" aria-labelledby="how-title">
      <h2 id="how-title">{t("From placement to practice", "از تعیین سطح تا تمرین")}</h2>
      <ol className="process-list">{steps.map(([title, copy], i) => <li key={i}>
        <span className="step-number" aria-hidden="true">{new Intl.NumberFormat(locale,{minimumIntegerDigits:2}).format(i+1)}</span>
        <h3>{title}</h3><p>{copy}</p>
      </li>)}</ol>
      <ReadingSample />
    </section>
  </div>;
}
