"use client";

import { useCallback, useEffect, useId, useRef, useState } from "react";
import ConfirmDialog from "@/components/ConfirmDialog";
import { Notice, Skeleton } from "@/components/Status";
import { api, ApiError } from "@/lib/api";
import ReadingFeedback from "./reading/ReadingFeedback";
import type { Interface, Language, ReadingFeedbackView } from "@/lib/profiles";
import { ReadingReady, ReadingWorkspace, type TimedSession } from "./reading/ReadingWorkspace";
import PhasedReading from "./reading/PhasedReading";
import ReadingResultV4 from "./reading/ReadingResultV4";
import type { ReadingResult as ReadingResultV4Type, ReadingViewV4 } from "./reading/model";

type Option = { id: string; text: string };
type Unit = { id: string; passage_id: string; prompt: string } & (
  | { family: "MATCHING_HEADINGS"; response: { group_id: string; paragraph_id: string } }
  | { family: "SENTENCE_COMPLETION" | "SHORT_ANSWER"; response: { max_words: number } }
  | { family: "MULTIPLE_CHOICE" | "TRUE_FALSE_NOT_GIVEN" | "REFERENCE_IDENTIFICATION";
      response: { options: Option[]; expression?: { text: string } } }
);
type Module = {
  language: Language;
  passages: { id: string; title: string | null; paragraphs: { id: string; text: string }[] }[];
  scoring_units: Unit[];
  groups: { id: string; reuse_headings: boolean; options: Option[] }[];
};

type Evidence = {
  passage_totals?: number[];
  outcomes?: Record<string,number>;
  stage: number;
  band: string | null;
  passage_bands: string[];
  passage_scores: number[];
  total_correct: number;
  supported: boolean;
  competencies_sampled: string[];
  competencies_correct: string[];
  competency_groups_supported: string[][];
  competency_groups_not_supported: string[][];
};

type PhaseEvidence = {
  placement: string | null;
  difficulty: Record<string, Record<string, {correct: number; total: number}>>;
};
type LegacyResult = {
  base?: PhaseEvidence;
  probe?: PhaseEvidence;
  challenge?: PhaseEvidence;
  status: "supported" | "below_a1" | "inconclusive";
  level: string | null;
  modules: Evidence[];
  reasons: string[];
  limitation: string;
  fixture: boolean;
};

export type Result = LegacyResult | ReadingResultV4Type;

export type ReadingView = ReadingFeedbackView & Partial<Omit<TimedSession,"module"|"delivery_id">> & {
  version?: number;
  purpose?: "base" | "probe" | "challenge";
  base_placement?: string;
  offer_expires_at?: string;
  waiting_for_content?: boolean;
  submission_reason?: string;
  stage: number;
  state: "challenge_choice" | "ready_to_assign" | "ready_to_start" | "evaluating" | "in_progress" | "technically_missing" |
    "configuration_unavailable" | "complete" | "archived";
  completed_units: number;
  max_units: number;
  delivery_id: string | null;
  module: Module | null;
  result: Result | null;
};

const post = (body: object) => ({ method: "POST", body: JSON.stringify(body) });
const competency: Record<string, [string, string]> = {
  R01: ["Main idea", "ایدهٔ اصلی"], R02: ["Explicit detail", "جزئیات روشن"],
  R03: ["Vocabulary in context", "واژگان در بافت"], R04: ["Inference", "استنباط"],
  R05: ["Text organization", "ساختار متن"], R06: ["Reference and cohesion", "ارجاع و پیوستگی"],
  R07: ["Author’s stance", "دیدگاه نویسنده"], R08: ["Argument", "استدلال"],
  R09: ["Synthesis", "ترکیب اطلاعات"],
};

