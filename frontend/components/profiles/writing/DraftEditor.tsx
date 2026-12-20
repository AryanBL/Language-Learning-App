"use client";

import { Check, FileText } from "lucide-react";
import { useCallback, useEffect, useId, useRef, useState } from "react";
import ConfirmDialog from "@/components/ConfirmDialog";
import { Notice } from "@/components/Status";
import { api, ApiError } from "@/lib/api";
import type { Interface, Language } from "@/lib/profiles";
import StudySplit from "../study/StudySplit";
import { type Attempt, type Draft, type Local, pathFor, post, type Task } from "./model";

type SaveState = "saved" | "unsaved" | "saving" | "error" | "conflict";

function TaskInstructions({ task, language, local }: { task: Task; language: Language; local: Local }) {
  return <details className="writing-instructions" open>
    <summary>{local("Task instructions", "دستور تکلیف")}</summary>
    {/* rtl-ignore-next: The assigned task is always in English or French. */}
    <div dir="ltr" lang={language} className="writing-task-language">
      <h3>{task.title}</h3>
      <p>{task.scenario}</p>
      <dl>
        <div><dt>{language === "fr" ? "Destinataire" : "Audience"}</dt><dd>{task.audience}</dd></div>
        <div><dt>{language === "fr" ? "Objectif" : "Purpose"}</dt><dd>{task.purpose}</dd></div>
      </dl>
      <ul>{task.instructions.map((instruction, index) => <li key={index}>{instruction}</li>)}</ul>
      {task.materials.map(material => <div key={material.id} className="writing-material">
        <h4>{material.label}</h4><p>{material.content}</p>
      </div>)}
    </div>
  </details>;
}

