"use client";

import type { Interface } from "@/lib/profiles";
import {
  copy,
  type ModuleEvidence,
  type PhaseEvidence,
  type ReadingPurpose,
  type ReadingResult,
  type WeightedEvidence,
} from "./model";

const competency: Record<string, [string, string]> = {
  R01: ["Main idea", "ایدهٔ اصلی"], R02: ["Explicit detail", "جزئیات روشن"],
  R03: ["Vocabulary in context", "واژگان در بافت"], R04: ["Inference", "استنباط"],
  R05: ["Text organization", "ساختار متن"], R06: ["Reference and cohesion", "ارجاع و پیوستگی"],
  R07: ["Author’s stance", "دیدگاه نویسنده"], R08: ["Argument", "استدلال"],
  R09: ["Synthesis", "ترکیب اطلاعات"],
};

const purposeTitle: Record<ReadingPurpose, [string, string]> = {
  base: ["Base reading assessment", "ارزیابی پایهٔ خواندن"],
  probe: ["Short reading check", "بررسی کوتاه خواندن"],
  challenge: ["C2 challenge", "چالش C2"],
};

function difficultyLabel(label: string, fa: boolean) {
  if (label === "FOUNDATION") return fa ? "پایه" : "Foundation";
  if (label === "CORE") return fa ? "اصلی" : "Core";
  return fa ? "پیشرفته" : "Stretch";
}

function moduleTotal(module: ModuleEvidence) {
  if (module.outcomes) return Object.values(module.outcomes).reduce((sum, n) => sum + n, 0);
  return module.passage_totals?.reduce((sum, n) => sum + n, 0);
}

function ModuleEvidenceView({ module, locale }: { module: ModuleEvidence; locale: Interface }) {
  const fa = locale === "fa";
  const t = copy(locale);
  const names = (ids: string[]) =>
    ids.map(id => competency[id]?.[fa ? 1 : 0] ?? id).join(", ");
  const groups = (values: string[][]) =>
    values.map(group => names(group)).join(" · ") || "—";
  const total = moduleTotal(module);
  return <details className="evidence">
    <summary>
      <bdi>{module.band ?? t("Reading passage", "متن خواندن")}</bdi> ·{" "}
      <bdi>{module.total_correct}{total !== undefined ? `/${total}` : ""}</bdi>{" "}
      {t("correct", "پاسخ درست")}
    </summary>
    {module.outcomes && <p>
      {t("Skipped", "رد شده")}: {module.outcomes.learner_skipped ?? 0} ·{" "}
      {t("Unanswered at timeout", "بی‌پاسخ در پایان زمان")}: {module.outcomes.timeout_unanswered ?? 0} ·{" "}
      {t("Invalid answers", "پاسخ‌های نامعتبر")}: {module.outcomes.invalid_answer ?? 0}
    </p>}
    <dl className="profile-details">
      <div>
        <dt>{t("Passage scores", "امتیاز متن‌ها")}</dt>
        <dd>{module.passage_scores.map((score, i) => <bdi key={i}>
          {i > 0 && " · "}{module.passage_bands[i]} {score}/{module.passage_totals?.[i] ?? "—"}
        </bdi>)}</dd>
      </div>
      <div>
        <dt>{t("Competencies sampled", "مهارت‌های ارزیابی‌شده")}</dt>
        <dd>{names(module.competencies_sampled)}</dd>
      </div>
      <div>
        <dt>{t("Competencies with correct responses", "مهارت‌های دارای پاسخ درست")}</dt>
        <dd>{names(module.competencies_correct) || "—"}</dd>
      </div>
      {module.band && <>
        <div>
          <dt>{t("Supported competency groups", "گروه‌های دارای شواهد کافی")}</dt>
          <dd>{groups(module.competency_groups_supported)}</dd>
        </div>
        <div>
          <dt>{t("Competency groups with insufficient evidence", "گروه‌های دارای شواهد ناکافی")}</dt>
          <dd>{groups(module.competency_groups_not_supported)}</dd>
        </div>
      </>}
    </dl>
  </details>;
}

