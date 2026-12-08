"use client";

import { FormEvent, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { api, Account } from "@/lib/api";

export default function AuthForm({ mode }: { mode: "register" | "login" }) {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setBusy(true); setError(""); setSuccess("");
    try {
      if (mode === "register") {
        await api<{message: string}>("/api/auth/register", { method: "POST", body: JSON.stringify({ email, password }) });
        setSuccess("Check your email for the verification link. The local inbox is at localhost:8025.");
      } else {
        const account = await api<Account>("/api/auth/login", { method: "POST", body: JSON.stringify({ email, password }) });
        if (account.role === "learner") router.push("/dashboard");
        else { await api("/api/auth/logout", { method: "POST" }); setError("This dashboard is for learner accounts."); }
      }
    } catch (cause) { setError(cause instanceof Error ? cause.message : "Something went wrong"); }
    finally { setBusy(false); }
  }
  return <section className="auth-shell"><div className="auth-intro"><div className="eyebrow">YOUR NEXT CHAPTER</div><h1>{mode === "register" ? "Begin with curiosity." : "Welcome back."}</h1><p>{mode === "register" ? "A secure learner account keeps your progress yours." : "Your learning space is waiting for you."}</p></div><form className="panel" onSubmit={submit}><h2>{mode === "register" ? "Create your account" : "Sign in"}</h2><label htmlFor="email">Email address</label><input id="email" type="email" autoComplete="email" required value={email} onChange={e => setEmail(e.target.value)} /><label htmlFor="password">Password</label><input id="password" type="password" autoComplete={mode === "register" ? "new-password" : "current-password"} required minLength={mode === "register" ? 12 : undefined} value={password} onChange={e => setPassword(e.target.value)} /><p className="hint">{mode === "register" ? "Use at least 12 characters." : "Use the password you created."}</p>{error && <p role="alert" className="error">{error}</p>}{success && <p role="status" className="success">{success} <Link href="/verify">Request another link</Link></p>}<button disabled={busy}>{busy ? "Please wait…" : mode === "register" ? "Create account" : "Sign in"}</button><p className="switch">{mode === "register" ? <>Already registered? <Link href="/login">Sign in</Link></> : <>New here? <Link href="/register">Create an account</Link></>}</p></form></section>;
}

