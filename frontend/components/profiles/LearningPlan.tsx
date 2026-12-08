"use client";

import { useEffect, useState } from "react";
import { api, API, ApiError } from "@/lib/api";
import { interests, purposes, skills, type Interface, type Language } from "@/lib/profiles";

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

export default function LearningPlan({ profile, locale, refresh }: {
  profile: string; locale: Interface; refresh: number;
}) {
  const fa = locale === "fa";
  const local = (en: string, ir: string) => fa ? ir : en;
  const name = (skill: Skill) => skills[skill][fa ? 1 : 0];
  const [workspace, setWorkspace] = useState<Workspace>({ versions: [], practice: [] });
  const [selected, setSelected] = useState<string | null>(null);
  const [activity, setActivity] = useState<Activity | null>(null);
  const [answer, setAnswer] = useState("");
  const [busy, setBusy] = useState(true);
  const [error, setError] = useState<string | null>(null);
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
    setBusy(true); setError(null);
    try { await action(); }
    catch { setError(errorCode); }
    finally { setBusy(false); }
  }

  async function advance(value: Activity) {
    setActivity(value);
    if (["generating", "evaluating"].includes(value.state)) {
      setActivity(await api<Activity>(`/api/practice/${value.id}/process`, post()));
    }
    setWorkspace(await api<Workspace>(path));
  }
  async function begin(version: Version, skill: Skill) {
    setAnswer("");
    await advance(await api<Activity>(`${path}/${version.id}/practice`, post({ skill })));
  }

  const active = workspace.versions.find(v => v.accepted_at && !v.retired_at);
  const suggestion = workspace.versions.find(v => !v.accepted_at && (!active || v.plan.previous_version === active.version));
  const view = workspace.versions.find(v => v.id === selected) ?? active;
  const plan = view?.plan;
  const utcDay = new Date().toISOString().slice(0, 10);
  const next = active?.plan.priorities.find(skill => !workspace.practice.some(
    attempt => attempt.roadmap_id === active.id && attempt.skill === skill &&
      attempt.study_day === utcDay && attempt.state === "complete",
  ));
  const activityPath = activity ? `/api/practice/${activity.id}` : "";
  const available = activity?.state === "awaiting_answer";
  const processing = activity && (activity.state.endsWith("_failed") ||
    ["generating", "evaluating"].includes(activity.state));
  const startLabel = local("Start daily practice", "شروع تمرین روزانه");
  return <section className="workspace-card diagnostic" aria-labelledby="plan-title" aria-busy={busy}>
    <h2 id="plan-title">{local("Learning roadmap", "نقشهٔ یادگیری")}</h2>
    {!active && <p>{local("Complete a diagnostic with supported skill evidence to build a roadmap.",
      "برای ساخت نقشهٔ یادگیری، یک ارزیابی با شواهد کافی کامل کنید.")}</p>}
    <div className="profile-actions">
      <button id="generate-roadmap" disabled={busy} onClick={() => void run(async () => {
        setWorkspace(await api<Workspace>(path, post())); setSelected(null);
      }, "roadmap")}>
        {active ? local("Check for a roadmap adjustment", "بررسی پیشنهاد تغییر نقشه") :
          local("Generate my roadmap", "ساخت نقشهٔ یادگیری")}
      </button>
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
    {busy && <p role="status">{local("Loading your learning plan…", "در حال بارگیری نقشهٔ یادگیری…")}</p>}
    {error && <p role="alert">{error === "roadmap" ?
      local("Roadmap unavailable. Finish a diagnostic or retry shortly.", "نقشه آماده نیست. ارزیابی را کامل کنید یا دوباره تلاش کنید.") :
      local("The request failed. Retry or reopen your saved activity.", "درخواست ناموفق بود. دوباره تلاش کنید یا تمرین ذخیره‌شده را باز کنید.")}
      {" "}<button className="secondary" disabled={busy}
        onClick={() => void run(async () => setWorkspace(await api<Workspace>(path)))}>
        {local("Reload saved plan", "بارگیری نقشهٔ ذخیره‌شده")}
      </button></p>}
    {suggestion && <div className="placement-panel">
      <h3>{local("Suggested roadmap adjustment", "پیشنهاد تغییر نقشه")}</h3>
      <p dir="ltr" lang={suggestion.plan.support_language}>{suggestion.plan.summary}</p>
      <p>{local("New priority order", "ترتیب تازهٔ اولویت‌ها")} · {suggestion.plan.priorities.map(name).join(" → ")}</p>
      {suggestion.plan.changes.length > 0 && <p>{local("New skill findings", "یافته‌های تازهٔ مهارتی")} ·
        {" "}{suggestion.plan.changes.map(name).join(" · ")}</p>}
      <button disabled={busy} onClick={() => void run(async () => {
        setWorkspace(await api<Workspace>(`${path}/${suggestion.id}/accept`, post()));
        setSelected(null);
      })}>{local("Accept adjustment", "پذیرش تغییر")}</button>
    </div>}
    {view && plan && <>
      <div className="placement-panel">
        <h3>{local("Daily study plan", "برنامهٔ مطالعهٔ روزانه")} · {plan.scheduled_minutes} {local("min", "دقیقه")}</h3>
        <p dir="ltr" lang={plan.support_language}>{plan.summary}</p>
        <p>{local("Provisional placement", "سطح پیشنهادی")} · {plan.placement ?? local("Withheld", "تعیین نشده")}
          {" · "}{purposes[plan.purpose][fa ? 1 : 0]}</p>
        <p>{local("Completed practice in this version", "تمرین‌های انجام‌شده در این نسخه")} · {view.completed}</p>
        <p>{local("Speaking is pending.", "مهارت گفتن در انتظار ارزیابی است.")}</p>
        {plan.limitations.map(note => <p key={note} dir="ltr" lang={plan.support_language}>{note}</p>)}
        {view.id === active?.id && next && <button disabled={busy}
          onClick={() => void run(() => begin(active, next))}>
          {local("Start next recommended practice", "شروع تمرین پیشنهادی بعدی")} · {name(next)}
        </button>}
        {view.id === active?.id && !next && <p>{local("Today's planned practice is complete.",
          "تمرین‌های برنامه‌ریزی‌شدهٔ امروز انجام شد.")}</p>}
        {plan.fixture && <p className="fixture">{local("Simulated provider · test data", "ارائه‌دهندهٔ شبیه‌سازی‌شده · دادهٔ آزمایشی")}</p>}
      </div>
      <ol className="milestones">
        {plan.milestones.map(m => {
          const theme = interests[m.theme as keyof typeof interests] ?? purposes[m.theme as keyof typeof purposes];
          return <li key={m.skill}>
            <p><strong>{name(m.skill)}</strong> · {m.minutes} {local("min", "دقیقه")} · {theme?.[fa ? 1 : 0]}</p>
            <h4 lang={plan.support_language} dir="ltr">{m.title}</h4>
            <p lang={plan.support_language} dir="ltr">{m.objective}</p>
            <p lang={plan.support_language} dir="ltr">{m.reason}</p>
            <p>{local("Diagnostic evidence", "شواهد ارزیابی")} · {m.source_level ?? local("Insufficient", "ناکافی")}
              {m.criterion && <> · <bdi>{m.criterion.replaceAll("_", " ")}</bdi></>}</p>
            <p dir="ltr" lang={plan.support_language}>{m.activity} · {m.completion}</p>
            {active?.id === view.id && <button className="secondary" disabled={busy}
              onClick={() => void run(() => begin(view, m.skill))}>{startLabel} · {name(m.skill)}</button>}
          </li>;
        })}
      </ol>
    </>}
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
    {activity && <div className="diagnostic-task">
      <h3>{local("Practice", "تمرین")} · {name(activity.skill)}</h3>
      {activity.operations.some(op => op.provider === "fixture") &&
        <p className="fixture">{local("Simulated provider · test data", "ارائه‌دهندهٔ شبیه‌سازی‌شده · دادهٔ آزمایشی")}</p>}
      {processing && <div role="status">
        <p>{activity.state.endsWith("_failed") && local("Processing failed. Saved work can be retried.",
          "پردازش ناموفق بود. می‌توانید دوباره تلاش کنید.")}</p>
        <button disabled={busy} onClick={() => void run(async () => {
          setActivity(await api<Activity>(activityPath + "/process", post()));
          setWorkspace(await api<Workspace>(path));
        })}>{local("Continue or retry practice", "ادامه یا تلاش دوباره")}</button>
      </div>}
      {activity.task && <div dir="ltr" lang={activity.language}>
        {activity.task.passage && <blockquote>{activity.task.passage}</blockquote>}
        {activity.has_audio && <audio key={activity.id} controls preload="none" src={API + activityPath + "/audio"}
          onError={() => void run(async () => setActivity(await api<Activity>(activityPath)), "audio")}
          aria-label={local("Practice recording", "صدای تمرین")}/>}
        <form onSubmit={event => {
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
            <legend>{activity.task.prompt}</legend>
            {activity.task.choices ? activity.task.choices.map((choice, i) => <label key={choice} className="diagnostic-choice">
              <input type="radio" name="practice-answer" required checked={(activity.answer ?? answer) === String(i)}
                onChange={() => setAnswer(String(i))}/>{choice}</label>) :
              <textarea aria-label={activity.task.prompt} required rows={5} maxLength={6000}
                value={activity.answer ?? answer} onChange={e => setAnswer(e.target.value)}/>}
            {available && <button disabled={!answer.trim()}>{local("Submit practice", "ثبت تمرین")}</button>}
          </fieldset>
        </form>
      </div>}
      {activity.feedback && <div className="placement-panel" role="status">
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
  </section>;
}
