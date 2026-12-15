"use client";

import { ArrowRight, BookOpen, Check, Clock3 } from "lucide-react";
import { useEffect, useId, useRef, useState } from "react";
import ConfirmDialog from "@/components/ConfirmDialog";
import { Notice, Skeleton } from "@/components/Status";
import { api } from "@/lib/api";
import type { Interface } from "@/lib/profiles";
import DraftEditor from "./DraftEditor";
import { type Attempt, pathFor, post } from "./model";
import WritingReport from "./WritingReport";

export default function WritingDiagnostic({ profile, locale, attemptId, canStart = false, combined,
  reviewed, readOnly, onUpdate }: {
  profile: string; locale: Interface; attemptId?: string; canStart?: boolean;
  combined?: boolean; reviewed?: boolean; readOnly?: boolean; onUpdate?: () => Promise<void>;
}) {
  const titleId = useId();
  const heading = useRef<HTMLHeadingElement>(null);
  const local = (english: string, persian: string) => locale === "fa" ? persian : english;
  const [attempt, setAttempt] = useState<Attempt | null>(null);
  const [loading, setLoading] = useState(Boolean(attemptId));
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState(false);
  const [pollError, setPollError] = useState(false);
  const [confirm, setConfirm] = useState(false);
  const [archive, setArchive] = useState(false);
  const [reload, setReload] = useState(0);
  const action = useRef(false);
  const announced = useRef<string | null>(null);
  const started = useRef<string | null>(null);
  const moveFocus = useRef(false);
  const currentId = attempt?.id;
  const state = attempt?.state;
  const preparing = attempt?.preparing_task;
  const running = state === "queued" || state === "evaluating";
  const archived = readOnly || attempt?.archived;

  useEffect(() => {
    if (!attemptId) return;
    let active = true;
    void api<Attempt>(pathFor(attemptId)).then(result => {
      if (active) { setAttempt(result); setError(false); }
    }).catch(() => { if (active) setError(true); })
      .finally(() => { if (active) setLoading(false); });
    return () => { active = false; };
  }, [attemptId, reload]);

  useEffect(() => {
    if ((!running && !preparing) || !currentId || archived) return;
    let active = true;
    let timer: ReturnType<typeof setTimeout>;
    async function poll() {
      if (!currentId) return;
      try {
        const value = await api<Attempt>(pathFor(currentId));
        if (!active) return;
        setAttempt(value);
        setPollError(false);
        if (!value.preparing_task && !["queued", "evaluating"].includes(value.state)) return;
      } catch {
        if (active) setPollError(true);
      }
      if (active) timer = setTimeout(() => void poll(), 1500);
    }
    void poll();
    return () => { active = false; clearTimeout(timer); };
  }, [running, preparing, currentId, archived]);

  useEffect(() => {
    if (state !== "complete" || !currentId || !onUpdate || announced.current === currentId) return;
    announced.current = currentId;
    void onUpdate().catch(() => { announced.current = null; setError(true); });
  }, [state, currentId, onUpdate]);

  useEffect(() => {
    if (moveFocus.current && heading.current) {
      heading.current.focus();
      moveFocus.current = false;
    }
  }, [state, attempt?.current?.id]);

  async function run(operation: () => Promise<Attempt>, focus = true) {
    if (action.current) return;
    action.current = true;
    setBusy(true);
    setError(false);
    try {
      const updated = await operation();
      moveFocus.current = focus;
      setAttempt(updated);
    } catch { setError(true); }
    finally { action.current = false; setBusy(false); }
  }

  async function start() {
    started.current ??= crypto.randomUUID();
    let value = attempt;
    if (!value) {
      value = await api<Attempt>(`/api/profiles/${profile}/writing-v2`, post({ request_id: started.current }));
      setAttempt(value);
    }
    return value.state === "awaiting_task"
      ? api<Attempt>(pathFor(value.id) + "/next", post()) : value;
  }

  const intro = !attempt || (state === "awaiting_task" && attempt.completed_tasks === 0 && !attempt.error);
  const shown = attempt?.current;
  const number = new Intl.NumberFormat(locale);
  const title = state === "complete" ? local("Writing report", "گزارش نوشتن")
    : shown && state === "draft" ? local("Writing task", "تکلیف نوشتن")
    : running || state === "evaluation_failed" ? local("Writing response", "پاسخ نوشتاری")
    : !intro ? local("Continue writing diagnostic", "ادامهٔ ارزیابی نوشتن")
    : local("Writing diagnostic", "ارزیابی نوشتن");

  return <section className={combined ? "writing-v2 skill-step" : "writing-v2 workspace-card"}
    aria-labelledby={titleId} data-testid="writing-v2">
    <header className="writing-heading">
      <h2 id={titleId} ref={heading} tabIndex={-1}>{title}</h2>
      {shown && state === "draft" && <span className="writing-task-number">
        {local("Task", "تکلیف")} <bdi>{number.format(shown.ordinal)}</bdi>
      </span>}
    </header>
    {loading && <Skeleton label={local("Loading saved writing…", "در حال بارگیری نوشته…")} />}
    {error && <Notice tone="error">{local("The writing diagnostic could not be updated. Try again.",
      "ارزیابی نوشتن به‌روز نشد. دوباره تلاش کنید.")}
      {attemptId && !attempt && <button className="secondary" onClick={() => { setLoading(true); setReload(x => x + 1); }}>
        {local("Reload", "بارگیری دوباره")}
      </button>}
      {state === "complete" && onUpdate && <button className="secondary"
        onClick={() => void onUpdate().then(() => setError(false)).catch(() => setError(true))}>
        {local("Reload diagnostic", "بارگیری دوبارهٔ ارزیابی")}
      </button>}
    </Notice>}
    {preparing && !archived && <p role="status">{pollError
      ? local("Connection interrupted. Checking again…", "ارتباط قطع شد. در حال بررسی دوباره…")
      : local("Preparing and reviewing your next task…", "در حال آماده‌سازی و بررسی تکلیف بعدی…")}</p>}
    {!preparing && !loading && intro && (!attemptId || attempt || !error) && !archived && <div className="writing-intro">
      <p>{local("Write for everyday situations and different readers. Your first short sample helps choose the tasks that follow.",
        "برای موقعیت‌های روزمره و مخاطبان مختلف بنویسید. نخستین نمونهٔ کوتاه به انتخاب تکلیف‌های بعدی کمک می‌کند.")}</p>
      <ul className="writing-intro-details">
        <li><Clock3 size={18} aria-hidden="true" /><span>{local("Plan for about 15–40 minutes. The number of tasks can vary.",
          "حدود ۱۵ تا ۴۰ دقیقه در نظر بگیرید. تعداد تکلیف‌ها ممکن است متفاوت باشد.")}</span></li>
        <li><Check size={18} aria-hidden="true" /><span>{local("Your draft saves as you write, so you can return later.",
          "پیش‌نویس هنگام نوشتن ذخیره می‌شود تا بتوانید بعداً ادامه دهید.")}</span></li>
        <li><BookOpen size={18} aria-hidden="true" /><span>{local("An AI-assisted review gives a provisional estimate for study planning. This is separate from the official IELTS test.",
          "ارزیابی با کمک هوش مصنوعی انجام می‌شود و برآوردی اولیه برای برنامه‌ریزی مطالعه می‌دهد. این ارزیابی جدا از آزمون رسمی آیلتس است.")}</span></li>
      </ul>
      {(attempt || canStart) && <button disabled={busy} onClick={() => void run(start)}>
        {local("Start writing", "شروع نوشتن")}<ArrowRight size={17} className="direction-arrow" aria-hidden="true" />
      </button>}
    </div>}
    {attempt && !preparing && !intro && state === "awaiting_task" && !archived && <div className="writing-stage">
      {attempt.error ? <Notice tone="error">{attempt.error === "bank_unavailable"
        ? local("A suitable writing task is temporarily unavailable. Any submitted work is safe.",
          "تکلیف نوشتاری مناسب فعلاً در دسترس نیست. پاسخ‌های ارسال‌شده محفوظ هستند.")
        : local("This assessment version is temporarily unavailable. Your saved work is safe.",
          "این نسخهٔ ارزیابی فعلاً در دسترس نیست. نوشته‌های ذخیره‌شده محفوظ هستند.")}</Notice>
        : <p>{local("An additional sample will help assess a different aspect of your writing.",
          "نمونهٔ دیگری به ارزیابی جنبه‌ای متفاوت از نوشتن شما کمک می‌کند.")}</p>}
      <div className="writing-actions">
        <button disabled={busy} onClick={() => void run(start)}>
          {attempt.error ? local("Retry task", "تلاش دوباره برای تکلیف") : local("Open next task", "باز کردن تکلیف بعدی")}
        </button>
        <button className="secondary" disabled={busy} onClick={() => setConfirm(true)}>
          {local("Finish writing diagnostic", "پایان ارزیابی نوشتن")}
        </button>
      </div>
    </div>}
    {attempt && shown && attempt.draft && state === "draft" && <DraftEditor key={shown.id}
      attempt={attempt} task={shown} initial={attempt.draft} locale={locale} local={local}
      readOnly={Boolean(archived)} onSubmitted={value => { moveFocus.current = true; setAttempt(value); }} />}
    {state === "draft" && !archived && <div className="writing-exit">
      <button className="secondary" onClick={() => setConfirm(true)}>
        {local("Finish writing diagnostic", "پایان ارزیابی نوشتن")}
      </button>
    </div>}
    {attempt && (running || state === "evaluation_failed") && <div className="writing-stage">
      {running && !archived && <div className="writing-review-status" role="status">
        <Clock3 size={20} aria-hidden="true" />
        <div><strong>{state === "queued" ? local("Response recorded", "پاسخ ثبت شد")
          : attempt.phase === "additional_review" ? local("Reviewing your writing again", "در حال بازبینی نوشتهٔ شما")
          : attempt.phase === "report" ? local("Preparing your writing report", "در حال آماده‌سازی گزارش نوشتن")
          : local("Reviewing your writing", "در حال بررسی نوشتهٔ شما")}</strong>
          <p>{local("You can leave this page and return for the result.", "می‌توانید این صفحه را ترک کنید و بعداً نتیجه را ببینید.")}</p></div>
      </div>}
      {pollError && <p role="status">{local("Connection interrupted. Checking again…", "ارتباط قطع شد. در حال بررسی دوباره…")}</p>}
      {state === "evaluation_failed" && <Notice tone="error">
        {attempt.error === "configuration_unavailable" ? local("This assessment version is temporarily unavailable. Your submission is safe.",
          "این نسخهٔ ارزیابی فعلاً در دسترس نیست. پاسخ ارسالی شما محفوظ است.")
          : local("The review could not finish. Your response is saved.", "بررسی کامل نشد. پاسخ شما ذخیره شده است.")}
      </Notice>}
      {attempt.submission && <details className="writing-details">
        <summary>{local("View submitted response", "دیدن پاسخ ارسال‌شده")}</summary>
        {attempt.submission.skipped ? <p>{local("Skipped", "رد شد")}</p>
          : <blockquote dir="ltr" lang={attempt.language}>{attempt.submission.original}</blockquote>}
      </details>}
      {state === "evaluation_failed" && !archived && <div className="writing-actions">
        {attempt.retry_available && <button disabled={busy} onClick={() =>
          void run(() => api<Attempt>(pathFor(attempt.id) + "/retry", post()))}>
          {local("Retry evaluation", "تلاش دوباره برای ارزیابی")}
        </button>}
        <button className="secondary" disabled={busy} onClick={() => setConfirm(true)}>
          {local("Finish writing diagnostic", "پایان ارزیابی نوشتن")}
        </button>
      </div>}
    </div>}
    {state === "complete" && attempt?.report && (!combined || reviewed) &&
      <WritingReport report={attempt.report} attempt={attempt} local={local} />}
    {state === "complete" && combined && !reviewed &&
      <p>{local("Your writing section is complete.", "بخش نوشتن شما کامل شد.")}</p>}
    {archived && state !== "complete" && <p>{local("This diagnostic is archived.", "این ارزیابی بایگانی شده است.")}</p>}
    {(state === "complete" || archived) && !combined && canStart && <div className="writing-actions">
      <button className="secondary" onClick={() => {
        started.current = null;
        moveFocus.current = true;
        setError(false);
        setAttempt(null);
      }}>
        {local("Start a fresh writing diagnostic", "شروع ارزیابی نوشتن تازه")}
      </button>
    </div>}
    {!combined && !archived && attempt?.error === "configuration_unavailable" && <div>
      <button className="secondary" disabled={busy} onClick={() => setArchive(true)}>
        {local("Archive writing diagnostic", "بایگانی ارزیابی نوشتن")}
      </button>
    </div>}
    {archive && attempt && <ConfirmDialog title={local("Archive this writing diagnostic?", "این ارزیابی نوشتن بایگانی شود؟")}
      onCancel={() => { if (!busy) setArchive(false); }}>
      <p>{local("Your saved work will stay in this attempt. You can start a new one when writing tasks are available.",
        "نوشته‌های ذخیره‌شده در این ارزیابی می‌مانند. با فراهم شدن تکلیف‌ها می‌توانید ارزیابی تازه‌ای شروع کنید.")}</p>
      <div className="profile-actions">
        <button className="secondary" autoFocus disabled={busy} onClick={() => setArchive(false)}>{local("Cancel", "لغو")}</button>
        <button disabled={busy} onClick={() => void run(async () => {
          const result = await api<Attempt>(pathFor(attempt.id) + "/archive", post());
          setArchive(false);
          return result;
        })}>{local("Archive attempt", "بایگانی ارزیابی")}</button>
      </div>
      {error && <Notice tone="error">{local("Archiving failed. Try again.", "بایگانی انجام نشد. دوباره تلاش کنید.")}</Notice>}
    </ConfirmDialog>}
    {confirm && attempt && <ConfirmDialog title={local("Finish now?", "اکنون پایان یابد؟")}
      onCancel={() => { if (!busy) setConfirm(false); }}>
      <p>{local("The report will use the evidence already collected. Your draft will not be submitted.",
        "گزارش از شواهد گردآوری‌شده استفاده می‌کند. پیش‌نویس شما ارسال نمی‌شود.")}</p>
      <div className="profile-actions">
        <button className="secondary" autoFocus disabled={busy} onClick={() => setConfirm(false)}>{local("Cancel", "لغو")}</button>
        <button disabled={busy} onClick={() => void run(async () => {
          const result = await api<Attempt>(pathFor(attempt.id) + "/finish", post());
          setConfirm(false);
          return result;
        })}>{local("Finish and view result", "پایان و دیدن نتیجه")}</button>
      </div>
      {error && <Notice tone="error">{local("The diagnostic could not be finished. Your work is saved.",
        "پایان دادن به ارزیابی ممکن نبود. نوشتهٔ شما ذخیره شده است.")}</Notice>}
    </ConfirmDialog>}
  </section>;
}
