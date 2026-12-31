"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import ConfirmDialog from "@/components/ConfirmDialog";
import { Notice, Skeleton } from "@/components/Status";
import { api, ApiError } from "@/lib/api";
import type { Interface } from "@/lib/profiles";
import ReadingFeedback from "./ReadingFeedback";
import ReadingResultV4 from "./ReadingResultV4";
import { ReadingWorkspace } from "./ReadingWorkspace";
import {
  copy,
  formatDuration,
  type ReadingViewV4,
} from "./model";

type Failure = "network" | "stale";

type ResponseReading = {
  waiting_for_content?: boolean;
  state?: string;
  stage?: number;
  delivery_id?: string | null;
};

function ActiveHeader({ reading, locale }: { reading: ReadingViewV4; locale: Interface }) {
  const t = copy(locale);
  return <>
    <h3>
      {t("Reading assessment", "ارزیابی خواندن")}
      {!!reading.passage_count && !!reading.question_count && <small>
        {" · "}{reading.passage_count} {t(
          reading.passage_count === 1 ? "passage" : "passages",
          "متن",
        )}{" · "}{reading.question_count} {t("questions", "پرسش")}
      </small>}
    </h3>
  </>;
}

function PhaseIntro({ reading, locale, busy, start }: {
  reading: ReadingViewV4; locale: Interface; busy: boolean; start: () => void;
}) {
  const t = copy(locale);
  const duration = formatDuration(reading.duration_seconds, locale);
  return <section className="reading-ready">
    <h4>{t("Reading assessment", "ارزیابی خواندن")}</h4>
    <strong>
      {reading.passage_count} {t(reading.passage_count === 1 ? "passage" : "passages", "متن")} ·{" "}
      {reading.question_count} {t("questions", "پرسش")} · {duration} {t("minutes", "دقیقه")}
    </strong>
    <p>{t(
      "You can move freely between questions, skip, flag and change answers before submitting.",
      "می‌توانید میان پرسش‌ها جابه‌جا شوید و پیش از ثبت، پرسش‌ها را رد یا نشانه‌گذاری کنید و پاسخ‌ها را تغییر دهید.",
    )}</p>
    <p>{t(
      "Once you start, the timer cannot be paused. Answers save automatically. When time runs out, only saved answers are submitted.",
      "پس از شروع، زمان متوقف نمی‌شود. پاسخ‌ها خودکار ذخیره می‌شوند و در پایان زمان فقط پاسخ‌های ذخیره‌شده ثبت می‌شوند.",
    )}</p>
    <p>{t(
      "You cannot change answers after submission or expiration.",
      "پس از ثبت یا پایان زمان، پاسخ‌ها قابل تغییر نیستند.",
    )}</p>
    <button type="button" disabled={busy} onClick={start}>
      {t("Start reading assessment", "شروع ارزیابی خواندن")}
    </button>
  </section>;
}

