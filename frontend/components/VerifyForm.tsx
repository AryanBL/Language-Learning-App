"use client";

import Link from "next/link";
import { FormEvent, useState } from "react";
import { api } from "@/lib/api";

export default function VerifyForm() {
  const [state, setState] = useState<"idle" | "loading" | "success" | "error">("idle");
  const [message, setMessage] = useState("");
  const [email, setEmail] = useState("");
  const [resendBusy, setResendBusy] = useState(false);
  const [resendMessage, setResendMessage] = useState("");

  async function verify() {
    const token = new URLSearchParams(window.location.hash.slice(1)).get("token");
    if (!token) {
      setState("error");
      setMessage("This link is missing its token.");
      return;
    }
    window.history.replaceState(null, "", window.location.pathname + window.location.search);
    setState("loading");
    setMessage("");
    try {
      const result = await api<{ message: string }>("/api/auth/verify", {
        method: "POST",
        body: JSON.stringify({ token }),
      });
      setMessage(result.message);
      setState("success");
    } catch (cause) {
      setMessage(cause instanceof Error ? cause.message : "Verification failed");
      setState("error");
    }
  }

  async function resend(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setResendBusy(true);
    setResendMessage("");
    try {
      const result = await api<{ message: string }>("/api/auth/resend", {
        method: "POST",
        body: JSON.stringify({ email }),
      });
      setResendMessage(result.message);
    } catch (cause) {
      setResendMessage(cause instanceof Error ? cause.message : "Could not request a new link");
    } finally {
      setResendBusy(false);
    }
  }

  return <section className="center-card">
    <div className="eyebrow">EMAIL VERIFICATION</div>
    <h1>Confirm your address</h1>
    <p>Verify your email before signing in to your learner space.</p>
    <button onClick={verify} disabled={state === "loading" || state === "success"}>
      {state === "loading" ? "Verifying…" : state === "success" ? "Verified" : "Verify email"}
    </button>
    {message && <p role={state === "error" ? "alert" : "status"} className={state === "error" ? "error" : "success"}>{message}</p>}
    <form className="resend-form" onSubmit={resend}>
      <h2>Need a new link?</h2>
      <label htmlFor="resend-email">Email address</label>
      <input id="resend-email" type="email" autoComplete="email" required value={email} onChange={event => setEmail(event.target.value)} />
      <button className="secondary" disabled={resendBusy}>{resendBusy ? "Sending…" : "Send new link"}</button>
      {resendMessage && <p role="status" className="hint">{resendMessage}</p>}
    </form>
    <p className="switch"><Link href="/login">Go to sign in</Link></p>
  </section>;
}
