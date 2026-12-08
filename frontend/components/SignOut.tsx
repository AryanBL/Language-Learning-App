"use client";
import { useRouter } from "next/navigation";
import { useState } from "react";
import { api } from "@/lib/api";
export default function SignOut({
  label = "Sign out", pendingLabel = "Signing out…", errorLabel = "Sign-out failed", disabled = false,
}: { label?: string; pendingLabel?: string; errorLabel?: string; disabled?: boolean }) {
  const router = useRouter();
  const [busy, setBusy] = useState(false);
  const [failed, setFailed] = useState(false);

  async function signOut() {
    setBusy(true);
    setFailed(false);
    try {
      await api("/api/auth/logout", { method: "POST" });
      router.replace("/login");
      router.refresh();
    } catch {
      setFailed(true);
      setBusy(false);
    }
  }

  return <>
    <button type="button" className="secondary" disabled={busy || disabled} onClick={signOut}>
      {busy ? pendingLabel : label}
    </button>
    {failed && <p role="alert" className="error">{errorLabel}</p>}
  </>;
}