const reasons: Record<string, [string, string]> = {
  timeout_insufficient: ["Time ran out before enough evidence was collected.", "زمان پیش از جمع‌آوری شواهد کافی تمام شد."],
  same_band_conflict: ["Results at the same band conflict.", "نتایج در یک سطح ناسازگارند."],
  higher_supported_lower_weak: ["Results at lower and higher bands conflict.", "نتایج سطح‌های پایین‌تر و بالاتر ناسازگارند."],
  screening_conflict: ["Later stages did not resolve inconsistent screening results.", "مراحل بعدی ناسازگاری غربالگری را برطرف نکردند."],
  passages_inconsistent: ["Scores differed sharply between passages.", "امتیازهای متن‌ها اختلاف زیادی داشتند."],
  boundary_changed_after_replacement: ["Replacing unavailable material changed the boundary evidence.", "جایگزینی مطالب، شواهد مرزی را تغییر داد."],
  a1_not_yet_supported: ["The evidence fell below the tested A1 threshold.", "شواهد به آستانهٔ آزموده‌شدهٔ A1 نرسید."],
  confirmed_below_a1_threshold: ["Two A1 stages confirmed performance below the provisional A1 threshold.", "دو مرحلهٔ A1 عملکردی پایین‌تر از آستانهٔ اولیهٔ A1 را تأیید کردند."],
  insufficient_competency_evidence: ["Some required competencies still need evidence.", "شواهد برای برخی مهارت‌های الزامی هنوز کافی نیست."],
  no_supported_full_module: ["No full stage met the support criteria.", "هیچ مرحله‌ای معیارهای لازم را برآورده نکرد."],
};

function LegacyReadingReport({ result, locale }: { result: LegacyResult; locale: Interface }) {
  const fa = locale === "fa";
  const l = (english: string, persian: string) => fa ? persian : english;
  const names = (ids: string[]) => ids.map(id => competency[id]?.[fa ? 1 : 0] ?? id).join(", ");
  const groups = (values: string[][]) => values.map(group => names(group)).join(" · ") || "—";
  return <section className="placement-panel">
    <h3>{l("Provisional reading estimate", "برآورد اولیهٔ مهارت خواندن")} · <bdi>{result.level ??
      (result.status === "below_a1" ? l("A1 not yet supported", "شواهد سطح A1 کافی نبود") :
        l("Inconclusive", "نتیجه نامشخص"))}</bdi></h3>
    <p lang={fa ? "fa" : "en"}>{fa ?
      "این برآورد اولیه با توجه به CEFR تنها بر متن‌ها و مهارت‌های نمونه‌برداری‌شده استوار است. آستانه‌ها و متن‌ها به بررسی با یادگیرندگان نیاز دارند." :
      result.limitation}</p>
    {result.fixture && <p className="fixture">{l("Simulated provider · test data", "دادهٔ آزمایشی")}</p>}
    {!!result.reasons.length && <ul>{result.reasons.map(reason =>
      <li key={reason}>{reasons[reason]?.[fa ? 1 : 0] ?? reason}</li>)}</ul>}
    {result.challenge && <p>{l("Base placement", "سطح اولیه")} <bdi>{result.base?.placement}</bdi> · {l("Final placement", "سطح نهایی")} <bdi>{result.level}</bdi></p>}
    {[result.base, result.probe, result.challenge].map(phase => phase && Object.entries(phase.difficulty).map(([band, counts]) =>
      <div className="profile-details" key={band}>
        <strong><bdi>{band}</bdi> · {l("Correct by difficulty", "پاسخ درست بر اساس دشواری")}</strong>
        <dl>{Object.entries(counts).map(([label, count]) => <div key={label}>
          <dt>{label === "FOUNDATION" ? l("Foundation","پایه") : label === "CORE" ? l("Core","اصلی") : l("Stretch","پیشرفته")}</dt>
          <dd><bdi>{count.correct}/{count.total}</bdi></dd>
        </div>)}</dl>
      </div>))}
    {result.modules.map(module => <details className="evidence" key={module.stage+"-"+module.band}>
      <summary>{l("Stage", "مرحله")} {module.stage} · <bdi>{module.band ??
        l("Screening", "غربالگری")}</bdi> · <bdi>{module.total_correct}/{module.passage_totals?.reduce((a,b)=>a+b,0) ?? 8}</bdi></summary>
      {module.outcomes && <p>{l("Skipped","رد شده")}: {module.outcomes.learner_skipped ?? 0} · {l("Unanswered at timeout","بی‌پاسخ در پایان زمان")}: {module.outcomes.timeout_unanswered ?? 0} · {l("Invalid answers","پاسخ‌های نامعتبر")}: {module.outcomes.invalid_answer ?? 0}</p>}
      <dl className="profile-details">
        <div><dt>{l("Passage scores", "امتیاز متن‌ها")}</dt><dd>{module.passage_scores.map((score, i) =>
          <bdi key={i}>{i > 0 && " · "}{module.passage_bands[i]} {score}/{module.passage_totals?.[i] ?? 4}</bdi>)}</dd></div>
        <div><dt>{l("Competencies sampled", "مهارت‌های ارزیابی‌شده")}</dt><dd>{names(module.competencies_sampled)}</dd></div>
        <div><dt>{l("Competencies with correct responses", "مهارت‌های دارای پاسخ درست")}</dt><dd>{names(module.competencies_correct) || "—"}</dd></div>
        {module.band && <>
          <div><dt>{l("Supported competency groups", "گروه‌های دارای شواهد کافی")}</dt>
            <dd>{groups(module.competency_groups_supported)}</dd></div>
          <div><dt>{l("Competency groups with insufficient evidence", "گروه‌های دارای شواهد ناکافی")}</dt>
            <dd>{groups(module.competency_groups_not_supported)}</dd></div>
        </>}
      </dl>
    </details>)}
  </section>;
}