function PhaseView({ phase, final, locale }: {
  phase: PhaseEvidence; final?: string | null; locale: Interface;
}) {
  const fa = locale === "fa";
  const t = copy(locale);
  const title = purposeTitle[phase.purpose][fa ? 1 : 0];
  const reason = phase.reason === "timeout"
    ? t("Time expired. Saved answers were submitted.", "زمان تمام شد. پاسخ‌های ذخیره‌شده ثبت شدند.")
    : phase.reason === "abandoned"
      ? t("This phase was archived before completion.", "این بخش پیش از تکمیل بایگانی شد.")
      : null;
  return <details className="evidence" open>
    <summary>
      {title} · <bdi>{phase.placement ?? t("No placement", "بدون سطح")}</bdi> ·{" "}
      {t("correct", "پاسخ درست")}: <bdi>{phase.correct}/{phase.valid}</bdi>
    </summary>
    {phase.purpose === "challenge" && <p>{t("Placement after the challenge", "سطح پس از چالش")}:{" "}
      <bdi>{phase.placement ?? final ?? "—"}</bdi></p>}
    {phase.purpose === "probe" && <p>{t(
      "This short check finishes placement between A1 and A2.",
      "این بررسی کوتاه سطح نهایی را بین A1 و A2 مشخص می‌کند.",
    )}</p>}
    {reason && <p role="status">{reason}</p>}
    {Object.entries(phase.difficulty).map(([band, counts]) => <div className="profile-details" key={band}>
      <strong><bdi>{band}</bdi> · {t("Correct by difficulty", "پاسخ درست بر اساس دشواری")}</strong>
      <dl>{Object.entries(counts).map(([label, count]) => <div key={label}>
        <dt>{difficultyLabel(label, fa)}</dt>
        <dd><bdi>{count.correct}/{count.total}</bdi></dd>
      </div>)}</dl>
    </div>)}
    {phase.modules.map((module, i) =>
      <ModuleEvidenceView key={i} module={module} locale={locale} />)}
  </details>;
}

function WeightedResult({ evidence, locale }: { evidence: WeightedEvidence; locale: Interface }) {
  const t = copy(locale);
  const counts = Object.entries(evidence.difficulty).sort(([, a], [, b]) => a.weight - b.weight);
  const total = counts.reduce((sum, [, count]) => sum + count.total, 0);
  const format = new Intl.NumberFormat(locale);
  const fraction = (value: number, max: number) => `${format.format(value)}/${format.format(max)}`;
  return <>
    {evidence.reason === "timeout" && <p role="status">{t(
      "Time expired. Saved answers were submitted.",
      "زمان تمام شد. پاسخ‌های ذخیره‌شده ثبت شدند.",
    )}</p>}
    {evidence.valid === 0 && <p>{t(
      "There were no valid answers. A1 is the lowest band this assessment reports.",
      "هیچ پاسخ معتبری ثبت نشد. A1 پایین‌ترین سطحی است که این ارزیابی گزارش می‌کند.",
    )}</p>}
    <dl className="profile-details">
      <div><dt>{t("Correct answers", "پاسخ‌های درست")}</dt>
        <dd><bdi>{fraction(evidence.correct, total)}</bdi></dd></div>
      <div><dt>{t("Weighted score", "امتیاز وزنی")}</dt>
        <dd><bdi>{fraction(evidence.points, evidence.max_points)}</bdi></dd></div>
    </dl>
    <h4>{t("Correct answers by difficulty", "پاسخ‌های درست بر اساس دشواری")}</h4>
    <dl className="profile-details">
      {counts.map(([band, count]) => <div key={band}>
        <dt><bdi>{band}</bdi></dt>
        <dd><bdi>{fraction(count.correct, count.total)}</bdi>{" · "}
          {t(`${format.format(count.weight)} per correct answer`,
            `${format.format(count.weight)} امتیاز برای هر پاسخ درست`)}
        </dd>
      </div>)}
    </dl>
  </>;
}

export default function ReadingResultV4({ result, locale }: {
  result: ReadingResult; locale: Interface;
}) {
  const t = copy(locale);
  const phases = [result.base, result.probe, result.challenge].filter(
    (phase): phase is PhaseEvidence => !!phase,
  );
  const base = result.base;
  return <section className="placement-panel">
    <h3>{t("Provisional reading estimate", "برآورد اولیهٔ مهارت خواندن")} ·{" "}
      <bdi>{result.level ?? t("Inconclusive", "نتیجه نامشخص")}</bdi></h3>
    <p lang={locale === "fa" ? "fa" : "en"}>{locale === "fa"
      ? "این برآورد آزمایشی است. زمان‌بندی و آستانه‌ها هنوز به کالیبراسیون نیاز دارند."
      : result.limitation}</p>
    {result.fixture && <p className="fixture">{t("Simulated provider · test data", "دادهٔ آزمایشی")}</p>}
    {result.weighted && <WeightedResult evidence={result.weighted} locale={locale} />}
    {base && <p>
      {t("Base placement", "سطح پایه")}: <bdi>{base.placement ?? "—"}</bdi>
      {result.level && <>{t(" · Final placement", " · سطح نهایی")}: <bdi>{result.level}</bdi></>}
    </p>}
    {phases.map(phase => <PhaseView
      key={phase.purpose} phase={phase} final={result.level} locale={locale}/>)}
  </section>;
}