export default function PhasedReading<T extends { reading: ResponseReading | null }>({
  reading,
  attempt,
  locale,
  standalone,
  readOnly,
  onChange,
}: {
  reading: ReadingViewV4; attempt: string; locale: Interface; standalone: boolean;
  readOnly?: boolean; onChange: (value: T) => Promise<void>;
}) {
  const t = copy(locale);
  const path = `/api/attempts/${attempt}`;
  const assignment = "/reading/v4/phases";
  const acting = useRef(false);
  const refreshing = useRef(false);
  const [busy, setBusy] = useState(false);
  const [waiting, setWaiting] = useState(false);
  const [error, setError] = useState<Failure | null>(null);
  const [archiving, setArchiving] = useState(false);

  const refresh = useCallback(async (silent: boolean) => {
    if (refreshing.current) return false;
    refreshing.current = true;
    try {
      const saved = await api<T>(path, { signal: AbortSignal.timeout(8000) });
      await onChange(saved);
      if (!silent) setError(null);
      return true;
    } catch {
      if (!silent) setError("network");
      return false;
    } finally {
      refreshing.current = false;
    }
  }, [onChange, path]);

  const send = useCallback(async (route: string, body: object) => {
    if (acting.current) return false;
    acting.current = true;
    setBusy(true);
    setError(null);
    try {
      const updated = await api<T>(path + route, {
        method: "POST",
        body: JSON.stringify(body),
        signal: AbortSignal.timeout(10000),
      });
      setWaiting(Boolean(updated.reading?.waiting_for_content));
      await onChange(updated);
      return true;
    } catch (cause) {
      setWaiting(false);
      if (cause instanceof ApiError && cause.status === 409) {
        setError("stale");
        return false;
      }
      // A timed-out mutation may still have succeeded. Reconcile before offering a retry.
      try {
        const saved = await api<T>(path, { signal: AbortSignal.timeout(8000) });
        const changed = saved.reading?.state !== reading.state ||
          saved.reading?.stage !== reading.stage ||
          saved.reading?.delivery_id !== reading.delivery_id;
        if (changed) {
          await onChange(saved);
          return false;
        }
      } catch {
        // Preserve the original failure when the snapshot cannot be loaded either.
      }
      setError("network");
      return false;
    } finally {
      acting.current = false;
      setBusy(false);
    }
  }, [onChange, path, reading.delivery_id, reading.stage, reading.state]);

  const assignPhase = useCallback(async () => {
    if (acting.current) return;
    setWaiting(true);
    setError(null);
    await send(assignment, { stage: reading.stage });
  }, [assignment, reading.stage, send]);


  // Assignment can reserve a slot while the worker creates content. Retry with the
  // POST the backend exposes for assignment; GET alone cannot create the phase.
  useEffect(() => {
    if (readOnly || !waiting || reading.state !== "ready_to_assign") return;
    const timer = window.setInterval(() => void assignPhase(), 3000);
    return () => window.clearInterval(timer);
  }, [assignPhase, readOnly, reading.state, waiting]);

  // The server completes scoring after submission.
  useEffect(() => {
    if (readOnly || reading.state !== "evaluating") return;
    const timer = window.setInterval(() => void refresh(true), 2500);
    return () => window.clearInterval(timer);
  }, [readOnly, reading.state, refresh]);

  const failureNotice = error === "stale" ? <Notice tone="error">
    {t(
      "This reading assessment changed in another tab or is no longer available. Reload the saved state.",
      "این ارزیابی در برگهٔ دیگری تغییر کرده یا دیگر در دسترس نیست. وضعیت ذخیره‌شده را دوباره بارگیری کنید.",
    )}{" "}
    <button type="button" className="secondary" disabled={busy}
      onClick={() => void refresh(false)}>
      {t("Reload saved state", "بارگیری وضعیت ذخیره‌شده")}
    </button>
  </Notice> : error === "network" ? <Notice tone="error">
    {t(
      "The request could not be completed. Check your connection and try again.",
      "درخواست انجام نشد. اتصال خود را بررسی کنید و دوباره تلاش کنید.",
    )}{" "}
    <button type="button" className="secondary" disabled={busy}
      onClick={() => void refresh(false)}>
      {t("Reload saved state", "بارگیری وضعیت ذخیره‌شده")}
    </button>
  </Notice> : null;

  let content: React.ReactNode;

  if (reading.result) {
    content = <>
      <ReadingResultV4 result={reading.result} locale={locale} />
      <ReadingFeedback attempt={path} initial={reading} locale={locale} />
    </>;
  } else if (reading.state === "archived") {
    content = <p>{t("This reading assessment is archived.", "این ارزیابی خواندن بایگانی شده است.")}</p>;
  } else if (reading.state === "configuration_unavailable") {
    content = <Notice tone="error">{t(
      "The assessment configuration for this attempt is unavailable. Archive the assessment to start again.",
      "پیکربندی این ارزیابی در دسترس نیست. برای شروع دوباره، ارزیابی را بایگانی کنید.",
    )}</Notice>;
  } else if (reading.state === "complete") {
    content = <Notice tone="success">{t(
      "Reading assessment completed. Your evidence will be available when the full diagnostic is complete.",
      "ارزیابی خواندن کامل شد. شواهد شما پس از تکمیل کل ارزیابی در دسترس خواهد بود.",
    )}</Notice>;
  } else if (reading.state === "evaluating") {
    content = <>
      <h3>{t("Checking your reading answers…", "داریم پاسخ‌های خواندن شما را بررسی می‌کنیم…")}</h3>
      <p role="status">{t(
        "Your answers are locked. This usually takes only a moment.",
        "پاسخ‌های شما ثبت شده‌اند. این کار معمولاً فقط چند لحظه طول می‌کشد.",
      )}</p>
      {failureNotice}
    </>;
  } else if (reading.state === "ready_to_start" && !readOnly) {
    content = <>
      <PhaseIntro reading={reading} locale={locale} busy={busy}
        start={() => void send(
          `/reading/v4/phases/${reading.stage}/start`,
          { delivery_id: reading.delivery_id, confirmed: true },
        )} />
      {failureNotice}
    </>;
  } else if (reading.state === "in_progress" && reading.module && reading.delivery_id && !readOnly) {
    content = <div className="reading-module" aria-busy={busy}>
      <ActiveHeader reading={reading} locale={locale} />
      {reading.submission_reason === "timeout" && <Notice tone="success">{t(
        "Time expired. Your saved answers were submitted.",
        "زمان تمام شد. پاسخ‌های ذخیره‌شده ثبت شدند.",
      )}</Notice>}
      <ReadingWorkspace key={reading.delivery_id} locale={locale} path={path}
        session={{
          version: reading.version,
          purpose: reading.purpose,
          stage: reading.stage,
          delivery_id: reading.delivery_id,
          server_now: reading.server_now ?? "",
          deadline_at: reading.deadline_at ?? "",
          passage_count: reading.passage_count ?? 0,
          question_count: reading.question_count ?? 0,
          duration_seconds: reading.duration_seconds ?? 0,
          revision: reading.revision ?? 0,
          responses: reading.responses ?? {},
          flagged_unit_ids: reading.flagged_unit_ids ?? [],
          module: reading.module,
        }}
        onChange={onChange as (updated: { reading: import("../ReadingModule").ReadingView | null }) => Promise<void>} />
    </div>;
  } else if (reading.state === "ready_to_assign" && !readOnly) {
    const pending = waiting || busy;
    content = <>
      <ActiveHeader reading={reading} locale={locale} />
      {pending ? <Skeleton label={t(
        "Preparing your reading assessment. We are checking again automatically.",
        "داریم ارزیابی خواندن را آماده می‌کنیم و به‌طور خودکار دوباره بررسی می‌کنیم.",
      )} /> : <section className="reading-ready">
        <p>{reading.passage_count === 1 ? t(
          "Read one passage and answer 8–10 questions in one timed session. Harder questions are worth more points.",
          "در یک نوبت زمان‌دار یک متن بخوانید و به ۸ تا ۱۰ پرسش پاسخ دهید. پرسش‌های دشوارتر امتیاز بیشتری دارند.",
        ) : t(
          "Read two passages with 8–10 questions each in one timed session. Harder questions are worth more points.",
          "در یک نوبت زمان‌دار دو متن بخوانید و به ۸ تا ۱۰ پرسش برای هر متن پاسخ دهید. پرسش‌های دشوارتر امتیاز بیشتری دارند.",
        )}</p>
        <button type="button" disabled={busy} onClick={() => void assignPhase()}>
          {t("Prepare reading assessment", "آماده‌سازی ارزیابی خواندن")}
        </button>
      </section>}
      {!pending && error === "network" && <Notice tone="error">
        {t(
          "Preparing the reading assessment did not finish. Try again.",
          "آماده‌سازی ارزیابی خواندن کامل نشد. دوباره تلاش کنید.",
        )}
      </Notice>}
      {!pending && error === "stale" && failureNotice}
    </>;
  } else if (reading.state === "technically_missing") {
    content = <>
      <h3>{t("Reading assessment needs to be reloaded", "ارزیابی خواندن باید دوباره بارگیری شود")}</h3>
      {failureNotice ?? <Notice tone="error">{t(
        "The current reading phase could not be loaded from your saved state.",
        "بخش فعلی خواندن از وضعیت ذخیره‌شده بارگیری نشد.",
      )}</Notice>}
      <button type="button" className="secondary" disabled={busy}
        onClick={() => void refresh(false)}>
        {t("Reload saved state", "بارگیری وضعیت ذخیره‌شده")}
      </button>
    </>;
  } else {
    content = failureNotice ?? <Notice tone="info">{t(
      "Reload the saved state to continue.",
      "برای ادامه، وضعیت ذخیره‌شده را دوباره بارگیری کنید.",
    )}</Notice>;
  }

  const canArchive = standalone && !readOnly && !reading.result &&
    !["archived", "complete"].includes(reading.state);

  return <>
    {content}
    {canArchive && <div className="profile-actions">
      <button type="button" className="secondary" disabled={busy}
        onClick={() => setArchiving(true)}>
        {t("Archive reading attempt", "بایگانی ارزیابی خواندن")}
      </button>
    </div>}
    {archiving && <ConfirmDialog
      title={t("Archive this reading attempt?", "ارزیابی خواندن بایگانی شود؟")}
      onCancel={() => { if (!busy) setArchiving(false); }}
    >
      {error && <Notice tone="error">{t(
        "The archive request failed. Try again.",
        "بایگانی ناموفق بود. دوباره تلاش کنید.",
      )}</Notice>}
      <p>{t(
        "A future attempt will use different passages.",
        "در ارزیابی بعدی متن‌های دیگری ارائه می‌شود.",
      )}</p>
      <div className="profile-actions">
        <button type="button" className="secondary" disabled={busy}
          onClick={() => setArchiving(false)}>
          {t("Cancel", "انصراف")}
        </button>
        <button type="button" disabled={busy} onClick={async () => {
          if (await send("/reading/archive", {})) setArchiving(false);
        }}>
          {t("Archive attempt", "بایگانی ارزیابی")}
        </button>
      </div>
    </ConfirmDialog>}
  </>;
}
