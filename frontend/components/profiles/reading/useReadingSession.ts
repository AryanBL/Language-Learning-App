import { useState, useEffect, useRef, useCallback } from "react";
import { api, ApiError } from "@/lib/api";
import type { ReadingView } from "../ReadingModule";
import type { TimedSession } from "./ReadingWorkspace";

type Snapshot = {
  responses: Record<string, string>;
  flagged_unit_ids: string[];
  revision: number;
};
type SaveState = "saved" | "saving" | "offline" | "invalid" | "conflict" | "locked";

const isRevisionConflict = (error: unknown) =>
  error instanceof ApiError && error.status === 409 &&
  error.message === "reading_revision_conflict";

export function useReadingSession<T extends { reading: ReadingView | null }>(
  path: string,
  session: TimedSession,
  onChange: (value: T) => Promise<void>,
) {
  const phased = session.version === 4 || session.version === 5;
  const route = `${path}/reading/${phased ? "v4/phases" : "stages"}/${session.stage}`;
  const id = session.delivery_id;
  const [answers, setAnswers] = useState(session.responses);
  const [flags, setFlags] = useState(session.flagged_unit_ids);
  const [status, setStatus] = useState<SaveState>("saved");
  const [seconds, setSeconds] = useState(() =>
    Math.max(
      0,
      Math.ceil(
        (Date.parse(session.deadline_at) - Date.parse(session.server_now)) /
          1000,
      ),
    ),
  );
  const [closing, setClosing] = useState(false);
  const latest = useRef<Snapshot>(session);
  const saved = useRef<Snapshot>(session);
  const rejected = useRef<Snapshot | null>(null);
  const timer = useRef<number | undefined>(undefined);
  const end = useRef<number | null>(null);
  const closed = useRef(false);
  const conflict = useRef(false);
  const flight = useRef<Promise<boolean> | null>(null);
  const refreshing = useRef<Promise<boolean> | null>(null);
  const submitting = useRef(false);
  const submitUncertain = useRef(false);
  const finalized = useRef(false);
  const syncRef = useRef<() => Promise<boolean>>(async () => false);
  const pending = useRef<{ body: string; snapshot: Snapshot } | null>(
    null,
  );
  const syncTime = useCallback(
    (now: string) => {
      end.current =
        performance.now() + Date.parse(session.deadline_at) - Date.parse(now);
    },
    [session.deadline_at],
  );

  const flush = useCallback(async () => {
    clearTimeout(timer.current);
    if (closed.current || conflict.current) return false;
    if (flight.current) return flight.current;
    const run = async () => {
      while (latest.current !== saved.current && !closed.current) {
        if (latest.current === rejected.current) return false;
        const current = pending.current?.snapshot ?? latest.current;
        if (!pending.current) {
          const changes: Record<string, string | null> = {};
          for (const key of new Set([
            ...Object.keys(saved.current.responses),
            ...Object.keys(current.responses),
          ])) {
            if (current.responses[key] !== saved.current.responses[key])
              changes[key] = current.responses[key] ?? null;
          }
          pending.current = {
            snapshot: current,
            body: JSON.stringify({
              delivery_id: id,
              request_id: crypto.randomUUID(),
              base_revision: saved.current.revision,
              changes,
              flags: current.flagged_unit_ids,
            }),
          };
        }
        try {
          setStatus("saving");
          const result = await api<{ revision: number; server_now: string }>(
            route + "/draft",
            {
              method: "PATCH",
              signal: AbortSignal.timeout(8000),
              body: pending.current.body,
            },
          );
          pending.current = null;
          current.revision = result.revision;
          saved.current = current;
          syncTime(result.server_now);
        } catch (error) {
          if (isRevisionConflict(error)) {
            conflict.current = true;
            setStatus("conflict");
          } else if (error instanceof ApiError && error.status === 422) {
            pending.current = null;
            rejected.current = current;
            if (latest.current !== current) continue;
            setStatus("invalid");
          } else if (error instanceof ApiError && error.status === 409) {
            closed.current = true;
            setStatus("locked");
            void syncRef.current();
          } else setStatus("offline");
          return false;
        }
      }
      if (!closed.current) setStatus("saved");
      return !closed.current;
    };
    flight.current = run();
    try {
      return await flight.current;
    } finally {
      flight.current = null;
    }
  }, [route, id, syncTime]);

  const refresh = useCallback(
    async (discard = false): Promise<boolean> => {
      while (refreshing.current) {
        const active = await refreshing.current;
        if (!discard || !active) return active;
      }
      if (finalized.current) return false;
      const read = async () => {
        try {
          const attempt = await api<T>(path, {
            signal: AbortSignal.timeout(8000),
          });
          if (finalized.current) return false;
          const r = attempt.reading;
          if (r?.delivery_id !== id || r.state !== "in_progress") {
            closed.current = true;
            finalized.current = true;
            setStatus("locked");
            void onChange(attempt);
            return false;
          }
          const data = r as unknown as TimedSession;
          syncTime(data.server_now);
          closed.current = false;
          if (
            discard ||
            (latest.current === saved.current &&
              data.revision > saved.current.revision)
          ) {
            pending.current = null;
            conflict.current = false;
            saved.current = latest.current = data;
            setAnswers(data.responses);
            setFlags(data.flagged_unit_ids);
            setStatus("saved");
          }
          return true;
        } catch {
          if (finalized.current) return false;
          setStatus(conflict.current ? "conflict" :
            latest.current === rejected.current ? "invalid" : "offline");
          return false;
        }
      };
      refreshing.current = read();
      try {
        return await refreshing.current;
      } finally {
        refreshing.current = null;
      }
    },
    [path, id, onChange, syncTime],
  );
  useEffect(() => {
    syncRef.current = refresh;
  }, [refresh]);
  const recover = useCallback(async (discard = false) => {
    if (await refresh(discard) && !submitting.current) await flush();
  }, [refresh, flush]);
  useEffect(() => {
    function sync() {
      void recover();
    }
    syncTime(session.server_now);
    let retry = 0;
    function tick() {
      const left = Math.max(
        0,
        Math.ceil(((end.current ?? 0) - performance.now()) / 1000),
      );
      setSeconds(left);
      if (left === 0 && performance.now() >= retry) {
        closed.current = true;
        setStatus("locked");
        retry = performance.now() + 3000;
        sync();
      }
    }
    function resume() {
      if (!document.hidden) sync();
      else void flush();
    }
    function beforeUnload(event: BeforeUnloadEvent) {
      if (!closed.current && latest.current !== saved.current) {
        void flush();
        event.preventDefault();
        event.returnValue = true;
      }
    }
    const clock = window.setInterval(tick, 200);
    const check = window.setInterval(() => {
      if (!document.hidden) sync();
    }, 30000);
    window.addEventListener("online", resume);
    window.addEventListener("beforeunload", beforeUnload);
    document.addEventListener("visibilitychange", resume);
    return () => {
      clearInterval(clock);
      clearInterval(check);
      clearTimeout(timer.current);
      window.removeEventListener("online", resume);
      window.removeEventListener("beforeunload", beforeUnload);
      document.removeEventListener("visibilitychange", resume);
    };
  }, [session.server_now, syncTime, flush, recover]);
  function update(
    key: string,
    value: string,
    immediate: boolean,
    flag = false,
  ) {
    if (closed.current || conflict.current || closing) return;
    const next = { ...latest.current.responses };
    let marked = latest.current.flagged_unit_ids;
    if (flag)
      marked = marked.includes(key)
        ? marked.filter((x) => x !== key)
        : [...marked, key];
    else if (value) next[key] = value;
    else delete next[key];
    latest.current = {
      responses: next,
      flagged_unit_ids: marked,
      revision: saved.current.revision,
    };
    setAnswers(next);
    setFlags(marked);
    setStatus("saving");
    clearTimeout(timer.current);
    if (immediate) void flush();
    else timer.current = window.setTimeout(() => void flush(), 450);
  }
  async function submit() {
    if (submitting.current) return;
    submitting.current = true;
    setClosing(true);
    try {
      if (submitUncertain.current) {
        await refreshing.current;
        if (!(await refresh())) return;
        submitUncertain.current = false;
      }
      if (!(await flush())) return;
      const result = await api<T>(route + "/submit", {
        method: "POST",
        signal: AbortSignal.timeout(10000),
        body: JSON.stringify({
          delivery_id: id,
          expected_revision: saved.current.revision,
          confirmed: true,
        }),
      });
      closed.current = true;
      finalized.current = true;
      void onChange(result);
    } catch (error) {
      if (isRevisionConflict(error)) {
        conflict.current = true;
        setStatus("conflict");
      } else if (error instanceof ApiError && error.status === 422) {
        setStatus("invalid");
      } else {
        submitUncertain.current = true;
        setStatus("offline");
        await refreshing.current;
        if (await refresh()) submitUncertain.current = false;
      }
    } finally {
      submitting.current = false;
      setClosing(false);
    }
  }
  return {
    answers,
    flags,
    status,
    seconds,
    closing,
    update,
    flush,
    refresh: recover,
    submit,
  };
}