function isV4Result(result: Result): result is ReadingResultV4Type {
  return ("result_version" in result && (result.result_version === 2 || result.result_version === 3)) ||
    (!!result.base && "purpose" in result.base);
}

export function ReadingReport({ result, locale }: { result: Result; locale: Interface }) {
  if (isV4Result(result)) return <ReadingResultV4 result={result} locale={locale} />;
  return <LegacyReadingReport result={result} locale={locale} />;
}

type Drafts = Record<string, string>;

function restoreDrafts(key: string): Drafts {
  try {
    const saved: unknown = JSON.parse(sessionStorage.getItem(key) ?? "{}");
    if (saved && typeof saved === "object" && !Array.isArray(saved)) {
      return Object.fromEntries(Object.entries(saved).filter(([, value]) => typeof value === "string"));
    }
  } catch { /* Draft storage can be disabled. */ }
  return {};
}

function PassageStage({ module, delivery, locale, busy, onSubmit }: {
  module: Module; delivery: string; locale: Interface; busy: boolean;
  onSubmit: (drafts: Drafts) => Promise<boolean>;
}) {
  const fa = locale === "fa";
  const l = (en: string, persian: string) => fa ? persian : en;
  const heading = useId();
  const storage = "reading-draft:" + delivery;
  const [drafts, setDrafts] = useState<Drafts>(() => restoreDrafts(storage));
  const [page, setPage] = useState(0);
  const [confirm, setConfirm] = useState(false);
  const title = useRef<HTMLHeadingElement>(null);
  const passage = module.passages[page];
  const units = module.scoring_units.filter(unit => unit.passage_id === passage.id);
  const openCount = module.scoring_units.filter(unit => !drafts[unit.id]?.trim()).length;
  const overLimit = module.scoring_units.some(unit => "max_words" in unit.response &&
    (drafts[unit.id]?.trim().split(/\s+/).filter(token => /[\p{L}\p{N}]/u.test(token)).length ?? 0)
      > unit.response.max_words);
  const numbered = units.some(unit => unit.family === "MATCHING_HEADINGS");

  function update(id: string, response: string) {
    const next = { ...drafts, [id]: response };
    setDrafts(next);
    try { sessionStorage.setItem(storage, JSON.stringify(next)); } catch { /* Optional storage. */ }
  }

  return <div className="diagnostic-task reading-module" data-skill="reading">
    <p>{l("Read both passages before submitting this stage.", "قبل از ثبت جواب‌ها، هر دو متن رو بخون.")}</p>
    <div className="profile-actions" role="group" aria-label={l("Passages", "متن‌ها")}>
      {module.passages.map((row, i) => <button key={row.id} type="button" className="secondary"
        aria-current={i === page ? "step" : undefined} disabled={busy}
        onClick={() => {
          setPage(i);
          requestAnimationFrame(() => {
            title.current?.scrollIntoView({ block: "start" });
            title.current?.focus({ preventScroll: true });
          });
        }}>
        {l("Passage", "متن")} {i + 1} · <bdi>{module.scoring_units.filter(u =>
          u.passage_id === row.id && drafts[u.id]?.trim()).length}/4</bdi>
      </button>)}
    </div>
    <div className="reading-study">
      <article className="task-passage" dir="ltr" lang={module.language} aria-labelledby={heading}>
        <h3 ref={title} tabIndex={-1} id={heading}>{passage.title ?? "Passage " + (page + 1)}</h3>
        {passage.paragraphs.map((paragraph, i) => <p key={paragraph.id}>
          {numbered && <strong>{i + 1}. </strong>}{paragraph.text}
        </p>)}
      </article>
      <div className="reading-questions">
    {units.map(unit => {
      const answer = drafts[unit.id] ?? "";
      const status = answer.trim() ? l("Answered", "پاسخ داده شد") : l("Unanswered", "بدون پاسخ");
      const control = "reading-" + delivery + "-" + unit.id;
      const response = unit.response;
      const group = "group_id" in response ? module.groups.find(g => g.id === response.group_id) : undefined;
      const options = "options" in response ? response.options : group?.options;
      return <fieldset key={unit.id} disabled={busy} dir="ltr" lang={module.language}
        aria-describedby={control + "-status"}>
        <legend>{unit.prompt}</legend>
        {"expression" in response && response.expression && <p><q>{response.expression.text}</q></p>}
        <p className="screen-reader" id={control + "-status"} lang={locale} dir={fa ? "rtl" : "ltr"}>{status}</p>
        {"group_id" in response && <>
          <label htmlFor={control}>Paragraph {" "}
            {passage.paragraphs.findIndex(row => row.id === response.paragraph_id) + 1}</label>
          <select id={control} value={answer} onChange={event => update(unit.id, event.target.value)}>
            <option value="">Choose a heading</option>
            {options?.map(option => <option key={option.id} value={option.id}
              disabled={!group?.reuse_headings && option.id !== answer &&
                units.some(other => other.id !== unit.id && "group_id" in other.response &&
                  other.response.group_id === response.group_id && drafts[other.id] === option.id)}>
              {option.text}</option>)}
          </select>
          <p>{group?.reuse_headings ? "You can reuse headings." : "Use each heading only once."}</p>
        </>}
        {"max_words" in response && <>
          <label htmlFor={control}>Answer from the passage {" "}
            (up to {response.max_words} words)</label>
          <input id={control} type="text" maxLength={300} value={answer} autoComplete="off"
            spellCheck={false} onChange={event => update(unit.id, event.target.value)}/>
        </>}
        {"options" in response && <div className="answer-field">
          {response.options.map(option => <label className="diagnostic-choice" key={option.id}>
            <input type="radio" name={control} value={option.id} checked={answer === option.id}
              onChange={() => update(unit.id, option.id)}/>{option.text}</label>)}
          {answer && <button type="button" className="secondary"
            onClick={() => update(unit.id, "")}>Clear answer</button>}
        </div>}
      </fieldset>;
    })}
      </div>
    </div>
    <div className="profile-actions">
      {page < module.passages.length - 1 && <button type="button" disabled={busy} onClick={() => {
        setPage(page + 1);
        requestAnimationFrame(() => {
          title.current?.scrollIntoView({ block: "start" });
          title.current?.focus({ preventScroll: true });
        });
      }}>{l("Next passage", "متن بعدی")}</button>}
      <button className={page < module.passages.length - 1 ? "secondary" : undefined} type="button" disabled={busy || overLimit} onClick={() => setConfirm(true)}>
        {l("Review and submit stage", "بازبینی و ثبت مرحله")}
      </button>
    </div>
    {overLimit && <p role="status">{l("Shorten the response that exceeds its word limit.",
      "جوابی رو که از حد مجاز طولانی‌تره کوتاه کن.")}</p>}
    {confirm && <ConfirmDialog title={l("Submit this reading stage?", "این مرحله از خواندن ثبت شود؟")}
      onCancel={() => { if (!busy) setConfirm(false); }}>
      <p>{l("Submitting locks the answers for this stage.", "پس از ثبت، پاسخ‌های این مرحله قفل می‌شوند.")}</p>
      {!!openCount && <p>{l(`You will skip ${openCount} unanswered questions.`,
        `${openCount} پرسش بدون پاسخ ثبت می‌شود.`)}</p>}
      <div className="profile-actions">
        <button type="button" className="secondary" disabled={busy} onClick={() => setConfirm(false)}>
          {l("Keep working", "ادامهٔ پاسخ‌گویی")}</button>
        <button type="button" disabled={busy} onClick={async () => {
          setConfirm(false);
          if (await onSubmit(drafts)) {
            try { sessionStorage.removeItem(storage); } catch { /* Optional storage. */ }
          }
        }}>{openCount ? l("Skip unanswered and submit", "رد کردن پرسش‌های بی‌پاسخ و ثبت") :
          l("Submit stage", "ثبت مرحله")}</button>
      </div>
    </ConfirmDialog>}
  </div>;
}

