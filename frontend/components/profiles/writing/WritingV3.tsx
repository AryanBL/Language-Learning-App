"use client";

import { useEffect, useRef, useState } from "react";
import ConfirmDialog from "@/components/ConfirmDialog";
import { Notice, Skeleton } from "@/components/Status";
import { api, ApiError } from "@/lib/api";
import type { Interface } from "@/lib/profiles";

type Label = (english: string, persian: string) => string;
type State = "generating" | "draft" | "evaluating" | "reporting" | "complete" | "failed" | "archived";
type Task = {
  id: string; position: number; title: string; scenario: string; audience: string;
  purpose: string; genre: string; instructions: string[]; minimum: number; range: [number, number];
  ceiling: string;
};
type Evidence = { quote: string; start: number };
type Judgment = { level: string; rationale: string; evidence: Evidence[]; limitations: string[] };
type Outcome = {
  position: number; status: string; level: string | null; english_words: number; reason?: string;
  profile?: {
    dimensions: Record<string, Judgment>; fulfillment: string;
    readability: { serious_impairment: boolean; rationale: string; evidence: Evidence[] };
  };
};
type Feedback = {
  summary: string; strengths: string[]; weaknesses: string[]; priorities: string[];
  examples: {
    task_position: number; evidence: Evidence; kind: string; explanation: string;
    suggested_revision: string | null;
  }[];
};
type Attempt = {
  id: string; state: State; tasks: Task[]; originals: string[]; revision: number;
  progress: { position: number; state: string }[]; outcomes: Outcome[];
  classification: { status: "CONFIRMED" | "INSUFFICIENT"; level: string | null;
    source_task: number | null; ceiling: string } | null;
  feedback: Feedback | null; feedback_failed: boolean; retry_available: boolean;
  status: "CONFIRMED" | "INSUFFICIENT" | "EVALUATION_FAILED" | null;
  error: string | null;
};
type Availability = { enabled: boolean; history: { id: string; state: State; created_at: string }[] };

const attemptPath = (id: string) => `/api/writing-v3/${id}`;
const post = (body: object) => ({ method: "POST", body: JSON.stringify(body) });
const active = (state: State) => ["generating", "evaluating", "reporting"].includes(state);
const dimensions: Record<string, [string, string]> = {
  grammar: ["Grammar", "دستور زبان"],
  vocabulary: ["Vocabulary", "واژگان"],
  coherence: ["Coherence and cohesion", "انسجام و پیوستگی"],
  style_register: ["Style and register", "سبک و لحن"],
  orthography: ["Spelling and punctuation", "املا و نشانه‌گذاری"],
  flexibility: ["Expressive flexibility", "انعطاف در بیان"],
};

function failureLabel(attempt: Attempt, t: Label) {
  switch (attempt.error) {
    case "quota_exhausted":
    case "promotion_quota_exhausted":
    case "payment_required":
      return t("The writing service has no provider quota left. Nothing has been lost; try again after the service quota is restored.",
        "سهمیهٔ سرویس نوشتن تمام شده است. چیزی از دست نرفته؛ پس از بازگردانی سهمیه دوباره امتحان کنید.");
    case "invalid_credentials":
    case "configuration":
    case "unsupported_model":
    case "unsupported_parameters":
      return t("The writing service is not configured correctly. Nothing has been lost.",
        "سرویس نوشتن درست تنظیم نشده است. چیزی از دست نرفته است.");
    case "rate_limit":
      return t("The writing service is busy. Nothing has been lost; try again shortly.",
        "سرویس نوشتن شلوغ است. چیزی از دست نرفته؛ کمی بعد دوباره امتحان کنید.");
    default:
      return attempt.status === "EVALUATION_FAILED"
        ? t("Evaluation could not finish. Your writing has been saved.",
            "ارزیابی کامل نشد. نوشته‌ها ذخیره شده‌اند.")
        : t("The writing tasks could not be prepared. Nothing has been lost; try again shortly.",
            "آماده‌سازی تکالیف نوشتن ممکن نشد. چیزی از دست نرفته؛ کمی بعد دوباره امتحان کنید.");
  }
}

