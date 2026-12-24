"use client";

import { ArrowRight, Check, ClipboardCheck } from "lucide-react";
import { useEffect, useState } from "react";
import BandScale from "@/components/BandScale";
import ConfirmDialog from "@/components/ConfirmDialog";
import { Notice, Skeleton } from "@/components/Status";
import { api, ApiError } from "@/lib/api";
import { ReadingReport, type Result as ReadingResult } from "./ReadingModule";
import ReadingFeedback from "./reading/ReadingFeedback";
import { skills, type Interface, type ReadingFeedbackView } from "@/lib/profiles";
import Diagnostics from "./Diagnostics";
import { evidenceLabel } from "./copy";
import { skillIcons } from "./skillIcons";
import { showSection } from "./sections";
import WritingDiagnostic from "./writing/WritingDiagnostic";

type Skill = Exclude<keyof typeof skills, "speaking">;
type Failure = "load" | "archive" | { requestId: string };
type Row = { id: string; created_at: string; completed_at: string | null; abandoned_at: string | null; overall: string | null };
type Session = Row & {
  attempts: { id: string; state: string; skill: Skill; writing_v2?: boolean }[];
  result: { overall: string | null; status: string; policy_version: string; fixture: boolean;
    strengths: Skill[]; weaknesses: Skill[]; priorities: Skill[];
    skills: Record<Skill, ReadingFeedbackView & { reading?: ReadingResult; attempt_id: string; level: string | null; status: string; rubric_version: string }>;
    limitations: string[] };
};

