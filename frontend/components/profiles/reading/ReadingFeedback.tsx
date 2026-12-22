"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import type { Interface, ReadingFeedbackView } from "@/lib/profiles";

export default function ReadingFeedback({ attempt, initial, locale }: {
  attempt: string;
  initial: ReadingFeedbackView;
  locale: Interface;
}) {
  const [updated, setUpdated] = useState<ReadingFeedbackView | null>(null);
  const { report_status: status, report } = updated ?? initial;
  const t = (en: string, fa: string) => locale === "fa" ? fa : en;

  useEffect(() => {
    if (status !== "pending") return;
    let active = true;
    let timer: number;
    async function refresh() {
      try {
        const response = await api<{ reading: ReadingFeedbackView }>(attempt, {
          signal: AbortSignal.timeout(8000),
        });
        if (active && response.reading?.report_status) setUpdated(response.reading);
      } catch {
        // Preserve the deterministic result during a transient connection failure.
      }
      if (active) timer = window.setTimeout(refresh, 5000);
    }
    timer = window.setTimeout(refresh, 3000);
    return () => { active = false; window.clearTimeout(timer); };
  }, [attempt, status]);

  if (status === "pending") return <p role="status">{t(
    "Preparing your reading feedback…", "بازخورد خواندن در حال آماده‌سازی است…")}</p>;
  if (status === "failed") return <p role="status">{t(
    "Reading feedback is unavailable. Your assessment result is saved.",
    "بازخورد خواندن در دسترس نیست. نتیجهٔ ارزیابی ذخیره شده است.")}</p>;
  if (!report) return null;
  return <section className="reading-feedback">
    <h3>{t("Reading feedback", "بازخورد خواندن")}</h3>
    <p lang="en" dir="ltr">{report.summary}</p>
    {report.strengths.length > 0 && <>
      <h4>{t("Strengths", "نقاط قوت")}</h4>
      <ul lang="en" dir="ltr">{report.strengths.map((s, i) => <li key={i}>{s}</li>)}</ul>
    </>}
    <h4>{t("Next steps", "گام‌های بعدی")}</h4>
    <ol lang="en" dir="ltr">{report.next_steps.map((s, i) => <li key={i}>{s}</li>)}</ol>
    {report.resources.map((item, i) => <p lang="en" dir="ltr" key={i}>
      <a href={item.url} target="_blank" rel="noopener noreferrer">{item.title}</a>
      {" · "}{item.practice}
    </p>)}
  </section>;
}
