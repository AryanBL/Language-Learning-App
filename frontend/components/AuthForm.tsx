"use client";

import { Eye, EyeOff, ShieldCheck } from "lucide-react";
import { FormEvent, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { api, ApiError, type Account } from "@/lib/api";
import { usePublicCopy } from "./PublicShell";
import { Notice } from "./Status";

const errorsFa: Record<string, string> = {
  "Email already registered": "این ایمیل قبلاً ثبت شده است.",
  "Invalid email or password": "ایمیل یا گذرواژه درست نیست.",
  "Verify your email before signing in": "پیش از ورود، ایمیل خود را تأیید کنید.",
  "Email delivery unavailable; request a new link later": "ارسال ایمیل در دسترس نیست. کمی بعد پیوند تازه‌ای درخواست کنید.",
  "Too many requests; try later": "تعداد درخواست‌ها زیاد است. کمی بعد دوباره تلاش کنید.",
  "Sign in with a learner account to use this workspace.": "با حساب یادگیرنده وارد شوید.",
  "We couldn’t connect. Check your connection and try again.": "ارتباط برقرار نشد. اتصال خود را بررسی کنید و دوباره تلاش کنید.",
};

export default function AuthForm({ mode }: { mode: "register" | "login" }) {
  const router = useRouter();
  const { t } = usePublicCopy();
  const register = mode === "register";
  const [visible, setVisible] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [needsVerification, setNeedsVerification] = useState(false);
  const [registered, setRegistered] = useState("");

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (busy) return;
    const fields = new FormData(event.currentTarget);
    const email = String(fields.get("email"));
    const password = String(fields.get("password"));
    setBusy(true);
    setError("");
    setNeedsVerification(false);
    try {
      if (register) {
        await api("/api/auth/register", { method: "POST", body: JSON.stringify({ email, password }) });
        setRegistered(email);
      } else {
        const account = await api<Account>("/api/auth/login", { method: "POST", body: JSON.stringify({ email, password }) });
        if (account.role === "learner") {
          router.replace("/dashboard");
          return;
        }
        await api("/api/auth/logout", { method: "POST" });
        setError("Sign in with a learner account to use this workspace.");
      }
    } catch (cause) {
      if (cause instanceof ApiError) {
        setError(cause.message);
        setNeedsVerification(cause.status === 403 || (register && [409, 503].includes(cause.status)));
      } else {
        setError("We couldn’t connect. Check your connection and try again.");
      }
    }
    setBusy(false);
  }

  return <section className="site-frame auth-shell">
    <div className="auth-intro">
      <p className="eyebrow"><span aria-hidden="true" />{t("Learner account", "حساب یادگیرنده")}</p>
      <h1>{register ? t("Start your learning plan.", "برنامهٔ یادگیری‌تان را بسازید.") : t("Welcome back.", "خوش آمدید.")}</h1>
      <p>{register ? t("Create your account to assess your English or French and save your study roadmap.", "با ساخت حساب می‌توانید سطح انگلیسی یا فرانسوی خود را بسنجید و برنامهٔ مطالعه‌تان را ذخیره کنید.") :
        t("Pick up your diagnostic, revisit your roadmap or continue today’s practice.", "ارزیابی‌تان را ادامه دهید، نقشهٔ یادگیری را مرور کنید یا تمرین امروز را انجام دهید.")}</p>
    </div>
    {registered ? <div className="panel auth-panel">
      <h2>{t("Check your inbox", "صندوق ورودی‌تان را بررسی کنید")}</h2>
      <Notice tone="success">{t("Verification link sent to", "پیوند تأیید ارسال شد به")} <bdi>{registered}</bdi>.</Notice>
      <p>{t("Open the link to confirm your address, then sign in. Check your spam folder if the email hasn’t arrived.", "پیوند داخل ایمیل را باز کنید و سپس وارد شوید. اگر ایمیل نرسیده است، پوشهٔ هرزنامه را بررسی کنید.")}</p>
      <div className="actions"><Link className="button" href="/login">{t("Go to sign in", "رفتن به صفحهٔ ورود")}</Link><Link href="/verify">{t("Request another link", "درخواست پیوند تازه")}</Link></div>
    </div> : <form className="panel auth-panel" onSubmit={submit} aria-busy={busy}>
      <h2>{register ? t("Create your account", "ساخت حساب کاربری") : t("Sign in", "ورود")}</h2>
      <fieldset disabled={busy}>
        <label htmlFor="email">{t("Email address", "نشانی ایمیل")}</label>
        <input id="email" name="email" type="email" dir="ltr" autoComplete="email" required />
        <label htmlFor="password">{t("Password", "گذرواژه")}</label>
        <div className="password-field">
          <input id="password" name="password" dir="auto" type={visible ? "text" : "password"}
            autoComplete={register ? "new-password" : "current-password"} required
            minLength={register ? 12 : undefined} maxLength={register ? 128 : undefined}
            aria-describedby={register ? "password-hint" : undefined} />
          <button type="button" className="icon-button" aria-label={t("Show password", "نمایش گذرواژه")} aria-pressed={visible}
            onClick={() => setVisible(value => !value)}>
            {visible ? <EyeOff size={20} aria-hidden="true" /> : <Eye size={20} aria-hidden="true" />}
          </button>
        </div>
        {register && <p className="hint" id="password-hint">{t("Use at least 12 characters.", "دست‌کم ۱۲ نویسه وارد کنید.")}</p>}
        {error && <Notice tone="error">{t(error, errorsFa[error] ?? "درخواست انجام نشد. اطلاعات واردشده را بررسی کنید و دوباره تلاش کنید.")} {needsVerification && <Link href="/verify">{t("Request a verification link", "درخواست پیوند تأیید")}</Link>}</Notice>}
        <button className="wide" type="submit">{busy ? (register ? t("Creating account…", "در حال ساخت حساب…") : t("Signing in…", "در حال ورود…")) :
          (register ? t("Create account", "ساخت حساب") : t("Sign in", "ورود"))}</button>
      </fieldset>
      <p className="switch">{register ? <>{t("Already registered?", "حساب دارید؟")} <Link href="/login">{t("Sign in", "ورود")}</Link></> :
        <>{t("New here?", "تازه‌واردید؟")} <Link href="/register">{t("Create an account", "ساخت حساب")}</Link></>}</p>
      {register && <p className="hint auth-note"><ShieldCheck size={16} aria-hidden="true" /> {t("Email verification is required.", "تأیید ایمیل الزامی است.")}</p>}
    </form>}
  </section>;
}
