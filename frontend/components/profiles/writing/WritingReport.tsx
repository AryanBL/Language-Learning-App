import { type Attempt, type Local, type Report } from "./model";

const dimensions: Record<string, [string, string]> = {
  task_communication: ["Task and communication", "انجام تکلیف و ارتباط"],
  coherence_cohesion: ["Organization and cohesion", "سازمان‌دهی و پیوستگی"],
  lexical_resource: ["Vocabulary", "واژگان"], grammar: ["Grammar", "دستور زبان"],
};

const competencies: Record<string, [string, string]> = {
  W01: ["Completing the task", "انجام خواسته‌های تکلیف"],
  W02: ["Communicating clearly", "انتقال روشن منظور"],
  W03: ["Developing ideas", "پرورش ایده‌ها"], W04: ["Organization", "سازمان‌دهی"],
  W05: ["Coherence", "انسجام"], W06: ["Linking ideas", "پیوند ایده‌ها"],
  W07: ["Vocabulary range", "گسترهٔ واژگان"], W08: ["Word choice", "انتخاب واژه"],
  W09: ["Grammatical range", "گسترهٔ ساختارهای دستوری"],
  W10: ["Grammatical control", "تسلط بر دستور"],
  W11: ["Register", "لحن و سبک"], W12: ["Social appropriateness", "تناسب با موقعیت"],
  W13: ["Spelling and punctuation", "املا و نشانه‌گذاری"],
};

export default function WritingReport({ report, attempt, local }: {
  report: Report; attempt: Attempt; local: Local;
}) {
  const status: Record<string, [string, string]> = {
    demonstrated: ["Demonstrated", "نشان داده شد"], not_demonstrated: ["Area to develop", "زمینهٔ بهبود"],
    not_elicited: ["Not observed in these tasks", "در این تکلیف‌ها مشاهده نشد"],
    insufficient: ["Insufficient evidence", "شواهد ناکافی"], contradictory: ["Conflicting evidence", "شواهد متناقض"],
    strong: ["Strong", "قوی"], adequate: ["Demonstrated", "نشان داده شد"],
    weak: ["Area to develop", "زمینهٔ بهبود"], mixed: ["Mixed evidence", "شواهد متفاوت"],
  };
  const display = (value: string) => status[value] ? local(...status[value]) : local("Not assessed", "ارزیابی نشده");
  const conflict = report.reason === "unresolved_disagreement" || report.reason === "cross_task_conflict";
  const heading = report.level ? local("Provisional writing estimate", "برآورد اولیهٔ نوشتن")
    : report.status === "below_a1" ? local("Evidence below", "شواهد پایین‌تر از سطح")
    : conflict ? local("Writing evidence was conflicting", "شواهد نوشتن متناقض بود")
    : local("Writing result was inconclusive", "نتیجهٔ نوشتن نامشخص بود");
  const details = report.status === "supported"
    ? local("Your samples provided enough evidence for this learning estimate.",
      "نمونه‌های شما برای این برآورد آموزشی شواهد کافی فراهم کردند.")
    : report.reason === "technical_failure" || report.reason === "bank_unavailable"
      ? local("A technical issue limited the samples we could assess.", "یک مشکل فنی تعداد نمونه‌های قابل ارزیابی را محدود کرد.")
      : report.status === "below_a1"
        ? local("Two accessible tasks showed some recognizable writing below the A1 threshold.",
          "دو تکلیف قابل‌دسترس نشان دادند که نمونه‌ها واژه‌های قابل‌تشخیص دارند و پایین‌تر از آستانهٔ پایه هستند.")
        : local("These samples did not establish a clear writing level. The findings below describe what could be observed.",
          "این نمونه‌ها سطح روشنی برای نوشتن مشخص نکردند. یافته‌های زیر موارد قابل‌مشاهده را توضیح می‌دهند.");
  return <div className="writing-report">
    <header className="writing-result">
      <div><h3>{heading}{report.status === "below_a1" && <> <bdi dir="ltr">A1</bdi></>}</h3><p>{details}</p></div>
      {report.level && <bdi dir="ltr" className="writing-band">{report.level}</bdi>}
    </header>
    <p className="writing-muted">{local("Use this diagnostic for study planning. It carries no official IELTS score or certification.",
      "از این ارزیابی برای برنامه‌ریزی مطالعه استفاده کنید. نتیجه نمرهٔ رسمی آیلتس یا گواهی ندارد.")}</p>
    {report.fixture && <p className="fixture">{local("Simulated provider · test data", "ارائه‌دهندهٔ شبیه‌سازی‌شده · دادهٔ آزمایشی")}</p>}
    {(["strength", "priority"] as const).map(kind => {
      const findings = report.findings.filter(f => f.kind === kind);
      if (!findings.length) return null;
      return <section key={kind} className="writing-findings">
        <h3>{kind === "strength" ? local("Demonstrated strengths", "نقاط قوت مشاهده‌شده")
          : local("Learning priorities", "اولویت‌های یادگیری")}</h3>
        <ul>{findings.map((item, index) => <li key={index}>
          <strong>{competencies[item.competency] ? local(...competencies[item.competency]) : ""}</strong>
          <p dir="ltr" lang={attempt.support_language}>{item.text}</p>
          {item.examples.map((quote, i) => <blockquote key={i} dir="ltr" lang={attempt.language}>{quote}</blockquote>)}
          {item.exercise && <p dir="ltr" lang={attempt.support_language}>{item.exercise}</p>}
        </li>)}</ul>
      </section>;
    })}
    <section>
      <h3>{local("Writing areas", "جنبه‌های نوشتن")}</h3>
      <dl className="writing-evidence-list">{Object.entries(dimensions).map(([id, name]) =>
        <div key={id}><dt>{local(...name)}</dt><dd>{display(report.dimensions[id])}</dd></div>)}</dl>
    </section>
    <details className="writing-details">
      <summary>{local("Skills observed across tasks", "مهارت‌های مشاهده‌شده در تکلیف‌ها")}</summary>
      <dl className="writing-evidence-list">{Object.entries(competencies).map(([id, name]) =>
        <div key={id}><dt>{local(...name)}</dt><dd>{display(report.competencies[id])}</dd></div>)}</dl>
    </details>
    {report.samples.length > 0 && <details className="writing-details">
      <summary>{local("Your submitted writing", "نوشته‌های ارسال‌شدهٔ شما")}</summary>
      {report.samples.map(sample => <section key={sample.ordinal}>
        <h4 dir="ltr" lang={attempt.language}>{sample.title}</h4>
        {sample.skipped ? <p>{local("Skipped", "رد شد")}</p> : sample.original?.trim()
          ? <blockquote dir="ltr" lang={attempt.language}>{sample.original}</blockquote>
          : <p>{local("Empty response", "پاسخ خالی")}</p>}
      </section>)}
    </details>}
  </div>;
}