function outcomeLabel(status: string, t: Label) {
  switch (status) {
    case "VALID": return t("Assessed", "ارزیابی شد");
    case "EMPTY": return t("Blank", "خالی");
    case "BELOW_MINIMUM": return t("Below the minimum English word count", "کمتر از حداقل واژه‌های انگلیسی");
    case "NON_ENGLISH": return t("Predominantly non-English", "عمدتاً غیرانگلیسی");
    case "OFF_TOPIC": return t("Off topic", "خارج از موضوع");
    default: return t("Insufficient meaningful writing", "نوشتهٔ معنادار ناکافی");
  }
}

function Report({ attempt, t }: { attempt: Attempt; t: Label }) {
  const { classification, feedback } = attempt;
  if (!classification) return null;
  return <section aria-label={t("Writing report", "گزارش نوشتن")}>
    <h3>{classification.level
      ? t(`Writing level ${classification.level}`, `سطح نوشتن ${classification.level}`)
      : t("Insufficient evidence to assign a writing level", "شواهد کافی برای تعیین سطح نوشتن وجود ندارد")}</h3>
    {classification.source_task && <p>{t(
      `Task ${classification.source_task} supports the result. Eligibility ceiling: ${classification.ceiling}.`,
      `تکلیف ${classification.source_task} پشتوانهٔ این نتیجه است. سقف ارزیابی: ${classification.ceiling}.`,
    )}</p>}
    <div className="writing-v3-profiles">
      {attempt.outcomes.map(task => <section key={task.position}>
        <h4>{t(`Task ${task.position}`, `تکلیف ${task.position}`)}</h4>
        <p>{outcomeLabel(task.status, t)}{task.level && ` · ${task.level}`} · {t(
          `${task.english_words} English words`, `${task.english_words} واژهٔ انگلیسی`,
        )}</p>
        {task.level && <p>{t(
          `Task ceiling ${attempt.tasks[task.position - 1].ceiling}`,
          `سقف تکلیف ${attempt.tasks[task.position - 1].ceiling}`,
        )}</p>}
        {task.reason && <p lang="en" dir="ltr">{task.reason}</p>}
        {task.profile && <>
          <p lang="en" dir="ltr">{task.profile.fulfillment}</p>
          <dl>
            {Object.entries(task.profile.dimensions).map(([name, judgment]) => <div key={name}>
              <dt>{t(...dimensions[name])} · {judgment.level === "NOT_OBSERVED"
                ? t("Not observed", "مشاهده نشد") : judgment.level}</dt>
              <dd lang="en" dir="ltr">
                <p>{judgment.rationale}</p>
                {judgment.evidence.map((evidence, index) =>
                  <blockquote key={index}>{evidence.quote}</blockquote>)}
                {judgment.limitations.length > 0 && <ul>
                  {judgment.limitations.map((item, index) => <li key={index}>{item}</li>)}
                </ul>}
              </dd>
            </div>)}
          </dl>
          {task.profile.readability.serious_impairment && <div lang="en" dir="ltr">
            <p>{task.profile.readability.rationale}</p>
            {task.profile.readability.evidence.map((evidence, index) =>
              <blockquote key={index}>{evidence.quote}</blockquote>)}
          </div>}
        </>}
      </section>)}
    </div>
    {feedback && <>
      <h4>{t("Feedback", "بازخورد")}</h4>
      <p lang="en" dir="ltr">{feedback.summary}</p>
      {([
        ["strengths", t("Strengths", "نقاط قوت")],
        ["weaknesses", t("Areas to improve", "موارد نیازمند بهبود")],
        ["priorities", t("What to practise next", "تمرین‌های پیشنهادی")],
      ] as const).map(([key, title]) => feedback[key].length > 0 && <div key={key}>
        <h4>{title}</h4>
        <ul lang="en" dir="ltr">{feedback[key].map((item, index) => <li key={index}>{item}</li>)}</ul>
      </div>)}
      {feedback.examples.map((example, index) => <section key={index}>
        <h4>{t(`Task ${example.task_position}`, `تکلیف ${example.task_position}`)} · {
          example.kind === "ERROR" ? t("Correction", "اصلاح") :
            example.kind === "STRENGTH" ? t("Strength", "نقطهٔ قوت") :
              t("Optional improvement", "بهبود اختیاری")}</h4>
        <blockquote lang="en" dir="ltr">{example.evidence.quote}</blockquote>
        <p lang="en" dir="ltr">{example.explanation}</p>
        {example.suggested_revision && <p lang="en" dir="ltr">{example.suggested_revision}</p>}
      </section>)}
    </>}
  </section>;
}

