"use client";

import { useEffect, useState } from "react";
import { api, ApiError } from "@/lib/api";
import { skills, type Interface } from "@/lib/profiles";
import Diagnostics from "./Diagnostics";

type Skill = Exclude<keyof typeof skills, "speaking">;
type Row = { id: string; created_at: string; completed_at: string | null; abandoned_at: string | null; overall: string | null };
type Session = Row & {
  attempts: { id: string; state: string; skill: Skill }[];
  result: { overall: string | null; status: string; policy_version: string; fixture: boolean;
    strengths: Skill[]; weaknesses: Skill[]; priorities: Skill[];
    skills: Record<Skill, { level: string | null; status: string; rubric_version: string }>;
    limitations: string[] };
};

export default function ThreeSkill({ profile, locale, onReport }: {
  profile: string; locale: Interface; onReport: () => void;
}) {
  const local = (en: string, fa: string) => locale === "fa" ? fa : en;
  const name = (skill: keyof typeof skills) => skills[skill][locale === "fa" ? 1 : 0];
  const [rows, setRows] = useState<Row[]>([]);
  const [session, setSession] = useState<Session | null>(null);
  const [confirmArchive, setConfirmArchive] = useState(false);
  const [selected, setSelected] = useState<Skill | null>(null);
  const [busy, setBusy] = useState(true);
  const [error, setError] = useState(false);
  const [reload, setReload] = useState(0);
  const path = `/api/profiles/${profile}/diagnostics`;

  useEffect(() => {
    let mounted = true;
    async function load() {
      try {
        const all = await api<Row[]>(path);
        const first = all.find(x => !x.completed_at && !x.abandoned_at) ?? all[0];
        const found = first ? await api<Session>(`/api/diagnostics/${first.id}`) : null;
        if (mounted) { setRows(all); setSession(found); setError(false); }
      } catch { if (mounted) setError(true); }
      finally { if (mounted) setBusy(false); }
    }
    void load();
    return () => { mounted = false; };
  }, [path, reload]);

  async function run(action: () => Promise<Session>) {
    setBusy(true); setError(false);
    try {
      setSession(await action());
      setSelected(null);
      setConfirmArchive(false);
      setRows(await api<Row[]>(path));
    } catch { setError(true); }
    finally { setBusy(false); }
  }

  async function start() {
    try {
      return await api<Session>(path, { method: "POST", body: JSON.stringify({ request_id: crypto.randomUUID() }) });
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
  const open = rows.find(row => !row.completed_at && !row.abandoned_at);
  const stateLabel = (state: string) => {
    switch (state) {
      case "supported": return local("Evidence supported", "شواهد کافی");
      case "technical_failure": return local("Technical retry needed", "نیازمند تلاش دوباره");
      case "conflicting_evidence": return local("Conflicting evidence", "شواهد ناسازگار");
      case "below_a1": return local("A1 evidence not demonstrated", "شواهد سطح A1 کافی نبود");
      case "insufficient_evidence": return local("Insufficient evidence", "شواهد ناکافی");
      default: return local("In progress", "در حال انجام");
    }
  };
  return <section className="workspace-card diagnostic" aria-labelledby="three-skill-title" aria-busy={busy}>
    <h2 id="three-skill-title">{local("Three-skill placement diagnostic", "ارزیابی تعیین سطح سه‌مهارتی")}</h2>
    <p>{local("Complete reading, writing and listening to receive a provisional placement.",
      "برای دریافت سطح پیشنهادی، مهارت‌های خواندن، نوشتن و شنیدن را کامل کنید.")}</p>
    <div className="profile-actions">
      <button disabled={busy || rows.some(row => !row.completed_at && !row.abandoned_at)}
        onClick={() => void run(start)}>
        {rows.length ? local("Start a fresh diagnostic", "شروع ارزیابی تازه") : local("Start diagnostic", "شروع ارزیابی")}
      </button>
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
    </div>
    {confirmArchive && open && <div className="placement-panel">
      <p>{local("Archive this attempt and keep its saved answers in history?",
        "این ارزیابی بایگانی و پاسخ‌های ذخیره‌شده در تاریخچه نگه‌داری شوند؟")}</p>
      <div className="profile-actions">
        <button disabled={busy} onClick={() => void run(() => api<Session>(`/api/diagnostics/${open.id}/archive`,
          { method: "POST", body: "{}" }))}>{local("Archive attempt", "بایگانی ارزیابی")}</button>
        <button className="secondary" disabled={busy} onClick={() => setConfirmArchive(false)}>
          {local("Cancel", "لغو")}</button>
      </div>
    </div>}
    {busy && <p role="status">{local("Loading saved diagnostic…", "در حال بارگیری ارزیابی…")}</p>}
    {error && <p role="alert">{local("The diagnostic could not be loaded.", "بارگیری ارزیابی ناموفق بود.")}{" "}
      <button onClick={() => { setBusy(true); setReload(x => x + 1); }}>{local("Reload", "بارگیری دوباره")}</button></p>}
    {session && result && <>
      <ol className="diagnostic-stepper" aria-label={local("Diagnostic steps", "مراحل ارزیابی")}>
        {session.attempts.map(step => {
          const outcome = result.skills[step.skill];
          return <li key={step.id}>
            <button type="button" className="secondary" aria-current={current?.id === step.id ? "step" : undefined}
              onClick={() => setSelected(step.skill)}>
              {name(step.skill)} · {outcome.level && <>{outcome.level}{outcome.status !== "supported" && " · "}</>}
              {outcome.status !== "supported" && stateLabel(outcome.status)}
            </button>
          </li>;
        })}
      </ol>
      <div className="placement-panel">
        <h3>{result.overall ? `${local("Provisional placement", "سطح پیشنهادی")} · ${result.overall}` :
          local("Placement withheld", "سطح تعیین نشد")}</h3>
        <p>{local("This is a provisional CEFR-aligned learning placement. Speaking has not yet been assessed.",
          "این تعیین سطح آموزشیِ اولیه بر اساس CEFR است. مهارت گفتن هنوز ارزیابی نشده است.")}</p>
        <p>{local("Five tasks per skill provide limited coverage.", "پنج تکلیف برای هر مهارت پوشش محدودی فراهم می‌کند.")}</p>
        {!result.overall && <p>{local("A provisional placement requires supported estimates in all three skills.",
          "برای تعیین سطح اولیه، شواهد کافی در هر سه مهارت لازم است.")}</p>}
        {result.fixture && <p className="fixture">{local("Simulated provider · test data", "ارائه‌دهندهٔ شبیه‌سازی‌شده · دادهٔ آزمایشی")}</p>}
        {session.completed_at && <dl className="profile-details">
          <div><dt>{local("Strengths", "نقاط قوت")}</dt><dd>{result.strengths.map(name).join(" · ") || "—"}</dd></div>
          <div><dt>{local("Areas to develop", "زمینه‌های بهبود")}</dt><dd>{result.weaknesses.map(name).join(" · ")}</dd></div>
          <div><dt>{local("Learning priorities", "اولویت‌های یادگیری")}</dt><dd>{result.priorities.map(name).join(" → ")}</dd></div>
          <div><dt>{local("Speaking", "گفتن")}</dt><dd>{local("Unassessed", "ارزیابی نشده")}</dd></div>
        </dl>}
        {session.completed_at && <small>{local("Policy", "سیاست")} <bdi>{result.policy_version}</bdi> ·
          {" "}{local("Rubric", "روبریک")} <bdi>{[...new Set(Object.values(result.skills).map(skill => skill.rubric_version))].join(" · ")}</bdi></small>}
      </div>
      {(current || selected) && current && <Diagnostics key={current.id} profile={profile} locale={locale}
        attemptId={current.id} readOnly={!!session.abandoned_at} onUpdate={async () => {
          const updated = await api<Session>(`/api/diagnostics/${session.id}`);
          setSession(updated);
          if (!session.completed_at && updated.completed_at) onReport();
          if (updated.completed_at) setRows(await api<Row[]>(path));
        }}/>}
    </>}
  </section>;
}
