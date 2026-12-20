"use client";

import { BookOpen, FileText, Headphones, PenLine } from "lucide-react";
import { useState } from "react";
import { usePublicCopy } from "./PublicShell";

const levels = ["A1", "A2", "B1", "B2", "C1", "C2"];

function Trail({ level, label }: { level: string; label: string }) {
  const heights = [120, 103, 78, 71, 41, 22];
  const index = levels.indexOf(level);
  return <div className="trail" dir="ltr">
    <svg viewBox="0 0 480 150" fill="none" aria-hidden="true">
      <circle cx="92" cy="48" r="30" fill="#b9ddac" />
      <path fill="#377461" d="M0 72 Q32 42 63 58 T140 52 Q191 18 250 58 T364 45 Q421 4 480 33 V150H0Z"/>
      <path fill="#245746" d="M0 57 Q40 59 92 90 T220 86 Q272 56 334 64 T480 49 V150H0Z"/>
      <path fill="#123d34" d="M0 106 Q58 88 122 115 T250 113 Q295 87 365 86 T480 63 V150H0Z"/>
      <path stroke="#b9ddac" strokeWidth="2" strokeDasharray="4 5" d="M40 120 C76 121 90 112 120 103 S168 78 200 78 S245 82 280 71 S328 48 360 41 S416 21 440 22"/>
      <path stroke="#b9ddac" strokeWidth="2" strokeLinecap="round" d="M126 25q5 0 7 4q2-4 7-4m6-11q4 0 6 3q2-3 6-3"/>
      {heights.map((y,i) => <circle key={y} cx={40+i*80} cy={y} r="5" stroke="#123d34" strokeWidth="2" fill="#d3e8d5"/>)}
      <g className="trail-pin" style={{transform:`translate(${40+index*80}px,${heights[index]}px)`}}>
        <circle r="17" fill="#dcf49a" opacity=".3"/><circle r="9" fill="#dcf49a" stroke="#123d34" strokeWidth="3"/>
      </g>
    </svg>
    <ol aria-label={label}>{levels.map(item => <li key={item} aria-current={level === item ? "true" : undefined}>{item}</li>)}</ol>
  </div>;
}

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
        <Trail level={skill.level} label={t("CEFR scale", "مقیاس CEFR")} />
    </div>
    <div className="report-skills" role="group" aria-label={t("Explore a sample skill", "مشاهدهٔ نمونهٔ مهارت")}>
      {samples.map(({ name, icon: Icon }, i) => <button key={i} type="button" aria-pressed={i === selected}
        onClick={() => setSelected(i)}><Icon size={16} aria-hidden="true"/>{name}</button>)}
    </div>
  </section>;
}