export default function DraftEditor({ attempt, task, initial, locale, local, readOnly, onSubmitted }: {
  attempt: Attempt; task: Task; initial: Draft; locale: Interface; local: Local;
  readOnly: boolean; onSubmitted: (value: Attempt) => void;
}) {
  const field = useId();
  const [text, setText] = useState(initial.original);
  const [saveState, setSaveState] = useState<SaveState>(initial.saved_at ? "saved" : "unsaved");
  const [conflict, setConflict] = useState<Draft | null>(null);
  const [pending, setPending] = useState<"submit" | "skip" | null>(null);
  const [busy, setBusy] = useState(false);
  const [submitError, setSubmitError] = useState(false);
  const latest = useRef(initial.original);
  const saved = useRef(initial);
  const inFlight = useRef<Promise<Draft> | null>(null);
  const locked = useRef(false);
  const blocked = useRef(false);
  const completed = useRef(false);
  const requestId = useRef<string | null>(null);
  const path = `${pathFor(attempt.id)}/tasks/${task.id}`;

  const conflictDetected = useCallback(async () => {
    blocked.current = true;
    setSaveState("conflict");
    const remote = await api<Attempt>(pathFor(attempt.id)).catch(() => null);
    if (!remote) return;
    if (remote.state === "draft" && remote.draft && remote.current?.id === task.id) {
      setConflict(remote.draft);
    }
  }, [attempt.id, task.id]);

  const save = useCallback(async (): Promise<Draft> => {
    if (blocked.current) throw new Error("Draft conflict");
    if (inFlight.current) return inFlight.current;
    const original = latest.current;
    if (original === saved.current.original) return saved.current;
    setSaveState("saving");
    const sending = api<Draft>(path + "/draft", {
      method: "PUT", body: JSON.stringify({ original, revision: saved.current.revision }),
    }).then(result => {
      saved.current = result;
      setSaveState(latest.current === result.original ? "saved" : "unsaved");
      return result;
    }).catch(async cause => {
      if (cause instanceof ApiError && cause.status === 409) await conflictDetected();
      else setSaveState("error");
      throw cause;
    }).finally(() => { inFlight.current = null; });
    inFlight.current = sending;
    return sending;
  }, [path, conflictDetected]);

  useEffect(() => {
    if (readOnly || busy || saveState !== "unsaved") return;
    const timer = window.setTimeout(() => { void save().catch(() => {}); }, 800);
    return () => window.clearTimeout(timer);
  }, [text, saveState, readOnly, busy, save]);

  useEffect(() => {
    if (readOnly) return;
    function leave(event: BeforeUnloadEvent) {
      if (completed.current || latest.current === saved.current.original) return;
      event.preventDefault();
      event.returnValue = "";
    }
    window.addEventListener("beforeunload", leave);
    return () => {
      window.removeEventListener("beforeunload", leave);
      if (!completed.current && !locked.current && !blocked.current &&
          latest.current !== saved.current.original) {
        void (inFlight.current ?? Promise.resolve(saved.current))
          .catch(() => saved.current).then(() => save()).catch(() => {});
      }
    };
  }, [readOnly, save]);

  async function submit() {
    if (locked.current || !pending) return;
    locked.current = true;
    setBusy(true);
    setSubmitError(false);
    const original = pending === "skip" ? null : latest.current;
    try {
      if (inFlight.current) await inFlight.current;
      if (original !== null) await save();
      requestId.current ??= crypto.randomUUID();
      const value = await api<Attempt>(path + "/submit", post({
        revision: saved.current.revision, request_id: requestId.current,
        original, skipped: original === null,
      }));
      completed.current = true;
      onSubmitted(value);
    } catch (cause) {
      if (cause instanceof ApiError && cause.status === 409) await conflictDetected();
      setSubmitError(true);
    } finally {
      locked.current = false;
      setBusy(false);
      setPending(null);
    }
  }

  function chooseDraft(useServer: boolean) {
    if (!conflict) return;
    saved.current = conflict;
    if (useServer) {
      latest.current = conflict.original;
      setText(conflict.original);
    }
    blocked.current = false;
    setConflict(null);
    setSaveState(useServer ? "saved" : "unsaved");
  }

  async function checkSaved() {
    try {
      const current = await api<Attempt>(pathFor(attempt.id));
      if (current.state !== "draft" || current.current?.id !== task.id) {
        completed.current = true;
        onSubmitted(current);
      } else {
        setConflict(current.draft);
      }
    } catch {
      setSubmitError(true);
    }
  }

  const words = text.trim().match(/[\p{L}\p{N}]+(?:[’'\-][\p{L}\p{N}]+)*/gu)?.length ?? 0;
  const number = new Intl.NumberFormat(locale);
  const range = task.response_length_guidance;
  const status = {
    saved: local("Saved", "ذخیره شد"), unsaved: text === initial.original && !initial.saved_at
      ? local("Draft saves as you write", "پیش‌نویس هنگام نوشتن ذخیره می‌شود")
      : local("Unsaved changes", "تغییرات ذخیره نشده"),
    saving: local("Saving…", "در حال ذخیره…"), error: local("Save failed", "ذخیره ناموفق بود"),
    conflict: local("A newer draft exists", "پیش‌نویس تازه‌تری وجود دارد"),
  }[saveState];

  return <>
    <StudySplit
      storageKey="writing-split:v1"
      locale={locale}
      className="writing-split"
      primaryLabel={local("Task instructions", "دستور تکلیف")}
      secondaryLabel={local("Your response", "جوابت")}
      labels={{
        resize: local("Resize instructions and response", "تغییر اندازهٔ دستور تکلیف و جواب"),
        adjust: local("Adjust layout", "تنظیم چیدمان"),
        reset: local("Reset size", "بازنشانی اندازه"),
        width: local("Instructions width", "عرض دستور تکلیف"),
        height: local("Instructions height", "ارتفاع دستور تکلیف"),
      }}
      defaultRatio={0.42}
      defaultHeight={22}
      minPrimaryRem={18}
      minSecondaryRem={22}
      primary={<TaskInstructions task={task} language={attempt.language} local={local} />}
      secondary={<div className="writing-editor">
        <div className="writing-editor-heading">
          <label htmlFor={field}>{local("Your response", "جوابت")}</label>
          <span className="writing-count" data-testid="writing-word-count">
            <bdi>{number.format(words)}</bdi> {local(words === 1 ? "word" : "words", "واژه")}
          </span>
        </div>
        <p id={field + "-range"} className="writing-muted">
          {local("Suggested length", "طول پیشنهادی")}{" "}
          <bdi dir="ltr">{number.format(range.min_words)}–{number.format(range.max_words)}</bdi>{" "}
          {local("words", "واژه")}
        </p>
        <textarea id={field} dir="ltr" lang={attempt.language} value={text} rows={11}
          maxLength={12000} disabled={busy} readOnly={readOnly} spellCheck={false}
          autoCorrect="off" autoCapitalize="off" autoComplete="off"
          aria-describedby={field + "-range"}
          onChange={event => {
            latest.current = event.currentTarget.value;
            setText(latest.current);
            setSubmitError(false);
            if (!blocked.current) setSaveState(latest.current === saved.current.original && saved.current.saved_at
              ? "saved" : "unsaved");
          }} />
        {!readOnly && <div className="writing-save">
          {saveState === "saved" ? <Check size={16} aria-hidden="true" /> : <FileText size={16} aria-hidden="true" />}
          <span>{status}</span>
          <span className="sr-only" role="status">{saveState === "error" || saveState === "conflict" ? status : ""}</span>
          {saveState === "error" && <button className="secondary" onClick={() => void save().catch(() => {})}>
            {local("Retry save", "تلاش دوباره برای ذخیره")}
          </button>}
        </div>}
        {!readOnly && <div className="writing-actions">
          <button onClick={() => setPending("submit")} disabled={busy || saveState === "conflict" || !text.trim()}>
            {local("Submit response", "ارسال پاسخ")}
          </button>
          <button className="secondary" onClick={() => setPending("skip")} disabled={busy || saveState === "conflict"}>
            {local("Skip this task", "رد کردن این تکلیف")}
          </button>
        </div>}
      </div>}
    />
    {saveState === "conflict" && <Notice tone="error">
      <p>{local("Your current text is still in the editor. Compare it with the newer saved draft before choosing.",
        "نوشته‌ات هنوز توی کادره. قبل از انتخاب، با پیش‌نویس جدیدتر مقایسه‌اش کن.")}</p>
      {conflict && <blockquote dir="ltr" lang={attempt.language}>{conflict.original}</blockquote>}
      <div className="profile-actions">
        {conflict ? <>
          <button className="secondary" onClick={() => chooseDraft(true)}>{local("Use saved draft", "استفاده از پیش‌نویس ذخیره‌شده")}</button>
          <button className="secondary" onClick={() => chooseDraft(false)}>{local("Save my current text", "ذخیرهٔ نوشتهٔ فعلی من")}</button>
        </> : <button className="secondary" onClick={() => void checkSaved()}>
          {local("Check saved version", "بررسی نسخهٔ ذخیره‌شده")}
        </button>}
      </div>
    </Notice>}
    {submitError && <Notice tone="error">{local("Submission could not be confirmed. Your text is still here. Try again.",
      "ارسال پاسخ تأیید نشد. نوشته‌ات هنوز اینجاست. دوباره امتحان کن.")}</Notice>}
    {pending && <ConfirmDialog title={pending === "submit" ? local("Submit this response?", "این پاسخ ارسال شود؟")
      : local("Skip this task?", "این تکلیف رد شود؟")} onCancel={() => { if (!busy) setPending(null); }}>
      <p>{pending === "submit" ? local("You can review your response later. After submission, you cannot edit it.",
        "بعداً می‌تونی جوابت رو ببینی، ولی بعد از ارسال نمی‌تونی تغییرش بدی.")
        : local("This task will be recorded as skipped. You may be asked for another sample.",
          "این تمرین به‌عنوان ردشده ثبت می‌شه. ممکنه یه نمونهٔ دیگه ازت بخوایم.")}</p>
      <div className="profile-actions">
        <button className="secondary" autoFocus disabled={busy} onClick={() => setPending(null)}>{local("Cancel", "لغو")}</button>
        <button disabled={busy} onClick={() => void submit()}>{pending === "submit"
          ? local("Confirm submission", "تأیید ارسال") : local("Confirm skip", "تأیید رد کردن")}</button>
      </div>
      {busy && <p role="status">{local("Sending…", "در حال ارسال…")}</p>}
    </ConfirmDialog>}
  </>;
}
