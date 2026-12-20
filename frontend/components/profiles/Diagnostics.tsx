"use client";

import { BookmarkCheck } from "lucide-react";
import { useCallback, useEffect, useId, useRef, useState } from "react";
import { Notice, Skeleton } from "@/components/Status";
import { api, ApiError } from "@/lib/api";
import { skills, type Interface, type Language } from "@/lib/profiles";
import { evidenceLabel } from "./copy";
import ListeningPlayer from "./ListeningPlayer";
import type { Availability } from "./writing/model";
import WritingDiagnostic from "./writing/WritingDiagnostic";
import ReadingModule, { type ReadingView } from "./ReadingModule";

type Skill = "reading" | "writing" | "listening";
type Summary = { id: string; skill: Skill; state: string; result_level: string | null; created_at: string; archived_at?: string | null };
type Task = { id: string; ordinal: number; band: string; prompt: string; passage: string | null;
  choices: string[] | null; answer: string | null; plays_remaining: number | null };
type Feedback = { selected?: string; anchor?: string; criterion?: string;
  findings?: { criterion: string; excerpt: string; verdict: string; explanation: string }[];
  strengths?: string[]; weaknesses?: string[]; limitation?: string };
type Attempt = Summary & { language: Language; support_language: Language; rubric_version: string;
  reading: ReadingView | null; max_tasks: number; current: Task | null; history: (Task & { verdict: string | null; feedback: Feedback })[];
  operations: { status: string; provider: string; model: string; error_code: string | null;
    operation: string; ordinal: number; started_at: string; finished_at: string | null }[] };

function RetryAction({ attempt, locale, retry }: {
  attempt: Attempt; locale: Interface; retry: () => void;
}) {
  const fa = locale === "fa";
  const last = attempt.operations.at(-1);
  const throttled = last?.error_code === "rate_limit";
  const recent = attempt.operations.filter(op =>
    op.ordinal === last?.ordinal && op.operation === last.operation);
  // Match the server's three operations per question in a rolling five-minute window.
  const third = recent.at(-3);
  const unlock = Math.max(
    third ? Date.parse(third.started_at) + 300_000 : 0,
    throttled && last.finished_at ? Date.parse(last.finished_at) + 30_000 : 0,
  );
  const [now, setNow] = useState(() => Date.now());
  const seconds = Math.ceil((unlock - now) / 1000);
  const waiting = seconds > 0;
  useEffect(() => {
    if (!waiting) return;
    const timer = setInterval(() => setNow(Date.now()), 1000);
    return () => clearInterval(timer);
  }, [waiting]);
  return <div>
    <p role="status">{throttled || waiting
      ? (fa ? "سرویس فعلاً شلوغه. پیشرفتت ذخیره شده و لازم نیست از اول شروع کنی."
        : "The service is busy. Your progress is saved. You can retry here without starting over.")
      : (fa ? "پردازش کامل نشد. پیشرفتت ذخیره شده. دوباره امتحان کن."
        : "Processing stopped. Your work is saved. Try again.")}</p>
    <button disabled={waiting} onClick={retry}>{waiting
      ? (fa ? `تلاش دوباره تا ${new Intl.NumberFormat("fa").format(seconds)} ثانیهٔ دیگه` : `Retry in ${seconds}s`)
      : (fa ? "تلاش دوباره" : "Retry processing")}</button>
  </div>;
}

const post = (body: object) => ({ method: "POST", body: JSON.stringify(body) });

