"use client";

import { MailCheck } from "lucide-react";
import Link from "next/link";
import { FormEvent, useRef, useState } from "react";
import { api, ApiError } from "@/lib/api";
import { usePublicCopy } from "./PublicShell";
import { Notice } from "./Status";

export default function VerifyForm() {
  const { t } = usePublicCopy();
  const tokenRef = useRef("");
  const [state, setState] = useState<"idle" | "loading" | "success" | "error">("idle");
  const [message, setMessage] = useState<readonly [string, string]>(["", ""]);
  const [resendBusy, setResendBusy] = useState(false);
  const [resendNotice, setResendNotice] = useState<{ text: readonly [string, string]; error: boolean } | null>(null);

  async function verify() {
    if (state === "loading") return;
    tokenRef.current ||= new URLSearchParams(window.location.hash.slice(1)).get("token") ?? "";
    if (!tokenRef.current) {
      setState("error");
      setMessage(["Open the verification link in your email or request a new one below.", "پیوند تأیید را در ایمیل‌تان باز کنید یا در همین صفحه پیوند تازه‌ای درخواست کنید."]);
      return;
    }
    window.history.replaceState(window.history.state, "", window.location.pathname + window.location.search);
    setState("loading");
    setMessage(["", ""]);
    try {
      await api("/api/auth/verify", { method: "POST", body: JSON.stringify({ token: tokenRef.current }) });
      tokenRef.current = "";
      setState("success");
      setMessage(["Email verified. You can now sign in.", "ایمیل تأیید شد. اکنون می‌توانید وارد شوید."]);
    } catch (cause) {
      if (cause instanceof ApiError && [400, 422].includes(cause.status)) {
        tokenRef.current = "";
        setMessage(["This link is invalid, expired or already used. Request a new link or try signing in.", "این پیوند نامعتبر، منقضی یا استفاده‌شده است. پیوند تازه‌ای درخواست کنید یا وارد شوید."]);
      } else {
        setMessage(["We couldn’t verify your address. Check your connection and retry.", "تأیید ایمیل انجام نشد. اتصال خود را بررسی کنید و دوباره تلاش کنید."]);
      }
      setState("error");
    }
  }

  async function resend(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (resendBusy) return;
    const email = new FormData(event.currentTarget).get("email");
    setResendBusy(true);
    setResendNotice(null);
    try {
      const result = await api<{ message: string }>("/api/auth/resend", {
        method: "POST", body: JSON.stringify({ email }),
      });
      setResendNotice({ text: [result.message, "اگر حساب تأییدنشده‌ای با این نشانی وجود داشته باشد، پیوند ارسال شده است."], error: false });
    } catch {
      setResendNotice({ text: ["Couldn’t request a new link. Try again shortly.", "درخواست پیوند تازه انجام نشد. کمی بعد دوباره تلاش کنید."], error: true });
    } finally {
      setResendBusy(false);
    }
  }

  return <section className="center-card">
    <span className="icon-tile"><MailCheck size={22} aria-hidden="true" /></span>
    <h1>{t("Confirm your address", "ایمیل خود را تأیید کنید")}</h1>
    <p>{t("Verify your email before signing in to your learner space.", "پیش از ورود به فضای یادگیری، نشانی ایمیل خود را تأیید کنید.")}</p>
    {state !== "success" && <button onClick={verify} disabled={state === "loading"}>
      {state === "loading" ? t("Verifying…", "در حال تأیید…") : t("Verify email", "تأیید ایمیل")}
    </button>}
    {message[0] && <Notice tone={state === "error" ? "error" : "success"}>{t(...message)}</Notice>}
    {state !== "success" && <form className="resend-form" onSubmit={resend} aria-busy={resendBusy}>
      <h2>{t("Need a new link?", "به پیوند تازه نیاز دارید؟")}</h2>
      <label htmlFor="resend-email">{t("Email address", "نشانی ایمیل")}</label>
      <input id="resend-email" name="email" type="email" dir="ltr" autoComplete="email" required />
      <button className="secondary" disabled={resendBusy}>{resendBusy ? t("Sending…", "در حال ارسال…") : t("Send new link", "ارسال پیوند تازه")}</button>
      {resendNotice && <Notice tone={resendNotice.error ? "error" : "info"}>{t(...resendNotice.text)}</Notice>}
    </form>}
    <Link className={state === "success" ? "button" : "text-link"} href="/login">{t("Go to sign in", "رفتن به صفحهٔ ورود")}</Link>
  </section>;
}
