"use client";

import { BookOpen, FileText, Headphones, PenLine } from "lucide-react";
import { useState } from "react";
import { usePublicCopy } from "./PublicShell";

import BandScale from "./BandScale";

export default function SampleReport() {
  const [selected, setSelected] = useState(0);
  const { t } = usePublicCopy();
  const samples = [
    { name: t("Reading", "خواندن"), level: "B1", icon: BookOpen, description: t("Can follow the main points of a familiar text.", "می‌تواند نکات اصلی متنی دربارهٔ موضوعی آشنا را دنبال کند.") },
    { name: t("Writing", "نوشتن"), level: "A2", icon: PenLine, description: t("Can write short messages about everyday needs.", "می‌تواند دربارهٔ نیازهای روزمره پیام‌های کوتاه بنویسد.") },
    { name: t("Listening", "شنیدن"), level: "B2", icon: Headphones, description: t("Can follow a sustained discussion on a familiar topic.", "می‌تواند بحثی طولانی دربارهٔ موضوعی آشنا را دنبال کند.") },
  ];
  const skill = samples[selected];
  return <section className="sample-report" id="sample-report" aria-labelledby="sample-title">
    <div className="report-heading"><h2 id="sample-title"><FileText size={17} aria-hidden="true"/>{t("Placement report", "گزارش تعیین سطح")}</h2>
      <span className="sample-label">{t("Sample data", "دادهٔ نمونه")}</span></div>
    <div className="report-body">
      <div className="report-score" aria-live="polite">
        <span className="report-caption">{skill.name} · {t("Estimated level", "سطح تخمینی")}</span>
        <strong dir="ltr">{skill.level}</strong>
        <p>{skill.description}</p>
      </div>
      <BandScale level={skill.level} label={t("CEFR scale", "مقیاس CEFR")} />
    </div>
    <div className="report-skills" role="group" aria-label={t("Explore a sample skill", "مشاهدهٔ نمونهٔ مهارت")}>
      {samples.map(({ name, icon: Icon }, i) => <button key={i} type="button" aria-pressed={i === selected}
        onClick={() => setSelected(i)}><Icon size={16} aria-hidden="true"/>{name}</button>)}
    </div>
  </section>;
}