export default function Diagnostics({ profile, locale, attemptId, onUpdate, readOnly, outcome }: {
  profile: string; locale: Interface; attemptId?: string; readOnly?: boolean; onUpdate?: () => Promise<void>;
  outcome?: { status: string; level: string | null };
}) {
  const heading = useId();
  const fa = locale === "fa";
  const label = (english: string, persian: string) => fa ? persian : english;
  const [writing, setWriting] = useState<Availability | null>(null);
  const [writingError, setWritingError] = useState(false);
  const [writingReload, setWritingReload] = useState(0);
  const [showWriting, setShowWriting] = useState(false);
  const [writingReport, setWritingReport] = useState<string | null>(null);
  const [list, setList] = useState<Summary[]>([]);
  const [attempt, setAttempt] = useState<Attempt | null>(null);
  const [busy, setBusy] = useState(true);
  const [error, setError] = useState(false);
  const [progressError, setProgressError] = useState(false);
  const [reload, setReload] = useState(0);
  const [answer, setAnswer] = useState("");
  const acting = useRef(false);
  const path = "/api/profiles/" + profile + "/attempts";

  useEffect(() => {
    let live = true;
    async function restore() {
      try {
        const rows = attemptId ? [] : await api<Summary[]>(path);
        const first = attemptId ? { id: attemptId } : rows.find(row => row.state !== "complete" && !row.archived_at) ?? rows[0];
        const saved = first ? await api<Attempt>("/api/attempts/" + first.id) : null;
        if (live) { setList(rows); setAttempt(saved); setError(false); }
      } catch { if (live) setError(true); }
      finally { if (live) setBusy(false); }
    }
    void restore();
    return () => { live = false; };
  }, [attemptId, path, profile, reload]);

  useEffect(() => {
    if (attemptId) return;
    const request = new AbortController();
    api<Availability>(`/api/profiles/${profile}/writing-v2`, {
      signal: AbortSignal.any([request.signal, AbortSignal.timeout(15000)]),
    }).then(available => {
      if (!request.signal.aborted) {
        setWriting(available);
        setWritingError(false);
      }
    }).catch(() => {
      if (!request.signal.aborted) setWritingError(true);
    });
    return () => request.abort();
  }, [attemptId, profile, reload, writingReload]);

  const refreshProgress = useCallback(async () => {
    try {
      if (onUpdate) await onUpdate();
      else setList(await api<Summary[]>(path));
      setProgressError(false);
    } catch {
      setProgressError(true);
    }
  }, [onUpdate, path]);

  const updateReading = useCallback(async (updated: Attempt) => {
    setAttempt(updated);
    if (updated.state === "complete" || (!onUpdate && updated.archived_at)) {
      await refreshProgress();
    }
  }, [onUpdate, refreshProgress]);

  async function act(request: () => Promise<Attempt>, advance = true) {
    if (acting.current) return;
    acting.current = true;
    setBusy(true); setError(false);
    try {
      let value = await request();
      setAttempt(value);
      // A single answer can need one evaluation and one generation. Explicit retry after failure.
      for (let n = 0; advance && !value.reading && n < 2 && ["generating", "evaluating"].includes(value.state); n++) {
        const operation = value.state === "generating" ? "generate" : "evaluate";
        const prior = value.state;
        value = await api<Attempt>("/api/attempts/" + value.id + "/process",
          { ...post({ operation, ordinal: value.history.length + 1 }), timeoutMs: 180000 });
        setAttempt(value);
        if (value.state === prior) break;
      }
      setAnswer("");
      if (onUpdate) await onUpdate();
      else setList(await api<Summary[]>(path));
    } catch (cause) {
      if (cause instanceof ApiError && cause.status === 429 && attempt?.state.endsWith("_failed")) {
        setReload(x => x + 1);
      } else setError(true);
      if (cause instanceof ApiError && cause.status === 503) setReload(x => x + 1);
    }
    finally { acting.current = false; setBusy(false); }
  }

  async function openSkill(skill: Skill) {
    const resume = (rows: Summary[]) => rows.find(row => row.skill === skill && row.state !== "complete" && !row.archived_at);
    const saved = resume(list);
    if (saved) return api<Attempt>("/api/attempts/" + saved.id);
    try {
      return await api<Attempt>(path, post({ skill, request_id: crypto.randomUUID() }));
    } catch (cause) {
      if (cause instanceof ApiError && cause.status === 409) {
        const existing = resume(await api<Summary[]>(path));
        if (existing) return api<Attempt>("/api/attempts/" + existing.id);
      }
      throw cause;
    }
  }

  const name = (s: Skill) => skills[s][fa ? 1 : 0];
  const task = attempt?.current;
  const audioPath = attempt && task ? `/api/attempts/${attempt.id}/items/${task.id}` : "";
  const remaining = task?.plays_remaining ?? 0;
  const failed = attempt?.state.endsWith("_failed");
  const complete = attempt?.state === "complete";
  const needsWork = attempt && !complete && attempt.state !== "awaiting_answer";
  const fixture = attempt?.operations.some(op => op.provider === "fixture");
  const verdict = (v: string) => v === "meets" ? label("Demonstrated", "نشان داده شد") :
    v === "below" ? label("Below task difficulty", "پایین‌تر از سطح تکلیف") : label("Insufficient evidence", "شواهد ناکافی");
  const review = attempt?.history.filter(h => h.verdict !== null) ?? [];
  const passageBlock = task ? <div className="task-passage" dir="ltr" lang={attempt?.language}>
    <small>{attempt?.language === "fr" ? "Tâche" : "Task"} {task.ordinal} · <bdi>{task.band}</bdi></small>
    {task.passage && <blockquote>{task.passage}</blockquote>}
  </div> : null;
  const answerBlock = task && attempt ? <>
    {task.answer !== null && <p className="saved-answer" role="status">
      <BookmarkCheck size={17} aria-hidden="true" />{label("Response saved", "پاسخ ذخیره شد")}</p>}
    <form onSubmit={event => { event.preventDefault(); void act(() => api<Attempt>(
      "/api/attempts/" + attempt.id + "/items/" + task.id + "/response", post({ answer }))); }}>
      <fieldset disabled={busy || attempt.state !== "awaiting_answer"}>
        <legend dir="ltr" lang={attempt.language}>{task.prompt}</legend>
        <div className="answer-field" dir="ltr" lang={attempt.language}>
          {task.choices ? task.choices.map((choice, i) => <label key={choice} className="diagnostic-choice">
            <input required type="radio" name="answer" value={i} checked={answer === String(i)}
              onChange={e => setAnswer(e.target.value)} />{choice}</label>) :
            <textarea aria-label={task.prompt} required maxLength={6000} rows={6} value={task.answer ?? answer}
              onChange={e => setAnswer(e.target.value)} />}
        </div>
        {attempt.state === "awaiting_answer" &&
          <button disabled={!answer.trim() || (attempt.skill === "listening" && remaining === 2)}>
            {label("Submit answer", "ثبت پاسخ")}
          </button>}
      </fieldset>
    </form>
  </> : null;
  if (showWriting && writing) return <>
    <div className="profile-actions">
      <button className="secondary" onClick={() => {
        setShowWriting(false);
        setWritingReport(null);
        setReload(x => x + 1);
      }}>
        {label("Back to skill diagnostics", "بازگشت به ارزیابی مهارت‌ها")}
      </button>
      {writing.history.length > 1 && <label className="profile-fields">
        {label("Writing history", "تاریخچهٔ نوشتن")}
        <select value={writingReport ?? writing.latest ?? ""} onChange={(event) => {
          setWritingReport(event.target.value);
        }}>
          {writing.history.map(item => <option key={item.id} value={item.id}>
            {new Date(item.created_at).toLocaleString(locale)} · {item.archived
              ? label("Archived", "بایگانی‌شده") : item.complete
                ? label("Writing report", "گزارش نوشتن") : label("In progress", "در حال انجام")}
          </option>)}
        </select>
      </label>}
    </div>
    <WritingDiagnostic key={writingReport ?? writing.latest ?? "new"} profile={profile} locale={locale}
      attemptId={writingReport ?? writing.latest ?? undefined} canStart={writing.enabled} />
  </>;
  return <section className={attemptId ? "diagnostic skill-step" : "workspace-card diagnostic"}
    aria-labelledby={heading} aria-busy={busy}>
    <h2 id={heading}>{attemptId && attempt ? name(attempt.skill) : label("Skill diagnostics", "ارزیابی مهارت‌ها")}</h2>
    {!attemptId && <div className="profile-actions">
      {(["reading", "writing"] as const).map(skill => <button key={skill}
        disabled={busy || (skill === "writing" && (!writing || writingError))}
        onClick={() => {
          if (skill === "writing" && writing?.enabled) setShowWriting(true);
          else { setShowWriting(false); void act(() => openSkill(skill)); }
        }}>
        {name(skill)}
      </button>)}
      {!writing?.enabled && writing?.latest && <button className="secondary" disabled={busy}
        onClick={() => setShowWriting(true)}>{label("Saved writing diagnostic", "ارزیابی نوشتن ذخیره‌شده")}</button>}
    </div>}
    {!attemptId && writingError && <Notice tone="error">
      {label("Writing availability could not be loaded.", "وضعیت ارزیابی نوشتن بارگیری نشد.")}{" "}
      <button type="button" className="secondary" onClick={() => setWritingReload(n => n + 1)}>
        {label("Retry writing availability", "بررسی دوبارهٔ وضعیت نوشتن")}
      </button>
    </Notice>}
    {progressError && <Notice tone="error">
      {label("Reading was saved. The diagnostic summary could not be refreshed.",
        "مرحلهٔ خواندن ذخیره شد. خلاصهٔ ارزیابی به‌روز نشد.")}{" "}
      <button type="button" className="secondary" onClick={() => void refreshProgress()}>
        {label("Refresh summary", "به‌روزرسانی خلاصه")}
      </button>
    </Notice>}
    {!!list.length && <label className="profile-fields">{label("Saved attempts", "ارزیابی‌های ذخیره‌شده")}
      <select value={attempt?.id ?? ""} disabled={busy} onChange={event => {
        const id = event.target.value; void act(() => api<Attempt>("/api/attempts/" + id), false);
      }}>{list.map(row => <option key={row.id} value={row.id}>
        {name(row.skill)} · {new Date(row.created_at).toLocaleString(locale)} · {row.result_level ?? (row.state === "complete" ? label("Insufficient evidence", "شواهد ناکافی") : row.archived_at ? label("Archived", "بایگانی‌شده") : label("In progress", "در حال انجام"))}
      </option>)}</select></label>}
    {busy && <Skeleton
      mode={attempt?.state === "evaluating" ? "review" : attempt?.skill === "listening" ? "audio" : "prepare"}
      label={attempt?.state === "evaluating" ? label("Reviewing your answer…", "داریم جوابت رو بررسی می‌کنیم…")
        : attempt?.state === "generating" ? label("Preparing your next question…", "داریم سؤال بعدی رو آماده می‌کنیم…")
        : label("Loading your diagnostic…", "داریم ارزیابی‌ات رو باز می‌کنیم…")} />}
    {error && <Notice tone="error">{label("Could not finish the request.", "درخواست انجام نشد.")}{" "}
      <button className="secondary" disabled={busy} onClick={() => { setBusy(true); setReload(x => x + 1); }}>
        {label("Reload saved state", "بارگیری دوباره")}</button></Notice>}
    {attempt?.reading && <ReadingModule<Attempt> key={attempt.id} reading={attempt.reading}
      attempt={attempt.id} locale={locale} standalone={!attemptId} readOnly={readOnly}
      onChange={updateReading}/>}
    {attempt && !attempt.reading && <>
      <div className="task-progress">
        <span>{label("Tasks completed", "تکالیف انجام‌شده")}{" "}
          <bdi>{new Intl.NumberFormat(locale).format(attempt.history.length)}</bdi></span>
        <progress aria-label={label("Completed tasks", "تکالیف انجام‌شده")} max={attempt.max_tasks} value={attempt.history.length}/>
      </div>
      {fixture && <p className="fixture">{label("Simulated provider · test data", "ارائه‌دهندهٔ شبیه‌سازی‌شده · دادهٔ آزمایشی")}</p>}
      {complete && <Notice tone={outcome && outcome.status !== "supported" ? "info" : "success"}>{review.length ?
        <strong>{outcome && outcome.status !== "supported" ? label("Skill result", "نتیجهٔ مهارت") :
          label("Provisional skill estimate", "برآورد اولیهٔ مهارت")} · {outcome ?
          evidenceLabel(outcome.status, outcome.level, locale) : attempt.result_level ?? verdict("insufficient")}</strong> :
        label("Section completed. You can review your evidence when the diagnostic is complete.",
          "این بخش تموم شد. بعد از ارزیابی می‌تونی جزئیات نتیجه‌ات رو ببینی.")}</Notice>}
      {needsWork && !busy && !readOnly && (failed
        ? <RetryAction attempt={attempt} locale={locale} retry={() => void act(() =>
          api<Attempt>("/api/attempts/" + attempt.id + "/process",
            { ...post({ operation: attempt.state.startsWith("generat") ? "generate" : "evaluate", ordinal: attempt.history.length + 1 }),
              timeoutMs: 180000 }))}/>
        : <button onClick={() => void act(() => Promise.resolve(attempt))}>{label("Continue", "ادامه")}</button>)}
      {task && !readOnly && <div className="diagnostic-task" data-skill={attempt.skill} key={task.id}>
        {attempt.skill === "listening" && attempt.state === "awaiting_answer" &&
          <ListeningPlayer key={task.id} path={audioPath + "/audio"} remaining={remaining} locale={locale}
            onPlayed={() => setAttempt(previous => previous?.current ? {
              ...previous, current: { ...previous.current, plays_remaining: Math.max(0, (previous.current.plays_remaining ?? 0) - 1) },
            } : previous)}
            onUnavailable={async () => {
              const saved = await api<Attempt>("/api/attempts/" + attempt.id);
              setAttempt(previous => previous?.id === saved.id && previous.current?.id === task.id ? saved : previous);
            }}
            onError={grant => void act(() => api<Attempt>(audioPath + "/audio-error",
              post({ request_id: grant })), false)}/>}
        {attempt.skill === "reading" && <p className="reading-instruction">
          {label("Read the passage, then choose one answer.", "متن رو بخون و یه جواب انتخاب کن.")}
        </p>}
        {attempt.skill === "reading" ? <div className="reading-study">
          {passageBlock}
          {answerBlock && <div className="reading-questions">{answerBlock}</div>}
        </div> : <>
          {passageBlock}
          {answerBlock}
        </>}
      </div>}
      {review.map(h => <details className="evidence" key={h.ordinal}><summary>{label("Evidence", "شواهد")} {new Intl.NumberFormat(locale).format(h.ordinal)} · <bdi>{h.band}</bdi> · {verdict(h.verdict!)}</summary>
        <div dir="ltr" lang={attempt.language}><p>{h.prompt}</p><blockquote>{h.feedback.selected ?? h.answer}</blockquote>
          {h.feedback.criterion && <p>{h.feedback.criterion.replaceAll("_", " ")}
            {h.feedback.anchor && <> · <q>{h.feedback.anchor}</q></>}</p>}</div>
        <div dir="ltr" lang={attempt.support_language}>{h.feedback.findings?.map(f => <p key={f.criterion}>
          <strong>{f.criterion}</strong> · <bdi lang={locale}>{verdict(f.verdict)}</bdi><br/><q lang={attempt.language}>{f.excerpt}</q><br/>{f.explanation}</p>)}
          {!!h.feedback.strengths?.length && <p><bdi lang={locale}>{label("Strengths", "نقاط قوت")}</bdi> · {h.feedback.strengths.join(" ")}</p>}
          {!!h.feedback.weaknesses?.length && <p><bdi lang={locale}>{label("Areas to develop", "زمینه‌های بهبود")}</bdi> · {h.feedback.weaknesses.join(" ")}</p>}
          {h.feedback.limitation && <p>{h.feedback.limitation}</p>}</div>
      </details>)}
    </>}
  </section>;
}
