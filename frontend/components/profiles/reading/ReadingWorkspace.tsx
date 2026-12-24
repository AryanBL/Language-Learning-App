"use client";

import { useEffect, useRef, useState } from "react";
import { Bookmark, Check } from "lucide-react";
import ConfirmDialog from "@/components/ConfirmDialog";
import type { Interface } from "@/lib/profiles";
import type { ReadingView } from "../ReadingModule";
import { useReadingSession } from "./useReadingSession";

import type { ReadingPurpose, ReadingSessionModule } from "./model";

type Unit = ReadingSessionModule["scoring_units"][number];

export type TimedSession = {
  version?: number;
  max_stages?: number;
  purpose?: ReadingPurpose;
  stage: number;
  delivery_id: string;
  server_now: string;
  deadline_at: string;
  passage_count: number;
  question_count: number;
  duration_seconds: number;
  revision: number;
  responses: Record<string, string>;
  flagged_unit_ids: string[];
  module: ReadingSessionModule;
};

const local = (locale: Interface) => (en: string, fa: string) =>
  locale === "fa" ? fa : en;

export function ReadingReady({
  locale,
  reading,
  busy,
  start,
}: {
  locale: Interface;
  reading: ReadingView;
  busy: boolean;
  start: () => void;
}) {
  const t = local(locale);
  return (
    <section className="reading-ready">
      <h4>
        {t("Your reading assessment is ready", "آزمون خواندن شما آماده است")}
      </h4>
      <strong>
        {reading.passage_count} {t(reading.passage_count === 1 ? "passage" : "passages", "متن")} ·{" "}
        {reading.question_count} {t("questions", "پرسش")} ·{" "}
        {(reading.duration_seconds ?? 0) / 60} {t("minutes", "دقیقه")}
      </strong>
      <p>
        {t(
          "Read each passage. Use Previous, Next or the question numbers to move freely. You can skip, flag and change answers before submitting.",
          "هر متن را بخوانید. با قبلی، بعدی یا شمارهٔ پرسش‌ها جابه‌جا شوید. تا پیش از ثبت می‌توانید پرسش‌ها را رد یا نشانه‌گذاری کنید و پاسخ‌ها را تغییر دهید.",
        )}
      </p>
      <p>
        {t(
          "Once you start, the timer cannot be paused, even if you leave. Answers save automatically. When time runs out, only saved answers are submitted. Unanswered questions receive no credit.",
          "پس از شروع، حتی با خروج از صفحه زمان متوقف نمی‌شود. پاسخ‌ها خودکار ذخیره می‌شوند. در پایان زمان فقط پاسخ‌های ذخیره‌شده ثبت می‌شوند. پرسش‌های بی‌پاسخ امتیازی ندارند.",
        )}
      </p>
      <p>
        {t(
          "You cannot change answers after submission or expiration.",
          "پس از ثبت یا پایان زمان، پاسخ‌ها قابل تغییر نیستند.",
        )}
      </p>
      <button type="button" disabled={busy} onClick={start}>
        {t("Start assessment", "شروع آزمون")}
      </button>
    </section>
  );
}

export function QuestionNavigation({
  index,
  total,
  go,
  locale,
}: {
  index: number;
  total: number;
  go: (n: number) => void;
  locale: Interface;
}) {
  const t = local(locale);
  return (
    <>
      <button
        type="button"
        className="secondary"
        disabled={!index}
        onClick={() => go(index - 1)}
      >
        {t("Previous", "قبلی")}
      </button>
      <button
        type="button"
        className="secondary"
        disabled={index === total - 1}
        onClick={() => go(index + 1)}
      >
        {t("Next", "بعدی")}
      </button>
    </>
  );
}

