"use client";

import { Headphones, Pause, Play } from "lucide-react";
import { useEffect, useRef, useState } from "react";
import { API } from "@/lib/api";
import type { Interface } from "@/lib/profiles";

export default function ListeningPlayer({ path, remaining, locale, onUnavailable, onError, onPlayed }: {
  path: string; remaining: number; locale: Interface;
  onUnavailable: () => Promise<void>; onError: (grant: string) => void; onPlayed: () => void;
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
  const [buffering, setBuffering] = useState(false);
  const [needsRefresh, setNeedsRefresh] = useState(false);

  useEffect(() => () => {
    request.current?.abort();
    if (objectUrl.current) URL.revokeObjectURL(objectUrl.current);
  }, []);

  async function reconcile(current: AbortController) {
    try {
      await onUnavailable();
      if (!current.signal.aborted) setNeedsRefresh(false);
    } catch {
      if (!current.signal.aborted) setNeedsRefresh(true);
    }
  }

  async function retryRefresh() {
    if (request.current) return;
    const current = new AbortController();
    request.current = current;
    setBusy(true);
    try {
      await reconcile(current);
    } finally {
      if (!current.signal.aborted) {
        request.current = null;
        setBusy(false);
      }
    }
  }

  async function toggle() {
    const player = audio.current;
    if (!player || request.current || needsRefresh) return;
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
          body: JSON.stringify({ request_id: grant.current }),
          signal: AbortSignal.any([current.signal, AbortSignal.timeout(30000)]),
        });
        if (!response.ok || !response.headers.get("Content-Type")?.startsWith("audio/"))
          throw new Error("Audio request failed");
        const blob = await response.blob();
        if (!blob.size) throw new Error("The audio response was empty");
        if (current.signal.aborted) return;
        objectUrl.current = URL.createObjectURL(blob);
        player.src = objectUrl.current;
        setLoaded(true);
        onPlayed();
      } catch {
        if (!current.signal.aborted) {
          setError(true);
          await reconcile(current);
        }
        return;
      } finally {
        if (!current.signal.aborted) {
          request.current = null;
          setBusy(false);
        }
      }
    }
    try { await player.play(); }
    catch { setBuffering(false); setError(true); }
  }

  function freeRecording(player: HTMLAudioElement) {
    if (objectUrl.current) URL.revokeObjectURL(objectUrl.current);
    objectUrl.current = "";
    setLoaded(false);
    setPlaying(false);
    setBuffering(false);
    player.removeAttribute("src");
    player.load();
  }

  const format = (seconds: number) => {
    const whole = Math.max(0, Math.floor(Number.isFinite(seconds) ? seconds : 0));
    const minute = new Intl.NumberFormat(locale, { useGrouping: false });
    const second = new Intl.NumberFormat(locale, { minimumIntegerDigits: 2 });
    return `${minute.format(Math.floor(whole / 60))}:${second.format(whole % 60)}`;
  };
  return <div className="listening-player" lang={locale} dir={locale === "fa" ? "rtl" : "ltr"}>
    <audio ref={audio} preload="none" onPlaying={() => { setPlaying(true); setBuffering(false); }}
      onPause={() => { setPlaying(false); setBuffering(false); }}
      onWaiting={() => { if (objectUrl.current) setBuffering(true); }}
      onTimeUpdate={e => setTime(e.currentTarget.currentTime)}
      onLoadedMetadata={e => setDuration(e.currentTarget.duration)}
      onEnded={e => freeRecording(e.currentTarget)}
      onError={e => {
        if (grant.current && objectUrl.current) {
          freeRecording(e.currentTarget);
          setError(true);
          onError(grant.current);
        }
      }}
    />
    <div className="audio-intro"><Headphones size={20} aria-hidden="true" />
      <p>{local("Listen before answering. You can pause and resume the current play.", "قبل از جواب دادن گوش بده. می‌تونی پخش رو متوقف کنی و از همون‌جا ادامه بدی.")}</p>
    </div>
    <div className="audio-controls">
      <button type="button" disabled={busy || needsRefresh || (!loaded && !remaining)} onClick={() => void toggle()}>
        {playing ? <Pause size={17} aria-hidden="true" /> : <Play size={17} aria-hidden="true" />}
        {playing ? local("Pause", "مکث") : loaded ? local("Resume audio", "ادامهٔ صدا") :
          local("Play recording", "پخش صدا")}
      </button>
      <progress dir="ltr" max={Math.max(1, duration || 0)} value={time} aria-label={local("Playback progress", "پیشرفت پخش")}/>
      <span className="audio-time" dir="ltr">{format(time)} / {format(duration)}</span>
    </div>
    <span>{local("Plays remaining", "دفعات پخش باقی‌مانده")} · {new Intl.NumberFormat(locale).format(remaining)}</span>
    {(busy || buffering) && <span role="status">{busy ? local("Loading audio…", "در حال بارگیری صدا…") :
      local("Buffering audio…", "در حال آماده‌سازی پخش…")}</span>}
    {error && <span role="alert">{local("Audio playback failed. Try the play control again or reload saved state.",
      "پخش ناموفق بود. دوباره امتحان کن یا از آخرین نقطهٔ ذخیره‌شده ادامه بده.")}</span>}
    {needsRefresh && <button type="button" className="secondary" disabled={busy}
      onClick={() => void retryRefresh()}>
      {local("Refresh remaining plays", "به‌روزرسانی دفعات پخش باقی‌مانده")}
    </button>}
  </div>;
}
