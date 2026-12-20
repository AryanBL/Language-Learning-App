"use client";

import { BookmarkCheck, Check, Clock3, Map, Target } from "lucide-react";
import { useEffect, useRef, useState } from "react";
import { Notice, Skeleton } from "@/components/Status";
import { api, API, ApiError } from "@/lib/api";
import { practiceAudioTrace } from "@/lib/communication";
import { interests, purposes, skills, type Interface, type Language } from "@/lib/profiles";
import { evidenceLabel } from "./copy";
import { skillIcons } from "./skillIcons";
import { showSection } from "./sections";

type Skill = Exclude<keyof typeof skills, "speaking">;
type PublicPractice = { id: string; skill: Skill; state: string; study_day: string; roadmap_id: string };
type Activity = PublicPractice & {
  language: Language; support_language: Language; has_audio: boolean; answer: string | null;
  operations: { error_code: string | null; provider: string }[];
  task: { band: string; prompt: string; passage?: string; choices: string[] | null } | null;
  feedback: { verdict: string; explanation?: string; anchor?: string; expected?: string;
    transcript?: string; limitation?: string;
    findings?: { criterion: string; excerpt: string; explanation: string }[] } | null;
};
type Milestone = { skill: Skill; band: string; source_level: string | null; source_status: string;
  minutes: number; title: string; reason: string; objective: string; activity: string; completion: string;
  theme: keyof typeof interests | keyof typeof purposes; criterion: string | null };
type Version = { id: string; version: number; accepted_at: string | null; retired_at: string | null; completed: number;
  plan: { placement: string | null; summary: string; support_language: Language; daily_minutes: number;
    scheduled_minutes: number; milestones: Milestone[]; changes: Skill[]; previous_version: number | null;
    priorities: Skill[]; limitations: string[]; fixture: boolean; purpose: keyof typeof purposes } };
type Workspace = { versions: Version[]; practice: PublicPractice[] };
const post = (body: object = {}) => ({ method: "POST", body: JSON.stringify(body) });

function PracticeAudio({ path, label, onError }: { path: string; label: string; onError: () => void }) {
  const [trace] = useState(() => practiceAudioTrace(API, path));
  return <audio controls preload="none" src={trace.url} aria-label={label}
    onLoadStart={() => trace.record("media_load_start")}
    onLoadedData={() => trace.record("media_loaded")}
    onError={() => { trace.record("media_error"); onError(); }} />;
}