export function ReadingWorkspace<T extends { reading: ReadingView | null }>({
  session,
  path,
  onChange,
  locale,
}: {
  session: TimedSession;
  path: string;
  onChange: (updated: T) => Promise<void>;
  locale: Interface;
}) {
  const {
    answers,
    flags,
    status,
    seconds,
    closing,
    update,
    flush,
    refresh,
    submit,
  } = useReadingSession(path, session, onChange);
  const { passages, scoring_units: units, groups, language } = session.module;
  const positionKey = `reading-position:${session.delivery_id}`;
  const [index, setIndex] = useState(() => {
    try {
      const saved = Number(sessionStorage.getItem(positionKey));
      return units[saved] ? saved : 0;
    } catch {
      return 0;
    }
  });
  useEffect(() => {
    try {
      sessionStorage.setItem(positionKey, String(index));
    } catch {
      // Storage is optional; the server retains answers and flags.
    }
  }, [index, positionKey]);
  const [review, setReview] = useState(false);
  const panel = useRef<HTMLDivElement>(null);
  const active = units[index];
  const passage = passages.find((p) => p.id === active.passage_id)!;
  const group = groups.find((g) => g.id === active.task_id);
  const members = group
    ? units.filter((u) => u.task_id === group.id)
    : [active];
  const t = local(locale);
  const unanswered = units.filter((u) => !answers[u.id]?.trim()).length;
  const locked =
    seconds === 0 || status === "locked" || closing || status === "conflict";
  const messages = {
    saved: t("Saved", "ذخیره شد"),
    saving: t("Saving…", "در حال ذخیره…"),
    offline: t(
      "Connection lost. Changes may not be saved.",
      "اتصال قطع شد. ممکن است تغییرات ذخیره نشده باشند.",
    ),
    invalid: t(
      "The server rejected a draft answer. Correct or clear it before submitting.",
      "سرور یکی از پاسخ‌ها را نپذیرفت. پیش از ثبت، آن را اصلاح یا پاک کنید.",
    ),
    conflict: t(
      "Another tab changed these answers. Reload to discard local changes.",
      "پاسخ‌ها در برگهٔ دیگری تغییر کرده‌اند. برای کنار گذاشتن تغییرات محلی بارگیری مجدد کنید.",
    ),
    locked: t(
      "Checking the saved answers…",
      "در حال بررسی پاسخ‌های ذخیره‌شده…",
    ),
  };
  function go(n: number) {
    void flush();
    setReview(false);
    setIndex(n);
    requestAnimationFrame(() =>
      panel.current
        ?.querySelector<HTMLElement>(`[data-number="${n + 1}"]`)
        ?.focus(),
    );
  }
  function pickPassage(passageId: string) {
    const n = units.findIndex((u) => u.passage_id === passageId);
    if (n < 0) return;
    void flush();
    setReview(false);
    setIndex(n);
    requestAnimationFrame(() => {
      const article = document.getElementById(
        `reading-passage-${passages.findIndex((p) => p.id === passageId)}`,
      );
      article?.scrollIntoView({ block: "start" });
      article?.focus({ preventScroll: true });
    });
  }
  function navigator() {
    return (
      <nav
        className="reading-numbers"
        aria-label={t("Question navigator", "فهرست پرسش‌ها")}
      >
        {units.map((u, n) => {
          const done = !!answers[u.id]?.trim();
          const flagged = flags.includes(u.id);
          return (
            <button
              type="button"
              key={u.id}
              aria-current={n === index ? "step" : undefined}
              className="secondary"
              data-done={done}
              onClick={() => go(n)}
              aria-label={`${t("Question", "پرسش")} ${n + 1}, ${done ? t("Answered", "پاسخ داده شده") : t("Unanswered", "بدون پاسخ")}${flagged ? t(", flagged", "، نشانه‌دار") : ""}`}
            >
              {n + 1}
              {flagged ? (
                <Bookmark size={13} aria-hidden />
              ) : done ? (
                <Check size={14} aria-hidden />
              ) : null}
            </button>
          );
        })}
      </nav>
    );
  }
  function control(u: Unit) {
    const number = units.indexOf(u) + 1;
    const value = answers[u.id] ?? "";
    const { response: r } = u;
    const words = value
      .split(/\s+/)
      .filter((w) => /[\p{L}\p{N}]/u.test(w)).length;
    const over = r.max_words && words > r.max_words;
    return (
      <fieldset
        key={u.id}
        data-number={number}
        tabIndex={-1}
        disabled={locked}
        data-active={u.id === active.id}
        onFocus={() => setIndex(number - 1)}
      >
        <legend>
          {number}.{" "}{u.difficulty && <small>{u.difficulty} · </small>}
          {u.family === "TABLE_COMPLETION" ? u.prompt.split("|").at(-1) : u.prompt}
        </legend>
        {r.expression && <q>{r.expression.text}</q>}
        {r.max_words ? (
          <label>
            From the passage · up to {r.max_words} words
            <input
              type="text"
              maxLength={300}
              autoComplete="off"
              spellCheck={false}
              value={value}
              onChange={(e) => update(u.id, e.target.value, false)}
            />
          </label>
        ) : r.options ? (
          <div className="answer-field">
            {r.options.map((o) => (
              <label key={o.id} className="diagnostic-choice">
                <input
                  type="radio"
                  name={u.id}
                  checked={value === o.id}
                  value={o.id}
                  onChange={() => update(u.id, o.id, true)}
                />
                {o.text}
              </label>
            ))}
            {value && (
              <button
                type="button"
                className="secondary"
                onClick={() => update(u.id, "", true)}
              >
                Clear answer
              </button>
            )}
          </div>
        ) : (
          <label>
            {r.paragraph_id
              ? "Paragraph " +
                String.fromCharCode(
                  65 +
                    passage.paragraphs.findIndex(
                      (p) => p.id === r.paragraph_id,
                    ),
                )
              : "Answer"}
            <select
              value={value}
              onChange={(e) => update(u.id, e.target.value, true)}
            >
              <option value="">Select</option>
              {group?.options.map((o) => (
                <option
                  key={o.id}
                  value={o.id}
                  disabled={
                    !group.reuse_headings &&
                    members.some((m) => m.id !== u.id && answers[m.id] === o.id)
                  }
                >
                  {o.text}
                </option>
              ))}
            </select>
          </label>
        )}
        {over && (
          <span role="alert">
            Over the word limit: no credit.
          </span>
        )}
      </fieldset>
    );
  }
  return (
    <section className="timed-reading diagnostic-task" data-skill="reading">
      <header className="reading-clock">
        <strong>
          {t(
            `Question ${index + 1} of ${units.length}`,
            `پرسش ${index + 1} از ${units.length}`,
          )}
        </strong>
        <span role="status">{messages[status]}</span>
        {(status === "offline" || status === "conflict") && (
          <button
            type="button"
            className="secondary"
            onClick={() => void refresh(status === "conflict")}
          >
            {status === "conflict"
              ? t("Reload saved answers", "بارگیری پاسخ‌ها")
              : t("Retry", "تلاش مجدد")}
          </button>
        )}
        <strong role="timer" dir="ltr" data-low={seconds <= 60}>
          {String(Math.floor(seconds / 60)).padStart(2, "0")}:
          {String(seconds % 60).padStart(2, "0")}
        </strong>
        <span className="screen-reader" aria-live="polite">
          {seconds <= 60
            ? t("One minute or less remaining", "یک دقیقه یا کمتر باقی مانده")
            : seconds <= 300
              ? t(
                  "Five minutes or less remaining",
                  "پنج دقیقه یا کمتر باقی مانده",
                )
              : ""}
        </span>
      </header>
      <div className="reading-tools">
        {passages.map((p, n) => (
          <button
            type="button"
            className="secondary"
            key={p.id}
            aria-current={passage.id === p.id ? "step" : undefined}
            onClick={() => pickPassage(p.id)}
          >
            {t("Passage", "متن")} {n + 1}
          </button>
        ))}
      </div>
      <div className="reading-study" dir="ltr" lang={language}>
        {passages.map((p, n) => (
          <article
            className="task-passage"
            hidden={p.id !== passage.id}
            tabIndex={0}
            key={p.id}
            id={`reading-passage-${n}`}
            aria-label={p.title ?? undefined}
          >
            <h3>{p.title}{p.target_band && <small> · <bdi>{p.target_band}</bdi></small>}</h3>
            {p.paragraphs.map((para, i) => (
              <p key={para.id}>
                <strong>{String.fromCharCode(65 + i)} </strong>
                {para.text}
              </p>
            ))}
          </article>
        ))}
        <div className="reading-questions" ref={panel}>
          {group && (
            <>
              <p>
                <strong>{group.instructions}</strong>
              </p>
              {!!group.options.length && (
                <p>
                  {group.reuse_headings
                    ? "Options may be reused."
                    : "Use each option only once."}
                </p>
              )}
            </>
          )}
          {active.family === "TABLE_COMPLETION" ? (
            <table>
              <thead>
                <tr>
                  {group?.headers?.map((h, i) => (
                    <th key={i} scope="col">
                      {h}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {members.map((u) => {
                  const cells = u.prompt.split("|");
                  return (
                    <tr key={u.id}>
                      <th scope="row">{cells[0]}</th>
                      {cells.slice(1, -1).map((text, i) => <td key={i}>{text}</td>)}
                      <td>{control(u)}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          ) : active.family === "SUMMARY_COMPLETION" ? (
            <p className="reading-summary">
              {members.map((u) => {
                const number = units.indexOf(u) + 1;
                const [before, after] = u.prompt.split(/_{2,}|\[blank\]/i);
                const limit = u.response.max_words!;
                const value = answers[u.id] ?? "";
                const over = value.split(/\s+/).filter(w => /[\p{L}\p{N}]/u.test(w)).length > limit;
                return (
                  <label key={u.id}>
                    {before}
                    <span>({number})</span>{u.difficulty && <small> {u.difficulty}</small>}{" "}
                    <input type="text" data-number={number} maxLength={300}
                      disabled={locked} value={value} spellCheck={false} autoComplete="off"
                      onFocus={() => setIndex(number - 1)}
                      onChange={e => update(u.id, e.target.value, false)}
                      aria-invalid={over} />
                    {after}{" "}
                    <small>{limit} words maximum</small>{" "}
                    {over && <span role="alert">Over the word limit.</span>}
                  </label>
                );
              })}
            </p>
          ) : active.family === "NOTE_COMPLETION" ? (
            <ul>{members.map(u => <li key={u.id}>{control(u)}</li>)}</ul>
          ) : active.family === "FLOWCHART_COMPLETION" ? (
            <ol>
              {members.map((u, i) => (
                <li key={u.id}>
                  {i > 0 && <span aria-hidden>↓</span>}
                  {control(u)}
                </li>
              ))}
            </ol>
          ) : members.map(control)}
        </div>
      </div>
      <footer>
        {navigator()}
        <div className="reading-tools">
          <QuestionNavigation
            index={index}
            total={units.length}
            go={go}
            locale={locale}
          />
          <button
            type="button"
            className="secondary"
            aria-pressed={flags.includes(active.id)}
            disabled={locked}
            onClick={() => update(active.id, "", true, true)}
          >
            <Bookmark size={16} aria-hidden />
            {flags.includes(active.id)
              ? t("Unflag", "حذف نشان")
              : t("Flag", "نشانه‌گذاری")}
          </button>
          <button
            type="button"
            disabled={locked}
            onClick={() => {
              void flush();
              setReview(true);
            }}
          >
            {t("Review and submit", "بازبینی و ثبت")}
          </button>
        </div>
      </footer>
      {review && !locked && (
        <ConfirmDialog
          title={session.version === 4 || session.version === 5
            ? session.purpose === "base" || passages.length === 2
              ? t("Submit both passages?", "پاسخ‌های هر دو متن ثبت شوند؟")
              : session.purpose === "probe"
                ? t("Submit this short reading check?", "این بررسی کوتاه خواندن ثبت شود؟")
                : session.purpose === "challenge"
                  ? t("Submit this C2 challenge?", "این چالش C2 ثبت شود؟")
                  : t("Submit this reading assessment?", "این ارزیابی خواندن ثبت شود؟")
            : t("Submit this stage?", "این مرحله ثبت شود؟")}
          onCancel={() => setReview(false)}
        >
          <p>
            {t(
              `${unanswered} unanswered · ${flags.length} flagged`,
              `${unanswered} بدون پاسخ · ${flags.length} نشانه‌دار`,
            )}
          </p>
          {navigator()}
          <p>
            {t(
              "Unanswered questions will be skipped. You cannot edit answers after submission.",
              "پرسش‌های بی‌پاسخ رد می‌شوند. پس از ثبت نمی‌توانید پاسخ‌ها را تغییر دهید.",
            )}
          </p>
          <div className="profile-actions">
            <button
              type="button"
              className="secondary"
              onClick={() => setReview(false)}
            >
              {t("Keep working", "ادامه")}
            </button>
            <button
              type="button"
              onClick={() => {
                setReview(false);
                void submit();
              }}
            >
              {session.version === 4 || session.version === 5
                ? session.purpose === "base" || passages.length === 2
                  ? t("Submit both passages", "ثبت هر دو متن")
                  : session.purpose === "probe"
                    ? t("Submit short reading check", "ثبت بررسی کوتاه")
                    : session.purpose === "challenge"
                      ? t("Submit C2 challenge", "ثبت چالش C2")
                      : t("Submit reading assessment", "ثبت ارزیابی خواندن")
                : t("Submit stage", "ثبت مرحله")}
            </button>
          </div>
        </ConfirmDialog>
      )}
    </section>
  );
}