export default function ThreeSkill({ profile, locale, onReport, section, planReady, onHistory }: {
  profile: string; locale: Interface; onReport: () => void;
  section: string; planReady: boolean; onHistory: (completed: boolean) => void;
}) {
  const local = (en: string, fa: string) => locale === "fa" ? fa : en;
  const name = (skill: keyof typeof skills) => skills[skill][locale === "fa" ? 1 : 0];
  const [rows, setRows] = useState<Row[]>([]);
  const [session, setSession] = useState<Session | null>(null);
  const [confirmArchive, setConfirmArchive] = useState(false);
  const [selected, setSelected] = useState<Skill | null>(null);
  const [busy, setBusy] = useState(true);
  const [error, setError] = useState<Failure | null>(null);
  const [reload, setReload] = useState(0);
  const [historyError, setHistoryError] = useState(false);
  const path = `/api/profiles/${profile}/diagnostics`;

  useEffect(() => {
    let mounted = true;
    async function load() {
      try {
        const all = await api<Row[]>(path);
        const first = all.find(x => !x.completed_at && !x.abandoned_at) ?? all[0];
        const found = first ? await api<Session>(`/api/diagnostics/${first.id}`) : null;
        if (mounted) { setRows(all); setSession(found); setError(null); setHistoryError(false); }
      } catch { if (mounted) setError("load"); }
      finally { if (mounted) setBusy(false); }
    }
    void load();
    return () => { mounted = false; };
  }, [path, reload]);

  async function run(action: () => Promise<Session>, failure: Failure = "load") {
    setBusy(true); setError(null);
    try {
      setSession(await action());
      setSelected(null);
      setConfirmArchive(false);
      failure = "load";
      setRows(await api<Row[]>(path));
    } catch { setError(failure); }
    finally { setBusy(false); }
  }

  async function updateSection(previous: Session, id: string) {
    const updated = await api<Session>(`/api/diagnostics/${previous.id}`);
    setSession(updated);
    if (!updated.completed_at && updated.attempts.find(step => step.id === id)?.state === "complete") {
      setSelected(null);
    }
    if (!previous.completed_at && updated.completed_at) onReport();
    if (updated.completed_at) await refreshHistory();
  }

  async function refreshHistory() {
    try {
      setRows(await api<Row[]>(path));
      setHistoryError(false);
    } catch {
      setHistoryError(true);
    }
  }

  function begin(requestId: string = crypto.randomUUID()) {
    showSection("diagnostic");
    void run(() => start(requestId), { requestId });
  }

  async function start(requestId: string) {
    try {
      return await api<Session>(path, { method: "POST", body: JSON.stringify({ request_id: requestId }) });
    } catch (cause) {
      if (cause instanceof ApiError && cause.status === 409) {
        const open = (await api<Row[]>(path)).find(row => !row.completed_at && !row.abandoned_at);
        if (open) return api<Session>(`/api/diagnostics/${open.id}`);
      }
      throw cause;
    }
  }

  const next = session?.abandoned_at ? undefined : session?.attempts.find(attempt => attempt.state !== "complete");
  const current = session?.attempts.find(attempt => attempt.skill === selected) ?? next;
  const result = session?.result;
  const reading = result?.skills.reading.reading;
  const weightedReading = !!reading && "weighted" in reading && !!reading.weighted;
  const usesWritingV2 = session?.attempts.some(step => step.writing_v2);
  const open = rows.find(row => !row.completed_at && !row.abandoned_at);
  const latest = rows.find(row => row.completed_at);
  useEffect(() => { onHistory(!!latest); }, [latest, onHistory]);
  const reviewed = !!(session?.completed_at || session?.abandoned_at);
  const completedSkills = session?.attempts.filter(step => step.state === "complete").length ?? 0;
  const studying = !!open && open.id === session?.id;
  const home = section === "#overview";
  return <section hidden={section !== "#diagnostic" && !(home && !planReady)}
    className="workspace-card diagnostic diagnostic-overview" id="diagnostic"
    tabIndex={-1} aria-labelledby="three-skill-title" aria-busy={busy}>
    <div className="diagnostic-banner">
      <div>
        <p className="section-kicker"><ClipboardCheck size={18} aria-hidden="true" />{local("Placement diagnostic", "ارزیابی تعیین سطح")}</p>
        <h2 id="three-skill-title">{home && open ? local("Continue your assessment", "ادامهٔ ارزیابی") :
          home && latest ? local("Plan your practice", "برای تمرینت برنامه بچین") :
          studying ? local("Your assessment", "ارزیابی‌ات") :
          session?.abandoned_at ? local("Archived assessment", "ارزیابی بایگانی‌شده") :
          session?.completed_at ? local("Your diagnostic results", "نتیجهٔ ارزیابی‌ات") :
          local("Find your starting point", "از کجا شروع کنیم؟")}</h2>
        {!session && <p>{local("Complete reading, writing and listening to receive a provisional CEFR placement.",
          "برای اینکه سطح تقریبی‌ات رو در CEFR ببینی، بخش‌های خواندن، نوشتن و شنیدن رو کامل کن.")}</p>}
        {home && studying && current && <p>{name(current.skill)} · {completedSkills} / 3 {local("sections complete", "بخش تکمیل شده")}</p>}
      </div>
      {home && !open && latest && <div className="banner-result">
        <span>{local("Latest provisional placement", "آخرین سطح پیشنهادی")}</span>
        <strong><bdi>{latest.overall ?? local("Withheld", "تعیین نشده")}</bdi></strong>
        <time dateTime={latest.completed_at!}>{new Date(latest.completed_at!).toLocaleDateString(locale)}</time>
      </div>}
    </div>
    {!session && !busy && !error && <ul className="diagnostic-preview" aria-label={local("Assessed skills", "مهارت‌های ارزیابی‌شده")}>
      {(["reading", "writing", "listening"] as const).map(skill => {
        const Icon = skillIcons[skill];
        return <li key={skill}><Icon size={18} aria-hidden="true" />{name(skill)}</li>;
      })}
    </ul>}
    <div className="profile-actions">
      {latest && !open && <a className="button" href="#roadmap">{local("Go to your roadmap", "رفتن به نقشهٔ یادگیری")}</a>}
      {home && latest && !open && <a href="#diagnostic">{local("View results", "مشاهدهٔ نتایج")}</a>}
      {!open && !(home && latest) && <button className={latest ? "secondary" : undefined} disabled={busy || !!error}
        onClick={() => begin()}>
        {rows.length ? local("Start a fresh diagnostic", "شروع ارزیابی تازه") : local("Start diagnostic", "شروع ارزیابی")}
        <ArrowRight size={17} className="direction-arrow" aria-hidden="true" />
      </button>}
      {open && (home || !studying) && <button disabled={busy} onClick={() => {
        if (session?.id !== open.id) void run(() => api<Session>(`/api/diagnostics/${open.id}`));
        showSection("diagnostic");
      }}>{local("Resume diagnostic", "ادامهٔ ارزیابی")}</button>}
      {!home && rows.length > 0 && <details className="attempt-options">
        <summary>{local("History and options", "تاریخچه و گزینه‌ها")}</summary>
      {open && session?.id === open.id && !confirmArchive &&
        <button className="secondary" disabled={busy} onClick={() => setConfirmArchive(true)}>
          {local("Archive this diagnostic", "بایگانی این ارزیابی")}
        </button>}
      {rows.length > 0 && <label className="profile-fields">{local("Diagnostic history", "تاریخچهٔ تعیین سطح")}
        <select value={session?.id ?? ""} disabled={busy}
          onChange={e => { const id = e.target.value; void run(() => api<Session>(`/api/diagnostics/${id}`)); }}>
          {rows.map(row => <option key={row.id} value={row.id}>
            {new Date(row.created_at).toLocaleString(locale)} · {row.overall ??
              (row.completed_at ? local("Placement withheld", "سطح تعیین نشد") : row.abandoned_at ?
                local("Archived", "بایگانی‌شده") : local("In progress", "در حال انجام"))}</option>)}
      </select></label>}
      </details>}
    </div>
    {confirmArchive && open && <ConfirmDialog title={local("Archive this diagnostic?", "این ارزیابی بایگانی شود؟")}
      onCancel={() => { if (!busy) { setConfirmArchive(false); setError(null); } }}>
      <p>{local("Archive this attempt and keep its saved answers in history?",
        "این ارزیابی بایگانی و پاسخ‌های ذخیره‌شده در تاریخچه نگه‌داری شوند؟")}</p>
      <div className="profile-actions">
        <button autoFocus disabled={busy} className="secondary" onClick={() => { setConfirmArchive(false); setError(null); }}>
          {local("Cancel", "لغو")}</button>
        <button disabled={busy} onClick={() => void run(() => api<Session>(`/api/diagnostics/${open.id}/archive`,
          { method: "POST", body: "{}" }), "archive")}>{local("Archive attempt", "بایگانی ارزیابی")}</button>
      </div>
      {busy && <p role="status">{local("Archiving…", "در حال بایگانی…")}</p>}
      {error === "archive" && <Notice tone="error">{local("Archiving failed. Try again.", "بایگانی ناموفق بود. دوباره امتحان کن.")}</Notice>}
    </ConfirmDialog>}
    {busy && <Skeleton label={local("Loading saved diagnostic…", "در حال بارگیری ارزیابی…")} />}
    {error && typeof error === "object" && <Notice tone="error">
      {local("The diagnostic could not be started.", "شروع ارزیابی ناموفق بود.")}{" "}
      <button className="secondary" disabled={busy} onClick={() => begin(error.requestId)}>
        {local("Retry start", "تلاش دوباره برای شروع")}
      </button>
    </Notice>}
    {error === "load" && !confirmArchive && <Notice tone="error">{local("The diagnostic could not be loaded.", "بارگیری ارزیابی ناموفق بود.")}{" "}
      <button className="secondary" onClick={() => { setBusy(true); setError(null); setReload(x => x + 1); }}>{local("Reload", "بارگیری دوباره")}</button></Notice>}
    {historyError && <Notice tone="error">
      {local("The result was saved. Diagnostic history could not be refreshed.",
        "نتیجه ذخیره شد. تاریخچهٔ ارزیابی به‌روز نشد.")}{" "}
      <button type="button" className="secondary" onClick={() => void refreshHistory()}>
        {local("Refresh history", "به‌روزرسانی تاریخچه")}
      </button>
    </Notice>}
    {session && result && <div hidden={home}>
      <div id="diagnostic-progress" tabIndex={-1}>
        {!reviewed && <div className="section-progress">
          <label htmlFor="skill-progress">{local("Sections completed", "بخش‌های تکمیل‌شده")}{" "}
            <bdi>{new Intl.NumberFormat(locale).format(completedSkills)} / {new Intl.NumberFormat(locale).format(session.attempts.length)}</bdi>
          </label>
          <progress id="skill-progress" max={session.attempts.length} value={completedSkills} />
        </div>}
        <ol className="diagnostic-stepper" aria-label={local("Diagnostic steps", "مراحل ارزیابی")}>
          {session.attempts.map(step => {
            const outcome = result.skills[step.skill];
            const Icon = skillIcons[step.skill];
            return <li key={step.id}>
              <button type="button" className="secondary" aria-current={current?.id === step.id ? "step" : undefined}
                disabled={busy} onClick={() => setSelected(step.skill)}>
                <span className="icon-tile"><Icon size={17} aria-hidden="true" /></span>
                <span><strong>{name(step.skill)}</strong><small>{reviewed ? evidenceLabel(outcome.status, outcome.level, locale) :
                  step.state === "complete" ? local("Completed", "تکمیل‌شده") :
                  step.state.endsWith("_failed") ? evidenceLabel("technical_failure", null, locale) :
                  current?.id === step.id ? local("Current section", "بخش فعلی") : local("Available", "در دسترس")}</small></span>
                {!reviewed && step.state === "complete" && <Check size={16} aria-hidden="true" />}
              </button>
            </li>;
          })}
        </ol>
      </div>
      {reviewed && <div className="placement-panel result-panel" key={session.id}>
        {reading && (reading.base || weightedReading) && <ReadingReport result={reading} locale={locale}/>}
        <ReadingFeedback key={session.id} attempt={`/api/attempts/${result.skills.reading.attempt_id}`}
          initial={result.skills.reading} locale={locale}/>
        <h3>{result.overall ? `${local("Provisional placement", "سطح پیشنهادی")} · ${result.overall}` :
          local("Placement withheld", "سطح تعیین نشد")}</h3>
        {session.completed_at && <time dateTime={session.completed_at}>{new Date(session.completed_at).toLocaleDateString(locale)}</time>}
        <BandScale level={result.overall} label={local("CEFR bands", "سطوح CEFR")} />
        <p>{local("This is a provisional CEFR-aligned learning placement. Speaking has not yet been assessed.",
          "این تعیین سطح آموزشیِ اولیه بر اساس CEFR است. مهارت گفتن هنوز ارزیابی نشده است.")}</p>
        {weightedReading && <p>{local(
          "Reading uses two passages with 10 questions each. The questions span A1 to C2 and carry different weights.",
          "ارزیابی خواندن شامل دو متن با ۱۰ پرسش برای هر متن است. سطح پرسش‌ها از A1 تا C2 است و امتیازهای متفاوتی دارند.",
        )}</p>}
        <p>{usesWritingV2 ? local("Reading, listening and adaptive writing samples provide a limited basis for study planning.",
          "نمونه‌های خواندن، شنیدن و نوشتن تطبیقی پوشش محدودی برای برنامه‌ریزی مطالعه دارند.") : weightedReading ?
          local("Writing and listening use five tasks each. These samples provide limited coverage.",
            "نوشتن و شنیدن هر کدام پنج تکلیف دارند. این نمونه‌ها پوشش محدودی فراهم می‌کنند.") : result.skills.reading.rubric_version === "reading-module-1" ?
          local("Reading uses passage-based modules with follow-up checks when needed. Writing and listening use five tasks each. These samples provide limited coverage.",
            "ارزیابی خواندن از بخش‌های متنی و در صورت نیاز بررسی‌های تکمیلی استفاده می‌کند. نوشتن و شنیدن هر کدام پنج تکلیف دارند. این نمونه‌ها پوشش محدودی فراهم می‌کنند.") : local("Five tasks per skill provide limited coverage. Use this estimate to plan study. Certification requires a separate assessment.",
          "پنج تکلیف برای هر مهارت پوشش محدودی فراهم می‌کند. از این برآورد برای برنامه‌ریزی مطالعه‌ات استفاده کن. گواهی به ارزیابی جداگانه نیاز دارد.")}</p>
        {!result.overall && <p>{local("A provisional placement requires supported estimates in all three skills.",
          "برای تعیین سطح اولیه، شواهد کافی در هر سه مهارت لازم است.")}</p>}
        {result.fixture && <p className="fixture">{local("Simulated provider · test data", "ارائه‌دهندهٔ شبیه‌سازی‌شده · دادهٔ آزمایشی")}</p>}
        {session.completed_at && <dl className="profile-details">
          <div><dt>{local("Strengths", "نقاط قوت")}</dt><dd>{result.strengths.map(name).join(" · ") || "—"}</dd></div>
          <div><dt>{local("Areas to develop", "زمینه‌های بهبود")}</dt><dd>{result.weaknesses.map(name).join(" · ") || "—"}</dd></div>
          <div><dt>{local("Learning priorities", "اولویت‌های یادگیری")}</dt><dd>{result.priorities.map(name).join(locale === "fa" ? " ← " : " → ")}</dd></div>
          <div><dt>{local("Speaking", "گفتن")}</dt><dd>{local("Unassessed", "ارزیابی نشده")}</dd></div>
        </dl>}
        {session.completed_at && <details>
          <summary>{local("Assessment details", "جزئیات ارزیابی")}</summary>
          <small>{local("Policy", "سیاست")} <bdi>{result.policy_version}</bdi> ·
          {" "}{local("Rubric", "روبریک")} <bdi>{[...new Set(Object.values(result.skills).map(skill => skill.rubric_version))].join(" · ")}</bdi></small>
        </details>}
      </div>}
      {current && (current.writing_v2
        ? <WritingDiagnostic key={current.id} profile={profile} locale={locale} attemptId={current.id}
            combined reviewed={reviewed} readOnly={!!session.abandoned_at}
            onUpdate={() => updateSection(session, current.id)} />
        : <Diagnostics key={current.id} profile={profile} locale={locale} attemptId={current.id}
            readOnly={!!session.abandoned_at} outcome={reviewed ? result.skills[current.skill] : undefined}
            onUpdate={() => updateSection(session, current.id)} />)}
    </div>}
  </section>;
}