function Editor({ attempt, updated, t }: { attempt: Attempt; updated: (value: Attempt) => void; t: Label }) {
  const [values, setValues] = useState(attempt.originals);
  const [revision, setRevision] = useState(attempt.revision);
  const [notice, setNotice] = useState<"saved" | "error" | "conflict" | null>(null);
  const [confirm, setConfirm] = useState(false);
  const [busy, setBusy] = useState(false);
  const submissionId = useRef<string | null>(null);

  async function save(submit: boolean) {
    setBusy(true);
    setNotice(null);
    const path = attemptPath(attempt.id);
    try {
      if (submit) {
        submissionId.current ??= crypto.randomUUID();
        updated(await api<Attempt>(path + "/submit", post({
          revision, originals: values, request_id: submissionId.current,
        })));
      } else {
        const next = await api<{ revision: number }>(path + "/draft", {
          method: "PUT", body: JSON.stringify({ revision, originals: values }),
        });
        setRevision(next.revision);
        setNotice("saved");
      }
    } catch (error) {
      setNotice(error instanceof ApiError && error.status === 409 ? "conflict" : "error");
    } finally {
      setBusy(false);
      setConfirm(false);
    }
  }

  return <>
    <p>{t("Write in English. You can leave any task blank.", "به انگلیسی بنویسید. می‌توانید هر تکلیف را خالی بگذارید.")}</p>
    {attempt.tasks.map((task, index) => <section key={task.id} aria-labelledby={`${task.id}-title`}>
      <h3 id={`${task.id}-title`} lang="en" dir="ltr">{task.position}. {task.title}</h3>
      <div lang="en" dir="ltr">
        <p>{task.scenario}</p>
        <p>{task.genre} · {task.audience} · {task.purpose}</p>
        <ul>{task.instructions.map((instruction, item) => <li key={item}>{instruction}</li>)}</ul>
        <p id={`${task.id}-guidance`}>
          Minimum {task.minimum} English words. Suggested range {task.range[0]}–{task.range[1]}.
        </p>
      </div>
      <label htmlFor={task.id}>{t(`Response to task ${task.position}`, `پاسخ تکلیف ${task.position}`)}</label>
      <textarea id={task.id} lang="en" dir="ltr" rows={6} disabled={busy}
        aria-describedby={`${task.id}-guidance`} value={values[index]}
        onChange={event => {
          const value = event.currentTarget.value;
          setNotice(null);
          setValues(previous => previous.map((text, item) => item === index ? value : text));
        }} />
    </section>)}
    <div className="profile-actions">
      <button type="button" className="secondary" disabled={busy} onClick={() => void save(false)}>
        {t("Save drafts", "ذخیرهٔ پیش‌نویس‌ها")}
      </button>
      <button type="button" disabled={busy} onClick={() => setConfirm(true)}>
        {t("Submit responses", "ارسال پاسخ‌ها")}
      </button>
    </div>
    {notice === "saved" && <p role="status">{t("Drafts saved.", "پیش‌نویس‌ها ذخیره شدند.")}</p>}
    {notice === "error" && <Notice tone="error">{t("Unable to save. Try again.", "ذخیره نشد. دوباره امتحان کنید.")}</Notice>}
    {notice === "conflict" && <Notice tone="error">
      {t("This attempt changed in another tab.", "این ارزیابی در زبانهٔ دیگری تغییر کرده است.")}
      <button className="secondary" type="button" onClick={() => {
        void api<Attempt>(attemptPath(attempt.id)).then(updated).catch(() => setNotice("error"));
      }}>{t("Load saved version", "بارگیری نسخهٔ ذخیره‌شده")}</button>
    </Notice>}
    {confirm && <ConfirmDialog title={t("Submit all three tasks?", "هر سه تکلیف ارسال شوند؟")}
      onCancel={() => { if (!busy) setConfirm(false); }}>
      <p>{t("Submitting locks the responses for assessment.", "پس از ارسال، پاسخ‌ها برای ارزیابی قفل می‌شوند.")}</p>
      <div className="profile-actions">
        <button type="button" className="secondary" disabled={busy} onClick={() => setConfirm(false)}>
          {t("Keep writing", "ادامهٔ نوشتن")}
        </button>
        <button type="button" disabled={busy} onClick={() => void save(true)}>
          {t("Submit responses", "ارسال پاسخ‌ها")}
        </button>
      </div>
    </ConfirmDialog>}
  </>;
}