export default function LearningPlan({ profile, locale, refresh, section, hasReport, onPlan }: {
  profile: string; locale: Interface; refresh: number;
  section: string; hasReport: boolean; onPlan: (ready: boolean) => void;
}) {
  const fa = locale === "fa";
  const local = (en: string, ir: string) => fa ? ir : en;
  const name = (skill: Skill) => skills[skill][fa ? 1 : 0];
  const [workspace, setWorkspace] = useState<Workspace>({ versions: [], practice: [] });
  const [selected, setSelected] = useState<string | null>(null);
  const [activity, setActivity] = useState<Activity | null>(null);
  const [answer, setAnswer] = useState("");
  const [busy, setBusy] = useState(true);
  const [planning, setPlanning] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const working = useRef(false);
  const path = `/api/profiles/${profile}/roadmaps`;

  useEffect(() => {
    let mounted = true;
    api<Workspace>(path).then(value => {
      if (mounted) { setWorkspace(value); setError(null); }
    }).catch(() => { if (mounted) setError("load"); })
      .finally(() => { if (mounted) setBusy(false); });
    return () => { mounted = false; };
  }, [path, refresh]);

  async function run(action: () => Promise<void>, errorCode = "action") {
    if (working.current) return;
    working.current = true;
    setPlanning(errorCode === "roadmap");
    setBusy(true); setError(null);
    try { await action(); }
    catch { setError(errorCode); }
    finally { working.current = false; setBusy(false); setPlanning(false); }
  }

  async function advance(value: Activity) {
    setActivity(value);
    if (["generating", "evaluating"].includes(value.state)) {
      setActivity(await api<Activity>(`/api/practice/${value.id}/process`, { ...post(), timeoutMs: 180000 }));
    }
    setWorkspace(await api<Workspace>(path));
  }
  async function begin(version: Version, skill: Skill) {
    setAnswer("");
    await advance(await api<Activity>(`${path}/${version.id}/practice`, post({ skill })));
    showSection("practice");
  }

  const active = workspace.versions.find(v => v.accepted_at && !v.retired_at);
  useEffect(() => { onPlan(!!active); }, [active, onPlan]);
  const suggestion = workspace.versions.find(v => !v.accepted_at && (!active || v.plan.previous_version === active.version));
  const view = workspace.versions.find(v => v.id === selected) ?? active;
  const plan = view?.plan;
  const utcDay = new Date().toISOString().slice(0, 10);
  const completedToday = (version: Version, skill: Skill) => workspace.practice.some(
    attempt => attempt.roadmap_id === version.id && attempt.skill === skill &&
      attempt.study_day === utcDay && attempt.state === "complete");
  const next = active?.plan.priorities.find(skill => !completedToday(active, skill));
  const activityPath = activity ? `/api/practice/${activity.id}` : "";
  const available = activity?.state === "awaiting_answer";
  const processing = activity && (activity.state.endsWith("_failed") ||
    ["generating", "evaluating"].includes(activity.state));
  const startLabel = local("Start daily practice", "شروع تمرین روزانه");
  const home = section === "#overview";
  const practice = section === "#practice";
  const pending = active && workspace.practice.find(row => row.roadmap_id === active.id &&
    row.study_day === utcDay && row.state !== "complete");
  return <section hidden={section !== "#roadmap" && !practice && !(home && active)}
    className="workspace-card diagnostic learning-plan" id="roadmap"
    tabIndex={-1} aria-labelledby={practice || home ? "practice-title" : "plan-title"} aria-busy={busy}>
    <div hidden={practice || home}>
    <div className="section-heading">
      <span className="icon-tile"><Map size={21} aria-hidden="true" /></span>
      <h2 id="plan-title">{local("Learning roadmap", "نقشهٔ یادگیری")}</h2>
    </div>
    {!active && !busy && !hasReport && <p>{local("Complete an assessment to build your study plan.",
      "برای ساخت برنامه‌ات، اول ارزیابی رو کامل کن.")} <a href="#diagnostic">{local("Open assessment", "رفتن به ارزیابی")}</a></p>}
    <div className="profile-actions">
      {(active || hasReport) && <button id="generate-roadmap" className={active ? "secondary" : undefined} disabled={busy} onClick={() => void run(async () => {
        setWorkspace(await api<Workspace>(path, post())); setSelected(null);
      }, "roadmap")}>
        {active ? local("Check for a roadmap adjustment", "بررسی پیشنهاد تغییر نقشه") :
          local("Generate my roadmap", "ساخت نقشهٔ یادگیری")}
      </button>}
      {workspace.versions.length > 1 && <label className="profile-fields">
        {local("Roadmap versions", "نسخه‌های نقشه")}
        <select value={view?.id ?? ""} onChange={e => setSelected(e.target.value)}>
          {workspace.versions.map(v => <option key={v.id} value={v.id}>
            {local("Version", "نسخه")} {v.version} · {active?.id === v.id ? local("Current", "فعلی") :
              v.accepted_at ? local("Previous", "پیشین") : local("Suggested", "پیشنهادی")}
          </option>)}
        </select>
      </label>}
    </div>
    </div>
    {busy && !processing && <Skeleton mode="plan" label={planning
      ? local("Preparing your roadmap…", "داریم برنامه‌ات رو آماده می‌کنیم…")
      : local("Loading your learning plan…", "داریم برنامه‌ات رو می‌گیریم…")} />}
    {error && <Notice tone="error">{error === "roadmap" ?
      local("Roadmap unavailable. Finish a diagnostic or retry shortly.", "برنامه هنوز آماده نیست. ارزیابی رو کامل کن یا دوباره امتحان کن.") :
      local("The request failed. Retry or reopen your saved activity.", "درخواست ناموفق بود. دوباره امتحان کن یا تمرین ذخیره‌شده‌ات رو باز کن.")}
      {" "}<button className="secondary" disabled={busy}
        onClick={() => void run(async () => setWorkspace(await api<Workspace>(path)))}>
        {local("Reload saved plan", "بارگیری نقشهٔ ذخیره‌شده")}
      </button></Notice>}
    <div hidden={practice || home}>
    {suggestion && <div className="placement-panel">
      <h3>{local("Suggested roadmap adjustment", "پیشنهاد تغییر نقشه")}</h3>
      <p dir="ltr" lang={suggestion.plan.support_language}>{suggestion.plan.summary}</p>
      <p>{local("New priority order", "ترتیب تازهٔ اولویت‌ها")} · {suggestion.plan.priorities.map(name).join(fa ? " ← " : " → ")}</p>
      {suggestion.plan.changes.length > 0 && <p>{local("New skill findings", "یافته‌های تازهٔ مهارتی")} ·
        {" "}{suggestion.plan.changes.map(name).join(" · ")}</p>}
      <button disabled={busy} onClick={() => void run(async () => {
        setWorkspace(await api<Workspace>(`${path}/${suggestion.id}/accept`, post()));
        setSelected(null);
      })}>{local("Accept adjustment", "پذیرش تغییر")}</button>
    </div>}
    {view && plan && <>
      <div className="placement-panel">
        <h3>{local("Daily study plan", "برنامهٔ مطالعهٔ روزانه")} · {new Intl.NumberFormat(locale).format(plan.scheduled_minutes)} {local("min", "دقیقه")}</h3>
        <p dir="ltr" lang={plan.support_language}>{plan.summary}</p>
        <p>{local("Provisional placement", "سطح پیشنهادی")} · {plan.placement ?? local("Withheld", "تعیین نشده")}
          {" · "}{purposes[plan.purpose][fa ? 1 : 0]}</p>
        <p>{local("Completed practice in this version", "تمرین‌های انجام‌شده در این نسخه")} · {new Intl.NumberFormat(locale).format(view.completed)}</p>
        <p>{local("Speaking is pending.", "مهارت گفتن در انتظار ارزیابی است.")}</p>
        {plan.limitations.map(note => <p key={note} dir="ltr" lang={plan.support_language}>{note}</p>)}
        {plan.fixture && <p className="fixture">{local("Simulated provider · test data", "ارائه‌دهندهٔ شبیه‌سازی‌شده · دادهٔ آزمایشی")}</p>}
      </div>
      <ol className="milestones" aria-label={local("Roadmap milestones", "گام‌های نقشهٔ یادگیری")}>
        {plan.milestones.map(m => {
          const theme = interests[m.theme as keyof typeof interests] ?? purposes[m.theme as keyof typeof purposes];
          const Icon = skillIcons[m.skill];
          return <li key={m.skill} data-completed={completedToday(view, m.skill)}>
            <span className="milestone-icon icon-tile"><Icon size={20} aria-hidden="true" /></span>
            <p className="milestone-meta"><strong>{name(m.skill)}</strong><span><Clock3 size={15} aria-hidden="true" />
              {new Intl.NumberFormat(locale).format(m.minutes)} {local("min", "دقیقه")}</span>{theme?.[fa ? 1 : 0]}</p>
            <h4 lang={plan.support_language} dir="ltr">{m.title}</h4>
            <p lang={plan.support_language} dir="ltr">{m.objective}</p>
            <details className="evidence">
              <summary>{local("Why this milestone?", "چرا این گام پیشنهاد شده؟")}</summary>
              <p lang={plan.support_language} dir="ltr">{m.reason}</p>
              <p>{local("Diagnostic evidence", "شواهد ارزیابی")} · {evidenceLabel(m.source_status, m.source_level, locale)}
                {m.criterion && <> · <bdi>{m.criterion.replaceAll("_", " ")}</bdi></>}</p>
              <p dir="ltr" lang={plan.support_language}>{m.activity} · {m.completion}</p>
            </details>
            {active?.id === view.id && (completedToday(view, m.skill) ?
              <span className="status-pill"><Check size={16} aria-hidden="true" />{local("Completed today", "امروز انجام شد")}</span> :
              <button className="secondary" disabled={busy}
                onClick={() => void run(() => begin(view, m.skill))}>{startLabel} · {name(m.skill)}</button>)}
          </li>;
        })}
      </ol>
    </>}
    </div>
    <section hidden={!practice && !home} className="daily-practice" id="practice" tabIndex={-1} aria-labelledby="practice-title">
      <div className="section-heading">
        <span className="icon-tile"><Target size={21} aria-hidden="true" /></span>
        <h2 id="practice-title">{local("Daily practice", "تمرین روزانه")}</h2>
      </div>
      {!active && !busy && <p>{local("Your recommended activities will appear here after you generate a roadmap.",
        "پس از ساخت نقشهٔ یادگیری، تمرین‌های پیشنهادی اینجا نمایش داده می‌شوند.")} <a href="#roadmap">{local("Open roadmap", "مشاهدهٔ نقشه")}</a></p>}
      {active && next && !(practice && activity && activity.state !== "complete") && <button disabled={busy} onClick={() => void run(async () => {
        if (!pending) return begin(active, next);
        if (activity?.id !== pending.id) {
          setActivity(await api<Activity>(`/api/practice/${pending.id}`));
          setAnswer("");
        }
        showSection("practice");
      })}>
        {pending ? local("Resume practice", "ادامهٔ تمرین") : local("Start next recommended practice", "شروع تمرین پیشنهادی بعدی")} · {name(pending?.skill ?? next)}
      </button>}
      {active && !next && <Notice tone="success">{local("Today's planned practice is complete.",
        "تمرین‌های برنامه‌ریزی‌شدهٔ امروز انجام شد.")}</Notice>}
      {home && <p><a href="#roadmap">{local("View study plan", "مشاهدهٔ برنامه")}</a> · <a href="#diagnostic">{local("Assessment history", "تاریخچهٔ ارزیابی")}</a></p>}
      <div hidden={home}>
      {workspace.practice.length > 0 && <label className="profile-fields">
        {local("Saved practice", "تمرین‌های ذخیره‌شده")}
        <select value={activity?.id ?? ""} disabled={busy} onChange={e => {
          const id = e.target.value;
          setAnswer("");
          if (id) void run(async () => setActivity(await api<Activity>(`/api/practice/${id}`)));
          else setActivity(null);
        }}>
          <option value="">{local("Choose an activity", "انتخاب تمرین")}</option>
          {workspace.practice.map(row => <option key={row.id} value={row.id}>
            {new Date(row.study_day + "T12:00:00").toLocaleDateString(locale)} · {name(row.skill)} ·
            {" "}{row.state === "complete" ? local("Completed", "انجام شده") : local("In progress", "در حال انجام")}
          </option>)}
        </select>
      </label>}
      {activity && <div className="diagnostic-task practice-task" key={activity.id}>
        <h3>{local("Practice", "تمرین")} · {name(activity.skill)}</h3>
        {activity.operations.some(op => op.provider === "fixture") &&
          <p className="fixture">{local("Simulated provider · test data", "ارائه‌دهندهٔ شبیه‌سازی‌شده · دادهٔ آزمایشی")}</p>}
        {processing && busy && <Skeleton mode={activity.state.startsWith("evaluat") ? "review" : activity.skill === "listening" ? "audio" : "prepare"}
          label={activity.state.startsWith("evaluat") ? local("Reviewing your answer…", "داریم جوابت رو بررسی می‌کنیم…")
            : local("Preparing your practice…", "داریم تمرینت رو آماده می‌کنیم…")}/>}
        {processing && !busy && <div role="status">
          <p>{activity.state.endsWith("_failed") && local("Processing failed. Saved work can be retried.",
            "پردازش ناموفق بود. می‌تونی دوباره امتحان کنی.")}</p>
          <button disabled={busy} onClick={() => void run(async () => {
            setActivity(await api<Activity>(activityPath + "/process", { ...post(), timeoutMs: 180000 }));
            setWorkspace(await api<Workspace>(path));
          })}>{local("Continue or retry practice", "ادامه یا تلاش دوباره")}</button>
        </div>}
        {activity.task && <div dir="ltr" lang={activity.language}>
          {activity.task.passage && <blockquote>{activity.task.passage}</blockquote>}
          {activity.has_audio && <PracticeAudio key={activity.id} path={activityPath + "/audio"}
            onError={() => void run(async () => setActivity(await api<Activity>(activityPath)), "audio")}
            label={local("Practice recording", "صدای تمرین")}/>}
        </div>}
        {activity.task && <form onSubmit={event => {
          event.preventDefault();
          void run(async () => {
            try {
              await advance(await api<Activity>(activityPath + "/response", post({ answer })));
              setAnswer("");
            } catch (cause) {
              if (cause instanceof ApiError && cause.status === 503) {
                setActivity(await api<Activity>(activityPath));
              }
              throw cause;
            }
          });
        }}>
          <fieldset disabled={busy || !available}>
            <legend dir="ltr" lang={activity.language}>{activity.task.prompt}</legend>
            <div className="answer-field" dir="ltr" lang={activity.language}>
            {activity.task.choices ? activity.task.choices.map((choice, i) => <label key={choice} className="diagnostic-choice">
              <input type="radio" name="practice-answer" required checked={(activity.answer ?? answer) === String(i)}
                onChange={() => setAnswer(String(i))}/>{choice}</label>) :
              <textarea aria-label={activity.task.prompt} required rows={5} maxLength={6000}
                value={activity.answer ?? answer} onChange={e => setAnswer(e.target.value)}/>}
            </div>
            {available && <button disabled={!answer.trim()}>{local("Submit practice", "ثبت تمرین")}</button>}
          </fieldset>
        </form>}
        {activity.feedback && <div className="placement-panel practice-feedback" role="status">
          <p className="saved-answer"><BookmarkCheck size={17} aria-hidden="true" />{local("Practice saved", "تمرین ذخیره شد")}</p>
          <h4>{local("Practice feedback", "بازخورد تمرین")}</h4>
          <p dir="ltr" lang={activity.support_language}>{activity.feedback.explanation ?? activity.feedback.limitation}</p>
          {activity.feedback.expected && <p dir="ltr" lang={activity.language}>{activity.feedback.expected} ·
            {" "}<q>{activity.feedback.anchor}</q></p>}
          {activity.feedback.findings?.map(f => <p key={f.criterion} dir="ltr" lang={activity.support_language}>
            <strong>{f.criterion}</strong> · <q lang={activity.language}>{f.excerpt}</q> · {f.explanation}</p>)}
          {activity.feedback.transcript && <details>
            <summary>{local("Practice transcript", "متن صدای تمرین")}</summary>
            <p dir="ltr" lang={activity.language}>{activity.feedback.transcript}</p>
          </details>}
        </div>}
      </div>}
      </div>
    </section>
  </section>;
}
