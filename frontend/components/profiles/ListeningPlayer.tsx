"use client";

import { useEffect, useRef, useState } from "react";
import { API } from "@/lib/api";
import type { Interface } from "@/lib/profiles";

export default function ListeningPlayer({ path, remaining, locale, onUnavailable, onError, onPlayed }: {
  path: string; remaining: number; locale: Interface;
  onUnavailable: () => void; onError: (grant: string) => void; onPlayed: () => void;
}) {
  const local = (en: string, fa: string) => locale === "fa" ? fa : en;
  const audio = useRef<HTMLAudioElement>(null);
  const objectUrl = useRef("");
  const request = useRef<AbortController | null>(null);
  const grant = useRef("");
  const [busy, setBusy] = useState(false);
  const [loaded, setLoaded] = useState(false);
  const [playing, setPlaying] = useState(false);
  const [time, setTime] = useState(0);
  const [duration, setDuration] = useState(0);
  const [error, setError] = useState(false);

  useEffect(() => () => {
    request.current?.abort();
    if (objectUrl.current) URL.revokeObjectURL(objectUrl.current);
  }, []);

  async function toggle() {
    const player = audio.current;
    if (!player) return;
    if (!player.paused) { player.pause(); return; }
    setError(false);
    if (!objectUrl.current) {
      const current = new AbortController();
      request.current = current;
      grant.current = crypto.randomUUID();
      setBusy(true);
      try {
        const response = await fetch(API + path, {
          method: "POST", credentials: "include", cache: "no-store",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ request_id: grant.current }), signal: current.signal,
        });
        if (!response.ok) {
          if (response.status === 503 || response.status === 409) onUnavailable();
          throw new Error("Audio request failed");
        }
        const blob = await response.blob();
        if (current.signal.aborted) return;
        objectUrl.current = URL.createObjectURL(blob);
        player.src = objectUrl.current;
        setLoaded(true);
        onPlayed();
      } catch {
        if (!current.signal.aborted) setError(true);
        return;
      } finally {
        if (!current.signal.aborted) setBusy(false);
      }
    }
    try { await player.play(); }
    catch { setError(true); }
  }

  return <div className="listening-player" lang={locale} dir={locale === "fa" ? "rtl" : "ltr"}>
    <audio ref={audio} preload="none" onPlaying={() => setPlaying(true)} onPause={() => setPlaying(false)}
      onTimeUpdate={e => setTime(e.currentTarget.currentTime)}
      onLoadedMetadata={e => setDuration(e.currentTarget.duration)}
      onEnded={e => {
        setPlaying(false);
        URL.revokeObjectURL(objectUrl.current);
        objectUrl.current = "";
        setLoaded(false);
        e.currentTarget.removeAttribute("src");
        e.currentTarget.load();
      }}
      onError={() => { if (grant.current && objectUrl.current) onError(grant.current); }} />
    <button type="button" disabled={busy || (!loaded && !remaining)} onClick={() => void toggle()}>
      {playing ? local("Pause", "مکث") : loaded ? local("Resume audio", "ادامهٔ صدا") :
        local("Play recording", "پخش صدا")}
    </button>
    <progress max={Math.max(1, duration || 0)} value={time} aria-label={local("Playback progress", "پیشرفت پخش")}/>
    <span>{local("Plays remaining", "دفعات پخش باقی‌مانده")} · {remaining}</span>
    {busy && <span role="status">{local("Loading audio…", "در حال بارگیری صدا…")}</span>}
    {error && <span role="alert">{local("Audio playback failed. Try the play control again or reload saved state.",
      "پخش ناموفق بود. دوباره تلاش کنید یا وضعیت ذخیره‌شده را بارگیری کنید.")}</span>}
  </div>;
}