export default function WritingV3({ profile, locale, attemptId, readOnly, onUpdate }: {
  profile: string; locale: Interface; attemptId?: string; readOnly?: boolean;
  onUpdate?: () => Promise<void>;
}) {
  const t: Label = (english, persian) => locale === "fa" ? persian : english;
  const [availability, setAvailability] = useState<Availability | null>(null);
  const [attempt, setAttempt] = useState<Attempt | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState(false);
  const requestId = useRef<string | null>(null);
  const announced = useRef<string | null>(null);
  const path = `/api/profiles/${profile}/writing-v3`;
  const runningId = attempt && active(attempt.state) && !readOnly ? attempt.id : null;

  useEffect(() => {
    const controller = new AbortController();
    const request = attemptId
      ? api<Attempt>(attemptPath(attemptId), { signal: controller.signal }).then(setAttempt)
      : api<Availability>(path, { signal: controller.signal }).then(setAvailability);
    void request.catch(() => {
      if (!controller.signal.aborted) setError(true);
    });
    return () => controller.abort();
  }, [path, attemptId]);

  useEffect(() => {
    if (!onUpdate || attempt?.state !== "complete" || announced.current === attempt.id) return;
    announced.current = attempt.id;
    void onUpdate().catch(() => setError(true));
  }, [attempt?.state, attempt?.id, onUpdate]);

  useEffect(() => {
    if (!runningId) return;
    const id = runningId;
    const controller = new AbortController();
    let timer: ReturnType<typeof setTimeout>;
    async function poll() {
      try {
        const response = await api<Attempt>(attemptPath(id), {
          signal: AbortSignal.any([controller.signal, AbortSignal.timeout(15000)]),
        });
        if (controller.signal.aborted) return;
        setAttempt(response);
        setError(false);
        if (!active(response.state)) return;
      } catch {
        if (controller.signal.aborted) return;
        setError(true);
      }
      timer = setTimeout(() => void poll(), 1200);
    }
    void poll();
    return () => { controller.abort(); clearTimeout(timer); };
  }, [runningId]);

  function update(value: Attempt) {
    setAttempt(value);
    setAvailability(previous => previous && ({
      ...previous,
      history: previous.history.map(item => item.id === value.id ? { ...item, state: value.state } : item),
    }));
  }

  async function run(operation: () => Promise<Attempt>, reloadHistory = false) {
    setBusy(true);
    setError(false);
    try {
      update(await operation());
      if (reloadHistory) setAvailability(await api<Availability>(path));
    } catch { setError(true); }
    finally { setBusy(false); }
  }

  async function archiveAndRestart() {
    if (!attempt) return;
    setBusy(true);
    setError(false);
    try {
      await api<Attempt>(attemptPath(attempt.id) + "/archive", post({}));
      requestId.current = crypto.randomUUID();
      const value = await api<Attempt>(path, post({ request_id: requestId.current }));
      requestId.current = null;
      setAttempt(value);
      setAvailability(await api<Availability>(path));
    } catch { setError(true); }
    finally { setBusy(false); }
  }

  if (!attemptId && !availability?.enabled && !availability?.history.length) return null;
  return <section className={attemptId ? "skill-step writing-v3" : "workspace-card writing-v3"}
    aria-label={t("Writing Diagnostic V3", "ارزیابی نوشتن نسخهٔ ۳")}>
    <h2>{t("Writing Diagnostic V3", "ارزیابی نوشتن نسخهٔ ۳")}</h2>
    {availability && <div className="profile-actions">
      {availability.enabled && !runningId && (!attempt || ["complete", "archived"].includes(attempt.state)) &&
        <button type="button" disabled={busy} onClick={() => {
          requestId.current ??= crypto.randomUUID();
          void run(async () => {
            const value = await api<Attempt>(path, post({ request_id: requestId.current }));
            requestId.current = null;
            return value;
          }, true);
        }}>{t("Start Writing V3", "شروع ارزیابی نوشتن نسخهٔ ۳")}</button>}
      {availability.history.length > 0 && <label>
        {t("Writing V3 history", "تاریخچهٔ نوشتن نسخهٔ ۳")}
        <select value={attempt?.id ?? ""} disabled={busy || Boolean(runningId)}
          onChange={event => {
            const id = event.currentTarget.value;
            if (id) void run(() => api<Attempt>(attemptPath(id)));
          }}>
          <option value="">{t("Select an attempt", "یک ارزیابی را انتخاب کنید")}</option>
          {availability.history.map(item => <option value={item.id} key={item.id}>
            {new Date(item.created_at).toLocaleString(locale)}
          </option>)}
        </select>
      </label>}
    </div>}
    {attemptId && !attempt && !error && <Skeleton label={t("Loading writing…", "در حال بارگیری نوشتن…")} />}
    {error && <Notice tone="error">{t("The attempt could not be updated. Try again.", "ارزیابی به‌روز نشد. دوباره امتحان کنید.")}</Notice>}
    {attempt && <>
      {active(attempt.state) && <Skeleton label={attempt.state === "generating"
        ? t("Preparing your three tasks…", "در حال آماده‌سازی سه تکلیف…")
        : attempt.state === "reporting" ? t("Preparing feedback…", "در حال آماده‌سازی بازخورد…")
          : t(`Tasks completed: ${attempt.progress.filter(job => job.state === "done").length} of 3`,
            `تکلیف‌های ارزیابی‌شده: ${attempt.progress.filter(job => job.state === "done").length} از ۳`)} />}
      {attempt.state === "draft" && !readOnly && <Editor attempt={attempt} updated={update} t={t}
        key={`${attempt.id}:${attempt.revision}`} />}
      {attempt.classification && <Report attempt={attempt} t={t} />}
      {(attempt.state === "failed" || attempt.feedback_failed) && <Notice tone="error">
        {attempt.feedback_failed ? t("Feedback is temporarily unavailable.", "بازخورد فعلاً در دسترس نیست.")
          : failureLabel(attempt, t)}
        {attempt.retry_available && !readOnly && <button className="secondary" type="button" disabled={busy}
          onClick={() => void run(() => api<Attempt>(attemptPath(attempt.id) + "/retry", post({})))}>
          {t("Retry", "تلاش دوباره")}
        </button>}
        {attemptId && attempt.state === "failed" && !attempt.retry_available && !readOnly && <p>
          {t("This section cannot be retried. Archive the diagnostic to start a new one.",
            "این بخش قابل تکرار نیست. برای شروع ارزیابی تازه، ارزیابی را بایگانی کنید.")}
        </p>}
      </Notice>}
      {!attemptId && attempt.state === "draft" && !readOnly && <button className="secondary" type="button" disabled={busy}
        onClick={() => void run(() => api<Attempt>(attemptPath(attempt.id) + "/archive", post({})), true)}>
        {t("Archive attempt", "بایگانی ارزیابی")}
      </button>}
      {!attemptId && attempt.state === "failed" && !readOnly && <button className="secondary" type="button" disabled={busy}
        onClick={() => void archiveAndRestart()}>
        {t("Archive and start a new diagnostic", "بایگانی و شروع ارزیابی تازه")}
      </button>}
    </>}
  </section>;
}