export default function ReadingModule<T extends { reading: ReadingView | null }>(
  props: {
    reading: ReadingView; attempt: string; locale: Interface; standalone: boolean; readOnly?: boolean;
    onChange: (value: T) => Promise<void>;
  },
) {
  if (props.reading.version === 4 || props.reading.version === 5) {
    return <PhasedReading<T>
      {...props}
      reading={props.reading as unknown as ReadingViewV4}
    />;
  }
  return <LegacyReadingModule<T> {...props} />;
}

function LegacyReadingModule<T extends { reading: ReadingView | null }>({
  reading, attempt, locale, standalone, readOnly, onChange,
}: {
  reading: ReadingView; attempt: string; locale: Interface; standalone: boolean; readOnly?: boolean;
  onChange: (value: T) => Promise<void>;
}) {
  const l = (en: string, persian: string) => locale === "fa" ? persian : en;
  const acting = useRef(false);
  const startUncertain = useRef<string | null>(null);
  const focus = useRef<HTMLHeadingElement>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<"unavailable" | "technical" | "network" | null>(null);
  const [archiving, setArchiving] = useState(false);
  const path = "/api/attempts/" + attempt;
  const waiting = error === "unavailable";
  const phased = reading.version === 4;
  const assignment = phased ? "/reading/v4/phases" : "/reading/stage";

  const send = useCallback(async (url: string, body?: object, moveFocus = true) => {
    if (acting.current) return false;
    acting.current = true;
    setBusy(true);
    if (url !== assignment) setError(null);
    const starting = url.endsWith("/start");
    const startDelivery = reading.delivery_id;
    try {
      if (starting && startUncertain.current === startDelivery) {
        const saved = await api<T>(path, { signal: AbortSignal.timeout(8000) });
        if (saved.reading?.state !== "ready_to_start" || saved.reading.delivery_id !== startDelivery) {
          startUncertain.current = null;
          void onChange(saved);
          return true;
        }
      }
      if (starting) startUncertain.current = startDelivery;
      const updated = await api<T>(path + url, {
        ...(body === undefined ? {} : post(body)),
        signal: AbortSignal.timeout(10000),
      });
      if (starting) startUncertain.current = null;
      if (updated.reading?.waiting_for_content) {
        setError("unavailable");
        void onChange(updated);
        return false;
      }
      setError(null);
      void onChange(updated);
      if (moveFocus) focus.current?.focus();
      return true;
    } catch (cause) {
      if (starting) {
        const saved = await api<T>(path, { signal: AbortSignal.timeout(8000) }).catch(() => null);
        if (saved) {
          startUncertain.current = null;
          if (saved.reading?.state !== "ready_to_start" || saved.reading.delivery_id !== startDelivery) {
            setError(null);
            void onChange(saved);
            return true;
          }
        }
      }
      if (cause instanceof ApiError && cause.message === "Reading content unavailable") {
        setError("unavailable");
      } else if (cause instanceof ApiError && cause.status === 409) {
        setError("technical");
      } else {
        const retryable = cause instanceof ApiError &&
          (cause.kind === "network" || cause.kind === "timeout" || cause.status === 429 || cause.status >= 500);
        setError(previous => url === assignment && previous === "unavailable" && retryable
          ? previous : "network");
      }
      return false;
    } finally { acting.current = false; setBusy(false); }
  }, [path, onChange, reading.delivery_id, assignment]);

  useEffect(() => {
    if (!waiting || archiving || readOnly || reading.module ||
        !["ready_to_assign", "technically_missing"].includes(reading.state)) return;
    const timer = window.setInterval(() => {
      void send(assignment, { stage: reading.stage });
    }, phased ? 3000 : 15000);
    return () => window.clearInterval(timer);
  }, [waiting, archiving, readOnly, reading.module, reading.state, reading.stage, send, assignment, phased]);

  useEffect(()=>{
    if(reading.state!=="evaluating") return;
    const timer=window.setInterval(()=>void send("",undefined,false),2500);
    return ()=>window.clearInterval(timer);
  },[reading.state,send]);

  useEffect(() => {
    if (reading.state !== "challenge_choice" || !reading.offer_expires_at || !reading.server_now) return;
    const remaining = Date.parse(reading.offer_expires_at) - Date.parse(reading.server_now);
    const timer = window.setTimeout(() => void send("", undefined, false), Math.min(60000, Math.max(500, remaining + 250)));
    const refresh = () => void send("", undefined, false);
    window.addEventListener("focus", refresh);
    window.addEventListener("online", refresh);
    return () => {
      clearTimeout(timer);
      window.removeEventListener("focus", refresh);
      window.removeEventListener("online", refresh);
    };
  }, [reading.state, reading.offer_expires_at, reading.server_now, send]);

  if (reading.state === "challenge_choice" && !readOnly) return <section className="reading-ready" aria-busy={busy}>
    <h3>{l("Your reading placement", "سطح خواندن شما")} · <bdi>{reading.base_placement}</bdi></h3>
    <p>{l("You answered every question correctly. Try one more timed passage for C2, or keep your current placement. Your result can only go up.",
      "همهٔ پاسخ‌ها درست بود. می‌توانید برای C2 یک متن زمان‌دار دیگر بخوانید یا همین سطح را نگه دارید. نتیجهٔ شما پایین نمی‌آید.")}</p>
    {reading.duration_seconds && <p>{l("The timer starts when you choose the challenge.", "با انتخاب چالش زمان‌سنج شروع می‌شود.")} <bdi>{reading.duration_seconds / 60}</bdi> {l("minutes", "دقیقه")}</p>}
    {reading.offer_expires_at && <p>{l("If you leave, your current placement becomes final on", "اگر انتخاب نکنید، سطح فعلی در این زمان نهایی می‌شود")}{" "}
      <time dateTime={reading.offer_expires_at}>{new Date(reading.offer_expires_at).toLocaleString(locale === "fa" ? "fa-IR" : "en")}</time></p>}
    <div className="profile-actions">
      <button disabled={busy} onClick={() => void send("/reading/v4/decision", {decision:"start"})}>{l("Start timed challenge", "شروع چالش زمان‌دار")}</button>
      <button className="secondary" disabled={busy} onClick={() => void send("/reading/v4/decision", {decision:"skip"})}>{l("Keep my placement", "ثبت سطح فعلی")}</button>
    </div>
    {error && <Notice tone="error">{l("Could not confirm your choice. Reconnect and try again.", "انتخاب تأیید نشد. دوباره وصل شوید و تلاش کنید.")}</Notice>}
  </section>;

  if (reading.result) return <>
    <ReadingReport result={reading.result} locale={locale}/>
    <ReadingFeedback attempt={path} initial={reading} locale={locale}/>
  </>;
  if (reading.state === "complete") return <Notice tone="success">{l(
    "Reading completed. Your evidence will be available when the diagnostic is complete.",
    "بخش خواندن کامل شد. شواهد پس از پایان ارزیابی در دسترس خواهند بود.")}</Notice>;

  return <div className="reading-module" aria-busy={busy}>
    <h3 ref={focus} tabIndex={-1}>{l("Reading stage", "مرحلهٔ خواندن")} {reading.stage}
      {reading.max_stages === 3 && <small> · {l("Up to 3 stages", "حداکثر ۳ مرحله")}</small>}
      {reading.stage === 4 && " · " + l("Confirmation", "تأیید")}</h3>
    {reading.purpose === "challenge" && <p>{l("This timed C2 challenge can only raise your placement.", "این چالش زمان‌دار C2 فقط می‌تواند سطح شما را بالاتر ببرد.")}</p>}
    {reading.purpose === "probe" && <p>{l("Read one short passage to finish your placement.", "برای تکمیل تعیین سطح یک متن کوتاه بخوانید.")}</p>}
    {!phased && reading.version!==3 && <div className="task-progress">
      <span>{l("Responses completed", "پاسخ‌های ثبت‌شده")} <bdi>{reading.completed_units}</bdi></span>
      <progress aria-label={l("Submitted responses", "پاسخ‌های ثبت‌شده")}
        value={reading.completed_units} max={reading.stage === 4 ? reading.max_units : 24}/>
    </div>}
    {reading.submission_reason==="timeout" && <Notice tone="success">{l("Time expired. Your saved answers were submitted.","زمان تمام شد. پاسخ‌های ذخیره‌شده ثبت شدند.")}</Notice>}
    {busy && !archiving && !waiting && <Skeleton mode={reading.module ? "review" : "prepare"}
      label={reading.module ? l("Checking your reading stage…", "داریم این مرحله رو بررسی می‌کنیم…")
        : l("Loading your passages…", "داریم متن‌ها رو می‌گیریم…")} />}
    {waiting && <Skeleton label={
      l("Waiting for new passages. Your place is saved. Checking again every 15 seconds.",
        "منتظر متن‌های جدیدیم. پیشرفتت ذخیره شد. هر ۱۵ ثانیه دوباره بررسی می‌کنیم.")} />}
    {error && error !== "unavailable" && <Notice tone="error">{error === "technical" ?
        l("The reading stage needs to be reloaded before it can continue.", "برای ادامه، این مرحله رو دوباره باز کن.") :
        l("The request failed. Check your connection and retry.", "درخواست ناموفق بود. اتصال اینترنتت رو چک کن و دوباره امتحان کن.")}{" "}
      <button type="button" className="secondary" disabled={busy} onClick={() => void send("", undefined, false)}>
        {l("Reload saved stage", "بارگیری مرحلهٔ ذخیره‌شده")}</button></Notice>}
    {reading.state === "archived" || readOnly ? <p>{l("This reading attempt is archived.", "این ارزیابی خواندن بایگانی شده است.")}</p> :
      reading.state === "configuration_unavailable" ? <Notice tone="error">{l(
        "The assessment configuration for this attempt is unavailable. Archive the assessment to start again.",
        "پیکربندی این ارزیابی در دسترس نیست. برای شروع دوباره، ارزیابی رو بایگانی کن.")}</Notice> :
      reading.state==="evaluating" ? <p role="status">{l("Answers locked. Evaluating…","پاسخ‌ها ثبت شدند. در حال ارزیابی…")}</p> :
      reading.state==="ready_to_start" ? <ReadingReady locale={locale} reading={reading} busy={busy}
        start={()=>void send(`/reading/${phased ? "v4/phases" : "stages"}/${reading.stage}/start`,{delivery_id:reading.delivery_id,confirmed:true})}/> :
      (phased || reading.version===3) && reading.module && reading.delivery_id ?
        <ReadingWorkspace key={reading.delivery_id} locale={locale} path={path}
          session={reading as unknown as TimedSession} onChange={onChange}/> :
      reading.module && reading.delivery_id ?
        <PassageStage key={reading.delivery_id} module={reading.module} delivery={reading.delivery_id} locale={locale}
          busy={busy} onSubmit={drafts => send("/reading/stages/" + reading.stage + "/submit", {
            delivery_id: reading.delivery_id,
            responses: Object.fromEntries(reading.module!.scoring_units.map(unit => [
              unit.id, drafts[unit.id]?.trim() ? { status: "answered", answer: drafts[unit.id] } :
                { status: "learner_skipped" },
            ])),
          })}/> :
        <div className="profile-actions">
          <button type="button" disabled={busy} onClick={() => {
            void send(assignment, { stage: reading.stage });
          }}>
            {error === "unavailable" ? l("Check for new passages", "بررسی متن‌های تازه") :
              reading.state === "technically_missing" ?
              l("Recover reading stage", "بازیابی مرحله") : l("Open reading stage", "باز کردن مرحله")}
          </button>
        </div>}
    {standalone && reading.state !== "archived" && !readOnly && <div className="profile-actions">
      <button type="button" className="secondary" disabled={busy} onClick={() => setArchiving(true)}>
        {l("Archive reading attempt", "بایگانی ارزیابی خواندن")}</button>
    </div>}
    {archiving && <ConfirmDialog title={l("Archive this reading attempt?", "ارزیابی خواندن بایگانی شود؟")}
      onCancel={() => { if (!busy) setArchiving(false); }}>
      {error && <Notice tone="error">{l("The archive request failed. Try again.",
        "بایگانی ناموفق بود. دوباره امتحان کن.")}</Notice>}
      <p>{l("A future attempt will use different passages.", "در ارزیابی بعدی متن‌های دیگری ارائه می‌شود.")}</p>
      <div className="profile-actions">
        <button type="button" className="secondary" disabled={busy} onClick={() => setArchiving(false)}>
          {l("Cancel", "انصراف")}</button>
        <button type="button" disabled={busy} onClick={async () => {
          if (await send("/reading/archive", {})) setArchiving(false);
        }}>{l("Archive attempt", "بایگانی ارزیابی")}</button>
      </div>
    </ConfirmDialog>}
  </div>;
}
